/*!
 * ecommerce-ux-auditor · audit-snippet.js · v1.0
 * By Diana Coderina (diana.coderina.com · coderina.com) · MIT License
 *
 * A self-contained, read-only evidence collector for storefront audits.
 * Paste into the DevTools console, or pass the whole file to an agent browser
 * tool (Playwright MCP browser_evaluate, Chrome DevTools MCP evaluate_script,
 * or any "run JavaScript in page" tool). It resolves to one JSON-safe object.
 *
 * It does not change the page, except: it briefly moves focus to sample focus
 * styles (focus is restored afterwards) and stores the result on
 * window.__UX_AUDIT_LAST__ so you can run copy(JSON.stringify(window.__UX_AUDIT_LAST__, null, 2)).
 *
 * Options (optional, set before running):
 *   window.__UX_AUDIT_OPTS__ = { maxItems: 20, maxTextElements: 2500, focusSample: 15, perfWaitMs: 150, skipFocus: false }
 *
 * Every number here is a signal, not a verdict. Confirm each finding by eye
 * before it goes in the report. See references/evidence-capture.md.
 */
(async () => {
  'use strict';

  const OPTS = Object.assign(
    { maxItems: 20, maxTextElements: 2500, focusSample: 15, perfWaitMs: 150, skipFocus: false },
    window.__UX_AUDIT_OPTS__ || {}
  );
  const errors = [];
  const docEl = document.documentElement;
  const vw = docEl.clientWidth;
  const vh = window.innerHeight;
  const dpr = window.devicePixelRatio || 1;

  /* ------------------------------------------------------------------ utils */

  const round = (n, d = 2) => (Number.isFinite(n) ? Math.round(n * 10 ** d) / 10 ** d : null);
  const clip = (s, n = 80) => (s || '').replace(/\s+/g, ' ').trim().slice(0, n);
  const top = (arr, n = OPTS.maxItems) => arr.slice(0, n);
  const css = (el) => getComputedStyle(el);

  function safe(name, fn, fallback = null) {
    try {
      return fn();
    } catch (e) {
      errors.push(`${name}: ${e && e.message ? e.message : e}`);
      return fallback;
    }
  }

  function uniqueId(el) {
    if (!el.id) return null;
    const sel = '#' + CSS.escape(el.id);
    try {
      return document.querySelectorAll(sel).length === 1 ? sel : null;
    } catch (e) {
      return null;
    }
  }

  /** Short, human-readable CSS path (not guaranteed unique, good enough to find the node). */
  function cssPath(el) {
    if (!el || el.nodeType !== 1) return '';
    const own = uniqueId(el);
    if (own) return own;
    const parts = [];
    let node = el;
    while (node && node.nodeType === 1 && node !== document.body && node !== docEl && parts.length < 5) {
      const id = uniqueId(node);
      if (id) {
        parts.unshift(id);
        break;
      }
      let part = node.localName;
      const classes = Array.from(node.classList)
        .filter((c) => c.length < 40 && !/[0-9a-f]{6,}/i.test(c))
        .slice(0, 2);
      if (classes.length) part += '.' + classes.map((c) => CSS.escape(c)).join('.');
      const parent = node.parentElement;
      if (parent) {
        const same = Array.from(parent.children).filter((c) => c.localName === node.localName);
        if (same.length > 1) part += `:nth-of-type(${same.indexOf(node) + 1})`;
      }
      parts.unshift(part);
      node = parent;
    }
    return parts.join(' > ');
  }

  function rectOf(el) {
    const r = el.getBoundingClientRect();
    return { x: round(r.left, 0), y: round(r.top + window.scrollY, 0), w: round(r.width, 1), h: round(r.height, 1) };
  }

  /** Rendered and not hidden by display, visibility, or opacity:0 (self or ancestor). */
  function isVisible(el) {
    if (!el || !el.getClientRects || el.getClientRects().length === 0) return false;
    if (typeof el.checkVisibility === 'function') {
      if (!el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false;
    } else {
      const cs = css(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) return false;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  }

  const inAriaHidden = (el) => !!el.closest('[aria-hidden="true"], [inert]');

  /* ------------------------------------------------------- accessible name */

  function idrefText(ids) {
    return ids
      .split(/\s+/)
      .map((id) => document.getElementById(id))
      .filter(Boolean)
      .map((n) => clip(n.textContent, 200))
      .join(' ')
      .trim();
  }

  /** Approximation of the accessible name computation. Good for "is it empty?", not for exact strings. */
  function accName(el) {
    const labelledby = el.getAttribute('aria-labelledby');
    if (labelledby) {
      const t = idrefText(labelledby);
      if (t) return t;
    }
    const label = el.getAttribute('aria-label');
    if (label && label.trim()) return label.trim();

    const tag = el.localName;
    if (tag === 'input' || tag === 'select' || tag === 'textarea') {
      const type = (el.getAttribute('type') || '').toLowerCase();
      if (type === 'submit') return el.value || 'Submit';
      if (type === 'reset') return el.value || 'Reset';
      if (type === 'button') return (el.value || '').trim();
      if (type === 'image') return (el.getAttribute('alt') || el.getAttribute('value') || '').trim();
      if (el.labels && el.labels.length) {
        const t = Array.from(el.labels).map((l) => clip(l.innerText || l.textContent, 200)).join(' ').trim();
        if (t) return t;
      }
      return (el.getAttribute('title') || '').trim();
    }

    let t = clip(el.innerText || el.textContent, 200);
    if (!t) {
      t = Array.from(el.querySelectorAll('img[alt], [role="img"][aria-label], svg[aria-label], svg title'))
        .map((n) => (n.localName === 'title' ? n.textContent : n.getAttribute('alt') || n.getAttribute('aria-label') || ''))
        .join(' ')
        .trim();
    }
    if (!t) t = (el.getAttribute('title') || '').trim();
    return t;
  }

  /* ------------------------------------------------------------- colour */

  const canvasCtx = (() => {
    try {
      const c = document.createElement('canvas');
      c.width = 1;
      c.height = 1;
      return c.getContext('2d', { willReadFrequently: true });
    } catch (e) {
      return null;
    }
  })();
  const colorCache = new Map();

  /** Parse any computed colour into sRGB 0-255 + alpha 0-1. Falls back to canvas for oklch()/color() etc. */
  function parseColor(str) {
    if (!str) return null;
    if (colorCache.has(str)) return colorCache.get(str);
    let out = null;
    const m = str.match(/^rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$/i);
    if (m) {
      const a = m[4] === undefined ? 1 : m[4].endsWith('%') ? parseFloat(m[4]) / 100 : parseFloat(m[4]);
      out = { r: +m[1], g: +m[2], b: +m[3], a };
    } else if (str === 'transparent') {
      out = { r: 0, g: 0, b: 0, a: 0 };
    } else if (canvasCtx) {
      canvasCtx.globalCompositeOperation = 'copy';
      canvasCtx.fillStyle = 'rgba(0,0,0,0)';
      canvasCtx.fillStyle = str;
      canvasCtx.fillRect(0, 0, 1, 1);
      const d = canvasCtx.getImageData(0, 0, 1, 1).data;
      out = { r: d[0], g: d[1], b: d[2], a: d[3] / 255 };
    }
    colorCache.set(str, out);
    return out;
  }

  const toHex = (c) =>
    c ? '#' + [c.r, c.g, c.b].map((v) => Math.round(v).toString(16).padStart(2, '0')).join('') : null;
  const channel = (v) => {
    const c = v / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  };
  const luminance = (c) => 0.2126 * channel(c.r) + 0.7152 * channel(c.g) + 0.0722 * channel(c.b);
  const contrast = (a, b) => {
    const l1 = luminance(a);
    const l2 = luminance(b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  /** Source-over composite of `top` onto `bottom`. */
  function blend(topC, bottom) {
    const a = topC.a + bottom.a * (1 - topC.a);
    if (a === 0) return { r: 0, g: 0, b: 0, a: 0 };
    const mix = (k) => (topC[k] * topC.a + bottom[k] * bottom.a * (1 - topC.a)) / a;
    return { r: mix('r'), g: mix('g'), b: mix('b'), a };
  }

  /**
   * Walk ancestors to find the painted background behind `el`.
   * Returns { color } or { manual: reason } when it cannot be computed honestly.
   */
  function effectiveBackground(el) {
    const layers = [];
    let node = el;
    let reachedOpaque = false;
    while (node && node.nodeType === 1) {
      const cs = css(node);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return { manual: 'background-image or gradient behind text' };
      if (parseFloat(cs.opacity) < 1) return { manual: 'opacity < 1 on text or ancestor' };
      if (cs.filter && cs.filter !== 'none') return { manual: 'CSS filter on text or ancestor' };
      if (cs.mixBlendMode && cs.mixBlendMode !== 'normal') return { manual: 'mix-blend-mode on text or ancestor' };
      const bg = parseColor(cs.backgroundColor);
      if (bg && bg.a > 0) {
        layers.push(bg);
        if (bg.a >= 1) {
          reachedOpaque = true;
          break;
        }
      }
      node = node.parentElement;
    }
    let color = { r: 255, g: 255, b: 255, a: 1 }; // browser canvas default when nothing is opaque
    for (let i = layers.length - 1; i >= 0; i--) color = blend(layers[i], color);
    return { color, assumedWhiteCanvas: !reachedOpaque };
  }

  /** Detect media or positioned layers painted behind text that the ancestor walk cannot see (hero overlays). */
  function layerBehind(el) {
    const r = el.getBoundingClientRect();
    const cx = r.left + r.width / 2;
    const cy = r.top + r.height / 2;
    if (cx < 0 || cy < 0 || cx > vw || cy > vh) return null;
    const stack = document.elementsFromPoint(cx, cy);
    const i = stack.indexOf(el);
    if (i === -1) return null;
    for (const n of stack.slice(i + 1)) {
      const cs = css(n);
      if (n.contains(el)) {
        const bg = parseColor(cs.backgroundColor);
        if (bg && bg.a >= 1) return null;
        continue;
      }
      if (/^(img|video|canvas|picture|svg|iframe)$/.test(n.localName)) return `text sits over <${n.localName}>`;
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return 'text sits over a background-image layer';
      const bg = parseColor(cs.backgroundColor);
      if (bg && bg.a > 0) return 'text sits over a positioned, non-ancestor layer';
    }
    return null;
  }

  /* ------------------------------------------------------------------ meta */

  const meta = {
    tool: 'ecommerce-ux-auditor/audit-snippet',
    version: '1.0',
    url: location.href,
    title: document.title,
    lang: docEl.getAttribute('lang') || null,
    viewport: { width: vw, height: vh, innerWidth: window.innerWidth, dpr },
    zoomedOut: window.innerWidth > vw + 20 || (window.visualViewport ? window.visualViewport.scale < 0.99 : false),
    pageHasFocus: document.hasFocus(),
    domElements: document.getElementsByTagName('*').length,
    timestamp: new Date().toISOString(),
  };

  /* -------------------------------------------------------- viewport meta */

  const viewportMeta = safe('viewportMeta', () => {
    const tag = document.querySelector('meta[name="viewport"]');
    if (!tag) return { present: false, content: null, issues: ['No <meta name="viewport"> - mobile browsers will render a zoomed-out desktop layout.'] };
    const content = tag.getAttribute('content') || '';
    const map = {};
    content.split(/[,;]/).forEach((pair) => {
      const [k, v] = pair.split('=').map((s) => (s || '').trim().toLowerCase());
      if (k) map[k] = v;
    });
    const issues = [];
    if (map.width !== 'device-width') issues.push('viewport width is not device-width.');
    if (map['user-scalable'] === 'no' || map['user-scalable'] === '0') issues.push('user-scalable=no blocks pinch zoom (WCAG 1.4.4).');
    if (map['maximum-scale'] && parseFloat(map['maximum-scale']) < 2) issues.push(`maximum-scale=${map['maximum-scale']} limits zoom (WCAG 1.4.4).`);
    return { present: true, content, issues };
  });

  /* ------------------------------------------------------------- overflow */

  const overflow = safe('overflow', () => {
    const scrollWidth = docEl.scrollWidth;
    const hasOverflow = scrollWidth > vw + 1;
    const offenders = [];
    if (hasOverflow) {
      for (const el of document.body.querySelectorAll('*')) {
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        if (r.right <= vw + 1 && r.left >= -1) continue;
        // Ignore children of horizontally scrollable / clipped containers (carousels, tables in wrappers).
        let clipped = false;
        for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
          const ox = css(p).overflowX;
          if (ox === 'hidden' || ox === 'auto' || ox === 'scroll' || ox === 'clip') {
            clipped = true;
            break;
          }
        }
        if (clipped) continue;
        // Report the outermost offender only.
        if (offenders.length && offenders[offenders.length - 1].node.contains(el)) continue;
        offenders.push({ node: el, overBy: round(Math.max(r.right - vw, -r.left), 0) });
      }
    }
    return {
      hasOverflow,
      scrollWidth,
      clientWidth: vw,
      offenders: top(offenders.sort((a, b) => b.overBy - a.overBy)).map((o) => ({
        selector: cssPath(o.node),
        overByPx: o.overBy,
        text: clip(o.node.innerText, 60),
      })),
    };
  });

  /* --------------------------------------------------------------- images */

  const images = safe('images', () => {
    const imgs = Array.from(document.images);
    const missingAlt = [];
    const suspiciousAlt = [];
    const missingDimensions = [];
    const lazyAboveFold = [];
    const oversized = [];
    const noSrcset = [];
    const badAlt = /\.(jpe?g|png|webp|gif|avif|svg)$|^(image|img|photo|picture|product|untitled|placeholder|dsc[_-]?\d+|img[_-]?\d+|image[_-]?\d+)$/i;

    for (const img of imgs) {
      const visible = isVisible(img);
      const hidden = img.closest('[aria-hidden="true"]') || /^(presentation|none)$/.test(img.getAttribute('role') || '');
      const alt = img.getAttribute('alt');
      const entry = () => ({ selector: cssPath(img), src: clip(img.currentSrc || img.src, 120) });

      if (alt === null && !hidden) missingAlt.push(entry());
      else if (alt && badAlt.test(alt.trim())) suspiciousAlt.push(Object.assign(entry(), { alt }));

      if (!visible) continue;
      const r = img.getBoundingClientRect();
      const cs = css(img);
      if ((!img.hasAttribute('width') || !img.hasAttribute('height')) && cs.aspectRatio === 'auto') {
        missingDimensions.push(Object.assign(entry(), { renderedCss: `${round(r.width, 0)}x${round(r.height, 0)}` }));
      }
      if (img.loading === 'lazy' && r.top < vh && r.bottom > 0) lazyAboveFold.push(entry());
      if (img.complete && img.naturalWidth > 0) {
        const needed = r.width * dpr;
        if (img.naturalWidth > needed * 1.5 && img.naturalWidth - needed > 200) {
          oversized.push(Object.assign(entry(), { naturalWidth: img.naturalWidth, renderedCssWidth: round(r.width, 0), dpr }));
        }
      }
      if (r.width >= 300 && !img.hasAttribute('srcset') && !(img.parentElement && img.parentElement.localName === 'picture')) {
        noSrcset.push(entry());
      }
    }
    return {
      total: imgs.length,
      missingAlt: { count: missingAlt.length, items: top(missingAlt) },
      suspiciousAlt: { count: suspiciousAlt.length, items: top(suspiciousAlt) },
      missingDimensions: { count: missingDimensions.length, items: top(missingDimensions) },
      lazyAboveFold: { count: lazyAboveFold.length, items: top(lazyAboveFold) },
      oversized: { count: oversized.length, items: top(oversized) },
      largeWithoutSrcset: { count: noSrcset.length, items: top(noSrcset) },
    };
  });

  /* ---------------------------------------------------------------- forms */

  const forms = safe('forms', () => {
    const controls = Array.from(
      document.querySelectorAll(
        'input:not([type="hidden"]):not([type="submit"]):not([type="button"]):not([type="reset"]):not([type="image"]), select, textarea'
      )
    ).filter((el) => el.getClientRects().length > 0 && !inAriaHidden(el));

    const unlabeled = [];
    const placeholderOnly = [];
    const smallFont = [];
    const missingAutocomplete = [];
    const textLike = /^(|text|email|tel|search|number|password|url)$/;
    const purpose = /(e-?mail|phone|tel|first.?name|last.?name|given|family|full.?name|zip|postal|post.?code|address|street|city|country|region|state|cc-|card.?num)/i;

    for (const el of controls) {
      const type = (el.getAttribute('type') || '').toLowerCase();
      const name = accName(el);
      const base = { selector: cssPath(el), type: el.localName === 'input' ? type || 'text' : el.localName };
      if (!name) {
        if (el.getAttribute('placeholder')) placeholderOnly.push(Object.assign(base, { placeholder: el.getAttribute('placeholder') }));
        else unlabeled.push(base);
      }
      const isText = el.localName !== 'input' || textLike.test(type);
      if (isText && isVisible(el)) {
        const fs = parseFloat(css(el).fontSize);
        if (fs < 16) smallFont.push({ selector: base.selector, fontSizePx: round(fs, 1) });
      }
      const hint = `${el.name || ''} ${el.id || ''} ${type}`;
      const ac = (el.getAttribute('autocomplete') || '').toLowerCase();
      if ((type === 'email' || type === 'tel' || purpose.test(hint)) && (!ac || ac === 'off')) {
        missingAutocomplete.push({ selector: base.selector, hint: clip(hint, 60), autocomplete: ac || null });
      }
    }
    return {
      controls: controls.length,
      unlabeled: { count: unlabeled.length, items: top(unlabeled) },
      placeholderOnly: { count: placeholderOnly.length, items: top(placeholderOnly) },
      fontSizeUnder16: { count: smallFont.length, items: top(smallFont), note: 'iOS Safari zooms into inputs under 16px on focus.' },
      missingAutocomplete: { count: missingAutocomplete.length, items: top(missingAutocomplete), note: 'WCAG 1.3.5 Identify Input Purpose; also helps 3.3.7 Redundant Entry.' },
      note: 'Payment fields inside third-party iframes are not inspected.',
    };
  });

  /* ------------------------------------------- names of buttons and links */

  const names = safe('names', () => {
    const els = Array.from(
      document.querySelectorAll(
        'a[href], button, summary, [role="button"], [role="link"], input[type="button"], input[type="submit"], input[type="reset"], input[type="image"]'
      )
    ).filter((el) => isVisible(el) && !inAriaHidden(el));
    const unnamed = [];
    const generic = [];
    const genericRe = /^(click here|here|read more|more|learn more|shop now|buy now|link|button|details|view|go)$/i;
    for (const el of els) {
      const name = accName(el);
      if (!name) unnamed.push({ selector: cssPath(el), tag: el.localName, html: clip(el.outerHTML, 120) });
      else if (el.localName === 'a' && genericRe.test(name.trim())) generic.push({ selector: cssPath(el), name, href: clip(el.getAttribute('href'), 80) });
    }
    return {
      checked: els.length,
      unnamed: { count: unnamed.length, items: top(unnamed), note: 'WCAG 4.1.2 / 2.4.4. Icon-only cart, close, search, and swatch buttons are the usual suspects.' },
      genericLinkText: { count: generic.length, items: top(generic), note: 'Fine if context makes purpose clear (2.4.4); repeated "Shop now" links to different places are not.' },
    };
  });

  /* ---------------------------------------------------------- tap targets */

  const INTERACTIVE =
    'a[href], button, input:not([type="hidden"]), select, textarea, summary, [role="button"], [role="link"], [role="checkbox"], [role="radio"], [role="switch"], [role="tab"], [role="option"], [role="menuitem"], [tabindex]:not([tabindex="-1"])';

  const targets = safe('targets', () => {
    const els = Array.from(document.querySelectorAll(INTERACTIVE)).filter((el) => isVisible(el) && !inAriaHidden(el));
    const under24 = [];
    const under44 = [];
    let exemptInline = 0;
    let coveredByLabel = 0;
    for (const el of els) {
      const r = el.getBoundingClientRect();
      if (r.width >= 44 && r.height >= 44) continue;
      // A checkbox/radio whose <label> is a large enough target is fine.
      if (el.labels && el.labels.length) {
        const big = Array.from(el.labels).some((l) => {
          const lr = l.getBoundingClientRect();
          return lr.width >= 24 && lr.height >= 24;
        });
        if (big && (el.type === 'checkbox' || el.type === 'radio')) {
          coveredByLabel++;
          continue;
        }
      }
      // 2.5.8 inline exception: links inside a sentence or block of text.
      const cs = css(el);
      if (cs.display === 'inline' && el.parentElement) {
        const parentText = (el.parentElement.innerText || '').trim().length;
        const ownText = (el.innerText || '').trim().length;
        if (parentText > ownText + 10) {
          exemptInline++;
          continue;
        }
      }
      const item = { selector: cssPath(el), name: clip(accName(el), 40), sizeCss: `${round(r.width, 0)}x${round(r.height, 0)}` };
      if (r.width < 24 || r.height < 24) under24.push(Object.assign(item, { min: Math.min(r.width, r.height) }));
      else under44.push(item);
    }
    under24.sort((a, b) => a.min - b.min);
    return {
      checked: els.length,
      under24: {
        count: under24.length,
        items: top(under24).map(({ min, ...rest }) => rest),
        note: 'WCAG 2.2 SC 2.5.8 (AA) minimum is 24x24 CSS px unless spacing, equivalent-control, inline, or essential exceptions apply. Check spacing by eye.',
      },
      under44: { count: under44.length, items: top(under44), note: 'Passes AA; below the 44x44 best practice (Apple HIG, SC 2.5.5 AAA). Prioritise swatches, steppers, close, and filter chips.' },
      exemptInlineLinks: exemptInline,
      smallControlsWithLargeLabel: coveredByLabel,
    };
  });

  /* ------------------------------------------------- headings & landmarks */

  const structure = safe('structure', () => {
    const heads = Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6, [role="heading"]')).filter(
      (el) => el.getClientRects().length > 0 && !inAriaHidden(el)
    );
    const outline = [];
    const skips = [];
    let prev = 0;
    for (const h of heads) {
      const level = h.getAttribute('role') === 'heading' ? parseInt(h.getAttribute('aria-level') || '2', 10) : parseInt(h.localName[1], 10);
      const text = clip(h.innerText || h.textContent, 70);
      outline.push(`${'  '.repeat(Math.max(0, level - 1))}h${level} ${text || '(empty)'}`);
      if (prev && level > prev + 1) skips.push(`h${prev} -> h${level} at "${text}"`);
      prev = level;
    }
    const h1s = heads.filter((h) => h.localName === 'h1' || (h.getAttribute('role') === 'heading' && h.getAttribute('aria-level') === '1'));
    const focusables = Array.from(document.querySelectorAll('a[href], button, input, select, textarea, [tabindex]:not([tabindex="-1"])')).filter(
      (el) => !el.disabled
    );
    const first = focusables[0];
    const skipLink = !!(first && first.localName === 'a' && /^#/.test(first.getAttribute('href') || '') && /skip|main|content/i.test(first.textContent + first.getAttribute('href')));
    return {
      h1Count: h1s.length,
      h1Text: h1s.map((h) => clip(h.innerText || h.textContent, 80)),
      levelSkips: top(skips),
      outline: top(outline, 60),
      landmarks: {
        main: document.querySelectorAll('main, [role="main"]').length,
        nav: document.querySelectorAll('nav, [role="navigation"]').length,
        header: document.querySelectorAll('header, [role="banner"]').length,
        footer: document.querySelectorAll('footer, [role="contentinfo"]').length,
        search: document.querySelectorAll('search, [role="search"], form[role="search"]').length,
      },
      skipLinkFirst: skipLink,
      htmlLang: meta.lang,
    };
  });

  /* ------------------------------------------------------------- contrast */

  const contrastReport = safe('contrast', () => {
    const SKIP = /^(script|style|noscript|template|svg|math|option|title)$/;
    const parents = new Set();
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: (n) => (n.nodeValue && n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT),
    });
    while (walker.nextNode() && parents.size < OPTS.maxTextElements) {
      const p = walker.currentNode.parentElement;
      if (p && !SKIP.test(p.localName) && !p.closest('svg')) parents.add(p);
    }

    const fails = [];
    const manual = [];
    let checked = 0;
    let assumedCanvas = 0;
    for (const el of parents) {
      if (!isVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.width <= 1 || r.height <= 1) continue; // visually-hidden text
      if (el.closest(':disabled, [aria-disabled="true"]')) continue; // inactive UI is exempt (1.4.3)
      const cs = css(el);
      const fill = parseColor(cs.webkitTextFillColor || cs.color) || parseColor(cs.color);
      const text = clip(el.innerText || el.textContent, 60);
      if (!fill) continue;
      if (fill.a === 0) {
        manual.push({ selector: cssPath(el), text, reason: 'transparent text fill (gradient or clipped text)' });
        continue;
      }
      const bg = effectiveBackground(el);
      if (bg.manual) {
        manual.push({ selector: cssPath(el), text, reason: bg.manual });
        continue;
      }
      const behind = layerBehind(el);
      if (behind) {
        manual.push({ selector: cssPath(el), text, reason: behind });
        continue;
      }
      checked++;
      if (bg.assumedWhiteCanvas) assumedCanvas++;
      const fg = fill.a < 1 ? blend(fill, bg.color) : fill;
      const ratio = contrast(fg, bg.color);
      const size = parseFloat(cs.fontSize);
      const weight = parseInt(cs.fontWeight, 10) || 400;
      const large = size >= 24 || (size >= 18.66 && weight >= 700);
      const required = large ? 3 : 4.5;
      if (ratio < required) {
        fails.push({
          selector: cssPath(el),
          text,
          ratio: round(ratio, 2),
          required,
          fg: toHex(fg),
          bg: toHex(bg.color),
          fontSizePx: round(size, 1),
          fontWeight: weight,
          inViewport: r.top < vh && r.bottom > 0,
        });
      }
    }
    fails.sort((a, b) => a.ratio - b.ratio);
    return {
      checked,
      failing: { count: fails.length, items: top(fails, OPTS.maxItems * 2) },
      needsManualCheck: { count: manual.length, items: top(manual) },
      assumedWhiteCanvas: assumedCanvas,
      note: 'WCAG 1.4.3: 4.5:1 normal text, 3:1 large (>=24px, or >=18.66px bold). Text over images, gradients, video, or opacity is listed under needsManualCheck - sample it with a colour picker.',
    };
  });

  /* ---------------------------------------------------------------- focus */

  const focus = safe('focus', () => {
    // 1) Stylesheet scan.
    let focusVisibleRules = 0;
    let focusRules = 0;
    let outlineRemoved = 0;
    let unreadableSheets = 0;
    const scan = (rules) => {
      for (const rule of Array.from(rules || [])) {
        if (rule.cssRules && !rule.selectorText) scan(rule.cssRules); // @media, @supports, @layer
        const sel = rule.selectorText || '';
        if (!sel) continue;
        if (sel.includes(':focus-visible')) focusVisibleRules++;
        else if (sel.includes(':focus')) focusRules++;
        if (sel.includes(':focus') && rule.style) {
          const o = rule.style.getPropertyValue('outline') || rule.style.getPropertyValue('outline-style');
          const shadow = rule.style.getPropertyValue('box-shadow');
          if (/^(none|0(px)?)\b/.test(o.trim()) && (!shadow || shadow === 'none')) outlineRemoved++;
        }
      }
    };
    for (const sheet of Array.from(document.styleSheets)) {
      try {
        scan(sheet.cssRules);
      } catch (e) {
        unreadableSheets++;
      }
    }

    // 2) Sample real focus styles on the first N focusable, visible elements.
    const sample = [];
    const noChange = [];
    if (!OPTS.skipFocus) {
      const sig = (el) => {
        const s = css(el);
        return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderColor, s.backgroundColor, s.color, s.textDecorationLine].join('|');
      };
      const prevActive = document.activeElement;
      const scrollX = window.scrollX;
      const scrollY = window.scrollY;
      const candidates = Array.from(document.querySelectorAll(INTERACTIVE))
        .filter((el) => isVisible(el) && !el.disabled && !inAriaHidden(el))
        .slice(0, OPTS.focusSample);
      for (const el of candidates) {
        const before = sig(el);
        el.focus({ preventScroll: true });
        if (document.activeElement !== el) continue;
        const after = sig(el);
        let fv = false;
        try {
          fv = el.matches(':focus-visible');
        } catch (e) {
          /* old browser */
        }
        sample.push(el);
        if (before === after) noChange.push({ selector: cssPath(el), name: clip(accName(el), 40), matchedFocusVisible: fv });
        el.blur();
      }
      if (prevActive && typeof prevActive.focus === 'function' && prevActive !== document.body) prevActive.focus({ preventScroll: true });
      window.scrollTo(scrollX, scrollY);
    }

    return {
      stylesheet: { focusVisibleRules, focusRules, outlineRemovedWithoutReplacement: outlineRemoved, unreadableCrossOriginSheets: unreadableSheets },
      sampled: sample.length,
      noVisibleChangeOnFocus: { count: noChange.length, items: top(noChange) },
      reliable: meta.pageHasFocus,
      note: meta.pageHasFocus
        ? 'Programmatic focus may not trigger :focus-visible styles. Always confirm by pressing Tab through the page (WCAG 2.4.7).'
        : 'Page did not have focus (e.g. DevTools was focused), so :focus styles may not have applied. Re-run with the page focused, or Tab through by hand.',
    };
  });

  /* ------------------------------------------- fixed / sticky overlays */

  const overlays = safe('overlays', () => {
    const out = [];
    for (const el of document.body.querySelectorAll('*')) {
      const pos = css(el).position;
      if (pos !== 'fixed' && pos !== 'sticky') continue;
      if (!isVisible(el)) continue;
      const r = el.getBoundingClientRect();
      const visW = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0));
      const visH = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      const coverage = (visW * visH) / (vw * vh);
      if (coverage === 0) continue;
      const flags = [];
      if (coverage > 0.3) flags.push('covers >30% of viewport: popup, drawer, or interstitial?');
      if (r.top <= 1 && r.height > 0) flags.push('top-anchored: check it does not hide focused elements (2.4.11) or anchor targets (scroll-padding-top)');
      if (r.bottom >= vh - 1 && r.height > 0) flags.push('bottom-anchored: cookie bar / sticky ATC; check 2.4.11 and thumb zone');
      out.push({
        selector: cssPath(el),
        position: pos,
        sizeCss: `${round(r.width, 0)}x${round(r.height, 0)}`,
        viewportCoveragePct: round(coverage * 100, 1),
        zIndex: css(el).zIndex,
        text: clip(el.innerText, 60),
        flags,
      });
    }
    return { count: out.length, items: top(out.sort((a, b) => b.viewportCoveragePct - a.viewportCoveragePct)) };
  });

  /* ---------------------------------------------------------- performance */

  function observeBuffered(type) {
    return new Promise((resolve) => {
      const supported = (PerformanceObserver.supportedEntryTypes || []).includes(type);
      if (!supported) return resolve(null);
      const entries = [];
      let po;
      try {
        po = new PerformanceObserver((list) => entries.push(...list.getEntries()));
        po.observe({ type, buffered: true });
      } catch (e) {
        return resolve(null);
      }
      setTimeout(() => {
        try {
          entries.push(...po.takeRecords());
          po.disconnect();
        } catch (e) {
          /* ignore */
        }
        resolve(entries);
      }, OPTS.perfWaitMs);
    });
  }

  let performanceReport = null;
  try {
    const [lcpEntries, shiftEntries] = await Promise.all([observeBuffered('largest-contentful-paint'), observeBuffered('layout-shift')]);
    const nav = performance.getEntriesByType('navigation')[0];
    const resources = performance.getEntriesByType('resource');
    const byType = {};
    const thirdPartyHosts = new Set();
    let transfer = 0;
    for (const r of resources) {
      byType[r.initiatorType] = (byType[r.initiatorType] || 0) + 1;
      transfer += r.transferSize || 0;
      try {
        const u = new URL(r.name);
        if (u.hostname !== location.hostname) thirdPartyHosts.add(u.hostname);
      } catch (e) {
        /* data: etc */
      }
    }
    const lcp = lcpEntries && lcpEntries.length ? lcpEntries[lcpEntries.length - 1] : null;
    let cls = null;
    const shiftSources = [];
    if (shiftEntries) {
      cls = 0;
      for (const e of shiftEntries) {
        if (e.hadRecentInput) continue;
        cls += e.value;
        for (const s of e.sources || []) if (s.node && s.node.nodeType === 1) shiftSources.push(cssPath(s.node));
      }
    }
    performanceReport = {
      navigation: nav
        ? {
            ttfbMs: round(nav.responseStart, 0),
            domContentLoadedMs: round(nav.domContentLoadedEventEnd, 0),
            loadMs: round(nav.loadEventEnd, 0),
            documentTransferKB: round((nav.transferSize || 0) / 1024, 1),
          }
        : null,
      lcp: lcp
        ? {
            ms: round(lcp.startTime, 0),
            element: lcp.element ? cssPath(lcp.element) : null,
            url: clip(lcp.url, 120) || null,
            budget: 'good <= 2500 ms (75th percentile of real users)',
          }
        : null,
      clsApprox: cls === null ? null : { value: round(cls, 3), topSources: top([...new Set(shiftSources)], 8), budget: 'good <= 0.1' },
      inp: 'Not measurable from a snapshot. Use field data (CrUX / PageSpeed Insights) or the Performance panel while interacting.',
      resources: { count: resources.length, byType, transferKBVisible: round(transfer / 1024, 0), thirdPartyHosts: [...thirdPartyHosts].slice(0, 40), thirdPartyHostCount: thirdPartyHosts.size },
      note: 'Lab snapshot from this session only. transferSize is 0 for cross-origin assets without Timing-Allow-Origin and for cached assets.',
    };
  } catch (e) {
    errors.push(`performance: ${e && e.message ? e.message : e}`);
  }

  /* -------------------------------------------------------------- summary */

  const n = (obj, path) => path.split('.').reduce((o, k) => (o == null ? o : o[k]), obj);
  const signals = [];
  const add = (cond, dimension, text) => cond && signals.push({ dimension, signal: text });

  add(meta.zoomedOut, 'Responsive', 'Browser zoomed the page out to fit wide content: the layout is wider than the device.');
  add(viewportMeta && viewportMeta.issues.length, 'Responsive', viewportMeta && viewportMeta.issues.join(' '));
  add(overflow && overflow.hasOverflow, 'Responsive', `Horizontal overflow: page is ${overflow && overflow.scrollWidth}px wide at ${vw}px.`);
  add(n(images, 'missingAlt.count'), 'Accessibility', `${n(images, 'missingAlt.count')} image(s) without an alt attribute.`);
  add(n(images, 'missingDimensions.count'), 'Performance', `${n(images, 'missingDimensions.count')} visible image(s) without width/height or aspect-ratio (layout shift risk).`);
  add(n(images, 'lazyAboveFold.count'), 'Performance', `${n(images, 'lazyAboveFold.count')} above-the-fold image(s) are loading="lazy" (can delay LCP).`);
  add(n(images, 'oversized.count'), 'Performance', `${n(images, 'oversized.count')} image(s) much larger than their rendered size.`);
  add(n(forms, 'unlabeled.count'), 'Accessibility', `${n(forms, 'unlabeled.count')} form control(s) with no accessible name.`);
  add(n(forms, 'placeholderOnly.count'), 'Accessibility', `${n(forms, 'placeholderOnly.count')} form control(s) labelled only by placeholder.`);
  add(n(forms, 'fontSizeUnder16.count'), 'Responsive', `${n(forms, 'fontSizeUnder16.count')} input(s) under 16px (iOS zoom on focus).`);
  add(n(names, 'unnamed.count'), 'Accessibility', `${n(names, 'unnamed.count')} button(s)/link(s) with no accessible name.`);
  add(n(targets, 'under24.count'), 'Accessibility', `${n(targets, 'under24.count')} target(s) under 24x24 CSS px (check 2.5.8 exceptions).`);
  add(n(targets, 'under44.count'), 'Responsive', `${n(targets, 'under44.count')} target(s) between 24 and 44 CSS px.`);
  add(structure && structure.h1Count !== 1, 'Accessibility', `Page has ${structure && structure.h1Count} <h1> elements.`);
  add(structure && structure.levelSkips.length, 'Accessibility', `${structure && structure.levelSkips.length} heading level skip(s).`);
  add(structure && !structure.landmarks.main, 'Accessibility', 'No <main> landmark.');
  add(structure && !structure.htmlLang, 'Accessibility', 'Missing <html lang> (WCAG 3.1.1).');
  add(n(contrastReport, 'failing.count'), 'Accessibility', `${n(contrastReport, 'failing.count')} text element(s) below WCAG contrast.`);
  add(n(contrastReport, 'needsManualCheck.count'), 'Accessibility', `${n(contrastReport, 'needsManualCheck.count')} text element(s) over images/gradients need a manual contrast check.`);
  add(n(focus, 'stylesheet.outlineRemovedWithoutReplacement'), 'Accessibility', `${n(focus, 'stylesheet.outlineRemovedWithoutReplacement')} :focus rule(s) remove the outline without a box-shadow replacement.`);
  add(n(focus, 'noVisibleChangeOnFocus.count'), 'Accessibility', `${n(focus, 'noVisibleChangeOnFocus.count')} sampled element(s) showed no style change on focus.`);
  add(overlays && overlays.items.some((o) => o.viewportCoveragePct > 30), 'Trust', 'A fixed/sticky layer covers >30% of the viewport (popup or interstitial?).');
  add(n(performanceReport, 'lcp.ms') > 2500, 'Performance', `Lab LCP ${n(performanceReport, 'lcp.ms')}ms (> 2500ms).`);
  add(n(performanceReport, 'clsApprox.value') > 0.1, 'Performance', `Approx CLS ${n(performanceReport, 'clsApprox.value')} (> 0.1).`);

  const report = {
    meta,
    signals,
    checks: {
      viewportMeta,
      overflow,
      images,
      forms,
      names,
      targets,
      structure,
      contrast: contrastReport,
      focus,
      overlays,
      performance: performanceReport,
    },
    limitations: [
      'Shadow DOM and cross-origin iframes (payment fields, review widgets, chat) are not inspected.',
      'Accessible names are approximated; confirm with the browser accessibility tree or a screen reader.',
      'Contrast is computed against solid ancestor backgrounds only; anything over images, gradients, video, opacity or filters is listed for manual check.',
      'Only what is rendered at this viewport width and state is checked. Re-run per width and with drawers, menus, and modals open.',
      'Signals are not severities. The auditor assigns P0-P3 after confirming by eye.',
    ],
    errors,
  };
  window.__UX_AUDIT_LAST__ = report;
  return report;
})();

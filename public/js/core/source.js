// ---------------------------------------------------------------------------
// Where did this visit come from? Remembered for the visit (sessionStorage, no
// cookie, never tied to a person), so that (1) an Amazon click is counted under
// its source in the analytics and (2) the source's own Amazon tracking ID goes on
// the link. Tracking IDs live in data/site-config.json "sourceTags"; a source
// without one keeps the product's regular Amazon short link.
// ---------------------------------------------------------------------------

const KEY = 'pf-src';

function detect() {
  const q = new URLSearchParams(location.search);
  const named = (q.get('src') || q.get('utm_source') || '').toLowerCase().replace(/[^a-z0-9_]/g, '').slice(0, 20);
  if (named) return named === 'instagram' ? 'ig' : named;
  let host = '';
  try { host = new URL(document.referrer).hostname; } catch { /* typed address or app */ }
  if (/(^|\.)instagram\.com$/.test(host)) return 'ig';
  if (/(^|\.)tiktok\.com$/.test(host)) return 'tiktok';
  if (/(^|\.)(google|bing|duckduckgo|yandex)\./.test(host)) return 'search';
  return '';
}

export function getSource() {
  let saved = '';
  try { saved = sessionStorage.getItem(KEY) || ''; } catch { /* storage blocked */ }
  const now = detect();
  if (now && now !== saved) {
    try { sessionStorage.setItem(KEY, now); } catch { /* storage blocked */ }
    return now;
  }
  return saved || 'direct';
}

/** The Amazon address for this visit: the source's own tracking ID when there is one, else the short link. */
export function amazonUrl(product) {
  const tags = window.__PF_SOURCE_TAGS || {};
  const src = getSource();
  const tag = Object.hasOwn(tags, src) ? tags[src] : '';
  if (tag && /^[A-Z0-9]{10}$/.test(product.asin || '')) return `https://www.amazon.com/dp/${product.asin}?tag=${encodeURIComponent(tag)}`;
  return product.affiliateUrl || product.externalUrl || null;
}

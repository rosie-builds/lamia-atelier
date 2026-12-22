# -*- coding: utf-8 -*-
"""Shared layout + helpers for the LAMIA ATELIER static build."""
import html
import os

import os as _os

from catalog import BRAND, CATEGORIES

SITE = _os.environ.get("LAMIA_SITE", "https://rosie-builds.github.io")
BASE = _os.environ.get("LAMIA_BASE", "/lamia-atelier")

OUT = os.path.dirname(os.path.abspath(__file__))

NAV = [
    ("/shop", "Shop all", "كل الفساتين"),
    ("/collection/bridal", "Bridal", "زفاف"),
    ("/collection/evening", "Evening", "سواريه"),
    ("/collection/modest", "Modest", "محجبات"),
    ("/atelier", "Atelier", "الأتيليه"),
    ("/journal", "Journal", "المجلة"),
    ("/appointments", "Appointments", "المواعيد"),
]


def e(s):
    return html.escape(str(s), quote=True)


def L(en, ar, tag="span", cls=""):
    """Inline bilingual text node."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}><span class="en">{en}</span><span class="ar" dir="rtl" lang="ar">{ar}</span></{tag}>'


def money(v):
    return "$" + f"{v:,}"


def head(title, desc, path, extra_css="", og_image="/assets/img/editorial/hero-courtyard.jpg"):
    canonical = SITE + BASE + ("" if path == "/" else path)
    return f"""<!doctype html>
<html lang="en" data-lang="en" data-theme="light" dir="ltr" class="js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LAMIA ATELIER">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE + BASE + og_image}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF8F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#12100E" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/03bade3f62.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/style.css">
{extra_css}
<script>
(function(){{try{{
var qs=location.search;
var t=qs.indexOf('theme=dark')>-1?'dark':(qs.indexOf('theme=light')>-1?'light':(localStorage.getItem('lamia-theme')||'light'));document.documentElement.setAttribute('data-theme',t);
var l=qs.indexOf('lang=ar')>-1?'ar':(qs.indexOf('lang=en')>-1?'en':(localStorage.getItem('lamia-lang')||'en'));document.documentElement.setAttribute('data-lang',l);
document.documentElement.setAttribute('lang',l==='ar'?'ar':'en');
document.documentElement.setAttribute('dir',l==='ar'?'rtl':'ltr');
}}catch(e){{}}}})();
</script>
</head>
<body>
<a class="skip" href="#main"><span class="en">Skip to content</span><span class="ar" dir="rtl">تجاوز إلى المحتوى</span></a>
"""


def header(active=""):
    cats = "".join(
        f'<a href="/collection/{c[0]}"><span class="en">{e(c[1])}</span><span class="ar" dir="rtl">{e(c[2])}</span></a>'
        for c in CATEGORIES
    )
    parts = []
    for u, en, ar in NAV:
        cur = ' aria-current="page"' if u == active else ''
        parts.append(f'<a href="{u}"{cur}><span class="en">{e(en)}</span><span class="ar" dir="rtl">{e(ar)}</span></a>')
    nav = "".join(parts)
    return f"""<div class="announce">
  <div class="announce-track">
    <span class="en">Made to order in Cairo, 10–14 days</span><span class="ar" dir="rtl">تُصنع حسب الطلب في القاهرة، ١٠–١٤ يومًا</span>
    <span class="dot">·</span>
    <span class="en">Complimentary worldwide shipping over $400</span><span class="ar" dir="rtl">شحن مجاني عالميًا فوق ٤٠٠ دولار</span>
    <span class="dot">·</span>
    <span class="en">Bridal by appointment</span><span class="ar" dir="rtl">الزفاف بموعد مسبق</span>
  </div>
</div>
<header class="site-head" id="siteHead">
  <div class="head-inner">
    <button class="icon-btn menu-btn" id="menuBtn" aria-label="Menu" aria-expanded="false" aria-controls="navPanel">
      <span class="bars" aria-hidden="true"><i></i><i></i></span>
    </button>
    <a class="brand" href="/" aria-label="LAMIA ATELIER, home">
      <span class="brand-mark">LAMIA</span>
      <span class="brand-sub">ATELIER · CAIRO</span>
    </a>
    <nav class="nav-main" aria-label="Primary">
      {nav}
      <div class="nav-drop">
        <button class="nav-drop-btn" aria-expanded="false">
          <span class="en">Occasions</span><span class="ar" dir="rtl">المناسبات</span>
          <svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg>
        </button>
        <div class="nav-drop-panel">{cats}</div>
      </div>
    </nav>
    <div class="head-actions">
      <button class="icon-btn" id="searchBtn" aria-label="Search">
        <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.75"/><path d="M13 13l4.5 4.5"/></svg>
      </button>
      <a class="icon-btn wish-link" href="/wishlist" aria-label="Wishlist">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16.5S3.5 12.4 3.5 7.9A3.4 3.4 0 0110 5.6a3.4 3.4 0 016.5 2.3c0 4.5-6.5 8.6-6.5 8.6z"/></svg>
        <span class="count wish-count" data-count="0">0</span>
      </a>
      <a class="icon-btn" href="/orders" aria-label="Orders">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 6.5h12l-1 10H5l-1-10z"/><path d="M7.5 6.5V5a2.5 2.5 0 015 0v1.5"/></svg>
      </a>
      <button class="icon-btn cart-btn" id="cartBtn" aria-label="Bag">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5.5 6.5h9l-.8 10.5H6.3L5.5 6.5z"/><path d="M7.5 6.5V5.2a2.5 2.5 0 015 0v1.3"/></svg>
        <span class="count cart-count" data-count="0">0</span>
      </button>
      <button class="icon-btn lang-btn" id="langBtn" aria-label="Switch language">
        <span class="en">ع</span><span class="ar" dir="rtl">EN</span>
      </button>
      <button class="icon-btn theme-btn" id="themeBtn" aria-label="Switch theme">
        <svg class="i-sun" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 2v2M10 16v2M2 10h2M16 10h2M4.4 4.4l1.4 1.4M14.2 14.2l1.4 1.4M15.6 4.4l-1.4 1.4M5.8 14.2l-1.4 1.4"/></svg>
        <svg class="i-moon" viewBox="0 0 20 20" aria-hidden="true"><path d="M15.5 12.6A6.4 6.4 0 017.4 4.5a6.6 6.6 0 108.1 8.1z"/></svg>
      </button>
    </div>
  </div>
</header>
<div class="nav-panel" id="navPanel" hidden>
  <div class="nav-panel-inner">
    <p class="eyebrow"><span class="en">Shop</span><span class="ar" dir="rtl">تسوقي</span></p>
    <div class="nav-panel-cats">{cats}</div>
    <p class="eyebrow"><span class="en">House</span><span class="ar" dir="rtl">الدار</span></p>
    <div class="nav-panel-links">{nav}</div>
    <div class="nav-panel-meta">
      <a href="/appointments"><span class="en">Book a fitting</span><span class="ar" dir="rtl">احجزي قياسًا</span></a>
      <a href="/size-guide"><span class="en">Size guide</span><span class="ar" dir="rtl">دليل المقاسات</span></a>
      <a href="/contact"><span class="en">Contact</span><span class="ar" dir="rtl">اتصلي بنا</span></a>
    </div>
  </div>
</div>
<main id="main">
"""


def footer():
    shop_links = "".join(
        f'<a href="/collection/{c[0]}"><span class="en">{e(c[1])}</span><span class="ar" dir="rtl">{e(c[2])}</span></a>'
        for c in CATEGORIES
    )
    return f"""</main>
<footer class="site-foot">
  <div class="foot-news">
    <div>
      <p class="eyebrow"><span class="en">Letters from the atelier</span><span class="ar" dir="rtl">رسائل من الأتيليه</span></p>
      <h2 class="foot-news-h"><span class="en">New cuts, fabric notes, and the dates we open the fitting room.</span><span class="ar" dir="rtl">قصّات جديدة وملاحظات عن الأقمشة ومواعيد فتح غرفة القياس.</span></h2>
    </div>
    <form class="news-form" id="newsForm" novalidate>
      <label class="sr" for="newsEmail"><span class="en">Email address</span><span class="ar" dir="rtl">البريد الإلكتروني</span></label>
      <input id="newsEmail" type="email" required data-ph-en="Email address" data-ph-ar="البريد الإلكتروني" placeholder="Email address">
      <button class="btn btn-solid" type="submit"><span class="en">Subscribe</span><span class="ar" dir="rtl">اشتراك</span></button>
      <p class="form-note" id="newsNote" hidden></p>
    </form>
  </div>
  <div class="foot-grid">
    <div class="foot-brand">
      <span class="brand-mark">LAMIA</span>
      <p><span class="en">A dress house working in silk, satin and crepe from a studio in Zamalek. Every piece is cut to order.</span><span class="ar" dir="rtl">دار فساتين تعمل بالحرير والساتان والكريب من استوديو في الزمالك. كل قطعة تُقص حسب الطلب.</span></p>
      <p class="foot-addr"><span class="en">{e(BRAND['address_en'])}</span><span class="ar" dir="rtl">{e(BRAND['address_ar'])}</span></p>
    </div>
    <div class="foot-col">
      <p class="eyebrow"><span class="en">Shop</span><span class="ar" dir="rtl">تسوقي</span></p>
      {shop_links}
    </div>
    <div class="foot-col">
      <p class="eyebrow"><span class="en">Client care</span><span class="ar" dir="rtl">خدمة العميلات</span></p>
      <a href="/size-guide"><span class="en">Size guide</span><span class="ar" dir="rtl">دليل المقاسات</span></a>
      <a href="/appointments"><span class="en">Book an appointment</span><span class="ar" dir="rtl">احجزي موعدًا</span></a>
      <a href="/legal#shipping"><span class="en">Shipping &amp; returns</span><span class="ar" dir="rtl">الشحن والاسترجاع</span></a>
      <a href="/legal#made-to-order"><span class="en">Made to order</span><span class="ar" dir="rtl">التصنيع حسب الطلب</span></a>
      <a href="/faq"><span class="en">Questions</span><span class="ar" dir="rtl">أسئلة شائعة</span></a>
      <a href="/contact"><span class="en">Contact</span><span class="ar" dir="rtl">اتصلي بنا</span></a>
    </div>
    <div class="foot-col">
      <p class="eyebrow"><span class="en">House</span><span class="ar" dir="rtl">الدار</span></p>
      <a href="/atelier"><span class="en">The atelier</span><span class="ar" dir="rtl">الأتيليه</span></a>
      <a href="/journal"><span class="en">Journal</span><span class="ar" dir="rtl">المجلة</span></a>
      <a href="/orders"><span class="en">My orders</span><span class="ar" dir="rtl">طلباتي</span></a>
      <a href="/credits"><span class="en">Photo credits</span><span class="ar" dir="rtl">حقوق الصور</span></a>
      <a href="/legal"><span class="en">Legal &amp; privacy</span><span class="ar" dir="rtl">الشروط والخصوصية</span></a>
      <a href="/admin"><span class="en">Studio</span><span class="ar" dir="rtl">الاستوديو</span></a>
    </div>
  </div>
  <div class="foot-base">
    <p class="foot-disclaimer">
      <span class="en">LAMIA ATELIER is a fictional brand built as a design demonstration. Products, prices, addresses and policies are illustrative; nothing here is for sale. Photography is licensed from Pexels — see <a href="/credits">photo credits</a>.</span>
      <span class="ar" dir="rtl">لمياء أتيليه علامة خيالية صُممت كنموذج عرض. المنتجات والأسعار والعناوين والسياسات توضيحية، ولا شيء هنا للبيع. الصور مرخّصة من Pexels — انظري <a href="/credits">حقوق الصور</a>.</span>
    </p>
    <p class="foot-copy">© 2026 LAMIA ATELIER</p>
  </div>
</footer>
<div class="drawer" id="cartDrawer" hidden aria-hidden="true">
  <div class="drawer-scrim" data-close-drawer></div>
  <aside class="drawer-panel" role="dialog" aria-modal="true" aria-label="Shopping bag">
    <div class="drawer-head">
      <h2><span class="en">Your bag</span><span class="ar" dir="rtl">حقيبتك</span></h2>
      <button class="icon-btn" data-close-drawer aria-label="Close">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15"/></svg>
      </button>
    </div>
    <div class="drawer-body" id="cartLines"></div>
    <div class="drawer-foot">
      <div class="drawer-total"><span><span class="en">Subtotal</span><span class="ar" dir="rtl">الإجمالي</span></span><strong id="cartSubtotal">$0</strong></div>
      <p class="drawer-note"><span class="en">Shipping and duties calculated at checkout. Made-to-order pieces ship in 10–14 days.</span><span class="ar" dir="rtl">يُحسب الشحن والرسوم عند الدفع. القطع المصنوعة حسب الطلب تُشحن في ١٠–١٤ يومًا.</span></p>
      <a class="btn btn-solid btn-wide" href="/checkout"><span class="en">Checkout</span><span class="ar" dir="rtl">إتمام الشراء</span></a>
      <a class="btn btn-ghost btn-wide" href="/cart"><span class="en">View bag</span><span class="ar" dir="rtl">عرض الحقيبة</span></a>
    </div>
  </aside>
</div>
<div class="search-overlay" id="searchOverlay" hidden>
  <div class="search-inner">
    <div class="search-bar">
      <input id="searchInput" type="search" autocomplete="off" data-ph-en="Search dresses, colours, occasions" data-ph-ar="ابحثي عن فستان أو لون أو مناسبة" placeholder="Search dresses, colours, occasions">
      <button class="icon-btn" id="searchClose" aria-label="Close search">
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15"/></svg>
      </button>
    </div>
    <div class="search-results" id="searchResults"></div>
  </div>
</div>
<div class="toast" id="toast" hidden></div>
<script>window.LAMIA_BASE="{BASE}";</script>
<script src="/assets/js/data.js"></script>
<script src="/assets/js/app.js"></script>
</body>
</html>
"""


def product_card(p, index=0):
    slug, name, name_ar, cat = p[0], p[1], p[2], p[3]
    colour, colour_ar = p[4], p[5]
    fabric, fabric_ar = p[7], p[8]
    price, badge = p[13], p[14]
    badge_html = ""
    if badge == "new":
        badge_html = '<span class="badge badge-new"><span class="en">New</span><span class="ar" dir="rtl">جديد</span></span>'
    elif badge == "bestseller":
        badge_html = '<span class="badge"><span class="en">Bestseller</span><span class="ar" dir="rtl">الأكثر طلبًا</span></span>'
    elif badge == "limited":
        badge_html = '<span class="badge"><span class="en">Limited run</span><span class="ar" dir="rtl">إصدار محدود</span></span>'
    elif badge == "signature":
        badge_html = '<span class="badge"><span class="en">Signature</span><span class="ar" dir="rtl">القطعة المميزة</span></span>'
    alt_en = f"{name}, {colour.lower()} {fabric.lower()}, {cat} dress"
    alt_ar = f"{name_ar}، {fabric_ar} بلون {colour_ar}"
    return f"""<article class="card" data-slug="{slug}" data-cat="{cat}" data-price="{price}" data-colour="{e(colour.lower())}" data-length="{e(p[11].lower())}" data-badge="{badge or ''}" data-name="{e((name + ' ' + colour + ' ' + fabric + ' ' + cat + ' ' + name_ar + ' ' + colour_ar + ' ' + fabric_ar).lower())}" style="--i:{index % 8}">
  <a class="card-media" href="/product/{slug}" aria-label="{e(name)}">
    <img src="/assets/img/products/{slug}-900.webp" srcset="/assets/img/products/{slug}-450.webp 450w, /assets/img/products/{slug}-900.webp 900w" sizes="(max-width:640px) 50vw, (max-width:1100px) 33vw, 25vw" alt="{e(alt_en)}" data-alt-en="{e(alt_en)}" data-alt-ar="{e(alt_ar)}" loading="lazy" width="900" height="1125">
    {badge_html}
  </a>
  <button class="wish-btn" data-wish="{slug}" aria-pressed="false" aria-label="Save {e(name)}">
    <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16.5S3.5 12.4 3.5 7.9A3.4 3.4 0 0110 5.6a3.4 3.4 0 016.5 2.3c0 4.5-6.5 8.6-6.5 8.6z"/></svg>
  </button>
  <div class="card-info">
    <h3><a href="/product/{slug}"><span class="en">{e(name)}</span><span class="ar" dir="rtl">{e(name_ar)}</span></a></h3>
    <p class="card-meta"><span class="en">{e(colour)} {e(fabric.lower())}</span><span class="ar" dir="rtl">{e(fabric_ar)} بلون {e(colour_ar)}</span></p>
    <p class="card-price">{money(price)}</p>
  </div>
</article>"""


def _prefix(h):
    if not BASE:
        return h
    import re as _re

    def fix_href(m):
        attr, val = m.group(1), m.group(2)
        if not val.startswith("/") or val.startswith("//"):
            return m.group(0)
        head, _, frag = val.partition("#")
        path, q, query = head.partition("?")
        if "." not in path.rsplit("/", 1)[-1] and not path.endswith("/"):
            path = path + ".html"
        return f'{attr}="{path}{q}{query}{("#" + frag) if frag else ""}"'

    h = _re.sub(r'(href|action)="(/[^"]*)"', fix_href, h)
    h = h.replace('href="/', 'href="' + BASE + '/')
    h = h.replace('src="/', 'src="' + BASE + '/')
    h = h.replace('data-src="/', 'data-src="' + BASE + '/')
    h = h.replace(', /assets/', ', ' + BASE + '/assets/')
    h = h.replace('srcset="/', 'srcset="' + BASE + '/')
    h = h.replace('action="/', 'action="' + BASE + '/')
    return h


def page(path, title, desc, body, active="", extra_css="", body_class=""):
    html_out = head(title, desc, path, extra_css)
    html_out += header(active)
    html_out += body
    html_out += footer()
    full = os.path.join(OUT, path.strip("/") or "index.html")
    if path == "/":
        full = os.path.join(OUT, "index.html")
    else:
        full = os.path.join(OUT, path.strip("/") + ".html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    html_out = _prefix(html_out)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html_out)
    return full

# -*- coding: utf-8 -*-
"""Builds the shop-facing pages: home, shop, collection, product."""
import json
import os

from catalog import BRAND, CATEGORIES, P, SECOND_SHOT, EDITORIAL
from content import POSTS
from layout import BASE, OUT, e, L, money, page, product_card

BY_SLUG = {p[0]: p for p in P}
CAT_BY_SLUG = {c[0]: c for c in CATEGORIES}


FAMILY = {
    "emerald": "green", "sage": "green", "olive": "green",
    "black": "black", "charcoal": "grey", "stone": "grey", "silver": "silver",
    "champagne": "gold", "gold": "gold", "rose gold": "rose", "camel": "brown",
    "burgundy": "red", "red": "red", "terracotta": "orange",
    "midnight blue": "blue", "navy": "blue", "navy pinstripe": "blue", "dusty blue": "blue", "blue stripe": "blue",
    "deep plum": "purple", "lilac": "purple",
    "ivory": "ivory", "white": "white", "pearl white": "ivory", "cream": "ivory",
    "rose": "pink", "blush": "pink", "dusty rose": "pink", "floral": "print",
    "espresso": "brown",
}


def fam(colour):
    return FAMILY.get(colour.lower(), "other")


def img(slug, folder="products", w=900, ext="webp"):
    return f"/assets/img/{folder}/{slug}-{w}.{ext}"


def data_js():
    rows = []
    for p in P:
        rows.append({
            "slug": p[0], "name": p[1], "nameAr": p[2], "cat": p[3],
            "colour": p[4], "colourAr": p[5], "hex": p[6],
            "fabric": p[7], "fabricAr": p[8],
            "price": p[13], "img": BASE + img(p[0], w=450),
        })
    cats = [{"slug": c[0], "en": c[1], "ar": c[2]} for c in CATEGORIES]
    js = "window.LAMIA_DATA=" + json.dumps({"products": rows, "categories": cats}, ensure_ascii=False) + ";\n"
    path = os.path.join(OUT, "assets/js/data.js")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(js)


# ---------------------------------------------------------------- home
def build_home():
    new = [p for p in P if p[14] in ("new", "bestseller", "signature")][:8]
    sig = [p for p in P if p[14] in ("signature", "limited")][:4]
    rail = "".join(product_card(p, i) for i, p in enumerate(new))

    cat_tiles = ""
    tile_img = {
        "evening": "qamar-gown", "bridal": "jana-gown", "cocktail": "injy-dress",
        "engagement": "kenza-gown", "day": "camelia-dress", "work": "karima-dress",
        "modest": "tahani-kaftan", "bridesmaid": "nesma-gown",
    }
    for i, c in enumerate(CATEGORIES):
        count = len([p for p in P if p[3] == c[0]])
        cat_tiles += f"""<a class="cat-tile cat-tile-{i % 4}" href="/collection/{c[0]}">
  <img src="/assets/img/products/{tile_img[c[0]]}-900.webp" alt="" loading="lazy" width="900" height="1125">
  <div class="cat-tile-txt">
    <h3><span class="en">{e(c[1])}</span><span class="ar" dir="rtl">{e(c[2])}</span></h3>
    <p><span class="en">{count} pieces</span><span class="ar" dir="rtl">{count} قطعة</span></p>
  </div>
</a>"""

    journal = ""
    for post in POSTS[:3]:
        journal += f"""<a class="j-card" href="/journal/{post['slug']}">
  <div class="j-media"><img src="/assets/img/editorial/{post['img']}-900.webp" alt="" loading="lazy" width="900" height="1125"></div>
  <p class="eyebrow">{e(post['kind_en'])} · {e(post['date_en'])}<span class="ar" dir="rtl">{e(post['kind_ar'])}</span></p>
  <h3><span class="en">{e(post['title_en'])}</span><span class="ar" dir="rtl">{e(post['title_ar'])}</span></h3>
  <p class="j-dek"><span class="en">{e(post['dek_en'])}</span><span class="ar" dir="rtl">{e(post['dek_ar'])}</span></p>
</a>"""

    body = f"""
<section class="hero">
  <div class="hero-media">
    <img src="/assets/img/editorial/hero-courtyard.jpg" alt="A model in an ivory silk gown in a sunlit Cairo courtyard" data-alt-en="A model in an ivory silk gown in a sunlit Cairo courtyard" data-alt-ar="عارضة بفستان حرير عاجي في فناء مشمس بالقاهرة" width="2400" height="1350">
  </div>
  <div class="hero-inner">
    <p class="eyebrow eyebrow-light"><span class="en">Autumn / Winter 2026</span><span class="ar" dir="rtl">خريف وشتاء 2026</span></p>
    <h1 class="hero-title">
      <span class="en">Dresses for the<br>occasions of a life</span>
      <span class="ar" dir="rtl">فساتين لكل<br>مناسبة في حياتك</span>
    </h1>
    <p class="hero-sub"><span class="en">Fifty-six silhouettes in silk, satin and crepe, cut to order and finished by hand in our Cairo atelier.</span><span class="ar" dir="rtl">ست وخمسون قصّة من الحرير والساتان والكريب، تُقص حسب الطلب وتُنهى يدويًا في أتيليهنا بالقاهرة.</span></p>
    <div class="hero-cta">
      <a class="btn btn-light" href="/shop"><span class="en">Explore the collection</span><span class="ar" dir="rtl">استكشفي المجموعة</span></a>
      <a class="btn btn-outline-light" href="/appointments"><span class="en">Book a fitting</span><span class="ar" dir="rtl">احجزي قياسًا</span></a>
    </div>
  </div>
  <a class="scroll-cue" href="#newin" aria-label="Scroll">
    <span class="en">Scroll</span><span class="ar" dir="rtl">انزلي</span>
    <i></i>
  </a>
</section>

<section class="strip"><div class="strip-track"><span><span class="en">Made to order · 10–14 days</span><span class="ar" dir="rtl">تُصنع حسب الطلب · 10–14 يومًا</span></span><i>◆</i><span><span class="en">Cut and finished in Cairo</span><span class="ar" dir="rtl">تُقص وتُنهى في القاهرة</span></span><i>◆</i><span><span class="en">Sizes XS–XL and made to measure</span><span class="ar" dir="rtl">مقاسات XS–XL وحسب الطلب</span></span><i>◆</i><span><span class="en">Three fittings for bridal</span><span class="ar" dir="rtl">ثلاثة قياسات للزفاف</span></span><i>◆</i><span><span class="en">Complimentary shipping over $400</span><span class="ar" dir="rtl">شحن مجاني فوق 400 دولار</span></span><i>◆</i><span><span class="en">Made to order · 10–14 days</span><span class="ar" dir="rtl">تُصنع حسب الطلب · 10–14 يومًا</span></span><i>◆</i><span><span class="en">Cut and finished in Cairo</span><span class="ar" dir="rtl">تُقص وتُنهى في القاهرة</span></span><i>◆</i><span><span class="en">Sizes XS–XL and made to measure</span><span class="ar" dir="rtl">مقاسات XS–XL وحسب الطلب</span></span><i>◆</i><span><span class="en">Three fittings for bridal</span><span class="ar" dir="rtl">ثلاثة قياسات للزفاف</span></span><i>◆</i><span><span class="en">Complimentary shipping over $400</span><span class="ar" dir="rtl">شحن مجاني فوق 400 دولار</span></span><i>◆</i></div></section>

<section class="section" id="newin">
  <div class="wrap">
    <div class="sec-head reveal">
      <div>
        <p class="eyebrow"><span class="en">Just arrived</span><span class="ar" dir="rtl">وصل حديثًا</span></p>
        <h2><span class="en">New this season</span><span class="ar" dir="rtl">جديد الموسم</span></h2>
      </div>
      <a class="link-arrow" href="/shop?filter=new"><span class="en">All new arrivals</span><span class="ar" dir="rtl">كل الجديد</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
    </div>
  </div>
  <div class="rail-wrap">
    <button class="rail-btn rail-prev" aria-label="Previous" data-rail="newRail" data-dir="-1"><svg viewBox="0 0 24 12"><path d="M24 6H2M7 1L2 6l5 5"/></svg></button>
    <div class="rail" id="newRail">{rail}</div>
    <button class="rail-btn rail-next" aria-label="Next" data-rail="newRail" data-dir="1"><svg viewBox="0 0 24 12"><path d="M0 6h22M17 1l5 5-5 5"/></svg></button>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap">
    <div class="sec-head reveal">
      <div>
        <p class="eyebrow"><span class="en">The wardrobe</span><span class="ar" dir="rtl">الخزانة</span></p>
        <h2><span class="en">Shop by occasion</span><span class="ar" dir="rtl">تسوقي حسب المناسبة</span></h2>
      </div>
      <a class="link-arrow" href="/shop"><span class="en">See everything</span><span class="ar" dir="rtl">شوفي كل حاجة</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
    </div>
    <div class="cat-grid reveal">{cat_tiles}</div>
  </div>
</section>

<section class="split">
  <div class="split-media reveal">
    <img src="/assets/img/editorial/atelier-hands-900.webp" alt="Hands beading an ivory bodice in the atelier" data-alt-en="Hands beading an ivory bodice in the atelier" data-alt-ar="أيدٍ تطرّز صدرًا عاجيًا في الأتيليه" loading="lazy" width="900" height="1125">
  </div>
  <div class="split-txt reveal">
    <p class="eyebrow"><span class="en">The atelier</span><span class="ar" dir="rtl">الأتيليه</span></p>
    <h2><span class="en">A dress takes as long as it takes</span><span class="ar" dir="rtl">الفستان يأخذ وقته كما ينبغي</span></h2>
    <p><span class="en">We cut to order because bodies are not standard. Each piece is measured, cut, basted and finished by the same four hands in Zamalek, in a room that has been a workshop since 2014.</span><span class="ar" dir="rtl">نقص حسب الطلب لأن الأجساد ليست مقاسات جاهزة. كل قطعة تُقاس وتُقص وتُجمع وتُنهى بنفس الأيدي الأربع في الزمالك، في غرفة تعمل كورشة منذ 2014.</span></p>
    <p><span class="en">Bridal gowns include three fittings. Everything else arrives with a hem you can have let down, and a size exchange inside fourteen days.</span><span class="ar" dir="rtl">فساتين الزفاف تشمل ثلاثة قياسات. وما عداها يصل بحاشية قابلة للتطويل، وتغيير مقاس خلال أربعة عشر يومًا.</span></p>
    <a class="link-arrow" href="/atelier"><span class="en">Inside the atelier</span><span class="ar" dir="rtl">داخل الأتيليه</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
  </div>
</section>

<section class="bridal-band">
  <img src="/assets/img/editorial/veil-900.webp" alt="A cathedral veil lifted in the air" data-alt-en="A cathedral veil lifted in the air" data-alt-ar="طرحة كاتدرائية مرفوعة في الهواء" loading="lazy" width="900" height="1125">
  <div class="bridal-band-txt reveal">
    <p class="eyebrow eyebrow-light"><span class="en">Bridal</span><span class="ar" dir="rtl">الزفاف</span></p>
    <h2><span class="en">Eight gowns, three fittings, one morning</span><span class="ar" dir="rtl">ثمانية فساتين، ثلاثة قياسات، صباح واحد</span></h2>
    <p><span class="en">Bridal is by appointment only. Come alone or bring one person whose opinion you trust; we will have six gowns ready in your size.</span><span class="ar" dir="rtl">الزفاف بموعد فقط. تعالي وحدك أو مع شخص واحد تثقين برأيه؛ سنجهز ستة فساتين بمقاسك.</span></p>
    <a class="btn btn-light" href="/appointments"><span class="en">Request an appointment</span><span class="ar" dir="rtl">اطلبي موعدًا</span></a>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <div>
        <p class="eyebrow"><span class="en">Chosen often</span><span class="ar" dir="rtl">الأكثر اختيارًا</span></p>
        <h2><span class="en">Signature pieces</span><span class="ar" dir="rtl">القطع المميزة</span></h2>
      </div>
      <a class="link-arrow" href="/shop"><span class="en">Shop all 56</span><span class="ar" dir="rtl">كل الـ56</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
    </div>
    <div class="grid-4 reveal">{"".join(product_card(p, i) for i, p in enumerate(sig))}</div>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap">
    <div class="sec-head reveal">
      <div>
        <p class="eyebrow"><span class="en">Journal</span><span class="ar" dir="rtl">المجلة</span></p>
        <h2><span class="en">Notes from the workroom</span><span class="ar" dir="rtl">ملاحظات من الورشة</span></h2>
      </div>
      <a class="link-arrow" href="/journal"><span class="en">Read the journal</span><span class="ar" dir="rtl">اقرئي المجلة</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
    </div>
    <div class="grid-3 reveal">{journal}</div>
  </div>
</section>
"""
    page("/", "LAMIA ATELIER — Dresses for the occasions of a life", "A fictional Cairo dress house: 56 made-to-order evening, bridal, cocktail and modest dresses in silk, satin and crepe.", body, active="/")


# ---------------------------------------------------------------- shop
def shop_body(title_en, title_ar, sub_en, sub_ar, cards, coll=None):
    chips = '<button class="chip is-on" data-filter="cat" data-value="all"><span class="en">All</span><span class="ar" dir="rtl">الكل</span></button>'
    for c in CATEGORIES:
        n = len([p for p in P if p[3] == c[0]])
        chips += f'<button class="chip" data-filter="cat" data-value="{c[0]}"><span class="en">{e(c[1])} <i>{n}</i></span><span class="ar" dir="rtl">{e(c[2])} <i>{n}</i></span></button>'
    lengths = sorted({p[11] for p in P})
    len_opts = "".join(f'<option value="{e(l.lower())}">{e(l)}</option>' for l in lengths)
    colours = []
    seen = set()
    for p in P:
        key = fam(p[4])
        if key not in seen:
            seen.add(key)
            colours.append((key, p[5], p[6]))
    sw = "".join(f'<button class="sw" data-filter="colour" data-value="{e(c[0].lower())}" style="--sw:{c[2]}" title="{e(c[0])}" aria-label="{e(c[0])}"></button>' for c in colours)

    return f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">The collection</span><span class="ar" dir="rtl">المجموعة</span></p>
    <h1><span class="en">{title_en}</span><span class="ar" dir="rtl">{title_ar}</span></h1>
    <p class="page-sub"><span class="en">{sub_en}</span><span class="ar" dir="rtl">{sub_ar}</span></p>
  </div>
</section>

<section class="shop">
  <div class="wrap">
    <div class="shop-bar">
      <div class="chips" role="group" aria-label="Category">{chips}</div>
      <div class="shop-tools">
        <label class="field-inline">
          <span class="sr"><span class="en">Search</span><span class="ar" dir="rtl">بحث</span></span>
          <input id="shopSearch" type="search" data-ph-en="Search" data-ph-ar="بحث" placeholder="Search">
        </label>
        <div class="swatches" role="group" aria-label="Colour">{sw}</div>
        <label class="field-inline">
          <span class="sr"><span class="en">Length</span><span class="ar" dir="rtl">الطول</span></span>
          <select id="lengthSel"><option value="all" data-en="Any length" data-ar="أي طول">Any length</option>{len_opts}</select>
        </label>
        <label class="field-inline">
          <span class="sr"><span class="en">Sort</span><span class="ar" dir="rtl">الترتيب</span></span>
          <select id="sortSel">
            <option value="featured" data-en="Featured" data-ar="المميزة">Featured</option>
            <option value="price-asc" data-en="Price, low to high" data-ar="السعر: من الأقل">Price, low to high</option>
            <option value="price-desc" data-en="Price, high to low" data-ar="السعر: من الأعلى">Price, high to low</option>
            <option value="name" data-en="Name" data-ar="الاسم">Name</option>
          </select>
        </label>
        <button class="chip chip-clear" id="clearFilters" hidden><span class="en">Clear</span><span class="ar" dir="rtl">مسح</span></button>
      </div>
      <p class="shop-count" id="shopCount"></p>
    </div>
    <div class="grid-4 shop-grid" id="shopGrid"{f' data-coll="{coll}"' if coll else ""}>{cards}</div>
    <p class="empty" id="shopEmpty" hidden><span class="en">Nothing matches those filters. Try clearing one.</span><span class="ar" dir="rtl">لا شيء يطابق هذه الفلاتر. جرّبي مسح واحد منها.</span></p>
  </div>
</section>
"""


def build_shop():
    cards = "".join(product_card(p, i) for i, p in enumerate(P))
    body = shop_body("All dresses", "كل الفساتين",
                     "Fifty-six pieces, cut to order. Filters run on the page; nothing here is for sale.",
                     "ست وخمسون قطعة تُقص حسب الطلب. الفلاتر تعمل على الصفحة، ولا شيء هنا للبيع.",
                     cards)
    page("/shop", "Shop all dresses — LAMIA ATELIER", "All 56 LAMIA ATELIER dresses: evening, bridal, cocktail, engagement, day, tailoring, modest and bridesmaid.", body, active="/shop")


def build_collections():
    for c in CATEGORIES:
        items = [p for p in P if p[3] == c[0]]
        cards = "".join(product_card(p, i) for i, p in enumerate(items))
        body = f"""
<section class="coll-hero">
  <img src="/assets/img/products/{[p[0] for p in items][0]}-900.webp" alt="" loading="lazy" width="900" height="1125">
  <div class="coll-hero-txt">
    <p class="eyebrow eyebrow-light"><span class="en">{len(items)} pieces</span><span class="ar" dir="rtl">{len(items)} قطعة</span></p>
    <h1><span class="en">{e(c[1])}</span><span class="ar" dir="rtl">{e(c[2])}</span></h1>
    <p><span class="en">{e(c[3])}</span><span class="ar" dir="rtl">{e(c[4])}</span></p>
  </div>
</section>
{shop_body(c[1], c[2], c[3], c[4], cards, coll=c[0])}
"""
        page(f"/collection/{c[0]}", f"{c[1]} dresses — LAMIA ATELIER", f"{c[3]} Made to order in Cairo.", body, active=f"/collection/{c[0]}")


# ---------------------------------------------------------------- product
def build_products():
    for p in P:
        (slug, name, name_ar, cat, colour, colour_ar, hexv, fabric, fabric_ar,
         sil, sil_ar, length, length_ar, price, badge, desc, desc_ar, _img) = p
        catrow = CAT_BY_SLUG[cat]
        thumbs = [f"{slug}-900.webp"]
        if slug in SECOND_SHOT and os.path.exists(os.path.join(OUT, "assets/img/products", f"d-{slug}-900.webp")):
            thumbs.append(f"d-{slug}-900.webp")
        gallery_thumbs = "".join(
            f'<button class="pdp-thumb{" is-on" if i == 0 else ""}" data-src="/assets/img/products/{t}" aria-label="View image {i+1}"><img src="/assets/img/products/{t}" alt="" width="900" height="1125"></button>'
            for i, t in enumerate(thumbs)
        )
        related = [q for q in P if q[3] == cat and q[0] != slug][:4]
        rel = "".join(product_card(q, i) for i, q in enumerate(related))
        sizes = ["XS", "S", "M", "L", "XL"]
        size_btns = "".join(f'<button class="size" data-size="{s}">{s}</button>' for s in sizes)
        body = f"""
<div class="wrap pdp-crumb">
  <nav class="crumbs" aria-label="Breadcrumb">
    <a href="/"><span class="en">Home</span><span class="ar" dir="rtl">الرئيسية</span></a>
    <span>/</span>
    <a href="/collection/{cat}"><span class="en">{e(catrow[1])}</span><span class="ar" dir="rtl">{e(catrow[2])}</span></a>
    <span>/</span>
    <span class="crumbs-now"><span class="en">{e(name)}</span><span class="ar" dir="rtl">{e(name_ar)}</span></span>
  </nav>
</div>
<section class="pdp wrap" data-slug="{slug}" data-price="{price}">
  <div class="pdp-media">
    <div class="pdp-main">
      <img id="pdpMain" src="/assets/img/products/{thumbs[0]}" alt="{e(name)}, {e(colour.lower())} {e(fabric.lower())}" data-alt-en="{e(name)}, {e(colour.lower())} {e(fabric.lower())}" data-alt-ar="{e(name_ar)}، {e(fabric_ar)} بلون {e(colour_ar)}" width="900" height="1125">
    </div>
    <div class="pdp-thumbs">{gallery_thumbs}</div>
  </div>
  <div class="pdp-info">
    <p class="eyebrow"><span class="en">{e(catrow[1])}</span><span class="ar" dir="rtl">{e(catrow[2])}</span></p>
    <h1><span class="en">{e(name)}</span><span class="ar" dir="rtl">{e(name_ar)}</span></h1>
    <p class="pdp-price">{money(price)}</p>
    <p class="pdp-desc"><span class="en">{e(desc)}</span><span class="ar" dir="rtl">{e(desc_ar)}</span></p>
    <div class="pdp-colour">
      <span class="label"><span class="en">Colour</span><span class="ar" dir="rtl">اللون</span></span>
      <span class="swatch-dot" style="--sw:{hexv}"></span>
      <span class="pdp-colour-name"><span class="en">{e(colour)}</span><span class="ar" dir="rtl">{e(colour_ar)}</span></span>
    </div>
    <div class="pdp-size">
      <div class="pdp-size-head">
        <span class="label"><span class="en">Size</span><span class="ar" dir="rtl">المقاس</span></span>
        <a class="link-mini" href="/size-guide"><span class="en">Size guide</span><span class="ar" dir="rtl">دليل المقاسات</span></a>
      </div>
      <div class="sizes" role="group" aria-label="Size">{size_btns}<button class="size size-mtm" data-size="MTM"><span class="en">Made to measure</span><span class="ar" dir="rtl">حسب المقاس</span></button></div>
      <p class="size-note" id="sizeNote"><span class="en">Fitted in the atelier or made to your measurements, no extra charge.</span><span class="ar" dir="rtl">يُضبط في الأتيليه أو يُصنع على مقاسك دون مقابل.</span></p>
    </div>
    <div class="pdp-actions">
      <button class="btn btn-solid btn-wide" id="addToBag"><span class="en">Add to bag</span><span class="ar" dir="rtl">أضيفي إلى الحقيبة</span></button>
      <button class="btn btn-ghost btn-wide wish-toggle" data-wish="{slug}" aria-pressed="false"><span class="en">Save for later</span><span class="ar" dir="rtl">احفظي لوقت لاحق</span></button>
    </div>
    <dl class="pdp-specs">
      <div><dt><span class="en">Fabric</span><span class="ar" dir="rtl">القماش</span></dt><dd><span class="en">{e(fabric)}</span><span class="ar" dir="rtl">{e(fabric_ar)}</span></dd></div>
      <div><dt><span class="en">Silhouette</span><span class="ar" dir="rtl">القصّة</span></dt><dd><span class="en">{e(sil)}</span><span class="ar" dir="rtl">{e(sil_ar)}</span></dd></div>
      <div><dt><span class="en">Length</span><span class="ar" dir="rtl">الطول</span></dt><dd><span class="en">{e(length)}</span><span class="ar" dir="rtl">{e(length_ar)}</span></dd></div>
      <div><dt><span class="en">Made in</span><span class="ar" dir="rtl">مكان التصنيع</span></dt><dd><span class="en">Cairo, Egypt</span><span class="ar" dir="rtl">القاهرة، مصر</span></dd></div>
    </dl>
    <div class="acc" id="pdpAcc">
      <details open>
        <summary><span class="en">Details &amp; finishing</span><span class="ar" dir="rtl">التفاصيل والتشطيب</span></summary>
        <ul>
          <li><span class="en">Cut to order in our Zamalek atelier, 10–14 days.</span><span class="ar" dir="rtl">يُقص حسب الطلب في أتيليه الزمالك، 10–14 يومًا.</span></li>
          <li><span class="en">Fully lined; internal seams bound by hand.</span><span class="ar" dir="rtl">مبطن بالكامل؛ الخطوط الداخلية مشغولة يدويًا.</span></li>
          <li><span class="en">Concealed zip, hook and eye at the top.</span><span class="ar" dir="rtl">سحاب مخفي وخطاف عند الأعلى.</span></li>
          <li><span class="en">Sizes XS–XL, or made to measure at no extra cost.</span><span class="ar" dir="rtl">مقاسات XS–XL أو حسب المقاس دون مقابل.</span></li>
        </ul>
      </details>
      <details>
        <summary><span class="en">Fabric &amp; care</span><span class="ar" dir="rtl">القماش والعناية</span></summary>
        <ul>
          <li><span class="en">Dry clean only, by a cleaner who knows silk.</span><span class="ar" dir="rtl">تنظيف جاف فقط، عند منظف يعرف الحرير.</span></li>
          <li><span class="en">Steam from a distance; do not press directly on embellishment.</span><span class="ar" dir="rtl">بخّري من مسافة، ولا تكوي مباشرة على التطريز.</span></li>
          <li><span class="en">Store on a padded hanger, away from direct sun.</span><span class="ar" dir="rtl">احفظيه على شماعة مبطنة بعيدًا عن الشمس.</span></li>
        </ul>
      </details>
      <details>
        <summary><span class="en">Shipping &amp; returns</span><span class="ar" dir="rtl">الشحن والاسترجاع</span></summary>
        <ul>
          <li><span class="en">Ships worldwide; complimentary over $400.</span><span class="ar" dir="rtl">شحن عالمي؛ مجاني فوق 400 دولار.</span></li>
          <li><span class="en">Size exchange within 14 days of delivery.</span><span class="ar" dir="rtl">تغيير المقاس خلال 14 يومًا من الاستلام.</span></li>
          <li><span class="en">Made-to-measure and bridal pieces are final sale.</span><span class="ar" dir="rtl">القطع حسب المقاس والزفاف غير قابلة للاسترجاع.</span></li>
        </ul>
      </details>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow"><span class="en">Worn with</span><span class="ar" dir="rtl">تُلبس مع</span></p><h2><span class="en">You may also like</span><span class="ar" dir="rtl">قد يعجبك أيضًا</span></h2></div></div>
    <div class="grid-4">{rel}</div>
  </div>
</section>
"""
        page(f"/product/{slug}", f"{name} — {catrow[1]} dress | LAMIA ATELIER",
             f"{name}, {colour.lower()} {fabric.lower()}. {desc}", body, active="/shop")

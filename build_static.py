# -*- coding: utf-8 -*-
"""Static pages: atelier, appointments, journal, faq, contact, size guide,
cart, checkout, orders, wishlist, legal, admin, 404."""
import os

from catalog import BRAND, CATEGORIES, P
from content import FAQS, POSTS, SIZE_ROWS
from layout import e, L, page, product_card


def build_atelier():
    body = f"""
<section class="page-head page-head-wide">
  <div class="wrap">
    <p class="eyebrow"><span class="en">The house</span><span class="ar" dir="rtl">الدار</span></p>
    <h1><span class="en">A workroom in Zamalek, since 2014</span><span class="ar" dir="rtl">ورشة في الزمالك، منذ 2014</span></h1>
    <p class="page-sub"><span class="en">Four people, two machines, one long table, and a fitting room with a mirror we bought second-hand.</span><span class="ar" dir="rtl">أربعة أشخاص، ماكينتان، طاولة طويلة، وغرفة قياس بمرآة اشتريناها مستعملة.</span></p>
  </div>
</section>

<section class="atelier-hero">
  <img src="/assets/img/editorial/atelier-fabric-1600.webp" alt="Rolls of silk and tulle in the atelier" data-alt-en="Rolls of silk and tulle in the atelier" data-alt-ar="لفات حرير وتول في الأتيليه" width="1600" height="1000" loading="lazy">
</section>

<section class="section">
  <div class="wrap split-2">
    <div class="reveal">
      <p class="eyebrow"><span class="en">How we work</span><span class="ar" dir="rtl">كيف نعمل</span></p>
      <h2><span class="en">We cut one dress at a time</span><span class="ar" dir="rtl">نقص فستانًا واحدًا في المرة</span></h2>
      <p><span class="en">The atelier takes orders one at a time. A dress is measured, drafted, cut and basted by the same person who will finish it, which is slower than a line and the only way we know to keep the shoulder where it should be.</span><span class="ar" dir="rtl">الأتيليه يستقبل الطلبات واحدًا واحدًا. الفستان يُقاس ويُرسم ويُقص ويُجمع بواسطة نفس الشخص الذي سينهيه، وهذا أبطأ من خط إنتاج وهو الطريقة الوحيدة التي نعرفها للحفاظ على الكتف في مكانه.</span></p>
      <p><span class="en">We keep three fabrics in stock at all times: a silk crepe, a duchess satin and a fine tulle. Everything else is ordered for the piece, which is why a colour can take a week longer.</span><span class="ar" dir="rtl">نحتفظ بثلاثة أقمشة دائمًا: كريب حرير، وساتان دوقة، وتول رقيق. وما عداها يُطلب للقطعة نفسها، ولهذا قد يستغرق لون أسبوعًا إضافيًا.</span></p>
    </div>
    <div class="reveal">
      <img class="rounded" src="/assets/img/editorial/fitting-900.webp" alt="A dressmaker pinning a hem during a fitting" data-alt-en="A dressmaker pinning a hem during a fitting" data-alt-ar="خياطة تثبت الحاشية بالدبابيس أثناء القياس" width="900" height="1125" loading="lazy">
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap">
    <div class="principles">
      <div class="reveal">
        <p class="num">01</p>
        <h3><span class="en">Measured, not sized</span><span class="ar" dir="rtl">بالقياس لا بالمقاس</span></h3>
        <p><span class="en">Four measurements and a drafted pattern. If you are between sizes, you are simply a size we have not written down.</span><span class="ar" dir="rtl">أربعة مقاسات ونموذج مرسوم. إن كنت بين مقاسين، فأنت مقاس لم نكتبه بعد.</span></p>
      </div>
      <div class="reveal">
        <p class="num">02</p>
        <h3><span class="en">Finished by hand</span><span class="ar" dir="rtl">تشطيب يدوي</span></h3>
        <p><span class="en">Hems, hooks, boning channels and every bead are set by hand. The machine only does what the hand cannot.</span><span class="ar" dir="rtl">الحواشي والخطافات وقنوات التسليك وكل خرزة تُثبت يدويًا. الماكينة تفعل فقط ما لا تستطيعه اليد.</span></p>
      </div>
      <div class="reveal">
        <p class="num">03</p>
        <h3><span class="en">Kept, not replaced</span><span class="ar" dir="rtl">تُصان لا تُستبدل</span></h3>
        <p><span class="en">We alter our own dresses for as long as they exist: a let-down hem, a taken-in waist, a strap replaced.</span><span class="ar" dir="rtl">نعدّل فساتيننا ما دامت موجودة: حاشية تُطوّل، خصر يُضيّق، حمالة تُستبدل.</span></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split-2 split-rev">
    <div class="reveal">
      <img class="rounded" src="/assets/img/editorial/detail-embroidery-900.webp" alt="Gold thread embroidery on ivory silk" data-alt-en="Gold thread embroidery on ivory silk" data-alt-ar="تطريز بخيط ذهبي على حرير عاجي" width="900" height="1125" loading="lazy">
    </div>
    <div class="reveal">
      <p class="eyebrow"><span class="en">Numbers we keep</span><span class="ar" dir="rtl">أرقام نحتفظ بها</span></p>
      <h2><span class="en">Small on purpose</span><span class="ar" dir="rtl">صغيرة بقرار</span></h2>
      <ul class="fact-list">
        <li><span><span class="en">Four people in the workroom</span><span class="ar" dir="rtl">أربعة أشخاص في الورشة</span></span></li>
        <li><span><span class="en">Ten to fourteen days for a dress</span><span class="ar" dir="rtl">عشرة إلى أربعة عشر يومًا للفستان</span></span></li>
        <li><span><span class="en">Three fittings for bridal</span><span class="ar" dir="rtl">ثلاثة قياسات للزفاف</span></span></li>
        <li><span><span class="en">One dress cut at a time</span><span class="ar" dir="rtl">فستان واحد يُقص في المرة</span></span></li>
      </ul>
      <a class="btn btn-ghost" href="/appointments"><span class="en">Book an appointment</span><span class="ar" dir="rtl">احجزي موعدًا</span></a>
    </div>
  </div>
</section>
"""
    page("/atelier", "The atelier — LAMIA ATELIER", "Inside the LAMIA ATELIER workroom in Zamalek: made-to-order cutting, hand finishing and bridal fittings.", body, active="/atelier")


def build_appointments():
    slots = ["11:00", "12:30", "14:00", "15:30", "17:00", "18:30"]
    slot_opts = "".join(f'<option value="{s}">{s}</option>' for s in slots)
    types = [
        ("bridal", "Bridal consultation, 90 min", "استشارة زفاف، 90 دقيقة"),
        ("fitting", "Fitting, 45 min", "قياس، 45 دقيقة"),
        ("styling", "Occasion styling, 60 min", "تنسيق مناسبة، 60 دقيقة"),
        ("bridesmaids", "Bridesmaids party, 90 min", "طقم وصيفات، 90 دقيقة"),
    ]
    type_opts = "".join(f'<option value="{k}" data-en="{en}" data-ar="{ar}">{en}</option>' for k, en, ar in types)
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Appointments</span><span class="ar" dir="rtl">المواعيد</span></p>
    <h1><span class="en">Come and try things on</span><span class="ar" dir="rtl">تعالي وجرّبي</span></h1>
    <p class="page-sub"><span class="en">Tuesday to Saturday, 11:00 to 19:00, in the Zamalek atelier. One appointment, one guest, no charge.</span><span class="ar" dir="rtl">من الثلاثاء إلى السبت، من 11:00 إلى 19:00، في أتيليه الزمالك. موعد واحد وشخص واحد معك ودون مقابل.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap book-grid">
    <form class="form" id="apptForm" novalidate>
      <div class="field-row">
        <label class="field">
          <span class="label"><span class="en">Full name</span><span class="ar" dir="rtl">الاسم بالكامل</span></span>
          <input name="name" required autocomplete="name">
        </label>
        <label class="field">
          <span class="label"><span class="en">Email</span><span class="ar" dir="rtl">البريد الإلكتروني</span></span>
          <input name="email" type="email" required autocomplete="email">
        </label>
      </div>
      <div class="field-row">
        <label class="field">
          <span class="label"><span class="en">Phone</span><span class="ar" dir="rtl">الهاتف</span></span>
          <input name="phone" type="tel" required autocomplete="tel">
        </label>
        <label class="field">
          <span class="label"><span class="en">Appointment</span><span class="ar" dir="rtl">نوع الموعد</span></span>
          <select name="type">{type_opts}</select>
        </label>
      </div>
      <div class="field-row">
        <label class="field">
          <span class="label"><span class="en">Date</span><span class="ar" dir="rtl">التاريخ</span></span>
          <input name="date" type="date" required min="2026-12-24" max="2027-06-30">
        </label>
        <label class="field">
          <span class="label"><span class="en">Time</span><span class="ar" dir="rtl">الوقت</span></span>
          <select name="time">{slot_opts}</select>
        </label>
      </div>
      <label class="field">
        <span class="label"><span class="en">Anything we should know?</span><span class="ar" dir="rtl">هل هناك ما يجب أن نعرفه؟</span></span>
        <textarea name="notes" rows="4" data-ph-en="The occasion, a size you usually wear, a colour you have in mind…" data-ph-ar="المناسبة، المقاس الذي تلبسينه عادة، لون في ذهنك…"></textarea>
      </label>
      <button class="btn btn-solid" type="submit"><span class="en">Request appointment</span><span class="ar" dir="rtl">اطلبي الموعد</span></button>
      <p class="form-note"><span class="en">This is a demonstration site: nothing is sent, and the reference is stored in this browser only.</span><span class="ar" dir="rtl">هذا موقع عرض: لا يُرسل شيء، والمرجع يُحفظ في هذا المتصفح فقط.</span></p>
    </form>
    <aside class="book-aside">
      <div class="book-card" id="apptResult" hidden></div>
      <div class="book-card">
        <p class="eyebrow"><span class="en">The atelier</span><span class="ar" dir="rtl">الأتيليه</span></p>
        <p><span class="en">{e(BRAND['address_en'])}</span><span class="ar" dir="rtl">{e(BRAND['address_ar'])}</span></p>
        <p><a href="mailto:{BRAND['email']}">{BRAND['email']}</a><br>{e(BRAND['phone'])}</p>
      </div>
      <div class="book-card">
        <p class="eyebrow"><span class="en">Before you come</span><span class="ar" dir="rtl">قبل الحضور</span></p>
        <ul class="tiny-list">
          <li><span class="en">Bring the shoes you plan to wear.</span><span class="ar" dir="rtl">أحضري الحذاء الذي تنوين لبسه.</span></li>
          <li><span class="en">Wear the underwear you will wear on the day.</span><span class="ar" dir="rtl">البسي الملابس الداخلية التي ستلبسينها في اليوم.</span></li>
          <li><span class="en">Bridal: allow ninety minutes.</span><span class="ar" dir="rtl">الزفاف: اتركي تسعين دقيقة.</span></li>
        </ul>
      </div>
    </aside>
  </div>
</section>
"""
    page("/appointments", "Book an appointment — LAMIA ATELIER", "Book a bridal consultation, fitting or styling appointment at the LAMIA ATELIER workroom in Zamalek, Cairo.", body, active="/appointments")


def build_journal():
    cards = ""
    for post in POSTS:
        cards += f"""<a class="j-card" href="/journal/{post['slug']}">
  <div class="j-media"><img src="/assets/img/editorial/{post['img']}-900.webp" alt="" loading="lazy" width="900" height="1125"></div>
  <p class="eyebrow">{e(post['kind_en'])} · {e(post['date_en'])}<span class="ar" dir="rtl">{e(post['kind_ar'])} · {e(post['date_ar'])}</span></p>
  <h3><span class="en">{e(post['title_en'])}</span><span class="ar" dir="rtl">{e(post['title_ar'])}</span></h3>
  <p class="j-dek"><span class="en">{e(post['dek_en'])}</span><span class="ar" dir="rtl">{e(post['dek_ar'])}</span></p>
</a>"""
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Journal</span><span class="ar" dir="rtl">المجلة</span></p>
    <h1><span class="en">Notes from the workroom</span><span class="ar" dir="rtl">ملاحظات من الورشة</span></h1>
    <p class="page-sub"><span class="en">Fabric, fittings, and the practical business of getting dressed.</span><span class="ar" dir="rtl">أقمشة وقياسات والأمر العملي في ارتداء الفستان.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap"><div class="grid-2 j-grid">{cards}</div></div>
</section>
"""
    page("/journal", "Journal — LAMIA ATELIER", "Notes from the LAMIA ATELIER workroom: fabric guides, fittings, and dressing for Cairo occasions.", body, active="/journal")

    for post in POSTS:
        paras_en = "".join(f"<p>{e(x)}</p>" for x in post["body_en"])
        paras_ar = "".join(f'<p dir="rtl" lang="ar">{e(x)}</p>' for x in post["body_ar"])
        body = f"""
<article class="post">
  <header class="post-head wrap">
    <p class="eyebrow">{e(post['kind_en'])} · {e(post['date_en'])}<span class="ar" dir="rtl">{e(post['kind_ar'])} · {e(post['date_ar'])}</span></p>
    <h1><span class="en">{e(post['title_en'])}</span><span class="ar" dir="rtl">{e(post['title_ar'])}</span></h1>
    <p class="post-dek"><span class="en">{e(post['dek_en'])}</span><span class="ar" dir="rtl">{e(post['dek_ar'])}</span></p>
  </header>
  <div class="post-media wrap">
    <img src="/assets/img/editorial/{post['img']}-1600.webp" alt="" width="1600" height="1000" loading="lazy">
  </div>
  <div class="post-body wrap">
    <div class="post-col en">{paras_en}</div>
    <div class="post-col ar" dir="rtl" lang="ar">{paras_ar}</div>
  </div>
  <div class="post-foot wrap">
    <a class="link-arrow" href="/journal"><span class="en">All notes</span><span class="ar" dir="rtl">كل الملاحظات</span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M0 6h22M17 1l5 5-5 5"/></svg></a>
  </div>
</article>
"""
        page(f"/journal/{post['slug']}", f"{post['title_en']} — LAMIA ATELIER", post["dek_en"], body, active="/journal")


def build_faq():
    items = ""
    for i, (q_en, q_ar, a_en, a_ar) in enumerate(FAQS):
        items += f"""<details class="faq-item"{" open" if i == 0 else ""}>
  <summary><span class="en">{e(q_en)}</span><span class="ar" dir="rtl">{e(q_ar)}</span><i></i></summary>
  <p><span class="en">{e(a_en)}</span><span class="ar" dir="rtl">{e(a_ar)}</span></p>
</details>"""
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Questions</span><span class="ar" dir="rtl">أسئلة</span></p>
    <h1><span class="en">Everything clients ask</span><span class="ar" dir="rtl">كل ما تسأل عنه العميلات</span></h1>
    <p class="page-sub"><span class="en">If the answer is not here, write to the studio and a person will reply.</span><span class="ar" dir="rtl">إن لم يكن الجواب هنا، اكتبي للاستوديو وسيجيبك إنسان.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow">{items}</div>
</section>
"""
    page("/faq", "Questions — LAMIA ATELIER", "Answers on made-to-order timing, sizes, shipping, returns and bridal appointments.", body)


def build_contact():
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Contact</span><span class="ar" dir="rtl">اتصلي بنا</span></p>
    <h1><span class="en">Write to the studio</span><span class="ar" dir="rtl">اكتبي للاستوديو</span></h1>
    <p class="page-sub"><span class="en">We answer within one working day, Sunday to Thursday.</span><span class="ar" dir="rtl">نجيب خلال يوم عمل واحد، من الأحد إلى الخميس.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap book-grid">
    <form class="form" id="contactForm" novalidate>
      <div class="field-row">
        <label class="field"><span class="label"><span class="en">Name</span><span class="ar" dir="rtl">الاسم</span></span><input name="name" required autocomplete="name"></label>
        <label class="field"><span class="label"><span class="en">Email</span><span class="ar" dir="rtl">البريد الإلكتروني</span></span><input name="email" type="email" required autocomplete="email"></label>
      </div>
      <label class="field"><span class="label"><span class="en">Subject</span><span class="ar" dir="rtl">الموضوع</span></span>
        <select name="subject">
          <option data-en="A dress I saw" data-ar="فستان رأيته">A dress I saw</option>
          <option data-en="Bridal" data-ar="زفاف">Bridal</option>
          <option data-en="An alteration" data-ar="تعديل">An alteration</option>
          <option data-en="An order" data-ar="طلب">An order</option>
          <option data-en="Something else" data-ar="شيء آخر">Something else</option>
        </select>
      </label>
      <label class="field"><span class="label"><span class="en">Message</span><span class="ar" dir="rtl">الرسالة</span></span><textarea name="message" rows="6" required></textarea></label>
      <button class="btn btn-solid" type="submit"><span class="en">Send message</span><span class="ar" dir="rtl">إرسال</span></button>
      <p class="form-note"><span class="en">Demonstration site: the message is not sent anywhere.</span><span class="ar" dir="rtl">موقع عرض: الرسالة لا تُرسل إلى أي مكان.</span></p>
    </form>
    <aside class="book-aside">
      <div class="book-card" id="contactResult" hidden></div>
      <div class="book-card">
        <p class="eyebrow"><span class="en">Studio</span><span class="ar" dir="rtl">الاستوديو</span></p>
        <p><span class="en">{e(BRAND['address_en'])}</span><span class="ar" dir="rtl">{e(BRAND['address_ar'])}</span></p>
        <p><a href="mailto:{BRAND['email']}">{BRAND['email']}</a><br>{e(BRAND['phone'])}</p>
        <p class="muted"><span class="en">Tuesday–Saturday, 11:00–19:00</span><span class="ar" dir="rtl">الثلاثاء–السبت، 11:00–19:00</span></p>
      </div>
    </aside>
  </div>
</section>
"""
    page("/contact", "Contact — LAMIA ATELIER", "Write to the LAMIA ATELIER studio in Zamalek, Cairo.", body)


def build_size_guide():
    rows = ""
    for r in SIZE_ROWS:
        rows += f"<tr><th>{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td></tr>"
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Size guide</span><span class="ar" dir="rtl">دليل المقاسات</span></p>
    <h1><span class="en">Measure once, properly</span><span class="ar" dir="rtl">قيسي مرة واحدة، بشكل صحيح</span></h1>
    <p class="page-sub"><span class="en">Measurements in centimetres, taken over underwear, with the tape level and not pulled tight.</span><span class="ar" dir="rtl">المقاسات بالسنتيمتر، تُؤخذ فوق الملابس الداخلية، والشريط أفقي وغير مشدود.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="table-scroll">
      <table class="size-table">
        <thead><tr>
          <th><span class="en">Size</span><span class="ar" dir="rtl">المقاس</span></th>
          <th><span class="en">Bust</span><span class="ar" dir="rtl">الصدر</span></th>
          <th><span class="en">Waist</span><span class="ar" dir="rtl">الخصر</span></th>
          <th><span class="en">Hip</span><span class="ar" dir="rtl">الأرداف</span></th>
          <th><span class="en">UK</span><span class="ar" dir="rtl">بريطانيا</span></th>
          <th><span class="en">US</span><span class="ar" dir="rtl">أمريكا</span></th>
          <th><span class="en">IT</span><span class="ar" dir="rtl">إيطاليا</span></th>
        </tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div class="split-2 measure">
      <div>
        <p class="eyebrow"><span class="en">How to measure</span><span class="ar" dir="rtl">كيف تقيسين</span></p>
        <ul class="tiny-list">
          <li><span class="en"><strong>Bust:</strong> around the fullest part, tape under the arms and level at the back.</span><span class="ar" dir="rtl"><strong>الصدر:</strong> حول أوسع جزء، والشريط تحت الإبطين وأفقي من الخلف.</span></li>
          <li><span class="en"><strong>Waist:</strong> the narrowest part, usually just above the navel. Do not hold your breath.</span><span class="ar" dir="rtl"><strong>الخصر:</strong> أضيق جزء، عادة أعلى السرة قليلًا. لا تحبسي نفسك.</span></li>
          <li><span class="en"><strong>Hip:</strong> around the fullest part, about 20 cm below the waist.</span><span class="ar" dir="rtl"><strong>الأرداف:</strong> حول أوسع جزء، نحو 20 سم أسفل الخصر.</span></li>
          <li><span class="en"><strong>Height:</strong> barefoot, against a wall, and tell us the heel you plan to wear.</span><span class="ar" dir="rtl"><strong>الطول:</strong> حافية، وظهرك إلى الحائط، وأخبرينا بطول الكعب الذي تنوين لبسه.</span></li>
        </ul>
      </div>
      <div>
        <p class="eyebrow"><span class="en">Between sizes?</span><span class="ar" dir="rtl">بين مقاسين؟</span></p>
        <p><span class="en">Take the larger size and have it taken in, or order made to measure at no extra cost. For bridal we always draft a pattern from your measurements.</span><span class="ar" dir="rtl">خذي المقاس الأكبر وضيّقيه، أو اطلبي حسب المقاس دون مقابل. في الزفاف نرسم النموذج دائمًا من مقاساتك.</span></p>
        <a class="btn btn-ghost" href="/appointments"><span class="en">Book a fitting</span><span class="ar" dir="rtl">احجزي قياسًا</span></a>
      </div>
    </div>
  </div>
</section>
"""
    page("/size-guide", "Size guide — LAMIA ATELIER", "LAMIA ATELIER size chart in centimetres with UK, US and Italian conversions, and how to measure.", body)


def build_legal():
    body = """
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Legal</span><span class="ar" dir="rtl">قانوني</span></p>
    <h1><span class="en">Terms, privacy and policies</span><span class="ar" dir="rtl">الشروط والخصوصية والسياسات</span></h1>
    <p class="page-sub"><span class="en">Written plainly. This is a demonstration site, so all of it is illustrative.</span><span class="ar" dir="rtl">مكتوبة بوضوح. هذا موقع عرض، لذا فكل ما فيها توضيحي.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap legal-grid">
    <nav class="legal-nav" aria-label="Sections">
      <a href="#made-to-order"><span class="en">Made to order</span><span class="ar" dir="rtl">التصنيع حسب الطلب</span></a>
      <a href="#shipping"><span class="en">Shipping</span><span class="ar" dir="rtl">الشحن</span></a>
      <a href="#returns"><span class="en">Returns</span><span class="ar" dir="rtl">الاسترجاع</span></a>
      <a href="#privacy"><span class="en">Privacy</span><span class="ar" dir="rtl">الخصوصية</span></a>
      <a href="#terms"><span class="en">Terms of use</span><span class="ar" dir="rtl">شروط الاستخدام</span></a>
    </nav>
    <div class="legal-body">
      <section id="made-to-order">
        <h2><span class="en">Made to order</span><span class="ar" dir="rtl">التصنيع حسب الطلب</span></h2>
        <p><span class="en">Every dress is cut after the order is placed. Standard sizes take ten to fourteen days; bridal takes three to five weeks across three fittings. Colours ordered for a specific piece can add up to seven days.</span><span class="ar" dir="rtl">كل فستان يُقص بعد تقديم الطلب. المقاسات الجاهزة تستغرق من عشرة إلى أربعة عشر يومًا؛ والزفاف من ثلاثة إلى خمسة أسابيع بثلاثة قياسات. الألوان المطلوبة لقطعة معينة قد تضيف حتى سبعة أيام.</span></p>
      </section>
      <section id="shipping">
        <h2><span class="en">Shipping</span><span class="ar" dir="rtl">الشحن</span></h2>
        <p><span class="en">We ship worldwide with DHL. Shipping is complimentary on orders over $400; below that it is quoted at checkout by destination. Import duties and taxes are the client's responsibility. Orders inside Egypt are delivered by courier in two to four working days.</span><span class="ar" dir="rtl">نشحن عالميًا مع DHL. الشحن مجاني للطلبات فوق 400 دولار؛ وما دون ذلك يُحسب عند الدفع حسب الوجهة. الرسوم الجمركية والضرائب على العميلة. الطلبات داخل مصر تُسلّم بشركة شحن في يومين إلى أربعة أيام عمل.</span></p>
      </section>
      <section id="returns">
        <h2><span class="en">Returns and exchanges</span><span class="ar" dir="rtl">الاسترجاع والتبديل</span></h2>
        <p><span class="en">Standard-size pieces can be exchanged within fourteen days of delivery, unworn, with tags and in the original packaging. Made-to-measure and bridal pieces are final sale, since they are cut for one body. If a piece arrives faulty, we repair or remake it at our cost.</span><span class="ar" dir="rtl">القطع بالمقاسات الجاهزة يمكن تبديلها خلال أربعة عشر يومًا من الاستلام، غير ملبوسة وببطاقاتها وفي تغليفها الأصلي. القطع حسب المقاس وفساتين الزفاف غير قابلة للاسترجاع لأنها تُقص لجسم واحد. إن وصلت القطعة معيبة، نصلحها أو نعيد صنعها على حسابنا.</span></p>
      </section>
      <section id="privacy">
        <h2><span class="en">Privacy</span><span class="ar" dir="rtl">الخصوصية</span></h2>
        <p><span class="en">This demonstration site stores your bag, wishlist, orders and appointments in your own browser's local storage. Nothing is sent to a server and no analytics or advertising scripts run here. Clearing your browser data removes all of it.</span><span class="ar" dir="rtl">هذا الموقع التجريبي يحفظ حقيبتك وقائمة أمنياتك وطلباتك ومواعيدك في التخزين المحلي لمتصفحك. لا يُرسل شيء إلى أي خادم ولا تعمل هنا أي أدوات تحليل أو إعلانات. مسح بيانات المتصفح يزيل كل ذلك.</span></p>
      </section>
      <section id="terms">
        <h2><span class="en">Terms of use</span><span class="ar" dir="rtl">شروط الاستخدام</span></h2>
        <p><span class="en">LAMIA ATELIER is a fictional brand created as a design demonstration. Products, prices, addresses, telephone numbers and policies are illustrative and do not describe a real business. Nothing on this site can be purchased. All photography is licensed from Pexels and credited by photographer on the photo credits page; no real brand is depicted.</span><span class="ar" dir="rtl">لمياء أتيليه علامة خيالية أُنشئت كنموذج عرض تصميمي. المنتجات والأسعار والعناوين وأرقام الهاتف والسياسات توضيحية ولا تصف نشاطًا حقيقيًا. لا يمكن شراء أي شيء من هذا الموقع. كل الصور مرخّصة من Pexels ومذكورة بأسماء مصوريها في صفحة حقوق الصور؛ ولا تصوّر علامة تجارية حقيقية.</span></p>
      </section>
    </div>
  </div>
</section>
"""
    page("/legal", "Legal, privacy and policies — LAMIA ATELIER", "Illustrative terms, shipping, returns and privacy for the LAMIA ATELIER demonstration site.", body)


def build_cart_checkout():
    body = """
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Bag</span><span class="ar" dir="rtl">الحقيبة</span></p>
    <h1><span class="en">Your bag</span><span class="ar" dir="rtl">حقيبتك</span></h1>
  </div>
</section>
<section class="section">
  <div class="wrap cart-page">
    <div id="cartPageLines" class="cart-lines"></div>
    <aside class="cart-summary">
      <h2><span class="en">Summary</span><span class="ar" dir="rtl">الملخص</span></h2>
      <div class="sum-row"><span><span class="en">Subtotal</span><span class="ar" dir="rtl">الإجمالي</span></span><span id="pageSubtotal">$0</span></div>
      <div class="sum-row"><span><span class="en">Shipping</span><span class="ar" dir="rtl">الشحن</span></span><span><span class="en">Calculated at checkout</span><span class="ar" dir="rtl">يُحسب عند الدفع</span></span></div>
      <a class="btn btn-solid btn-wide" href="/checkout"><span class="en">Checkout</span><span class="ar" dir="rtl">إتمام الشراء</span></a>
      <a class="btn btn-ghost btn-wide" href="/shop"><span class="en">Continue shopping</span><span class="ar" dir="rtl">متابعة التسوق</span></a>
      <p class="drawer-note"><span class="en">Demonstration checkout: no payment is taken and no order is placed.</span><span class="ar" dir="rtl">دفع تجريبي: لا يُخصم مبلغ ولا يُسجّل طلب حقيقي.</span></p>
    </aside>
  </div>
</section>
"""
    page("/cart", "Your bag — LAMIA ATELIER", "Your LAMIA ATELIER bag.", body)

    body = """
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Checkout</span><span class="ar" dir="rtl">الدفع</span></p>
    <h1><span class="en">Two steps, then it is done</span><span class="ar" dir="rtl">خطوتان وينتهي الأمر</span></h1>
  </div>
</section>
<section class="section">
  <div class="wrap checkout-grid">
    <div>
      <form class="form" id="checkoutForm" novalidate>
        <fieldset>
          <legend><span class="en">1 · Delivery</span><span class="ar" dir="rtl">1 · التسليم</span></legend>
          <div class="field-row">
            <label class="field"><span class="label"><span class="en">Full name</span><span class="ar" dir="rtl">الاسم بالكامل</span></span><input name="name" required autocomplete="name"></label>
            <label class="field"><span class="label"><span class="en">Email</span><span class="ar" dir="rtl">البريد الإلكتروني</span></span><input name="email" type="email" required autocomplete="email"></label>
          </div>
          <label class="field"><span class="label"><span class="en">Address</span><span class="ar" dir="rtl">العنوان</span></span><input name="address" required autocomplete="street-address"></label>
          <div class="field-row">
            <label class="field"><span class="label"><span class="en">City</span><span class="ar" dir="rtl">المدينة</span></span><input name="city" required autocomplete="address-level2"></label>
            <label class="field"><span class="label"><span class="en">Country</span><span class="ar" dir="rtl">الدولة</span></span>
              <select name="country">
                <option data-en="Egypt" data-ar="مصر">Egypt</option>
                <option data-en="United Arab Emirates" data-ar="الإمارات">United Arab Emirates</option>
                <option data-en="Saudi Arabia" data-ar="السعودية">Saudi Arabia</option>
                <option data-en="United Kingdom" data-ar="المملكة المتحدة">United Kingdom</option>
                <option data-en="France" data-ar="فرنسا">France</option>
                <option data-en="United States" data-ar="الولايات المتحدة">United States</option>
              </select>
            </label>
          </div>
          <div class="field-row">
            <label class="field"><span class="label"><span class="en">Postcode</span><span class="ar" dir="rtl">الرمز البريدي</span></span><input name="postcode" autocomplete="postal-code"></label>
            <label class="field"><span class="label"><span class="en">Phone</span><span class="ar" dir="rtl">الهاتف</span></span><input name="phone" type="tel" required autocomplete="tel"></label>
          </div>
        </fieldset>
        <fieldset>
          <legend><span class="en">2 · Payment</span><span class="ar" dir="rtl">2 · الدفع</span></legend>
          <p class="form-note"><span class="en">Demonstration checkout. Choose a method and a reference will be issued; no card details are collected and nothing is charged.</span><span class="ar" dir="rtl">دفع تجريبي. اختاري طريقة وسيصدر مرجع؛ لا تُجمع بيانات بطاقة ولا يُخصم مبلغ.</span></p>
          <div class="pay-opts">
            <label class="pay-opt"><input type="radio" name="pay" value="card" checked><span><span class="en">Card (demo)</span><span class="ar" dir="rtl">بطاقة (تجريبي)</span></span></label>
            <label class="pay-opt"><input type="radio" name="pay" value="transfer"><span><span class="en">Bank transfer</span><span class="ar" dir="rtl">تحويل بنكي</span></span></label>
            <label class="pay-opt"><input type="radio" name="pay" value="studio"><span><span class="en">Pay in the studio</span><span class="ar" dir="rtl">الدفع في الاستوديو</span></span></label>
          </div>
        </fieldset>
        <button class="btn btn-solid btn-wide" type="submit"><span class="en">Place order</span><span class="ar" dir="rtl">تأكيد الطلب</span></button>
      </form>
    </div>
    <aside class="cart-summary" id="checkoutSummary"></aside>
  </div>
  <div class="wrap">
    <div class="order-confirm" id="orderConfirm" hidden></div>
  </div>
</section>
"""
    page("/checkout", "Checkout — LAMIA ATELIER", "Demonstration checkout for LAMIA ATELIER.", body)

    body = """
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Account</span><span class="ar" dir="rtl">الحساب</span></p>
    <h1><span class="en">My orders</span><span class="ar" dir="rtl">طلباتي</span></h1>
    <p class="page-sub"><span class="en">Orders placed in this browser, kept locally.</span><span class="ar" dir="rtl">الطلبات المسجلة في هذا المتصفح، محفوظة محليًا.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap"><div id="ordersList" class="orders"></div></div>
</section>
"""
    page("/orders", "My orders — LAMIA ATELIER", "Orders placed on this device.", body)

    body = """
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Saved</span><span class="ar" dir="rtl">محفوظ</span></p>
    <h1><span class="en">Your wishlist</span><span class="ar" dir="rtl">قائمة أمنياتك</span></h1>
    <p class="page-sub"><span class="en">Pieces you saved on this device.</span><span class="ar" dir="rtl">القطع التي حفظتها على هذا الجهاز.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap"><div class="grid-4" id="wishGrid"></div>
  <p class="empty" id="wishEmpty" hidden><span class="en">Nothing saved yet. The heart on any dress adds it here.</span><span class="ar" dir="rtl">لا شيء محفوظ بعد. القلب على أي فستان يضيفه هنا.</span></p>
  </div>
</section>
"""
    page("/wishlist", "Wishlist — LAMIA ATELIER", "Dresses saved on this device.", body)


def build_admin():
    body = """
<section class="studio">
  <div class="wrap">
    <div class="studio-gate" id="studioGate">
      <p class="eyebrow"><span class="en">Studio</span><span class="ar" dir="rtl">الاستوديو</span></p>
      <h1><span class="en">The workroom</span><span class="ar" dir="rtl">الورشة</span></h1>
      <p class="page-sub"><span class="en">Products, orders and appointments. Passcode for the demo: <code>studio-lamia</code></span><span class="ar" dir="rtl">المنتجات والطلبات والمواعيد. كلمة المرور للتجربة: <code>studio-lamia</code></span></p>
      <form class="form form-inline" id="studioForm">
        <label class="field"><span class="label"><span class="en">Passcode</span><span class="ar" dir="rtl">كلمة المرور</span></span><input id="studioCode" type="password" autocomplete="off" required></label>
        <button class="btn btn-solid" type="submit"><span class="en">Enter</span><span class="ar" dir="rtl">دخول</span></button>
      </form>
    </div>
    <div class="studio-app" id="studioApp" hidden>
      <div class="studio-head">
        <div>
          <p class="eyebrow"><span class="en">Studio</span><span class="ar" dir="rtl">الاستوديو</span></p>
          <h1><span class="en">Workroom board</span><span class="ar" dir="rtl">لوحة الورشة</span></h1>
        </div>
        <button class="btn btn-ghost btn-sm" id="studioExit"><span class="en">Sign out</span><span class="ar" dir="rtl">خروج</span></button>
      </div>
      <div class="studio-stats" id="studioStats"></div>
      <div class="studio-tabs" role="tablist">
        <button class="studio-tab is-on" data-tab="products" role="tab"><span class="en">Products</span><span class="ar" dir="rtl">المنتجات</span></button>
        <button class="studio-tab" data-tab="orders" role="tab"><span class="en">Orders</span><span class="ar" dir="rtl">الطلبات</span></button>
        <button class="studio-tab" data-tab="appointments" role="tab"><span class="en">Appointments</span><span class="ar" dir="rtl">المواعيد</span></button>
      </div>
      <div class="studio-panel" id="studioPanel"></div>
    </div>
  </div>
</section>
"""
    page("/admin", "Studio — LAMIA ATELIER", "Demonstration workroom board for the fictional LAMIA ATELIER.", body)


def build_404():
    body = """
<section class="page-head notfound">
  <div class="wrap">
    <p class="eyebrow"><span class="en">404</span><span class="ar" dir="rtl">404</span></p>
    <h1><span class="en">This rail is empty</span><span class="ar" dir="rtl">هذا الرف فارغ</span></h1>
    <p class="page-sub"><span class="en">The page you asked for is not here. The collection is.</span><span class="ar" dir="rtl">الصفحة التي طلبتها ليست هنا. المجموعة موجودة.</span></p>
    <p class="nf-cta"><a class="btn btn-solid" href="/shop"><span class="en">Shop all dresses</span><span class="ar" dir="rtl">كل الفساتين</span></a> <a class="btn btn-ghost" href="/"><span class="en">Home</span><span class="ar" dir="rtl">الرئيسية</span></a></p>
  </div>
</section>
"""
    page("/404", "Not found — LAMIA ATELIER", "Page not found.", body)


def build_credits():
    import json
    from photos import PHOTO
    from catalog import P
    by_slug = {p[0]: p for p in P}
    try:
        cred = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock/credits.json")))
    except Exception:
        cred = {}
    try:
        fix = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock/credits_fix.json")))
        cred.update({k: {"author": v, "title": "", "url": "https://www.pexels.com/photo/" + k + "/"} for k, v in fix.items()})
    except Exception:
        pass
    rows = ""
    for p in P:
        slug = p[0]
        pid = PHOTO.get(slug, "")
        c = cred.get(pid, {})
        author = (c.get("author") or "").strip() or "Pexels contributor"
        rows += f"""<tr>
  <td><a href="/product/{slug}">{e(p[1])}</a></td>
  <td>{e(author)}</td>
  <td><a href="https://www.pexels.com/photo/{pid}/" rel="noopener" target="_blank">pexels.com/photo/{pid}</a></td>
</tr>"""
    body = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow"><span class="en">Credits</span><span class="ar" dir="rtl">حقوق الصور</span></p>
    <h1><span class="en">Photography</span><span class="ar" dir="rtl">التصوير</span></h1>
    <p class="page-sub"><span class="en">Every photograph on this site is licensed from Pexels and used under the Pexels License. Photographer and source are listed for each piece.</span><span class="ar" dir="rtl">كل صورة على هذا الموقع مرخّصة من Pexels وتُستخدم بموجب ترخيص Pexels. اسم المصور والمصدر مذكوران لكل قطعة.</span></p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="table-scroll">
      <table class="size-table credits-table">
        <thead><tr>
          <th><span class="en">Piece</span><span class="ar" dir="rtl">القطعة</span></th>
          <th><span class="en">Photographer</span><span class="ar" dir="rtl">المصور</span></th>
          <th><span class="en">Source</span><span class="ar" dir="rtl">المصدر</span></th>
        </tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="form-note" style="margin-top:22px"><span class="en">Pexels License: free to use, no attribution required — credited here anyway. Images are cropped to a 4:5 frame for the product cards.</span><span class="ar" dir="rtl">ترخيص Pexels: الاستخدام مجاني دون إلزام بالإشارة — ونذكرها هنا على أي حال. الصور مقصوصة إلى 4:5 لكروت المنتجات.</span></p>
  </div>
</section>
"""
    page("/credits", "Photo credits — LAMIA ATELIER", "Photographer and source for every photograph used on LAMIA ATELIER.", body)

# -*- coding: utf-8 -*-
"""Catalogue content for LAMIA ATELIER (fictional brand)."""

BRAND = {
    "name": "LAMIA ATELIER",
    "name_ar": "لمياء أتيليه",
    "tagline_en": "Dresses for the occasions of a life",
    "tagline_ar": "فساتين لكل مناسبة في حياتك",
    "city_en": "Cairo",
    "city_ar": "القاهرة",
    "est": "2014",
    "email": "studio@lamia-atelier.com",
    "phone": "+20 2 2735 4400",
    "address_en": "14 Sharia El Nil, Zamalek, Cairo",
    "address_ar": "14 شارع النيل، الزمالك، القاهرة",
}

CATEGORIES = [
    # slug, en, ar, blurb_en, blurb_ar
    ("evening", "Evening & Soirée", "سواريه وسهرة",
     "Floor-sweeping silk, satin and taffeta for the nights that matter.",
     "حرير وساتان وتافتا طويل لأهم الليالي."),
    ("bridal", "Bridal", "زفاف",
     "Made-to-order gowns, fitted over three appointments in the atelier.",
     "فساتين تُصنع حسب المقاس، بثلاث قياسات في الأتيليه."),
    ("cocktail", "Cocktail", "كوكتيل",
     "Shorter hems, stronger lines, from mini to tea length.",
     "أطوال أقصر وخطوط أقوى، من الميني إلى تحت الركبة."),
    ("engagement", "Engagement", "خطوبة",
     "Pearl, lace and champagne for the first of the celebrations.",
     "لؤلؤ ودانتيل وشامبانيا لأول الاحتفالات."),
    ("day", "Day & Occasion", "نهاري ومناسبات",
     "Cotton, linen and chiffon for daylight and long lunches.",
     "قطن وكتان وشيفون لضوء النهار والغداءات الطويلة."),
    ("work", "Tailoring & Work", "تايلور وعمل",
     "Wool crepe and clean shoulders, cut to move through a working day.",
     "كريب صوف وأكتاف نظيفة، مصممة ليوم عمل كامل."),
    ("modest", "Modest & Kaftan", "محجبات وقفطان",
     "Full coverage, floor length, with the same hand finishing.",
     "تغطية كاملة وطول أرضي بنفس التشطيب اليدوي."),
    ("bridesmaid", "Bridesmaids", "وصيفات",
     "One silhouette, many shades, ordered together for a party.",
     "قصّة واحدة بدرجات متعددة، تُطلب معًا للطرف."),
]

# slug, name_en, name_ar, cat, colour_en, colour_ar, hex, fabric_en, fabric_ar,
# silhouette_en, silhouette_ar, length_en, length_ar, price, badge,
# desc_en, desc_ar, img_prompt
P = [
    ("amira-gown", "Amira", "أميرة", "evening", "Emerald", "زمردي", "#1d4a3a",
     "Duchess satin", "ساتان دوقة", "Cowl-neck column", "عمودي برقبة كوول",
     "Floor length", "طويل حتى الأرض", 640, "signature",
     "A single drape of satin from shoulder to hem, cut on the bias so it moves with the body rather than around it.",
     "قطعة واحدة من الساتان من الكتف إلى الحاشية، مقصوصة بشكل مائل تتحرك مع الجسم لا حوله.",
     "emerald green duchess satin floor-length column gown with a draped cowl neckline and a subtle train, minimal jewellery"),

    ("layla-gown", "Layla", "ليلى", "evening", "Black", "أسود", "#151515",
     "Stretch velvet", "قطيفة مطاطية", "Off-shoulder with slit", "مكشوف الكتف بفتحة",
     "Floor length", "طويل حتى الأرض", 720, "new",
     "Velvet holds light the way few fabrics do. Here it is pulled off the shoulder, with a slit that starts high on the thigh.",
     "القطيفة تحتفظ بالضوء كما لا تفعل كثير من الأقمشة. هنا منسدلة عن الكتف بفتحة تبدأ عاليًا على الفخذ.",
     "black stretch velvet floor-length gown, off-shoulder neckline, high thigh slit, long fitted sleeves, model standing"),

    ("qamar-gown", "Qamar", "قمر", "evening", "Champagne", "شامبانيا", "#d8c3a0",
     "Hand-sewn sequin", "سيكوين مخيط يدويًا", "Scoop-back sheath", "ضيق بظهر مفتوح",
     "Floor length", "طويل حتى الأرض", 880, "bestseller",
     "Sequins are placed by hand in overlapping rows, denser at the hem so the light gathers as you walk.",
     "السيكوين يُثبّت يدويًا في صفوف متراكبة، أكثر كثافة عند الحاشية ليتجمع الضوء مع كل خطوة.",
     "champagne gold hand-sequinned floor-length sheath gown with a deep scoop back, soft sheen, elegant evening styling"),

    ("salma-gown", "Salma", "سلمى", "evening", "Burgundy", "نبيتي", "#5c1f2b",
     "Silk crepe", "كريب حرير", "Mermaid with draped hip", "حورية بخصر ملفوف",
     "Floor length", "طويل حتى الأرض", 960, None,
     "The mermaid line is softened by a hip drape, so the silhouette reads long rather than tight.",
     "خط الحورية يلين بلفّة على الخصر، فيبدو القوام طويلًا لا ضيقًا.",
     "burgundy silk crepe mermaid gown with a draped hip detail and a small sweep train, deep rich colour, studio light"),

    ("farida-gown", "Farida", "فريدة", "evening", "Midnight blue", "أزرق ليلي", "#1b2440",
     "Wool-silk crepe", "كريب صوف وحرير", "High-neck long sleeve", "رقبة عالية وأكمام طويلة",
     "Floor length", "طويل حتى الأرض", 690, None,
     "A high neck, a long sleeve, no decoration: the whole dress rests on the cut of the shoulder.",
     "رقبة عالية وكم طويل بلا زخرفة: الفستان كله يعتمد على قصّة الكتف.",
     "midnight blue wool-silk crepe floor-length gown, high neck, long fitted sleeves, clean minimal cut, model standing straight"),

    ("nour-gown", "Nour", "نور", "evening", "Ivory", "عاجي", "#efe6d6",
     "Silk faille with pearl work", "فاي حريري بأعمال لؤلؤ", "A-line with pearl bodice", "A-line بصدر لؤلؤي",
     "Floor length", "طويل حتى الأرض", 1150, "limited",
     "Freshwater pearls are set along the bodice seams, sparse at the waist and close together at the neckline.",
     "لؤلؤ طبيعي مثبت على خطوط الصدر، متباعد عند الخصر ومتقارب عند الفتحة.",
     "ivory silk faille A-line evening gown with hand-set freshwater pearl embellishment across the bodice, soft ivory studio backdrop"),

    ("dalia-gown", "Dalia", "داليا", "evening", "Terracotta", "طيني", "#a8543c",
     "Pleated chiffon", "شيفون مطوي", "One-shoulder", "كتف واحد",
     "Floor length", "طويل حتى الأرض", 560, "new",
     "Sunray pleats from the waist give the skirt its weight and its movement at the same time.",
     "طيّات شمسية من الخصر تمنح التنورة ثقلها وحركتها في الوقت نفسه.",
     "terracotta pleated chiffon floor-length gown with a single shoulder strap and flowing sunray pleated skirt, warm tones"),

    ("yasmin-gown", "Yasmin", "ياسمين", "evening", "Deep plum", "برقوقي غامق", "#3d2036",
     "Silk taffeta", "تافتا حرير", "Structured ball gown", "بالون منسّق",
     "Floor length", "طويل حتى الأرض", 1240, None,
     "Taffeta keeps its own shape, so the skirt stands away from the body and the bodice stays knife-sharp.",
     "التافتا تحتفظ بشكلها، فتبتعد التنورة عن الجسم ويبقى الصدر حادًا ونظيفًا.",
     "deep plum silk taffeta ball gown with a full structured skirt, fitted bodice and narrow waist, dramatic studio lighting"),

    ("hana-gown", "Hana", "هنا", "evening", "Black", "أسود", "#101010",
     "Crepe with silk lining", "كريب ببطانة حرير", "Backless halter", "هالتر بظهر مكشوف",
     "Floor length", "طويل حتى الأرض", 610, None,
     "The back is cut to the waist in one clean curve; everything else is quiet.",
     "الظهر مقصوص حتى الخصر بمنحنى واحد نظيف؛ وما عدا ذلك هادئ تمامًا.",
     "black crepe floor-length halter gown with a completely open back, simple front, model turned three-quarters away"),

    ("zeina-gown", "Zeina", "زينة", "evening", "Gold", "ذهبي", "#c8a35b",
     "Silk lamé", "لاميه حرير", "Bias-cut slip", "مائل بسيط",
     "Floor length", "طويل حتى الأرض", 780, "bestseller",
     "Bias-cut lamé is unforgiving and worth it: it follows every line and catches light with the smallest movement.",
     "اللاميه المقصوص مائلًا لا يغفر الأخطاء ويستحق ذلك: يتبع كل خط ويلمع مع أقل حركة.",
     "gold silk lamé bias-cut floor-length slip gown, liquid metallic drape, thin straps, warm studio light, elegant"),

    # ---- BRIDAL ----
    ("aida-gown", "Aida", "عايدة", "bridal", "Ivory", "عاجي", "#f2ebdd",
     "Silk mikado", "ميكادو حرير", "Ball gown with pockets", "بالون بجيوب",
     "Floor length", "طويل حتى الأرض", 2400, "signature",
     "Mikado holds a sculpted skirt without a single crinoline, and the pockets are real, deep enough for a phone.",
     "الميكادو يحمل تنورة منحوتة دون أي إطار، والجيوب حقيقية وبعمق يكفي للهاتف.",
     "ivory silk mikado bridal ball gown with a sculpted full skirt, structured bodice and hidden pockets, bridal studio, soft light"),

    ("malak-gown", "Malak", "ملك", "bridal", "Ivory", "عاجي", "#f4eee2",
     "Stretch crepe", "كريب مطاطي", "Column with detachable train", "عمودي بذيل منفصل",
     "Floor length", "طويل حتى الأرض", 1980, "new",
     "A clean crepe column for the ceremony, with a tulle train that ties on for the aisle and lifts off for the party.",
     "عمود كريب نظيف للعقد، مع ذيل تول يُربط للممر ويُنزع للحفلة.",
     "ivory stretch crepe bridal column gown with a long detachable tulle train, minimal and modern, soft daylight studio"),

    ("jana-gown", "Jana", "جانا", "bridal", "Ivory", "عاجي", "#f6f0e4",
     "Tulle with beaded bodice", "تول بصدر مطرز", "A-line", "A-line",
     "Floor length", "طويل حتى الأرض", 2750, "limited",
     "The bodice carries around nine hundred hours of beadwork; the tulle skirt is left plain so the light stays on it.",
     "الصدر يحمل نحو تسعمائة ساعة من التطريز بالخرز؛ تنورة التول متروكة بسيطة ليبقى الضوء عليها.",
     "ivory tulle bridal A-line gown with a densely hand-beaded bodice and a plain full tulle skirt, cathedral light, ethereal"),

    ("reem-gown", "Reem", "ريم", "bridal", "Ivory", "عاجي", "#f1e9da",
     "Duchess satin", "ساتان دوقة", "Slip with cowl back", "بسيط بظهر كوول",
     "Floor length", "طويل حتى الأرض", 1450, None,
     "A satin slip with a cowl that falls to the small of the back, for a registry or a small garden wedding.",
     "ساتان بسيط بكوول ينسدل إلى أسفل الظهر، لعقد مدني أو فرح صغير في حديقة.",
     "ivory duchess satin bridal slip gown with a low draped cowl back, bias cut, simple and modern, warm neutral backdrop"),

    ("nesrine-gown", "Nesrine", "نسرين", "bridal", "Ivory", "عاجي", "#f3ecdf",
     "Chantilly lace", "دانتيل شانتيي", "Long-sleeve sheath", "ضيق بأكمام طويلة",
     "Floor length", "طويل حتى الأرض", 2150, None,
     "Chantilly lace over a nude lining, with an illusion back and a row of covered buttons down the spine.",
     "دانتيل شانتيي على بطانة لون البشرة، بظهر شفاف وصف من الأزرار المغطاة على طول الظهر.",
     "ivory chantilly lace bridal sheath gown with long sleeves, illusion back and covered buttons, delicate, soft window light"),

    ("habiba-gown", "Habiba", "حبيبة", "bridal", "Ivory", "عاجي", "#f5efe3",
     "Silk chiffon", "شيفون حرير", "Grecian with cape", "إغريقي بعباءة",
     "Floor length", "طويل حتى الأرض", 1690, "new",
     "Hand-pleated chiffon falls from one shoulder; a chiffon cape attaches at the collarbone for the ceremony.",
     "شيفون مطوي يدويًا ينسدل من كتف واحد؛ وعباءة شيفون تُثبّت عند الترقوة للعقد.",
     "ivory silk chiffon grecian bridal gown with hand pleating from one shoulder and a matching chiffon cape, soft drape, warm light"),

    ("bushra-gown", "Bushra", "بشرى", "bridal", "Ivory", "عاجي", "#f7f1e6",
     "Silk satin", "ساتان حرير", "Square-neck ball gown", "بالون برقبة مربعة",
     "Floor length", "طويل حتى الأرض", 2290, None,
     "A square neck and a wide satin bow at the back waist, tied by hand on the day.",
     "رقبة مربعة وفيونكة ساتان عريضة عند الخصر الخلفي، تُربط يدويًا في اليوم.",
     "ivory silk satin bridal ball gown with a square neckline, full skirt and a wide bow at the back waist, classic bridal studio"),

    ("lubna-gown", "Lubna", "لبنى", "bridal", "Ivory", "عاجي", "#f2ece0",
     "Crepe with cathedral veil", "كريب بطرحة كاتدرائية", "Minimal column", "عمودي بسيط",
     "Floor length", "طويل حتى الأرض", 1320, None,
     "Nothing but a seam at the waist and a veil long enough to reach the end of the aisle.",
     "لا شيء سوى خط عند الخصر وطرحة طويلة تصل إلى نهاية الممر.",
     "ivory crepe minimal bridal column gown with a long cathedral length tulle veil, plain and elegant, standing in a stone archway"),

    # ---- COCKTAIL ----
    ("rania-dress", "Rania", "رانيا", "cocktail", "Black", "أسود", "#141414",
     "Feather-trimmed crepe", "كريب بحواف ريش", "Mini with feathered hem", "ميني بحاشية ريش",
     "Mini", "ميني", 420, "new",
     "Ostrich feather trim at the hem, kept short and dense so it swings rather than floats.",
     "حواف ريش نعام عند الحاشية، قصيرة وكثيفة لتتأرجح لا لتطفو.",
     "black crepe cocktail mini dress with dense ostrich feather trim at the hem, long sleeves, party styling, studio light"),

    ("mai-dress", "Mai", "مي", "cocktail", "Rose", "وردي", "#c98f92",
     "Duchess satin", "ساتان دوقة", "Cowl midi", "كوول ميدي",
     "Midi", "ميدي", 340, "bestseller",
     "A satin cowl at the neck and a hem that stops just below the calf, which is where midi works best.",
     "كوول ساتان عند الرقبة وحاشية تتوقف تحت السمانة قليلًا، وهو أفضل طول للميدي.",
     "dusty rose duchess satin cocktail midi dress with a draped cowl neckline, soft sheen, minimal styling"),

    ("dina-dress", "Dina", "دينا", "cocktail", "Emerald", "زمردي", "#1c4636",
     "Velvet", "قطيفة", "Square-neck midi", "مربعة الرقبة ميدي",
     "Midi", "ميدي", 380, None,
     "Velvet with a square neck and a fitted sleeve, cut close and worn plain.",
     "قطيفة برقبة مربعة وكم ضيق، مقصوصة قريبة وتُلبس بسيطة.",
     "emerald green velvet cocktail midi dress with a square neckline and fitted long sleeves, rich texture, studio backdrop"),

    ("talia-dress", "Talia", "تاليا", "cocktail", "Silver", "فضي", "#b9bcc2",
     "Liquid sequin", "سيكوين سائل", "Long-sleeve mini", "ميني بأكمام طويلة",
     "Mini", "ميني", 460, "new",
     "Sequin on a stretch base, so the sleeve can be long and narrow without pulling across the arm.",
     "سيكوين على قاعدة مطاطية، فالكم يمكن أن يكون طويلًا وضيقًا دون شد على الذراع.",
     "silver liquid sequin cocktail mini dress with long narrow sleeves and a high neck, reflective, evening studio light"),

    ("ghada-dress", "Ghada", "غادة", "cocktail", "Ivory", "عاجي", "#efe7d8",
     "Crepe with pearl straps", "كريب بحمالات لؤلؤ", "Straight midi", "مستقيم ميدي",
     "Midi", "ميدي", 390, None,
     "Two strands of pearls do the work of a necklace and a strap at once.",
     "خيطان من اللؤلؤ يقومان بعمل العقد والحمالة في وقت واحد.",
     "ivory crepe cocktail midi dress with two strands of pearl shoulder straps, straight neckline, clean minimal, warm light"),

    ("heba-dress", "Heba", "هبة", "cocktail", "Red", "أحمر", "#8e1f26",
     "Silk crepe", "كريب حرير", "One-shoulder drape", "كتف واحد بلفّة",
     "Mini", "ميني", 360, None,
     "A single shoulder with a drape that crosses the body once and is caught at the hip.",
     "كتف واحد بلفّة تعبر الجسم مرة واحدة وتُثبّت عند الخصر.",
     "deep red silk crepe cocktail mini dress with a single shoulder and diagonal drape, bold colour, studio lighting"),

    ("lamis-dress", "Lamis", "لميس", "cocktail", "Navy", "كحلي", "#1c2333",
     "Wool-silk with satin lapel", "صوف حرير بياقة ساتان", "Tuxedo mini", "ميني تاكسيدو",
     "Mini", "ميني", 410, None,
     "A tuxedo jacket that became a dress: satin lapels, one button, nothing underneath but a slip.",
     "جاكيت تاكسيدو صار فستانًا: ياقة ساتان، زر واحد، وتحته ساتان بسيط فقط.",
     "navy wool-silk tuxedo mini dress with satin lapels and a single button closure, sharp tailoring, studio backdrop"),

    ("injy-dress", "Injy", "إنجي", "cocktail", "Blush", "وردي فاتح", "#e2c3bd",
     "Tulle with corset", "تول بكورساج", "Tea length", "تحت الركبة",
     "Tea length", "تحت الركبة", 480, "limited",
     "A boned corset under layered tulle, tea length so it can be worn to a garden party and again to a wedding.",
     "كورساج مقوّى تحت طبقات تول، بطول تحت الركبة ليُلبس في حفلة حديقة ثم في فرح.",
     "blush pink tulle tea-length dress with a boned corset bodice and layered skirt, romantic, soft daylight"),

    # ---- ENGAGEMENT ----
    ("yara-gown", "Yara", "يارا", "engagement", "Ivory", "عاجي", "#f0e8d9",
     "Pearl-embellished crepe", "كريب باللؤلؤ", "A-line midi", "A-line ميدي",
     "Midi", "ميدي", 720, "new",
     "Pearls scattered from the shoulder down one side, spaced by hand so they thin out towards the hem.",
     "لؤلؤ متناثر من الكتف على جانب واحد، متباعد يدويًا ليقلّ باتجاه الحاشية.",
     "ivory crepe engagement midi dress with scattered pearl embellishment down one side from the shoulder, elegant, soft light"),

    ("kenza-gown", "Kenza", "كنزة", "engagement", "Rose gold", "ذهبي وردي", "#c99a7e",
     "Sequin on tulle", "سيكوين على تول", "Fitted gown", "ضيق",
     "Floor length", "طويل حتى الأرض", 840, None,
     "Rose gold sequin on a fine tulle base, lined in a warm nude so the shine reads soft rather than metallic.",
     "سيكوين ذهبي وردي على تول رقيق، ببطانة بلون بشرة دافئ لتبدو اللمعة ناعمة لا معدنية.",
     "rose gold sequin floor-length engagement gown on fine tulle, warm nude lining, fitted silhouette, glowing light"),

    ("fayrouz-dress", "Fayrouz", "فيروز", "engagement", "White", "أبيض", "#f7f3ea",
     "Corded lace", "دانتيل مخيط", "Midi with puff sleeves", "ميدي بأكمام منتفخة",
     "Midi", "ميدي", 560, None,
     "Corded lace with a puff sleeve that is gathered small at the shoulder, not at the wrist.",
     "دانتيل مخيط بكم منتفخ مجمّع قليلًا عند الكتف لا عند الرسغ.",
     "white corded lace engagement midi dress with soft puff sleeves and a fitted waist, delicate, natural light"),

    ("nagwa-gown", "Nagwa", "نجوى", "engagement", "Champagne", "شامبانيا", "#dcc6a4",
     "Satin with cape sleeves", "ساتان بأكمام عباءة", "Column with cape", "عمودي بعباءة",
     "Floor length", "طويل حتى الأرض", 690, None,
     "Cape sleeves fall from the shoulder to the floor in one line, open at the side so the arms are free.",
     "أكمام عباءة تنسدل من الكتف إلى الأرض في خط واحد، مفتوحة من الجانب لتبقى الذراعان حرّتين.",
     "champagne satin floor-length engagement gown with floor-length cape sleeves, column silhouette, elegant, warm studio light"),

    ("bosaina-gown", "Bosaina", "بوسي", "engagement", "Pearl white", "أبيض لؤلؤي", "#f5f1e6",
     "Silk column with crystal belt", "عمود حرير بحزام كريستال", "Column", "عمودي",
     "Floor length", "طويل حتى الأرض", 760, None,
     "One seam, one belt of hand-set crystals, nothing else: the dress is a line.",
     "خط واحد وحزام من الكريستال المثبت يدويًا، لا شيء آخر: الفستان خط.",
     "pearl white silk column engagement gown with a narrow hand-set crystal belt at the waist, minimal, luminous"),

    # ---- DAY ----
    ("abeer-dress", "Abeer", "عبير", "day", "Sage", "سيج", "#9aa48a",
     "Washed linen", "كتان مغسول", "Midi sundress", "ميدي صيفي",
     "Midi", "ميدي", 180, "new",
     "Heavy washed linen that creases honestly, with a smocked back so it fits without a zip.",
     "كتان مغسول ثقيل يتجعد بصدق، بظهر مطاطي يناسب دون سحاب.",
     "sage green washed linen midi sundress with thin straps and a smocked back, soft natural light, garden setting"),

    ("camelia-dress", "Camelia", "كاميليا", "day", "Floral", "مطبوع زهري", "#c9b7a4",
     "Chiffon print", "شيفون مطبوع", "Tiered midi", "ميدي بطبقات",
     "Midi", "ميدي", 210, None,
     "The print is drawn in-house and printed on chiffon in three colourways; this is the sand one.",
     "الطبعة مرسومة داخل الأتيليه ومطبوعة على الشيفون بثلاث درجات لونية؛ هذه درجة الرمل.",
     "floral print chiffon tiered midi day dress with a V neckline and short sleeves, soft movement, daylight garden"),

    ("douaa-dress", "Douaa", "دعاء", "day", "White", "أبيض", "#f4f2ec",
     "Cotton poplin", "بوبلين قطن", "Shirt dress", "قميص",
     "Midi", "ميدي", 195, None,
     "Poplin with a collar that holds and a belt that is stitched in place, so it never goes missing.",
     "بوبلين بياقة تحتفظ بشكلها وحزام مثبت بالخياطة حتى لا يضيع أبدًا.",
     "white cotton poplin shirt dress with a collar, belted waist and midi length, crisp, bright natural light"),

    ("ehsan-dress", "Ehsan", "إحسان", "day", "Terracotta", "طيني", "#a9583f",
     "Cotton voile", "فوال قطن", "Tiered maxi", "ماكسي بطبقات",
     "Maxi", "ماكسي", 240, None,
     "Voile holds air, so a full tiered skirt stays light in heat.",
     "الفوال يحتفظ بالهواء، فتبقى التنورة الكاملة خفيفة في الحر.",
     "terracotta cotton voile tiered maxi day dress with long sleeves and a high neck, warm sunlight, desert edge"),

    ("ghazal-dress", "Ghazal", "غزال", "day", "Blue stripe", "خطوط زرقاء", "#b9c6cf",
     "Cotton poplin", "بوبلين قطن", "A-line midi", "A-line ميدي",
     "Midi", "ميدي", 185, None,
     "Wide-set stripes cut on the cross so they run around the body instead of down it.",
     "خطوط عريضة مقصوصة بالعرض لتلتف حول الجسم لا تنزل عليه.",
     "blue and white striped cotton poplin A-line midi dress with a square neck, crisp summer look, bright daylight"),

    ("iman-dress", "Iman", "إيمان", "day", "Espresso", "بني قهوة", "#4b3a2f",
     "Jersey crepe", "كريب جيرسي", "Wrap dress", "لف",
     "Midi", "ميدي", 205, "bestseller",
     "A true wrap, tied at the side, in a jersey heavy enough to hang straight.",
     "لف حقيقي يُربط على الجانب، من جيرسي ثقيل بما يكفي لينسدل مستقيمًا.",
     "espresso brown jersey crepe wrap midi dress with a tie waist and V neckline, simple elegant, soft indoor light"),

    ("jumana-dress", "Jumana", "جمانة", "day", "Ivory", "عاجي", "#f0ebdf",
     "Broderie anglaise", "برودري إنجليزي", "Midi with puff sleeve", "ميدي بأكمام منتفخة",
     "Midi", "ميدي", 230, None,
     "Cotton broderie with a scalloped hem, unlined at the sleeve so the eyelet shows against skin.",
     "قطن برودري بحاشية مسننة، غير مبطن عند الكم ليظهر الثقب على الجلد.",
     "ivory cotton broderie anglaise midi dress with puff sleeves and a scalloped hem, fresh, soft daylight"),

    # ---- WORK ----
    ("karima-dress", "Karima", "كريمة", "work", "Charcoal", "فحمي", "#3a3a3c",
     "Wool crepe", "كريب صوف", "Blazer dress", "فستان بليزر",
     "Midi", "ميدي", 320, "signature",
     "Cut like a double-breasted jacket and closed like a dress, with a lining that lets it sit over a shirt.",
     "مقصوص كجاكيت مزدوج الصدر ويُغلق كفستان، ببطانة تسمح بلبسه فوق قميص.",
     "charcoal wool crepe double-breasted blazer dress, midi length, sharp shoulders, minimal office styling, studio light"),

    ("maha-dress", "Maha", "مها", "work", "Navy pinstripe", "كحلي بخطوط رفيعة", "#232c3d",
     "Wool pinstripe", "صوف بخطوط رفيعة", "Belted midi", "ميدي بحزام",
     "Midi", "ميدي", 290, None,
     "Pinstripe wool with a self belt and a hem that clears the knee by a hand's width.",
     "صوف بخطوط رفيعة بحزام من نفس القماش وحاشية تعلو الركبة بعرض كف.",
     "navy pinstripe wool midi dress with a self belt and long sleeves, tailored office look, clean studio light"),

    ("nadia-dress", "Nadia", "نادية", "work", "Black", "أسود", "#161616",
     "Stretch crepe", "كريب مطاطي", "Sheath with cap sleeve", "ضيق بكم قصير",
     "Midi", "ميدي", 270, "bestseller",
     "The dress that survives a full day: stretch crepe, cap sleeve, no creases at the hip.",
     "الفستان الذي يتحمل يومًا كاملًا: كريب مطاطي وكم قصير بلا تجاعيد عند الخصر.",
     "black stretch crepe sheath dress with cap sleeves and a round neckline, midi length, professional, neutral studio"),

    ("ola-dress", "Ola", "علا", "work", "Camel", "جمالي", "#b08a5f",
     "Wool crepe", "كريب صوف", "Wrap midi", "لف ميدي",
     "Midi", "ميدي", 310, None,
     "Camel wool crepe, wrapped and belted, with a collar that stays open at the throat.",
     "كريب صوف بلون الجمل، ملفوف بحزام، بياقة تبقى مفتوحة عند الحلق.",
     "camel wool crepe wrap midi dress with a belted waist and open collar, warm neutral tone, soft studio light"),

    ("perihan-dress", "Perihan", "بريهان", "work", "Stone", "حجري", "#a9a49a",
     "Wool-silk", "صوف حرير", "Asymmetric midi", "ميدي غير متماثل",
     "Midi", "ميدي", 300, "new",
     "One side falls a hand lower than the other; the only decoration is the seam that does it.",
     "جانب ينسدل بعرض كف أقل من الآخر؛ والزخرفة الوحيدة هي الخط الذي يصنع ذلك.",
     "stone grey wool-silk midi dress with an asymmetric hem and a clean high neckline, architectural, studio light"),

    ("sabah-dress", "Sabah", "صباح", "work", "Ivory", "عاجي", "#efe9dc",
     "Crepe with long vest", "كريب بفيست طويل", "Column with vest", "عمودي بفيست",
     "Midi", "ميدي", 330, None,
     "A crepe column with a matching long vest that can be worn open, belted, or left at home.",
     "عمود كريب مع فيست طويل مطابق يُلبس مفتوحًا أو بحزام أو يُترك في البيت.",
     "ivory crepe column midi dress with a matching long sleeveless vest worn open, minimal modern workwear, soft light"),

    # ---- MODEST ----
    ("tahani-kaftan", "Tahani", "تهاني", "modest", "Dusty rose", "وردي باهت", "#c4a19b",
     "Silk-blend kaftan", "قفطان مخلوط حرير", "Kaftan with gold trim", "قفطان بحاشية ذهبية",
     "Floor length", "طويل حتى الأرض", 420, "bestseller",
     "A wide kaftan in silk blend with hand-stitched gold trim at the neck and cuff.",
     "قفطان واسع من مخلوط الحرير بحاشية ذهبية مخيطة يدويًا عند الرقبة والرسغ.",
     "dusty rose silk-blend kaftan gown with hand-stitched gold trim at neckline and cuffs, floor length, elegant modest styling"),

    ("sawsan-abaya", "Sawsan", "سوسن", "modest", "Black", "أسود", "#131313",
     "Crepe", "كريب", "Abaya-cut gown", "قصة عباية",
     "Floor length", "طويل حتى الأرض", 360, None,
     "An abaya cut as a gown: open front, internal ties, sleeves wide enough to fall back when you raise a hand.",
     "عباية بقصّة فستان: أمام مفتوح وربطات داخلية وأكمام واسعة تنسدل عند رفع اليد.",
     "black crepe abaya-cut modest gown, open front with internal ties, wide sleeves, floor length, soft studio light"),

    ("wafaa-gown", "Wafaa", "وفاء", "modest", "Olive", "زيتي", "#5c5f42",
     "Satin", "ساتان", "Long-sleeve modest gown", "فستان محتشم بأكمام طويلة",
     "Floor length", "طويل حتى الأرض", 480, "new",
     "Satin with a full sleeve and a high back, gathered once at the waist so it does not read as a column.",
     "ساتان بكم كامل وظهر عالٍ، مجمّع مرة عند الخصر حتى لا يبدو عمودًا.",
     "olive green satin modest evening gown with long full sleeves, high neckline and gathered waist, floor length, warm light"),

    ("zahra-kaftan", "Zahra", "زهرة", "modest", "Ivory", "عاجي", "#efe6d3",
     "Embroidered organza", "أورجانزا مطرزة", "Embroidered kaftan", "قفطان مطرز",
     "Floor length", "طويل حتى الأرض", 560, "limited",
     "Organza embroidered in tone-on-tone thread, worn over a full lining so the pattern reads at a distance.",
     "أورجانزا مطرزة بخيط من نفس اللون، تُلبس فوق بطانة كاملة ليظهر النقش من بعيد.",
     "ivory embroidered organza kaftan gown with tone-on-tone thread work and full lining, floor length, bridal-adjacent, soft light"),

    ("amal-gown", "Amal", "أمل", "modest", "Navy", "كحلي", "#1f2a3d",
     "Crepe with pleated sleeve", "كريب بكم مطوي", "A-line modest", "A-line محتشم",
     "Floor length", "طويل حتى الأرض", 390, None,
     "A-line crepe with a pleated sleeve that gives width at the wrist without volume at the shoulder.",
     "كريب A-line بكم مطوي يمنح اتساعًا عند الرسغ دون حجم عند الكتف.",
     "navy crepe modest A-line gown with pleated long sleeves and a high neckline, floor length, elegant, studio light"),

    ("buthaina-dress", "Buthaina", "بثينة", "modest", "Terracotta", "طيني", "#a65b43",
     "Linen blend", "مخلوط كتان", "Belted modest maxi", "ماكسي محتشم بحزام",
     "Maxi", "ماكسي", 340, None,
     "Linen blend with a wide belt and a skirt cut full enough to sit easily.",
     "مخلوط كتان بحزام عريض وتنورة كاملة بما يكفي للجلوس بأريحية.",
     "terracotta linen-blend modest maxi dress with a wide belt, long sleeves and high neck, floor length, warm daylight"),

    ("safiya-set", "Safiya", "صفية", "modest", "Cream", "كريمي", "#eae1cd",
     "Jacquard two-piece", "قطعتان جاكار", "Two-piece with overlay", "قطعتان بطبقة فوق",
     "Floor length", "طويل حتى الأرض", 450, None,
     "A jacquard column with a long overlay that ties at the waist, worn together or as two pieces.",
     "عمود جاكار مع طبقة طويلة تُربط عند الخصر، تُلبس معًا أو كقطعتين.",
     "cream jacquard modest two-piece gown with a long overlay tied at the waist, floor length, textured fabric, soft light"),

    # ---- BRIDESMAID ----
    ("samira-dress", "Samira", "سميرة", "bridesmaid", "Sage", "سيج", "#9fae96",
     "Satin", "ساتان", "Bridesmaid midi", "ميدي وصيفات",
     "Midi", "ميدي", 240, "bestseller",
     "The bridesmaid dress that gets worn again: satin, a soft V, and a hem that clears the ankle.",
     "فستان الوصيفات الذي يُلبس مرة أخرى: ساتان وفتحة V ناعمة وحاشية تعلو الكاحل.",
     "sage green satin bridesmaid midi dress with a soft V neckline and bias cut skirt, group styling, soft daylight"),

    ("nesma-gown", "Nesma", "نسمة", "bridesmaid", "Dusty blue", "أزرق باهت", "#9aa9b8",
     "Chiffon", "شيفون", "Bridesmaid floor gown", "طويل للوصيفات",
     "Floor length", "طويل حتى الأرض", 260, None,
     "Chiffon over satin, gathered at the shoulder, in the dusty blue the whole party ordered.",
     "شيفون فوق ساتان، مجمّع عند الكتف، بالأزرق الباهت الذي طلبته الطرف كلها.",
     "dusty blue chiffon floor-length bridesmaid gown with a gathered shoulder and soft flowing skirt, romantic, daylight"),

    ("rana-dress", "Rana", "رنا", "bridesmaid", "Blush", "وردي فاتح", "#e0c2bd",
     "Satin slip", "ساتان بسيط", "Slip bridesmaid dress", "فستان وصيفات بسيط",
     "Midi", "ميدي", 230, None,
     "A bias satin slip with adjustable straps, cut to the same length in every size.",
     "ساتان مائل بحمالات قابلة للتعديل، بنفس الطول في كل المقاسات.",
     "blush pink satin bias-cut slip bridesmaid dress with adjustable straps, midi length, soft sheen, warm light"),

    ("tala-gown", "Tala", "تالا", "bridesmaid", "Champagne", "شامبانيا", "#dcc9a9",
     "Pleated chiffon", "شيفون مطوي", "Pleated bridesmaid gown", "طويل مطوي للوصيفات",
     "Floor length", "طويل حتى الأرض", 250, "new",
     "Knife pleats from the waist, sewn down so they hold through a long night.",
     "طيّات سكينية من الخصر، مثبتة بالخياطة لتصمد خلال ليلة طويلة.",
     "champagne pleated chiffon floor-length bridesmaid gown with knife pleats from the waist, elegant, warm light"),

    ("mira-gown", "Mira", "ميرا", "bridesmaid", "Lilac", "ليلكي", "#b7a8c4",
     "Chiffon wrap", "شيفون ملفوف", "Wrap gown", "فستان ملفوف",
     "Floor length", "طويل حتى الأرض", 245, None,
     "A true wrap in chiffon, so one size covers two and the tie sits where the wearer wants it.",
     "لف حقيقي من الشيفون، فمقاس واحد يكفي اثنين والربطة تجلس حيث تريد من تلبسه.",
     "lilac chiffon floor-length wrap bridesmaid gown with a tie waist and soft flutter sleeve, romantic, daylight"),
]

# 12 featured products get a second photograph (different angle / detail)
SECOND_SHOT = {
    "amira-gown": "close-up detail of the draped emerald satin cowl neckline and shoulder seam, fabric texture, no face",
    "layla-gown": "detail of the black velvet off-shoulder neckline and sleeve, soft light on the pile of the velvet",
    "qamar-gown": "close-up of hand-sewn champagne sequins in overlapping rows, light catching the surface",
    "aida-gown": "detail of the ivory silk mikado bodice seams and hidden pocket, crisp fabric",
    "jana-gown": "macro detail of the hand-beaded bridal bodice, pearl and crystal beadwork",
    "zeina-gown": "detail of gold silk lamé bias drape falling across the hip, liquid metallic texture",
    "karima-dress": "detail of the charcoal wool crepe blazer lapel and double-breasted buttons",
    "tahani-kaftan": "detail of hand-stitched gold trim at the neckline of a dusty rose silk kaftan",
    "nesrine-gown": "macro detail of ivory chantilly lace sleeve and covered buttons",
    "dalia-gown": "detail of terracotta sunray pleated chiffon falling from the waist",
    "talia-dress": "detail of silver liquid sequin sleeve and high neck, reflective surface",
    "yara-gown": "detail of scattered freshwater pearls on ivory crepe, shoulder line",
}

EDITORIAL = [
    # slug, en title, ar title, prompt, aspect
    ("hero-courtyard", "The courtyard, at six", "الفناء، السادسة مساءً",
     "editorial fashion photograph, model in a long ivory silk gown walking through a sunlit stone courtyard in Cairo, long shadows, warm late afternoon light, film grain, wide cinematic composition, no text no logos", "16:9"),
    ("hero-dusk", "Dusk, on the terrace", "الغروب، على التراس",
     "editorial fashion photograph, model in a deep green satin gown standing on a terrace at dusk, city rooftops behind, soft blue hour light, cinematic, wide composition, no text no logos", "16:9"),
    ("atelier-hands", "Nine hundred hours", "تسعمائة ساعة",
     "close-up photograph of hands hand-sewing beads onto an ivory bodice on a wooden atelier table, thimble, thread, warm window light, documentary style, shallow depth of field, no text no logos", "4:5"),
    ("atelier-fabric", "Choosing the cloth", "اختيار القماش",
     "photograph of rolls of silk, satin and tulle in warm neutral tones stacked in a tailor's atelier, soft window light, texture detail, no text no logos", "4:5"),
    ("fitting", "The second fitting", "القياس الثاني",
     "photograph of a dressmaker pinning the hem of an ivory gown on a standing model in a bright atelier with a full-length mirror, documentary style, warm light, no text no logos", "4:5"),
    ("movement", "How it moves", "كيف تتحرك",
     "editorial photograph of a model in a flowing terracotta chiffon gown in motion, fabric caught mid-air, plain warm studio backdrop, motion blur at the hem, no text no logos", "4:5"),
    ("veil", "The veil", "الطرحة",
     "editorial photograph of an ivory cathedral-length tulle veil lifted and caught in the air, backlit, soft glow, minimal, no text no logos", "4:5"),
    ("detail-embroidery", "The last stitch", "آخر غرزة",
     "macro photograph of gold thread embroidery on ivory silk, needle and thread resting on the fabric, extremely close, warm light, no text no logos", "4:5"),
]


# ---- photo-driven overrides (colour, fabric and copy match the licensed photograph) ----
from photos import OVER as _OVER


def _apply_overrides():
    out = []
    for p in P:
        o = _OVER.get(p[0])
        if not o:
            out.append(p)
            continue
        (colour, colour_ar, hexv, fabric, fabric_ar, note_en, note_ar) = o
        q = list(p)
        q[4], q[5], q[6] = colour, colour_ar, hexv
        q[7], q[8] = fabric, fabric_ar
        q[15], q[16] = note_en, note_ar
        out.append(tuple(q))
    return out


P = _apply_overrides()

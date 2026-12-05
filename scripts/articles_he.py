"""Hebrew "Amazon to Israel" articles under /he/<slug>/.

Evergreen pages written for the questions Israelis actually type into Google
("משלוח חינם מאמזון לישראל", "מע"מ על קניות מאמזון", "מה כדאי לקנות באמזון",
"אמזון או עלי אקספרס"). Facts that change (shipping threshold, VAT exemption)
carry an "as of" date and tell the reader to confirm in the cart / with the
Tax Authority; update FACTS_AS_OF and the numbers together when they change.
"""
import json
import math

FACTS_AS_OF = "דצמבר 2026"
FREE_SHIP_MIN = 49   # USD, on items Amazon marks as eligible
VAT_EXEMPT_MAX = 75  # USD per order (personal import)
VAT_RATE = 18        # %
CUSTOMS_FROM = 500   # USD

CATEGORY_PICKS = [  # (category slug, heading)
    ("kitchen", "למטבח"),
    ("home", "לבית"),
    ("kids", "לילדים ולתינוקות"),
    ("travel", "לנסיעות"),
    ("pets", "לחיות המחמד"),
    ("gaming", "משחקים וגיימינג"),
    ("outdoors", "לטיולים ולספורט"),
    ("desk-setup", "לשולחן העבודה"),
]


def _score(p):
    return (p.get("rating") or 0) * math.log10((p.get("reviewCount") or 0) + 10)


ARTICLES = [
    {
        "slug": "free-shipping",
        "title": "משלוח חינם מאמזון לישראל: איך זה עובד ואיך לא לפספס",
        "h1": "משלוח חינם מאמזון לישראל",
        "metaTitle": "משלוח חינם מאמזון לישראל: מעל 49 דולר, איך בודקים",
        "metaDescription": "איך מקבלים משלוח חינם מאמזון לישראל: מעל 49 דולר על מוצרים מסומנים, איך בודקים בעגלה, כמה זמן לוקח ומה עושים כשחסר קצת לרף.",
        "lead": f"אמזון שולחת לישראל חינם הזמנות של {FREE_SHIP_MIN} דולר ומעלה, אבל רק על מוצרים שהיא מסמנת כזכאים. הנה איך לבדוק את זה לפני שמשלמים, ומה לעשות כשחסר קצת.",
        "sections": [
            ("מה התנאים", f"""
<p>נכון ל{FACTS_AS_OF}, אמזון ארה״ב מציעה משלוח חינם לישראל בהזמנה של <strong>{FREE_SHIP_MIN} דולר ומעלה</strong>, על מוצרים שזכאים להטבה. רק מוצרים מסומנים נספרים לרף. מוצר שנמכר ונשלח על ידי מוכר חיצוני בדרך כלל לא נספר, גם אם הוא מופיע באותה עגלה.</p>
<p>ההטבה הזו כבר הופסקה וחזרה יותר מפעם אחת, ולכן תמיד כדאי לבדוק בעגלה עצמה לפני התשלום.</p>"""),
            ("איך בודקים שמוצר זכאי", """
<ol>
<li>בעמוד המוצר, ליד המחיר, מופיעה עלות המשלוח לכתובת שלכם. ודאו שכתובת המשלוח (למעלה משמאל באמזון) היא כתובת בישראל.</li>
<li>חפשו את הכיתוב <strong>FREE delivery</strong> לישראל, או הודעה שההזמנה זכאית למשלוח חינם מעל הרף.</li>
<li>בדקו מי המוכר: <em>Ships from Amazon</em> ו-<em>Sold by Amazon</em> הם הסימן הכי טוב לזכאות.</li>
<li>בעגלה, לפני התשלום, ודאו שבשורת המשלוח כתוב 0 (FREE). אם לא, אחד המוצרים לא זכאי.</li>
</ol>"""),
            ("חסרים כמה דולרים לרף?", """
<p>זה קורה הרבה. במקום לשלם על משלוח, אפשר להוסיף מוצר קטן ושימושי שגם הוא זכאי. למשל דברים שממילא קונים: מטליות למטבח, ארגוניות, כבלים, צעצוע קטן או משחק קלפים.</p>
<p>באתר שלנו יש קטגוריה של <a href="/category/under-25/">מוצרים עד 25 דולר</a> ומדריך <a href="/guides/gifts-under-25/">מתנות עד 25 דולר</a>, שבדיוק מתאימים להשלמת סל.</p>"""),
            ("כמה זמן לוקח", """
<p>במשלוח הרגיל, הזמנה מאמזון מגיעה לישראל בדרך כלל תוך כשבועיים. התאריך המשוער מופיע בעמוד המוצר ובעגלה, לפי הכתובת שלכם. לקראת חגים כדאי להזמין מוקדם.</p>"""),
            ("ומה עם מע״מ?", f"""
<p>משלוח חינם לא אומר שאין מיסים. מעל {VAT_EXEMPT_MAX} דולר להזמנה משלמים מע״מ. אמזון בדרך כלל גובה אותו מראש בתשלום, בשורה "Import Fees Deposit". הפירוט המלא נמצא במדריך <a href="/he/vat-customs/">מע״מ ומכס על קניות מאמזון</a>.</p>"""),
        ],
        "faqs": [
            ("מה המינימום למשלוח חינם מאמזון לישראל?", f"נכון ל{FACTS_AS_OF}, {FREE_SHIP_MIN} דולר בהזמנה, על מוצרים שאמזון מסמנת כזכאים למשלוח חינם לישראל. כדאי לבדוק בעגלה לפני התשלום, כי התנאים משתנים מדי פעם."),
            ("למה בעגלה שלי יש דמי משלוח למרות שעברתי 49 דולר?", "כנראה שאחד המוצרים לא זכאי להטבה, בדרך כלל מוצר של מוכר חיצוני. מוצרים כאלה לא נספרים לרף ויכולים להוסיף דמי משלוח."),
            ("כמה זמן לוקח משלוח מאמזון לישראל?", "במשלוח הרגיל בדרך כלל כשבועיים. התאריך המדויק מופיע בעמוד המוצר ובעגלה לפי הכתובת שלכם."),
        ],
    },
    {
        "slug": "vat-customs",
        "title": "מע״מ ומכס על קניות מאמזון: כמה משלמים ומתי",
        "h1": "מע״מ ומכס על קניות מאמזון",
        "metaTitle": f"מע״מ על קניות מאמזון: הפטור עד {VAT_EXEMPT_MAX} דולר, מתי משלמים מכס",
        "metaDescription": f"כמה מס משלמים על הזמנה מאמזון לישראל: פטור ממע״מ עד {VAT_EXEMPT_MAX} דולר, {VAT_RATE}% מעל זה על כל ההזמנה, ומכס מעל {CUSTOMS_FROM} דולר. כולל דוגמאות.",
        "lead": f"הכלל הפשוט: עד {VAT_EXEMPT_MAX} דולר להזמנה אין מע״מ. מעל זה משלמים {VAT_RATE}% על כל הסכום. מעל {CUSTOMS_FROM} דולר עשוי להתווסף גם מכס. הנה איך זה עובד בפועל.",
        "sections": [
            ("הכללים, בקצרה", f"""
<ul>
<li><strong>עד {VAT_EXEMPT_MAX} דולר:</strong> פטור ממע״מ ביבוא אישי.</li>
<li><strong>מעל {VAT_EXEMPT_MAX} דולר:</strong> מע״מ של {VAT_RATE}% על <em>כל</em> ערך ההזמנה, לא רק על מה שמעל הרף.</li>
<li><strong>מעל {CUSTOMS_FROM} דולר:</strong> בנוסף למע״מ עשויים לחול מכס ומס קנייה, לפי סוג המוצר.</li>
</ul>
<p>נכון ל{FACTS_AS_OF}. ב-2026 הרף עלה לזמן קצר ל-150 דולר ואז חזר ל-{VAT_EXEMPT_MAX}. לכן לפני הזמנה גדולה כדאי לבדוק את המצב העדכני באתר רשות המסים.</p>"""),
            ("איך אמזון גובה את המס", """
<p>ברוב המקרים אמזון מחשבת את המיסים מראש ומוסיפה אותם לתשלום בשורה <strong>Import Fees Deposit</strong>. ככה לא מחכה לכם תשלום כשהחבילה מגיעה. אם בסוף נגבה פחות ממה ששילמתם, אמזון מחזירה את ההפרש.</p>"""),
            ("דוגמאות", f"""
<ul>
<li>הזמנה של 60 דולר: אין מע״מ. אם המוצרים זכאים, גם המשלוח חינם (מעל {FREE_SHIP_MIN} דולר).</li>
<li>הזמנה של 74 דולר: עדיין בפטור.</li>
<li>הזמנה של 90 דולר: מע״מ של {VAT_RATE}% על כל 90 הדולר, כלומר כ-16 דולר.</li>
</ul>
<p>מכאן הטיפ הכי שימושי: כשההזמנה קרובה ל-{VAT_EXEMPT_MAX} דולר, לפעמים עדיף לפצל אותה לשתי הזמנות בימים שונים. כדאי לבדוק את הכללים העדכניים לגבי פיצול לפני שעושים את זה.</p>"""),
            ("בין 49 ל-75 דולר: האזור המשתלם", f"""
<p>הזמנה בין {FREE_SHIP_MIN} ל-{VAT_EXEMPT_MAX} דולר, עם מוצרים זכאים, מקבלת גם משלוח חינם וגם פטור ממע״מ. זה הטווח שבו קנייה מאמזון הכי משתלמת. להשלמת סל אפשר להיעזר ב<a href="/category/under-25/">מוצרים עד 25 דולר</a>, וכל הפרטים על המשלוח נמצאים במדריך <a href="/he/free-shipping/">משלוח חינם מאמזון לישראל</a>.</p>"""),
        ],
        "faqs": [
            ("עד כמה אפשר לקנות מאמזון בלי מע״מ?", f"נכון ל{FACTS_AS_OF}, עד {VAT_EXEMPT_MAX} דולר להזמנה ביבוא אישי. מעל זה משלמים {VAT_RATE}% מע״מ על כל ערך ההזמנה."),
            ("מתי משלמים מכס על הזמנה מאמזון?", f"בדרך כלל מעל {CUSTOMS_FROM} דולר, ואז בנוסף למע״מ עשויים לחול מכס ומס קנייה לפי סוג המוצר."),
            ("מה זה Import Fees Deposit באמזון?", "זו מקדמה על המיסים שאמזון גובה מראש בתשלום. אם בסוף המס יוצא נמוך יותר, אמזון מחזירה את ההפרש."),
        ],
    },
    {
        "slug": "what-to-buy",
        "title": "מה כדאי לקנות באמזון: המוצרים שהכי שווה להזמין לישראל",
        "h1": "מה כדאי לקנות באמזון",
        "metaTitle": "מה כדאי לקנות באמזון: מוצרים שווים עם משלוח לישראל",
        "metaDescription": "מה הכי משתלם לקנות באמזון ארה״ב: מותגים מוכרים, מוצרים בלי חשמל, צעצועים ומשחקים. עם רשימת מוצרים מדורגים שנבדקו ונשלחים לישראל.",
        "lead": "לא כל דבר שווה להזמין מאמזון. מה שהכי משתלם: מותגים אמריקאיים שקשה למצוא בארץ, מוצרים קטנים שלא צריכים חשמל, ומשחקים וצעצועים במחירים שאין פה. הנה איך לבחור, ומה אנחנו ממליצים בכל תחום.",
        "sections": [
            ("מה משתלם במיוחד", """
<ul>
<li><strong>מותגים מוכרים:</strong> OXO, Melissa &amp; Doug, LEGO, CeraVe, Stanley ועוד. בארץ הם בדרך כלל יקרים בהרבה, אם בכלל אפשר למצוא אותם.</li>
<li><strong>משחקי קופסה וקלפים:</strong> מבחר גדול ומחירים טובים. רובם באנגלית, וזה מצוין בדף המוצר.</li>
<li><strong>מוצרים קטנים לבית ולמטבח:</strong> כלים, ארגוניות ואביזרים. הם קלים, זולים במשלוח ובדרך כלל זכאים למשלוח חינם.</li>
<li><strong>צעצועים ומוצרי תינוקות</strong> של מותגים מוכרים.</li>
</ul>"""),
            ("ממה כדאי להיזהר", """
<ul>
<li><strong>מכשירי חשמל לשקע:</strong> בארה״ב המתח הוא 120 וולט, ובישראל 230. מכשיר שלא תומך ב-230 וולט לא יעבוד כמו שצריך.</li>
<li><strong>מוצרים עם סוללות ליתיום:</strong> לעיתים קרובות אמזון לא שולחת אותם לישראל.</li>
<li><strong>רהיטים ומוצרים כבדים:</strong> המשלוח יקר, ולרוב הם לא זכאים למשלוח חינם.</li>
<li><strong>מוצרים בלי מותג ובלי ביקורות:</strong> אותו מוצר עולה בדרך כלל פחות באלי אקספרס.</li>
</ul>"""),
            ("איך אנחנו בוחרים", """
<p>כל מוצר באתר נבדק באמזון עם כתובת בישראל: שהוא נשלח לישראל, שהוא במלאי, שיש לו דירוג גבוה ואלפי ביקורות, ושהוא נמכר על ידי אמזון או המותג עצמו ולא על ידי מוכר חיצוני. את הבדיקה מריצים מחדש כל כמה ימים, ומוצר שכבר לא עומד בזה יורד מהאתר.</p>"""),
        ],
        "picks": True,
        "faqs": [
            ("מה הכי שווה לקנות באמזון?", "מותגים מוכרים שיקרים או קשים להשגה בארץ, משחקי קופסה, מוצרים קטנים לבית ולמטבח, וצעצועים. אלה מוצרים קלים שבדרך כלל זכאים למשלוח חינם לישראל."),
            ("מה לא כדאי לקנות באמזון לישראל?", "מכשירי חשמל לשקע שלא תומכים ב-230 וולט, רהיטים כבדים, ומוצרים גנריים בלי מותג. אותם מוצרים גנריים עולים בדרך כלל פחות באלי אקספרס."),
        ],
    },
    {
        "slug": "amazon-vs-aliexpress",
        "title": "אמזון או עלי אקספרס: מתי לקנות איפה",
        "h1": "אמזון או עלי אקספרס?",
        "metaTitle": "אמזון או עלי אקספרס: מה ההבדל ומתי עדיף כל אחד",
        "metaDescription": "השוואה פשוטה בין אמזון לעלי אקספרס לקונים בישראל: מחיר, זמן משלוח, מותגים, החזרות ואיכות. ומתי כל אחד מהם משתלם יותר.",
        "lead": "שני האתרים שולחים לישראל, אבל הם טובים בדברים שונים. בקצרה: באלי אקספרס קונים כשהמחיר הכי נמוך חשוב יותר מכל השאר. באמזון קונים כשרוצים מותג מוכר, איכות צפויה ומשלוח מהיר יותר.",
        "sections": [
            ("ההבדלים העיקריים", """
<div class="table-wrap"><table class="he-table">
<thead><tr><th></th><th>אמזון</th><th>עלי אקספרס</th></tr></thead>
<tbody>
<tr><th>מחיר</th><td>גבוה יותר על מוצרים גנריים, ומשתלם על מותגים</td><td>בדרך כלל הכי זול</td></tr>
<tr><th>מותגים</th><td>מותגים אמריקאיים ובינלאומיים מקוריים</td><td>בעיקר מוצרים גנריים ומותגים סיניים</td></tr>
<tr><th>משלוח לישראל</th><td>בדרך כלל כשבועיים, חינם מעל 49 דולר על מוצרים זכאים</td><td>משתנה מאוד לפי המוכר והמשלוח</td></tr>
<tr><th>ביקורות</th><td>ביקורות רבות ומפורטות על מוצרים מוכרים</td><td>משתנות מאוד בין מוכרים</td></tr>
<tr><th>החזרות</th><td>מדיניות אחידה של אמזון. חשוב לבדוק את התנאים להחזרה מישראל</td><td>תלוי במוכר ובמערכת המחלוקות</td></tr>
</tbody></table></div>"""),
            ("מתי עדיף אמזון", """
<ul>
<li>כשרוצים מוצר של מותג מסוים, ולא "משהו דומה".</li>
<li>מתנות, שבהן האיכות והאריזה חשובות.</li>
<li>משחקי קופסה, צעצועים של מותגים, מוצרי טיפוח ומוצרי תינוקות.</li>
<li>כשרוצים לקבל את החבילה מהר יותר וצפוי יותר.</li>
</ul>
<p>אנחנו ב<a href="/">שודדים את אמזון</a> מתמקדים רק באמזון. כל מוצר נבדק שהוא נשלח לישראל ושהוא נמכר על ידי אמזון או המותג עצמו.</p>"""),
            ("מתי עדיף עלי אקספרס", """
<ul>
<li>מוצרים גנריים פשוטים, כמו כבלים, כיסויים ואביזרים קטנים, כשהמחיר הוא הדבר הכי חשוב.</li>
<li>כשלא דחוף ואפשר לחכות.</li>
</ul>"""),
        ],
        "faqs": [
            ("מה עדיף, אמזון או עלי אקספרס?", "זה תלוי במוצר. באמזון עדיף לקנות מותגים מוכרים, מתנות ומוצרים שהאיכות בהם חשובה. בעלי אקספרס עדיף לקנות מוצרים גנריים פשוטים כשהמחיר הוא העיקר."),
            ("האם אמזון שולחת לישראל?", "כן. אמזון ארה״ב שולחת לישראל הרבה מוצרים, ועל מוצרים זכאים יש משלוח חינם בהזמנה מעל 49 דולר. לא כל מוצר נשלח לישראל, ולכן כדאי לבדוק בעמוד המוצר."),
        ],
    },
]


def _ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def _crumbs(base, a):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "דף הבית", "item": base + "/"},
        {"@type": "ListItem", "position": 2, "name": "אמזון לישראל", "item": base + "/he/"},
        {"@type": "ListItem", "position": 3, "name": a["h1"], "item": f"{base}/he/{a['slug']}/"}]}


def article_links(current=None):
    return "".join(
        f'<a class="he-guide" href="/he/{a["slug"]}/"><span>{a["title"]}</span></a>'
        for a in ARTICLES if a["slug"] != current)


def render_article(site, a, published, *, base_page, render_product_card, esc, updated):
    base = site["url"].rstrip("/")
    secs = "".join(f'<h2>{h}</h2>{html}' for h, html in a["sections"])
    picks_html = ""
    og = None
    if a.get("picks"):
        avail = [p for p in published if p.get("availability") != "unavailable"]
        blocks = []
        for cat, heading in CATEGORY_PICKS:
            items = sorted((p for p in avail if p["category"] == cat), key=_score, reverse=True)[:4]
            if not items:
                continue
            og = og or items[0]["image"]
            cards = "".join(render_product_card(p, reveal=False) for p in items)
            blocks.append(f'<h3 class="he-picks__title">{heading} <a href="/category/{cat}/">לכל המוצרים</a></h3>'
                          f'<div class="product-grid">{cards}</div>')
        picks_html = f'<section class="section container"><h2 class="section-title">המלצות לפי תחום</h2>{"".join(blocks)}</section>'
    faq_html = "".join(f'<details class="he-faq"><summary>{q}</summary><p>{ans}</p></details>' for q, ans in a["faqs"])
    body = f"""
<section class="page-hero container he-page">
  <nav class="he-crumbs" aria-label="פירורי לחם"><a href="/">דף הבית</a> / <a href="/he/">אמזון לישראל</a></nav>
  <h1 class="section-title" style="font-size: var(--fs-display-lg);">{a['h1']}</h1>
  <p class="category-hero__desc">{a['lead']}</p>
  <p class="he-updated">עודכן: {FACTS_AS_OF}</p>
</section>
<section class="section container he-page he-article">{secs}</section>
{picks_html}
<section class="section container he-page">
  <h2 class="section-title">שאלות נפוצות</h2>
  {faq_html}
  <p class="he-note">הקישורים באתר הם קישורי שותפים: אם קונים דרכם, ייתכן שנקבל עמלה מאמזון, בלי עלות נוספת עבורכם. <a href="/affiliate-disclosure.html">לגילוי הנאות</a>.</p>
</section>
<section class="section container he-page">
  <h2 class="section-title">עוד מדריכים</h2>
  <div class="he-guides"><a class="he-guide" href="/he/"><span>איך קונים מאמזון לישראל, צעד אחר צעד</span></a>{article_links(a['slug'])}<a class="he-guide" href="/guides/"><span>מדריכי מתנות</span></a></div>
</section>
"""
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "inLanguage": "he",
         "dateModified": updated, "author": {"@type": "Organization", "name": site["siteName"], "url": base + "/"},
         "publisher": {"@type": "Organization", "name": site["siteName"],
                       "logo": {"@type": "ImageObject", "url": base + "/assets/logo/favicon-512.png"}},
         "mainEntityOfPage": f"{base}/he/{a['slug']}/"},
        _crumbs(base, a),
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]},
    ]
    return base_page(site, title=f"{a['metaTitle']} | {site['siteName']}", description=a["metaDescription"],
                     canonical_path=f"/he/{a['slug']}/", og_image=og, body_html=body,
                     extra_head="".join(_ld(x) for x in ld))

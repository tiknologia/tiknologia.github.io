#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني موقع «تكنولوجيا المعلومات» كصفحات HTML ثابتة من data.json."""
import json, os, shutil, datetime, html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "_site")
SITE = "https://tiknologia.github.io"
AUTHOR = "أسامة الشورة"

with open(os.path.join(ROOT, "data.json"), encoding="utf-8") as f:
    d = json.load(f)
meta = d.get("meta", {})
UPDATED = meta.get("updated", "")
NEWS_RANGE = meta.get("news_range", "")
PRICES_DATE = meta.get("prices_date", "")
LAPTOPS_DATE = meta.get("laptops_date", "")

def e(s):
    return html.escape(str(s), quote=False)

NAV = [
    ("index.html", "الرئيسية"),
    ("news.html", "الأخبار"),
    ("inventions.html", "الاختراعات"),
    ("prices.html", "الأسعار"),
    ("tips.html", "النصائح"),
    ("videos.html", "الفيديوهات"),
    ("about.html", "عن الموقع"),
]

def head(slug, title, desc, extra=""):
    canon = SITE + "/" + ("" if slug == "index.html" else slug)
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(AUTHOR)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="تكنولوجيا المعلومات">
<meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%2307302d'/%3E%3Crect x='9' y='9' width='14' height='14' rx='2' transform='rotate(45 16 16)' fill='none' stroke='%23e6cd93' stroke-width='2'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700&family=Amiri:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{extra}</head>
<body>
<div class="tg-wrap">
<div class="tg-band"><p>أخبار موثقة بمصدرها · اختراعات مشروحة · أسعار بتاريخ رصدها · نصائح تقنية</p></div>
{nav(slug)}
"""

def nav(cur):
    items = []
    for slug, label in NAV:
        cur_attr = ' aria-current="page"' if slug == cur else ""
        items.append(f'<a href="{slug}"{cur_attr}>{label}</a>')
    return '<nav class="tg-nav" aria-label="صفحات الموقع">' + "".join(items) + "</nav>"

def hero(title, fact, intro, eyebrow=None, compact=True):
    eb = f'<p class="tg-eyebrow">{e(eyebrow)}</p>' if eyebrow else ""
    cls = "tg-hero is-compact" if compact else "tg-hero"
    return f'<section class="{cls}">{eb}<h1>{e(title)}</h1><p class="tg-fact">{e(fact)}</p><p class="tg-intro">{e(intro)}</p></section>'

def frame(label, heading, inner):
    h = f'<h2 class="tg-heading">{e(heading)}</h2>' if heading else ""
    return f'<div class="tg-frame"><div class="tg-group-head"><p class="tg-label">{e(label)}</p>{h}</div>{inner}</div>'

def rows(items, numbered=True):
    out = ['<ol class="tg-rows">']
    for i, it in enumerate(items, 1):
        num = f'<span class="tg-num">{i}</span>' if numbered else ""
        val = f'<span class="tg-value">{e(it["value"])}</span>' if it.get("value") else ""
        out.append(f'<li class="tg-row">{num}<div class="tg-row-main"><strong>{e(it["name"])}</strong><span class="tg-detail">{e(it["detail"])}</span></div>{val}</li>')
    out.append("</ol>")
    return "".join(out)

def steps(items):
    out = ['<ol class="tg-steps">']
    for i, s in enumerate(items, 1):
        out.append(f'<li><span class="tg-step-n">{i}</span><span>{e(s)}</span></li>')
    out.append("</ol>")
    return "".join(out)

def bullets(items):
    return '<ul class="tg-bullets">' + "".join(f"<li>{e(s)}</li>" for s in items) + "</ul>"

def callout(title, text, tone="note"):
    return f'<div class="tg-callout" data-tone="{tone}"><strong>{e(title)}</strong>{e(text)}</div>'

def para(text):
    return f'<p class="tg-p">{e(text)}</p>'

def links(pairs):
    return '<div class="tg-links">' + "".join(
        f'<a class="tg-btn{" secondary" if i else ""}" href="{h}">{e(t)}</a>'
        for i, (h, t) in enumerate(pairs)) + "</div>"

def photos(items):
    if not items:
        return ""
    out = ['<div class="tg-photos">']
    for src, alt in items:
        key = os.path.splitext(os.path.basename(src))[0]
        out.append(f'<figure class="tg-ph-{key}" role="img" aria-label="{e(alt)}"></figure>')
    out.append("</div>")
    return "".join(out)

def closing(text):
    return f'<p class="tg-closing">{e(text)}</p>'

def foot():
    return f"""<footer class="tg-footer">
<span>موقع تكنولوجيا المعلومات — إعداد: {e(AUTHOR)}</span>
<span>آخر تحديث: {e(UPDATED)} · <a href="about.html">عن الموقع</a> · <a href="sitemap.xml">خريطة الموقع</a></span>
</footer>
</div>
</body>
</html>
"""

PAGES = {}

# ---------------- home ----------------
tip = d["tipsPool"][datetime.date.today().toordinal() % len(d["tipsPool"])]
home = hero(
    "تكنولوجيا المعلومات",
    UPDATED,
    "موقع عربي واحد يجمع أخبار التقنية والاختراعات والأسعار والنصائح التقنية، وكل خبر مذكور معه مصدره وتاريخه. إعداد: " + AUTHOR,
    eyebrow="موقع عربي · تقنية وأسعار ونصائح",
    compact=False,
)
home += photos([("chip.jpg", "شريحة إلكترونية مكبّرة تُظهر مسارات معدنية ملوّنة"), ("robot.jpg", "روبوت بشري الشكل في معرض تقني"), ("solar.jpg", "ألواح شمسية في مزرعة شمسية")])
home += frame("أقسام الموقع", "خمسة أبواب تغطي ما نحتاجه في العمل والحياة", rows([
    {"name": "أخبار التكنولوجيا", "detail": "أهم ما حدث هذا الأسبوع في العالم، مختصرًا ومعه اسم المصدر وتاريخ النشر.", "value": f'{len(d["news"])} خبرًا'},
    {"name": "الاختراعات", "detail": "اختراعات وأبحاث جديدة من جامعات وشركات، مشروحة بلغة بسيطة بعيدًا عن التعقيد.", "value": f'{len(d["inventions"])} اختراعات'},
    {"name": "الأسعار", "detail": "الدولار والذهب وأسعار اللابتوبات والهواتف في مصر، وكل رقم بتاريخ رصده ومصدره.", "value": f'{len(d["gold"]) + len(d["laptops"]) + len(d["phones"])} سعرًا'},
    {"name": "نصائح تقنية", "detail": "حلول عملية للويندوز والإنترنت والطباعة والهاتف من واقع العمل اليومي.", "value": "نصائح متجددة"},
    {"name": "الفيديوهات", "detail": "شرح بالصوت والصورة لخطوة واحدة في كل حلقة، بصوت " + AUTHOR + "، وكل حلقة بسكريبتها وحالتها.", "value": f'{len(d["videos"])} حلقات'},
]) + links([("news.html", "الأخبار"), ("inventions.html", "الاختراعات"), ("prices.html", "الأسعار"), ("tips.html", "النصائح"), ("videos.html", "الفيديوهات")]))
home += frame("اختراع الأسبوع", "قماش يبرّد الجلد حتى 12 درجة في الحر الشديد",
              para("طوّر باحثو جامعة الملك عبدالله للعلوم والتقنية (كاوست) نسيجًا يخفّف حرارة الجسم في الحر الشديد بكفاءة تفوق القطن، ويحدّ من نمو البكتيريا المرتبطة بالملابس المشبعة بالعرق. نُشرت الدراسة في مجلة Microsystems & Nanoengineering في 9 ديسمبر 2026.")
              + callout("لماذا يهم", "ملابس التبريد تفقد قدرتها بالعرق، وتُصبح بيئة للبكتيريا. القماش الجديد يعالج المشكلتين معًا، وهو حتى الآن نتيجة بحثية لا منتج في السوق.", "note"))
home += frame("نصيحة اليوم", tip["title"], para(tip["body"]) + links([("tips.html", "بقية النصائح")]))
home += frame("فيديو الأسبوع", d["media"]["featured"]["title"],
              para(d["media"]["featured"]["line"] + ". " + d["media"]["featured"]["len"] + ".") + links([("videos.html", "شاهد الحلقة")]))
home += closing("الموقع يُحدَّث كل صباح: الأخبار والأسعار من مصادرها المذكورة، وكل رقم مالي بتاريخ رصده.")
PAGES["index.html"] = (
    "تكنولوجيا المعلومات | أخبار التقنية وأسعار الدولار والذهب في مصر",
    "موقع عربي لأخبار التكنولوجيا والاختراعات وأسعار الدولار والذهب واللابتوبات والهواتف في مصر، ونصائح تقنية وفيديوهات قصيرة. إعداد " + AUTHOR + ".",
    home,
    '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"تكنولوجيا المعلومات","url":"' + SITE + '/","inLanguage":"ar","publisher":{"@type":"Person","name":"' + AUTHOR + '"}}</script>\n'
)

# ---------------- news ----------------
news_body = hero("أخبار التكنولوجيا", NEWS_RANGE,
                 "أخبار الأيام الأخيرة حتى " + PRICES_DATE + ". كل خبر مذكور معه اسم المصدر وتاريخ نشره، وما نُقل عن طرف واحد يُقال عنه ذلك.")
news_body += frame("هذا الأسبوع", f'{len(d["news"])} خبرًا', rows(d["news"]))
news_body += callout("قاعدة النشر", "لا خبر بلا مصدر. وما لم يُؤكَّد رسميًا يُكتب بصراحة إنه لم يُؤكَّد.", "warning")
news_body += closing("الأخبار منشورة بين 16 و21 ديسمبر 2026، والأرقام والأسماء كما وردت في المصادر المذكورة.")
PAGES["news.html"] = ("أخبار التكنولوجيا | تكنولوجيا المعلومات",
                      "ملخص أخبار التقنية العالمية والمصرية مع اسم المصدر وتاريخ النشر لكل خبر.",
                      news_body, "")

# ---------------- inventions ----------------
inv_body = hero("الاختراعات", "من 3 إلى 12 ديسمبر 2026",
                "اختراعات وأبحاث جديدة من جامعات وشركات، مشروحة بلغة بسيطة ومصحوبة بمصدرها. الترتيب من الأحدث إلى الأقدم.")
inv_body += photos([("solar.jpg", "ألواح شمسية في مزرعة شمسية"), ("fabric.jpg", "نسيج منسوج مقرّب")])
inv_body += frame("جديد هذا الأسبوع", f'{len(d["inventions"])} اختراعات وأبحاث', rows(d["inventions"]))
inv_body += callout("ملاحظة", "الابتكار في مرحلة النموذج الأولي ليس منتجًا في السوق، ولا يعني توفّره للشراء.", "note")
PAGES["inventions.html"] = ("الاختراعات | تكنولوجيا المعلومات",
                            "اختراعات وأبحاث تقنية جديدة من جامعات وشركات، مشروحة بالعربية وبسيطة ومصحوبة بمصدرها.",
                            inv_body, "")

# ---------------- prices ----------------
pr_body = hero("الأسعار", PRICES_DATE,
               "الدولار والذهب بالجنيه المصري، وأسعار اللابتوبات والهواتف في مصر. كل رقم مكتوب بجانبه تاريخ رصده ومصدره، لأن السعر بلا تاريخ يبقى تخمينًا.")
pr_body += frame("الدولار والذهب بالجنيه المصري", "آخر تداول معروف", rows(d["gold"]))
pr_body += frame("اللابتوبات في مصر", f'{len(d["laptops"])} أجهزة مرصودة في {LAPTOPS_DATE}', rows(d["laptops"]))
pr_body += frame("الهواتف", "أقل سعر مرصود لكل هاتف", rows(d["phones"]))
pr_body += callout("قبل ما تدفع", "نفس الجهاز ظهر بفارق يصل إلى 4001 جنيه بين متجرين في نفس الدليل. اسأل عن النسخة بالظبط (المعالج، الذاكرة، ويندوز أصلي أم FreeDOS) قبل المقارنة، وراجع حالة الجهاز والضمان.", "warning")
pr_body += closing("مصادر الأسعار: اليوم السابع، أرخص فين؟ وpriceteq. كل الأرقام كما نشرتها هذه المصادر في تواريخها المذكورة.")
PAGES["prices.html"] = ("أسعار الدولار والذهب واللابتوبات والهواتف في مصر | تكنولوجيا المعلومات",
                        "أسعار الدولار والذهب عيار 21 و24 في مصر، وأقل سعر مرصود للابتوبات والهواتف، مع تاريخ كل رقم ومصدره.",
                        pr_body, "")

# ---------------- tips ----------------
TIP_SECTIONS = [
    ("ويندوز", "تسريع الويندوز في ثلاث خطوات",
     {"steps": ["أوقف برامج البدء: من مدير المهام، تبويب Startup، وعطّل كل ما لا تحتاجه عند التشغيل.",
                "نظّف الملفات المؤقتة: من الإعدادات ثم النظام ثم التخزين، وشغّل Storage Sense.",
                "حدّث النظام والتعريفات: ويندوز أبديت أولًا، ثم تعريف الشاشة والشريحة من موقع الشركة المصنّعة."]},
     "ولا تُثبّت أكثر من برنامج حماية واحد: اثنان يتصادمان ويُبطئان الجهاز أكثر من فيروس."),
    ("إنترنت", "النت بيقطع؟ ثلاث خطوات تعرف بها السبب",
     {"steps": ["أعد تشغيل الراوتر: افصل الكهرباء 30 ثانية ثم شغّله، وانتظر دقيقتين قبل الحكم.",
                "قرّب الجهاز وجرّب شبكة 5 جيجاهرتز إن كانت متاحة، فالمسافة والجدران سبب شائع.",
                "اختبر جهازًا آخر على نفس الشبكة: الجهازان يقطعان فالمشكلة في الراوتر أو الخط، وجهاز واحد فقط فالمشكلة في الجهاز أو بعده عن الراوتر."]},
     "الخطوة الثالثة هي التي تفرّق بين مشكلة تخصك ومشكلة تخص الشركة، فتوفّر عليك مكالمة أو مشوارًا بلا داع."),
    ("أمان", "حدّث المتصفح قبل أي حاجة تانية",
     {"p": "تحديثا Chrome 159 وFirefox 162 هذا الأسبوع سدّا 387 ثغرة أمنية، والثغرات تُستغل غالبًا من صفحة عادية. التحديث من قائمة المتصفح: Settings ثم About. ولا تُثبّت إضافة إلا من المتجر الرسمي بعد مراجعة صلاحياتها."}, None),
    ("ويندوز 11", "أربع خطوات قبل التثبيت",
     {"steps": ["افحص التوافق ببرنامج PC Health Check: المعالج و TPM 2.0 و Secure Boot.",
                "خُد نسخة احتياطية للملفات على قرص خارجي، لا على نفس القرص.",
                "استخدم مفتاحًا أصليًا، فالمفاتيح الرخيصة المجهولة قد تكون مسروقة وتُبطَل.",
                "سجّل الدخول بحساب مايكروسوفت لربط الترخيص بالجهاز، فيصير استرجاعه أسهل."]}, None),
    ("أوفيس", "اختصارات توفّر ساعات",
     {"bullets": ["F4 يكرّر آخر أمر عملته، سواء تنسيق خلية أو لون أو حدود.",
                  "Ctrl مع Shift مع V يلصق نصًا بدون تنسيق.",
                  "Ctrl مع T في Excel يحوّل نطاق البيانات إلى جدول يتمدد تلقائيًا.",
                  "الحفظ التلقائي على OneDrive يحمي العمل من انقطاع الكهرباء."]}, None),
    ("طباعة", "ريكو MP 402SPF: أربع خطوات تحلّ أغلب المشاكل",
     {"bullets": ["الطباعة على الوجهين: من خصائص الطابعة اختر 2-sided لتوفير نصف الورق.",
                  "المسح إلى البريد: اضبط SMTP مرة واحدة، وبعدها يعمل Scan to Email بضغطتين.",
                  "انحشار الورق: اسحب الورقة في اتجاه مسارها لا عكسه، وأخرج البقايا قبل الإغلاق.",
                  "طباعة باهتة: رجّ الخرطوشة أولًا، فإن لم تتحسن استبدلها."]}, None),
]
tips_body = hero("نصائح تقنية", "من واقع العمل اليومي",
                 "حلول عملية للكمبيوتر والإنترنت والطباعة والهاتف. جرّب خطوة واحدة في كل مرة، حتى تعرف سبب المشكلة بدلًا من أن تخمّنها.")
tips_body += photos([("laptop.jpg", "حاسوب محمول على مكتب"), ("security.jpg", "صفوف خوادم في مركز بيانات"), ("printer.jpg", "ماكينة تصوير في مكتب")])
for label, heading, content, tail in TIP_SECTIONS:
    inner = ""
    if "steps" in content:
        inner += steps(content["steps"])
    if "bullets" in content:
        inner += bullets(content["bullets"])
    if "p" in content:
        inner += para(content["p"])
    if tail:
        inner += para(tail)
    tips_body += frame(label, heading, inner)
tips_body += callout("تنبيه", "هذه إرشادات عامة من واقع العمل، وليست بديلًا عن دعم الشركة المصنّعة أو عن نسخة احتياطية قبل أي تغيير في النظام.", "note")
PAGES["tips.html"] = ("نصائح تقنية | تكنولوجيا المعلومات",
                      "حلول عملية بالعربية للويندوز والإنترنت والطباعة والهاتف: تسريع الويندوز، قطع الإنترنت، تحديث المتصفح، وماكينة ريكو.",
                      tips_body, "")

# ---------------- videos ----------------
m = d["media"]["featured"]
FB = m.get("fb", "https://www.facebook.com/reel/1174383092173213/")
EMBED = "https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1174383092173213%2F&show_text=false&width=340"
vid_body = hero("الفيديوهات", f'{len(d["videos"])} حلقات',
                "شرح تقني قصير بالصوت والصورة، رأسي للهاتف، مدته 40 ثانية إلى دقيقة. كل حلقة تحل مشكلة واحدة من واقع العمل اليومي، والسكريبت مكتوب قبل التصوير لا بعده.")
vid_body += photos([("assets/photos/laptop.jpg", "حاسوب محمول على مكتب"), ("assets/photos/phone.jpg", "هاتف ذكي في اليد")])
vid_body += frame("الحلقة الجديدة", m["title"],
                  '<div style="text-align:center">'
                  f'<iframe src="{EMBED}" width="340" height="604" title="حلقة حجب الإعلانات من جوه التطبيقات" '
                  'style="border:none;overflow:hidden;border-radius:16px;display:block;margin:14px auto 6px;max-width:100%" '
                  'scrolling="no" frameborder="0" allowfullscreen="true" '
                  'allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share"></iframe>'
                  '</div>'
                  + f'<p class="tg-video-note">{e(m["line"])} · {e(m["len"])}</p>'
                  + f'<p class="tg-links" style="justify-content:center"><a class="tg-btn secondary" href="{FB}">شاهده على فيسبوك</a></p>'
                  + para("الحلقة تُشغَّل داخل هذه الصفحة مباشرة. وإن كان متصفحك يمنع التضمين، الرابط تحتها يفتحها على فيسبوك."))
vid_body += frame("الحلقات وحالتها", f'{len(d["videos"])} حلقات', rows(d["videos"]))
vid_body += frame("كيف تُصنع الحلقة", "خمس خطوات ثابتة", steps([
    "تُختار مشكلة واحدة يتكرر السؤال عنها في العمل اليومي: الإنترنت، الويندوز، الطباعة، الهاتف.",
    "يُكتب سكريبت 45 ثانية بالعامية المصرية، بثلاث خطوات لا أكثر، ويُراجع قبل التسجيل.",
    "يسجّل " + AUTHOR + " صوته على السكريبت من هاتفه، فيبقى الشرح بصوته لا بصوت آخر.",
    "يُركّب الصوت على صورة الشخص نفسه مع انتقالات هادئة، ثم يُصدَّر الفيديو رأسيًا 9:16.",
    "تُنشر الحلقة هنا بمدتها وتاريخها، وتُضاف الحلقة التالية كلما جهزت.",
]))
vid_body += callout("الحلقتان التاليتان لم تُسجَّلا بعد", "سكريبت الحلقة الثانية جاهز، والمسجَّل حتى الآن حلقة حجب الإعلانات فقط. لا تُنشر حلقة ناقصة، وستظهر هنا في يوم تسجيلها.", "note")
vid_body += closing("كل الحلقات من إعداد وتقديم " + AUTHOR + "، وتُصوَّر رأسيًا للهاتف بمدة أقل من دقيقة.")
PAGES["videos.html"] = ("فيديوهات تقنية قصيرة بالعربية | تكنولوجيا المعلومات",
                        "حلقات فيديو قصيرة بالعربية عن الإنترنت والويندوز والأندرويد، تُشاهد داخل الصفحة، من إعداد " + AUTHOR + ".",
                        vid_body, "")

# ---------------- about ----------------
about_body = hero("عن الموقع", "النسخة الأولى، 12 ديسمبر 2026",
                  "موقع عربي واحد يجمع خمسة أبواب: الأخبار، والاختراعات، والأسعار، والنصائح التقنية، والفيديوهات. إعداد: " + AUTHOR + ".")
about_body += frame("الفكرة", "خبر بمصدره، وسعر بتاريخه",
                    para("كثير من أخبار التقنية بالعربية يُنشر بلا مصدر ولا تاريخ، وكثير من الأسعار يُنقل بلا وقت رصد، وكثير من الاختراعات يُشرح بلغة لا تناسب القارئ العادي. هذا الموقع يفعل العكس."))
about_body += frame("سياسة النشر", "خمس قواعد", bullets([
    "لا خبر بلا مصدر: كل خبر مذكور معه اسم الموقع الناشر وتاريخ النشر.",
    "الخبر المنقول عن طرف واحد يُقال عنه ذلك، وما لم يُؤكَّد رسميًا يُكتب أنه لم يُؤكَّد.",
    "كل سعر بتاريخه: لا يُنشر رقم مالي بدون تاريخ رصد ومصدر.",
    "لا اختراع مخترع: ما كان في مرحلة النموذج الأولي يُقال عنه إنه نموذج أولي.",
    "الصور برخص حرة من ويكيميديا كومنز، ومصدرها وترخيصها مذكوران في الجدول أدناه.",
]))
about_body += frame("الصور والتراخيص", "مصادر الصور", rows(d["credits"]))
about_body += frame("حالة النسخة", "ما تم وما لم يتم",
                    '<dl class="tg-facts">'
                    '<div><dt>المنشور</dt><dd>سبع صفحات بالعربية، بتصميم مزخرف، وروابط بينها.</dd></div>'
                    '<div><dt>الفيديوهات</dt><dd>حلقة واحدة تُشاهد داخل الموقع، وحلقة مسجّلة لم تُرفع، وحلقة سكريبتها جاهز.</dd></div>'
                    '<div><dt>الأسعار</dt><dd>مرصودة من مصادرها المذكورة، وتتغير يوميًا.</dd></div>'
                    '<div><dt>النطاق</dt><dd>لا يوجد نطاق مخصص، والموقع على استضافة مجانية.</dd></div>'
                    '<div><dt>التكلفة</dt><dd>لا شيء حتى الآن.</dd></div>'
                    '</dl>')
about_body += closing("آخر تحديث: " + UPDATED + ". مصادر الأخبار: المغزى، عرفني دوت كوم، تك عربي، صدى البلد، الراية، العربية، وجامعة الملك عبدالله للعلوم والتقنية.")
PAGES["about.html"] = ("عن الموقع | تكنولوجيا المعلومات",
                       "موقع " + AUTHOR + " لأخبار التقنية والأسعار والنصائح: سياسة النشر، ومصادر الصور وتراخيصها.",
                       about_body, "")

# ---------------- write ----------------
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
for slug, (title, desc, body, extra) in PAGES.items():
    with open(os.path.join(OUT, slug), "w", encoding="utf-8") as f:
        f.write(head(slug, title, desc, extra) + "<main>\n" + body + "\n</main>\n" + foot())

for sub in ("assets", "videos"):
    s = os.path.join(ROOT, sub)
    if os.path.isdir(s):
        shutil.copytree(s, os.path.join(OUT, sub))
for p in os.path.join(ROOT, "assets", "photos"):
    pass
for src_dir, exts in ((os.path.join(ROOT, "assets", "photos"), (".jpg", ".jpeg", ".png")),
                      (os.path.join(ROOT, "videos"), (".mp4", ".webm"))):
    if os.path.isdir(src_dir):
        for fn in os.listdir(src_dir):
            if fn.lower().endswith(exts):
                shutil.copy2(os.path.join(src_dir, fn), os.path.join(OUT, fn))

today = datetime.date.today().isoformat()
urls = "".join(
    f'<url><loc>{SITE}/{"" if s == "index.html" else s}</loc><lastmod>{today}</lastmod>'
    f'<changefreq>{"daily" if s in ("index.html", "news.html", "prices.html") else "weekly"}</changefreq></url>'
    for s in PAGES)
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\nSitemap: " + SITE + "/sitemap.xml\n")
print("built", len(PAGES), "pages into", OUT)

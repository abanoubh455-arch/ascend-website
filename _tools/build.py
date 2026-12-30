#!/usr/bin/env python3
"""Builds the ASCEND website.

Run:  python3 _tools/build.py
Output:
  index.html, services.html, packages.html, about.html, contact.html   (English)
  _preview/index.html   one-file preview with every page (for review only, not for GitHub Pages)

Edit the text in this file, then run it again. Styles: assets/css/style.css. Behaviour: assets/js/main.js
"""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["home", "services", "packages", "about", "contact"]
FILE = {"home": "index.html", "services": "services.html", "packages": "packages.html", "about": "about.html", "contact": "contact.html", "account": "account.html"}
ALL_PAGES = PAGES + ["account"]

WA = "201203243566"
WA_SHOW = "01203243566"
EMAIL = "ascendc52@gmail.com"
SOCIAL = {
    "facebook": "https://www.facebook.com/share/1EZdoNEYvE/",
    "instagram": "https://www.instagram.com/ascend01_",
    "tiktok": "https://www.tiktok.com/@ascend3651",
}
PRICE = {"growth": 9999, "studio": 999, "outdoor": 1299, "web": 14999, "ai": 999}

def fmt(n): return f"{n:,}"
def e(s): return html.escape(s, quote=True)

# ---------------------------------------------------------------- icons
ICON = {
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l7-7M16 5h3v3"/>',
 "idea": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>',
 "ai": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 "web": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "launch": '<path d="M5 19L19 5M9 5h10v10"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 6-6"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "shirt": '<path d="M8 3l-5 3 2 5 3-1v11h8V10l3 1 2-5-5-3a4 4 0 0 1-8 0z"/>',
 "lipstick": '<path d="M8 21h8V12H8zM10 12V7l4-3v8"/>',
 "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 "gem": '<path d="M6 3h12l3 6-9 12L3 9z"/><path d="M3 9h18"/>',
 "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
 "team": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20a6 6 0 0 1 12 0M14 20a5 5 0 0 1 8-4"/>',
 "phone": '<path d="M21 12a9 9 0 0 1-13.3 7.9L3 21l1.2-4.5A9 9 0 1 1 21 12z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def ic(name, cls="icon"):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[name]}</svg></span>'
def raw(name): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'

BRAND = {
 "facebook": '<path d="M14 8h3V4h-3c-2.8 0-4 1.7-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z"/>',
 "instagram": '<path fill-rule="evenodd" d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.3 5.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/>',
 "tiktok": '<path d="M16 3c.4 2.3 1.9 3.8 4 4v3.2c-1.5 0-2.9-.5-4-1.2V15a6 6 0 1 1-6-6v3.3a2.7 2.7 0 1 0 2.7 2.7V3z"/>',
 "whatsapp": '<path fill-rule="evenodd" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 2a8 8 0 1 1-4.1 14.9l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 0 1 12 4zm-3.2 4c-.2 0-.6.1-.9.4-.3.3-1.1 1.1-1.1 2.6s1.1 3 1.3 3.2c.2.2 2.2 3.4 5.4 4.6 2.6 1 3.2.8 3.7.8.6-.1 1.8-.8 2.1-1.5.3-.7.3-1.4.2-1.5l-.6-.4-2-.9c-.3-.1-.5-.1-.7.1l-.9 1.2c-.2.2-.3.2-.6.1a6.5 6.5 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5z"/>',
}
def brand(name): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{BRAND[name]}</svg>'

# ---------------------------------------------------------------- copy
T = {
"ar": {
 "dir": "rtl", "other": "en", "other_label": "EN", "other_name": "English",
 "nav": {"home": "الرئيسية", "services": "الخدمات", "packages": "الأسعار", "about": "عن ASCEND", "contact": "تواصل معانا", "account": "حسابي"},
 "cta": "اطلب Audit مجاني", "menu": "القائمة", "cur": "ج.م",
 "title": {"home": "ASCEND Marketing Agency | شريك البراند في النمو والنتايج",
           "services": "الخدمات | ASCEND Marketing Agency", "packages": "الأسعار والباكدجات | ASCEND Marketing Agency",
           "about": "عن ASCEND | ASCEND Marketing Agency", "contact": "Free Ads Audit وتواصل | ASCEND Marketing Agency", "account": "حسابي | ASCEND Marketing Agency"},
 "desc": "ASCEND وكالة Media Buying وContent ومواقع لبراندات الفاشون والملابس والكوزماتكس والإكسسوارات اللي بتبيع أونلاين في مصر. شريك البراند في النمو والنتايج.",
 "foot_about": "شريك البراند في النمو والنتايج. Media Buying وContent وتصوير ومواقع لبراندات الـ e-commerce في مصر.",
 "foot_pages": "الصفحات", "foot_contact": "تواصل", "rights": "كل الحقوق محفوظة.", "online": "بنشتغل أونلاين مع البراندات في كل مصر.",
},
"en": {
 "dir": "ltr", "other": "ar", "other_label": "عربي", "other_name": "العربية",
 "nav": {"home": "Home", "services": "Services", "packages": "Pricing", "about": "About", "contact": "Contact", "account": "Account"},
 "cta": "Get a free audit", "menu": "Menu", "cur": "EGP",
 "title": {"home": "ASCEND Marketing Agency | Your brand's partner in growth and results",
           "services": "Services | ASCEND Marketing Agency", "packages": "Pricing | ASCEND Marketing Agency",
           "about": "About | ASCEND Marketing Agency", "contact": "Free Ads Audit & Contact | ASCEND Marketing Agency", "account": "Your account | ASCEND Marketing Agency"},
 "desc": "ASCEND is a media buying, content and web agency for fashion, clothing, cosmetics and accessories brands that sell online in Egypt. Your brand's partner in growth and results.",
 "foot_about": "Your brand's partner in growth and results. Media buying, content, video and online stores for e-commerce brands in Egypt.",
 "foot_pages": "Pages", "foot_contact": "Contact", "rights": "All rights reserved.", "online": "We work online with brands across Egypt.",
}}

SERVICES = [
 {"id": "media", "icon": "target", "price": "growth", "featured": True,
  "ar": {"t": "Media Buying وإدارة الإعلانات", "s": "الأساس اللي بيجيب النتايج: إعلانات Facebook وInstagram مبنية على Strategy، بتتابع وتتظبط كل يوم.",
         "b": ["Ads Audit للحساب والـ Pixel قبل ما نبدأ", "Campaign Structure وTarget Audience مناسبين لبراندك", "Creative Testing مستمر عشان نلاقي اللي بيبيع", "Pixel وConversions API Tracking مظبوط", "Optimization يومي وScaling للي شغال", "Reports واضحة بلغة مفهومة"]},
  "en": {"t": "Media Buying & Ads Management", "s": "The engine behind results: strategy-led Facebook and Instagram ads, monitored and tuned every day.",
         "b": ["Ads audit of your account and Pixel before we start", "Campaign structure and target audiences built for your brand", "Ongoing creative testing to find what sells", "Pixel and Conversions API tracking set up right", "Daily optimization and scaling of what works", "Clear reports in plain language"]}},
 {"id": "content", "icon": "idea", "price": "growth",
  "ar": {"t": "Content Creation والكريتيفز", "s": "أفكار وCreatives معمولة للإعلان من الأول: Hooks وScripts وتصميمات بتوقف الـ Scroll.",
         "b": ["Content Ideas وScripts للـ Reels والإعلانات", "Ad Creatives: صور وتصميمات وفيديوهات قصيرة", "Hooks وAngles مختلفة للـ Testing", "Content Plan شهري للصفحات"]},
  "en": {"t": "Content Creation & Creatives", "s": "Ideas and creatives made for ads from day one: hooks, scripts and designs that stop the scroll.",
         "b": ["Content ideas and scripts for Reels and ads", "Ad creatives: images, designs and short videos", "Different hooks and angles for testing", "Monthly content plan for your pages"]}},
 {"id": "video", "icon": "video", "price": "studio",
  "ar": {"t": "تصوير ومونتاج فيديو", "s": "فيديو احترافي للمنتجات والموديلز، تصوير ومونتاج، في الاستوديو أو Outdoor.",
         "b": ["تصوير في الاستوديو أو Outdoor", "مونتاج احترافي بمقاسات Reels وStories والفيد", "فيديوهات منتج وموديلز وUGC Style", "الفيديو جاهز للإعلان"]},
  "en": {"t": "Video Shooting & Editing", "s": "Professional product and model videos, shot and edited, in the studio or outdoors.",
         "b": ["Studio or outdoor shooting", "Professional editing in Reels, Stories and feed sizes", "Product, model and UGC-style videos", "Every video delivered ad-ready"]}},
 {"id": "ai", "icon": "ai", "price": "ai",
  "ar": {"t": "AI Videos وAutomation", "s": "فيديوهات احترافية معمولة بالـ AI، أسرع وأوفر، مع Automation يوفر وقتك.",
         "b": ["فيديوهات AI للمنتجات والإعلانات", "أفكار وCreatives كتير للـ Testing في وقت قليل", "Automation للمهام المتكررة"]},
  "en": {"t": "AI Videos & Automation", "s": "Professional AI-made videos, faster and leaner, plus automation that saves you time.",
         "b": ["AI videos for products and ads", "Many creatives for testing in little time", "Automation for repetitive tasks"]}},
 {"id": "web", "icon": "web", "price": "web",
  "ar": {"t": "تصميم موقع البراند", "s": "Online Store سريع وشكله يليق ببراندك، على Shopify أو كود من الصفر، جاهز يبيع ويتربط بالإعلانات.",
         "b": ["تصميم مخصوص لهوية البراند", "Shopify أو موقع كود من الصفر", "سريع ومظبوط على الموبايل", "ربط الـ Pixel والـ Tracking"]},
  "en": {"t": "Brand Website Design", "s": "A fast online store that fits your brand, on Shopify or custom code, ready to sell and connected to your ads.",
         "b": ["Custom design in your brand identity", "Shopify or a custom-coded site", "Fast and mobile-first", "Pixel and tracking connected"]}},
 {"id": "social", "icon": "chat", "price": None,
  "ar": {"t": "Social Media Management", "s": "إدارة صفحاتك على Facebook وInstagram وTikTok بـ Content Plan ونشر منتظم.",
         "b": ["Content Plan ونشر منتظم", "Captions بنفس Tone البراند", "متابعة الصفحات والـ Engagement"]},
  "en": {"t": "Social Media Management", "s": "Your Facebook, Instagram and TikTok pages run on a content plan with steady posting.",
         "b": ["Content plan and steady posting", "Captions in your brand's tone", "Page and engagement follow-up"]}},
]

STEPS = [
 ("search", {"ar": ("Audit", "بنراجع الإعلانات والصفحة والموقع ونعرف فين الفرصة."), "en": ("Audit", "We review your ads, pages and site and find the opportunity.")}),
 ("map", {"ar": ("Strategy", "خطة واضحة: Audience وOffer وCreatives وميزانية."), "en": ("Strategy", "A clear plan: audience, offer, creatives and budget.")}),
 ("launch", {"ar": ("Launch", "بنطلق الكامبينز والكريتيفز بسرعة ومن غير تأخير."), "en": ("Launch", "We launch campaigns and creatives fast, without delays.")}),
 ("chart", {"ar": ("Optimize", "متابعة يومية، نوقف اللي مش شغال ونعمل Scale للي شغال."), "en": ("Optimize", "Daily follow-up: cut what doesn't work, scale what does.")}),
]
STEP_AR = ["مراجعة", "خطة", "إطلاق", "تحسين"]

WHY = [
 ("bolt", {"ar": ("سرعة في كل حاجة", "رد سريع، إطلاق سريع، وتعديل سريع. السوق مش بيستنى وإحنا كمان."),
           "en": ("Speed in everything", "Fast replies, fast launches, fast changes. The market doesn't wait, and neither do we.")}),
 ("team", {"ar": ("شريك مش مجرد Agency", "بنفكر في مبيعات البراند ونموه، مش في عدد البوستات."),
           "en": ("A partner, not just an agency", "We think about your sales and growth, not your post count.")}),
 ("shirt", {"ar": ("فاهمين الفاشون والبيوتي", "شغلنا مركز على براندات الملابس والكوزماتكس والإكسسوارات اللي بتبيع أونلاين."),
            "en": ("We know fashion and beauty", "We focus on clothing, cosmetics and accessories brands that sell online.")}),
 ("eye", {"ar": ("أسعار واضحة ومعلنة", "الأسعار على الموقع، من غير مفاجآت."),
          "en": ("Clear, public pricing", "Our prices are on the site, with no surprises.")}),
]

NICHES = [("shirt", "براندات الملابس", "Clothing brands"), ("gem", "الفاشون", "Fashion"),
          ("lipstick", "الكوزماتكس والبيوتي", "Cosmetics & beauty"), ("bag", "الإكسسوارات", "Accessories")]

# ---------------------------------------------------------------- page parts
class Ctx:
    def __init__(self, lang, page, preview):
        self.lang, self.page, self.preview = lang, page, preview
        self.t = T[lang]
    def link(self, page, lang=None):
        lang = lang or self.lang
        if self.preview: return f"#{lang}-{page}"
        return FILE[page]
    def asset(self, path):
        return "assets/" + path
    def pick(self, ar, en): return ar if self.lang == "ar" else en
    def price(self, key, per=""):
        return f'<div class="price"><span class="num">{fmt(PRICE[key])}</span><span class="cur">{self.t["cur"]}</span>{f"<span class=per>{per}</span>" if per else ""}</div>'

def wa_link(c, text=""):
    msg = text or c.pick("أهلاً ASCEND، عايز أعرف أكتر عن خدماتكم.", "Hi ASCEND, I'd like to know more about your services.")
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

def header(c):
    t = c.t
    items = "".join(f'<li><a href="{c.link(p)}"{" aria-current=page" if p == c.page else ""}>{t["nav"][p]}</a></li>' for p in PAGES)
    return f'''<header class="site-header"><div class="wrap nav">
<a class="brand" href="{c.link("home")}" aria-label="ASCEND">{shine(c, "logo-metal-wordmark.png", "ASCEND", 520, 136)}</a>
<ul class="menu" id="menu-{c.lang}-{c.page}">{items}<li class="menu-cta"><a href="{c.link("contact")}">{t["cta"]}</a></li></ul>
<div class="nav-actions">
<a class="lang acct-link" href="{c.link("account")}">Sign in</a>
<a class="btn btn-primary" href="{c.link("contact")}">{t["cta"]}</a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu-{c.lang}-{c.page}" aria-label="{t["menu"]}">{raw("menu")}</button>
</div></div></header>'''

def footer(c):
    t = c.t
    links = "".join(f'<li><a href="{c.link(p)}">{t["nav"][p]}</a></li>' for p in PAGES)
    soc = "".join(f'<a href="{SOCIAL[k]}" target="_blank" rel="noopener" aria-label="{k.title()}">{brand(k)}</a>' for k in ["facebook", "instagram", "tiktok"])
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><span class="foot-logo">{shine(c, "logo-metal-full.png", "ASCEND Marketing Agency", 760, 252)}</span><p>{t["foot_about"]}</p><div class="socials">{soc}</div></div>
<div><h3>{t["foot_pages"]}</h3><ul class="foot-links">{links}</ul></div>
<div><h3>{t["foot_contact"]}</h3><ul class="foot-links">
<li><a href="{wa_link(c)}" target="_blank" rel="noopener">WhatsApp: <bdi>{WA_SHOW}</bdi></a></li>
<li><a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a></li>
<li><span class="muted">{t["online"]}</span></li></ul></div>
</div>
<div class="copy"><span>© <span data-year>2026</span> ASCEND Marketing Agency. {t["rights"]}</span><span>Make every move count.</span></div>
</div></footer>
<a class="wa-float" href="{wa_link(c)}" target="_blank" rel="noopener" aria-label="WhatsApp">{brand("whatsapp")}</a>'''

def cta_band(c):
    return f'''<section class="section"><div class="wrap"><div class="cta-band reveal">
<h2>{c.pick("إعلانك شغال، بس هل بيكسب؟", "Your ads are running. Are they profitable?")}</h2>
<p>{c.pick("ابعتلنا لينك البراند، وهنراجع الإعلانات والصفحة ونقولك إيه اللي ممكن يتحسن. الـ Ads Audit مجاني.", "Send us your brand link. We'll review your ads and pages and tell you what can improve. The ads audit is free.")}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{c.link("contact")}">{c.t["cta"]}</a>
<a class="btn btn-ghost" href="{wa_link(c)}" target="_blank" rel="noopener">{brand("whatsapp")}WhatsApp</a></div>
</div></div></section>'''

def service_card(c, s, detail=False):
    d = s[c.lang]
    feat = " featured" if s.get("featured") else ""
    badge = f'<span class="badge">{c.pick("أساس النتايج", "The core of results")}</span>' if s.get("featured") else ""
    if detail:
        if s["price"] == "studio":
            pr = f'''<div class="price-rows"><div class="price-row"><span>{c.pick("فيديو في الاستوديو", "Studio video")}</span><b>{fmt(PRICE["studio"])} <small>{c.t["cur"]}</small></b></div>
<div class="price-row"><span>{c.pick("فيديو Outdoor", "Outdoor video")}</span><b>{fmt(PRICE["outdoor"])} <small>{c.t["cur"]}</small></b></div></div>'''
        elif s["price"] == "growth":
            pr = c.price("growth", c.pick("شهريًا، Media Buying + Content Creation مع بعض", "per month, media buying + content creation together"))
        elif s["price"] == "ai":
            pr = c.price("ai", c.pick("للفيديو الاحترافي الواحد", "per professional video"))
        elif s["price"] == "web":
            pr = c.price("web", c.pick("مرة واحدة لموقع البراند", "one-time, per brand website"))
        else:
            pr = f'<p class="muted" style="margin-top:18px">{c.pick("السعر حسب حجم الشغل، كلمنا.", "Priced by scope. Get in touch.")}</p>'
        bullets = "".join(f"<li>{b}</li>" for b in d["b"])
        return f'''<article class="card{feat} reveal"{"" if c.preview else f' id="{s["id"]}"'}>{badge}{ic(s["icon"])}<h3>{d["t"]}</h3><p>{d["s"]}</p>
<ul class="ticks{" cols2" if s.get("featured") else ""}">{bullets}</ul>{pr}</article>'''
    return f'''<article class="card{feat} reveal">{badge}{ic(s["icon"])}<h3>{d["t"]}</h3><p>{d["s"]}</p>
<a class="more" href="{c.link("services")}{"" if c.preview else "#" + s["id"]}">{c.pick("التفاصيل", "Details")}</a></article>'''

def steps(c):
    out = []
    for i, (icon, d) in enumerate(STEPS):
        name, text = d[c.lang]
        sub = f'<span class="en">{STEP_AR[i]}</span>' if c.lang == "ar" else ""
        out.append(f'<li class="step reveal">{ic(icon)}<h3>{name}</h3>{sub}<p>{text}</p></li>')
    return '<ol class="steps">' + "".join(out) + "</ol>"

def page_hero(c, title, lead):
    return f'<section class="page-hero"><div class="wrap"><h1>{title}</h1><p>{lead}</p><div class="lightline"></div></div></section>'

# ---------------------------------------------------------------- pages
def home(c):
    p = c.pick
    tags = "".join(f"<li>{x}</li>" for x in (["Media Buying", "Content Creation", "Video", "AI Videos", "Websites"]))
    cards = "".join(service_card(c, s) for s in SERVICES)
    why = "".join(f'<article class="card reveal">{ic(i)}<h3>{d[c.lang][0]}</h3><p>{d[c.lang][1]}</p></article>' for i, d in WHY)
    niches = "".join(f'<li>{raw(i)}{p(a, b)}</li>' for i, a, b in NICHES)
    mb = SERVICES[0][c.lang]
    points = [
        ("Ads Audit", p("نبدأ بمراجعة الحساب والـ Pixel وننضف قبل ما نصرف.", "We start by reviewing your account and Pixel before spending.")),
        ("Target Audience", p("Audiences مبنية على عميلك الحقيقي مش على التخمين.", "Audiences built on your real customer, not guesses.")),
        ("Creative Testing", p("بنجرب Hooks وAngles مختلفة لحد ما نلاقي اللي بيبيع.", "We test hooks and angles until we find what sells.")),
        ("Scaling", p("لما حاجة تشتغل، بنكبرها بحساب ومن غير ما نحرق الميزانية.", "When something works, we scale it carefully without burning budget.")),
    ]
    pts = "".join(f'<div class="point reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in points)
    return f'''
<section class="hero"><div class="wrap hero-grid">
<div class="reveal">
<h1>{p('شريك البراند بتاعك في <span class="accent">النمو والنتايج.</span>', 'Your brand’s partner in <span class="accent">growth and results.</span>')}</h1>
<p class="lead">{p("Media Buying وContent وتصوير ومواقع لبراندات الملابس والفاشون والكوزماتكس والإكسسوارات اللي بتبيع أونلاين في مصر.", "Media buying, content, video and online stores for clothing, fashion, cosmetics and accessories brands that sell online in Egypt.")}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{c.link("contact")}">{c.t["cta"]}</a><a class="btn btn-ghost" href="{c.link("packages")}">{p("شوف الأسعار", "See pricing")}</a></div>
<ul class="hero-tags">{tags}</ul>
</div>
<div class="hero-visual"><span class="flare" aria-hidden="true"></span>{shine(c, "symbol-metal.png", "", 900, 706, "hero-a")}<div class="lightline"></div></div>
</div></section>

<section class="section spotlight"><div class="wrap spot-grid">
<div class="reveal"><span class="kicker">{p("الخدمة الأساسية", "Our core service")}</span><h2>{p("Media Buying هو أساس النتايج.", "Media buying is where results come from.")}</h2>
<p class="muted" style="margin-top:16px;font-size:18px">{mb["s"]}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{c.link("contact")}">{c.t["cta"]}</a><a class="btn btn-ghost" href="{c.link("services")}">{p("كل تفاصيل الخدمة", "Full service details")}</a></div></div>
<div class="points">{pts}</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("الخدمات", "Services")}</span><h2>{p("كل اللي البراند محتاجه عشان يبيع أونلاين.", "Everything your brand needs to sell online.")}</h2>
<p>{p("من الفكرة والتصوير لحد الإعلان والموقع، في مكان واحد ومع فريق واحد.", "From idea and shoot to ads and website, in one place with one team.")}</p></div>
<div class="grid g3">{cards}</div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("إزاي بنشتغل", "How we work")}</span><h2>{p("أربع خطوات، وكل خطوة ليها هدف.", "Four steps, each with a purpose.")}</h2></div>
{steps(c)}
</div></section>

<section class="section spotlight"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("ليه ASCEND", "Why ASCEND")}</span><h2>{p("بنتحرك بسرعة، وبنفكر زي صاحب البراند.", "We move fast and think like a brand owner.")}</h2></div>
<div class="grid g4">{why}</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("بنشتغل مع مين", "Who we work with")}</span><h2>{p("براندات الـ e-commerce في الفاشون والبيوتي.", "E-commerce brands in fashion and beauty.")}</h2></div>
<ul class="chips reveal">{niches}</ul>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="grid g2">
<article class="card featured reveal" style="grid-column:auto"><span class="badge">{p("الباكدج الأساسية", "Core package")}</span><h3>{p("Media Buying + Content Creation", "Media Buying + Content Creation")}</h3>
<p>{p("إدارة الإعلانات مع الأفكار والكريتيفز في باكدج واحدة.", "Ads management plus ideas and creatives in one package.")}</p>{c.price("growth", p("شهريًا", "per month"))}
<a class="more" href="{c.link("packages")}">{p("كل الأسعار", "All pricing")}</a></article>
<article class="card reveal"><h3>{p("خصم 10% على الباكدج المجمعة", "10% off when you bundle")}</h3>
<p>{p("لما تاخد أكتر من خدمة مع بعض، بتاخد خصم 10% على إجمالي الباكدج. اعمل باكدجك واعرف السعر على طول.", "Take more than one service together and get 10% off the package total. Build your package and see the price right away.")}</p>
<div class="price"><span class="num">10%</span><span class="cur">{p("خصم", "off")}</span></div>
<a class="more" href="{c.link("packages")}">{p("اعمل باكدجك", "Build your package")}</a></article>
</div></div></section>
{cta_band(c)}'''

def services(c):
    p = c.pick
    cards = "".join(service_card(c, s, detail=True) for s in SERVICES)
    return page_hero(c, p("خدماتنا", "Our services"), p("ست خدمات بتشتغل مع بعض عشان البراند يكبر ويبيع، والـ Media Buying في قلبها.", "Six services that work together to grow your brand and sales, with media buying at the center.")) + f'''
<section class="section" style="padding-top:20px"><div class="wrap"><div class="grid g2">{cards}</div></div></section>
<section class="section" style="padding-top:0"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("إزاي بنشتغل", "How we work")}</span><h2>{p("من الـ Audit لحد الـ Scaling.", "From audit to scaling.")}</h2></div>
{steps(c)}</div></section>
{cta_band(c)}'''

def packages(c):
    p = c.pick
    cur = c.t["cur"]
    growth = SERVICES[0][c.lang]["b"][:4] + SERVICES[1][c.lang]["b"][:2]
    g_list = "".join(f"<li>{x}</li>" for x in growth)
    calc_items = [
        ("growth", p("Media Buying + Content Creation", "Media Buying + Content Creation"), p(f"{fmt(PRICE['growth'])} {cur} شهريًا: الإعلانات والأفكار والكريتيفز", f"{fmt(PRICE['growth'])} {cur} per month: ads, ideas and creatives"), False),
        ("studio", p("فيديو احترافي في الاستوديو", "Professional studio video"), p(f"{fmt(PRICE['studio'])} {cur} للفيديو", f"{fmt(PRICE['studio'])} {cur} per video"), True),
        ("outdoor", p("فيديو احترافي Outdoor", "Professional outdoor video"), p(f"{fmt(PRICE['outdoor'])} {cur} للفيديو", f"{fmt(PRICE['outdoor'])} {cur} per video"), True),
        ("ai", p("فيديو AI احترافي", "Professional AI video"), p(f"{fmt(PRICE['ai'])} {cur} للفيديو", f"{fmt(PRICE['ai'])} {cur} per video"), True),
        ("web", p("تصميم موقع البراند", "Brand website design"), p(f"{fmt(PRICE['web'])} {cur} مرة واحدة: Shopify أو كود من الصفر", f"{fmt(PRICE['web'])} {cur} one-time: Shopify or custom code"), False),
    ]
    rows = []
    for key, name, sub, q in calc_items:
        cid = f"c-{c.lang}-{key}"
        qty = (f'<div class="qty"><button type="button" data-step="-1" aria-label="-">−</button>'
               f'<input id="q-{c.lang}-{key}" name="q-{key}" type="number" min="1" value="1" inputmode="numeric" aria-label="{p("عدد الفيديوهات", "Number of videos")}">'
               f'<button type="button" data-step="1" aria-label="+">+</button></div>') if q else f'<b>{fmt(PRICE[key])}</b>'
        period = {"growth": "month", "web": "once"}.get(key, "video")
        rows.append(f'<div class="calc-item" data-price="{PRICE[key]}" data-period="{period}" data-name="{e(name)}"><input type="checkbox" id="{cid}" name="{cid}"><label for="{cid}">{name}<small>{sub}</small></label>{qty}</div>')
    return page_hero(c, p("أسعار واضحة، من غير مفاجآت", "Clear pricing, no surprises"), p("كل أسعارنا معلنة. اختار اللي محتاجه، ولو أخدت أكتر من خدمة مع بعض ليك خصم 10% على الإجمالي.", "All our prices are public. Pick what you need, and take more than one service together for 10% off the total.")) + f'''
<section class="section" style="padding-top:20px"><div class="wrap">
<div class="grid g3">
<article class="card featured pkg reveal"><span class="badge">{p("الباكدج الأساسية", "Core package")}</span>{ic("target")}<h3>Media Buying + Content Creation</h3>
<p>{p("الإعلانات والأفكار والكريتيفز مع بعض، عشان الإعلان والمحتوى يشتغلوا كفريق واحد.", "Ads plus ideas and creatives together, so your ads and content work as one team.")}</p>
<ul class="ticks cols2">{g_list}</ul>{c.price("growth", p("شهريًا", "per month"))}<div class="spacer"></div>
<a class="btn btn-primary" href="{c.link("contact")}">{p("ابدأ بـ Audit مجاني", "Start with a free audit")}</a></article>
<article class="card pkg reveal">{ic("web")}<h3>{p("تصميم موقع البراند", "Brand website design")}</h3><p>{SERVICES[4][c.lang]["s"]}</p>{c.price("web", p("مرة واحدة", "one-time"))}<div class="spacer"></div>
<a class="btn btn-ghost" href="{c.link("contact")}">{p("اطلب موقعك", "Request your website")}</a></article>
<article class="card pkg reveal">{ic("video")}<h3>{p("تصوير ومونتاج فيديو", "Video shooting & editing")}</h3><p>{p("فيديو احترافي واحد، تصوير ومونتاج.", "One professional video, shot and edited.")}</p>
<div class="price-rows"><div class="price-row"><span>{p("في الاستوديو", "In studio")}</span><b>{fmt(PRICE["studio"])} <small>{cur}</small></b></div>
<div class="price-row"><span>Outdoor</span><b>{fmt(PRICE["outdoor"])} <small>{cur}</small></b></div></div><div class="spacer"></div>
<a class="btn btn-ghost" href="{c.link("contact")}">{p("احجز تصوير", "Book a shoot")}</a></article>
<article class="card pkg reveal">{ic("ai")}<h3>{p("AI Videos وAutomation", "AI videos & automation")}</h3><p>{SERVICES[3][c.lang]["s"]}</p>{c.price("ai", p("للفيديو الاحترافي الواحد", "per professional video"))}<div class="spacer"></div>
<a class="btn btn-ghost" href="{c.link("contact")}">{p("اطلب فيديوهات AI", "Order AI videos")}</a></article>
<article class="card pkg reveal">{ic("chat")}<h3>Social Media Management</h3><p>{SERVICES[5][c.lang]["s"]}</p>
<p style="margin-top:18px;color:var(--ice);font-weight:600">{p("السعر حسب حجم الشغل", "Priced by scope")}</p><div class="spacer"></div>
<a class="btn btn-ghost" href="{wa_link(c, p("أهلاً ASCEND، عايز أعرف سعر Social Media Management.", "Hi ASCEND, I'd like a price for social media management."))}" target="_blank" rel="noopener">{p("اسأل على السعر", "Ask for a price")}</a></article>
</div>
<div class="discount reveal"><span class="big">10%</span><p>{p("خصم 10% على إجمالي الباكدج لما تاخد أكتر من خدمة مع بعض.", "10% off the package total when you take more than one service together.")}</p>
<a class="btn btn-primary" href="#builder-{c.lang}">{p("اعمل باكدجك", "Build your package")}</a></div>
</div></section>

<section class="section" style="padding-top:0" id="builder-{c.lang}"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("اعمل باكدجك", "Build your package")}</span><h2>{p("اختار الخدمات واعرف الإجمالي على طول.", "Pick your services and see the total instantly.")}</h2>
<p>{p("الخصم بيتحسب لوحده لما تختار أكتر من خدمة. الـ Media Buying + Content Creation اشتراك شهري، والموقع بيتدفع مرة واحدة.", "The discount applies automatically when you pick more than one service. Media buying + content creation is a monthly subscription; the website is a one-time payment.")}</p></div>
<div class="calc" data-calc data-lang="{c.lang}"><div class="calc-items">{"".join(rows)}</div>
<aside class="calc-sum"><h3>{p("ملخص الباكدج", "Package summary")}</h3><div data-out></div>
<a class="btn btn-primary disabled" data-send href="{c.link("contact")}">{p("اطلب الباكدج دي", "Request this package")}</a>
<p class="hint">{p("هتكمل بياناتك في صفحة التواصل، والطلب بيوصلنا على الإيميل والواتساب.", "Add your details on the next page, and the request reaches us by email and WhatsApp.")}</p></aside></div>
</div></section>
{cta_band(c)}'''

def photo(c):
    # Put Abanoub's photo at assets/abanoub.jpg (portrait, about 800x1000) and run the build again.
    if os.path.exists(os.path.join(ROOT, "assets", "abanoub.jpg")):
        return f'<img class="reveal" src="{c.asset("abanoub.jpg")}" alt="{c.pick("أبانوب، Media Buyer وCo-Founder في ASCEND", "Abanoub, Media Buyer and Co-Founder at ASCEND")}" width="800" height="1000" loading="lazy" style="border-radius:24px;aspect-ratio:4/5;object-fit:cover">'
    return f'<div class="photo reveal"><div>{raw("person")}<p>{c.pick("صورة أبانوب هنا", "Abanoub's photo here")}</p></div></div>'

def about(c):
    p = c.pick
    values = [
        ("bolt", p("السرعة", "Speed"), p("بنرد بسرعة، بنطلق بسرعة، وبنعدّل بسرعة.", "We reply, launch and adjust fast.")),
        ("team", p("الشراكة", "Partnership"), p("نجاح البراند هو نجاحنا، وبنشتغل على الأساس ده.", "Your brand's success is ours, and we work that way.")),
        ("eye", p("الوضوح", "Transparency"), p("أسعار معلنة وReports واضحة وكلام صريح.", "Public prices, clear reports and honest talk.")),
        ("chart", p("النتايج أولاً", "Results first"), p("كل قرار بناخده بيتقاس بأثره على المبيعات.", "Every decision is judged by its effect on sales.")),
    ]
    vals = "".join(f'<article class="card reveal">{ic(i)}<h3>{a}</h3><p>{b}</p></article>' for i, a, b in values)
    return page_hero(c, p("إحنا ASCEND", "We are ASCEND"), p("وكالة Marketing شابة بتشتغل مع براندات الـ e-commerce في الفاشون والبيوتي، وهدفنا واحد: البراند يكبر ويبيع أكتر.", "A young marketing agency working with fashion and beauty e-commerce brands, with one goal: help your brand grow and sell more.")) + f'''
<section class="section" style="padding-top:20px"><div class="wrap grid g2" style="align-items:center">
<div class="reveal"><span class="kicker">{p("قصتنا", "Our story")}</span><h2>{p("اتعملنا عشان نكون شريك، مش مورّد.", "Built to be a partner, not a vendor.")}</h2>
<p class="muted" style="margin-top:16px;font-size:18px">{p("براندات كتير بتصرف على إعلانات ومحتوى من غير ما تعرف إيه اللي بيجيب مبيعات فعلاً. ASCEND اتعملت عشان تجمع الـ Media Buying والـ Content والتصوير والمواقع في مكان واحد، وتشتغل بمنطق صاحب البراند: كل جنيه لازم يرجع.", "Many brands spend on ads and content without knowing what actually drives sales. ASCEND brings media buying, content, video and websites under one roof, and works the way a brand owner thinks: every pound has to earn its place.")}</p>
<p class="muted" style="margin-top:14px;font-size:18px">{p("اسمنا جاي من الصعود، والسهم في اللوجو طالع لفوق لأن ده اللي بنشتغل عليه مع كل براند.", "Our name means to rise, and the arrow in our logo climbs because that is what we work on with every brand.")}</p></div>
<div class="reveal" style="display:grid;place-items:center"><img class="glow-art" src="{c.asset("logo-glow.jpg")}" alt="ASCEND Marketing Agency" width="900" height="900" loading="lazy"></div>
</div></section>

<section class="section spotlight"><div class="wrap">
<div class="section-head reveal"><span class="kicker">{p("قيمنا", "Our values")}</span><h2>{p("اللي بيحكم شغلنا كل يوم.", "What guides our work every day.")}</h2></div>
<div class="grid g4">{vals}</div></div></section>

<section class="section"><div class="wrap person">
{photo(c)}
<div class="reveal"><span class="kicker">{p("هتتعامل مع مين", "Who you'll work with")}</span><h2>{p("أبانوب، Media Buyer وCo-Founder", "Abanoub, Media Buyer & Co-Founder")}</h2>
<p class="muted" style="margin-top:16px;font-size:18px">{p("من أول رسالة لحد الـ Reports، هتتعامل معايا أنا. نقطة تواصل واحدة، رد سريع، ومتابعة مباشرة لكل حاجة بتحصل في حساب البراند بتاعك.", "From the first message to the reports, you deal with me directly. One point of contact, fast replies, and direct follow-up on everything in your brand's account.")}</p>
<p class="muted" style="margin-top:14px;font-size:18px">{p("وورايا فريق متخصص في الـ Content والتصوير والـ Web Development.", "Behind me is a team specialised in content, video and web development.")}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{c.link("contact")}">{c.t["cta"]}</a><a class="btn btn-ghost" href="{wa_link(c)}" target="_blank" rel="noopener">{brand("whatsapp")}WhatsApp</a></div></div>
</div></section>
{cta_band(c)}'''

def contact(c):
    p = c.pick
    L = c.lang
    opts = [("audit", p("Free Ads Audit", "Free ads audit")), ("package", p("باكدج عملتها في الأسعار", "A package I built on the pricing page")), ("growth", "Media Buying + Content Creation"), ("video", p("تصوير ومونتاج فيديو", "Video shooting & editing")),
            ("ai", p("AI Videos وAutomation", "AI videos & automation")), ("web", p("تصميم موقع البراند", "Brand website design")),
            ("social", "Social Media Management"), ("other", p("مش متأكد، محتاج استشارة", "Not sure yet, I need advice"))]
    options = "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return page_hero(c, p("خلينا نشوف إعلاناتك", "Let's look at your ads"), p("املا الفورم واطلب Free Ads Audit أو أي خدمة. الطلب بيوصلنا على الإيميل والواتساب، وهنرد عليك بسرعة.", "Fill in the form to request a free ads audit or any service. Your request reaches us by email and WhatsApp, and we'll reply fast.")) + f'''
<section class="section" style="padding-top:20px"><div class="wrap contact-grid">
<div class="card reveal" style="padding:clamp(22px,4vw,36px)">
<h2 style="font-size:clamp(26px,3vw,34px)">{p("اطلب Free Ads Audit", "Request a free ads audit")}</h2>
<p style="margin-bottom:24px">{p("هنراجع حساب الإعلانات والصفحة والموقع، ونبعتلك إيه اللي ممكن يتحسن، من غير أي التزام.", "We'll review your ad account, pages and site and send you what can improve, with no commitment.")}</p>
<div class="gate" data-gate hidden><h3>Sign in to send your request</h3><p>Create a free ASCEND account or sign in, then send your free ads audit or package request.</p>
<div class="hero-ctas"><a class="btn btn-primary" data-to href="{c.link("account")}" data-back="{c.link("contact")}">Sign in</a><a class="btn btn-ghost" data-to href="{c.link("account")}" data-back="{c.link("contact")}">Create an account</a></div></div>
<form data-lead data-lang="{L}" novalidate><p class="form-note" data-signed-in hidden style="margin:0 0 14px"></p>
<div class="row">
<div class="field"><label for="f-{L}-name">{p("الاسم", "Name")}</label><input id="f-{L}-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-{L}-brand">{p("اسم البراند", "Brand name")}</label><input id="f-{L}-brand" name="brand" required></div>
</div>
<div class="row">
<div class="field"><label for="f-{L}-phone">{p("رقم الواتساب", "WhatsApp number")}</label><input id="f-{L}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" placeholder="01xxxxxxxxx" required></div>
<div class="field"><label for="f-{L}-link">{p("لينك البراند", "Brand link")} <span class="opt">{p("(Instagram أو الموقع، اختياري)", "(Instagram or website, optional)")}</span></label><input id="f-{L}-link" name="link" dir="ltr" placeholder="instagram.com/yourbrand"></div>
</div>
<div class="field"><label for="f-{L}-email">{p("الإيميل", "Email")} <span class="opt">{p("(اختياري)", "(optional)")}</span></label><input id="f-{L}-email" name="email" type="email" autocomplete="email" dir="ltr" placeholder="you@brand.com"></div>
<div class="field"><label for="f-{L}-service">{p("محتاج إيه؟", "What do you need?")}</label><select id="f-{L}-service" name="service">{options}</select></div>
<div class="field"><label for="f-{L}-message">{p("رسالتك", "Your message")} <span class="opt">{p("(اختياري)", "(optional)")}</span></label><textarea id="f-{L}-message" name="message" placeholder="{p("احكيلنا عن البراند وإيه اللي عايز توصله", "Tell us about your brand and what you want to achieve")}"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-{L}-honey">Leave empty</label><input id="f-{L}-honey" name="_honey" tabindex="-1" autocomplete="off"></div>
<button class="btn btn-primary" type="submit" style="width:100%">{p("ابعت الطلب", "Send request")}</button>
<p class="form-note">{p("لما تضغط إرسال، واتساب هيفتح بالرسالة جاهزة، والطلب هيوصلنا على الإيميل كمان.", "When you send, WhatsApp opens with your message ready, and the request also reaches us by email.")}</p>
<div class="status" role="status" aria-live="polite"></div>
</form></div>
<aside class="reveal">
<h3 style="margin-bottom:16px">{p("أو كلمنا على طول", "Or reach us directly")}</h3>
<div class="channels">
<a class="channel" href="{wa_link(c)}" target="_blank" rel="noopener">{raw("phone")}<div><span>WhatsApp</span><bdi>{WA_SHOW}</bdi></div></a>
<a class="channel" href="mailto:{EMAIL}">{raw("mail")}<div><span>{p("الإيميل", "Email")}</span><bdi>{EMAIL}</bdi></div></a>
<a class="channel" href="{SOCIAL["instagram"]}" target="_blank" rel="noopener">{brand("instagram")}<div><span>Instagram</span><bdi>@ascend01_</bdi></div></a>
<a class="channel" href="{SOCIAL["facebook"]}" target="_blank" rel="noopener">{brand("facebook")}<div><span>Facebook</span><bdi>ASCEND</bdi></div></a>
<a class="channel" href="{SOCIAL["tiktok"]}" target="_blank" rel="noopener">{brand("tiktok")}<div><span>TikTok</span><bdi>@ascend3651</bdi></div></a>
</div>
<p class="muted" style="margin-top:18px">{c.t["online"]}</p>
</aside>
</div></section>'''

def account(c):
    L = c.lang
    return page_hero(c, "Your ASCEND account", "Create an account or sign in to request a free ads audit or send us the package you built.") + f'''
<section class="section" style="padding-top:20px"><div class="wrap" style="max-width:560px">
<div class="card acct reveal" data-acct style="padding:clamp(22px,4vw,36px)">
<div data-state="off"><p class="form-note" style="margin:0 0 16px">Accounts open very soon. You can still send your request from the <a href="{c.link("contact")}">contact page</a>.</p></div>
<div data-state="out">
<div class="tabs" role="tablist"><button type="button" role="tab" data-tab="signin" aria-selected="true">Sign in</button><button type="button" role="tab" data-tab="signup" aria-selected="false">Create account</button></div>
<form data-auth="signin" novalidate>
<div class="field"><label for="a-{L}-in-email">Email</label><input id="a-{L}-in-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="a-{L}-in-pass">Password</label><input id="a-{L}-in-pass" name="password" type="password" autocomplete="current-password" required></div>
<button class="btn btn-primary" type="submit" style="width:100%">Sign in</button>
<button class="linkbtn" type="button" data-reset>Forgot password?</button>
</form>
<form data-auth="signup" novalidate hidden>
<div class="field"><label for="a-{L}-up-name">Your name</label><input id="a-{L}-up-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="a-{L}-up-email">Email</label><input id="a-{L}-up-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="a-{L}-up-pass">Password <span class="opt">(6 characters or more)</span></label><input id="a-{L}-up-pass" name="password" type="password" autocomplete="new-password" minlength="6" required></div>
<button class="btn btn-primary" type="submit" style="width:100%">Create account</button>
</form>
<div class="or"><span>or</span></div>
<button class="btn btn-ghost" type="button" data-google style="width:100%"><svg viewBox="0 0 24 24" aria-hidden="true" style="width:20px;height:20px"><path fill="#fff" d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3zM12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22zM6.4 14a6 6 0 0 1 0-3.9V7.5H3.1a10 10 0 0 0 0 9zM12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.5L6.4 10C7.2 7.7 9.4 5.9 12 5.9z"/></svg>Continue with Google</button>
</div>
<div data-state="in" hidden>
<h2 style="font-size:clamp(26px,3vw,34px)">Welcome, <span data-user-name></span></h2>
<p data-user-email style="margin-top:6px"></p>
<div class="channels" style="margin-top:22px">
<a class="channel" href="{c.link("contact")}">{raw("search")}<div><span>Free</span><bdi>Request a free ads audit</bdi></div></a>
<a class="channel" href="{c.link("packages")}">{raw("chart")}<div><span>Pricing</span><bdi>Build your package</bdi></div></a>
</div>
<button class="btn btn-ghost" type="button" data-signout style="width:100%;margin-top:18px">Sign out</button>
</div>
<div class="status" role="status" aria-live="polite"></div>
</div></div></section>'''

BUILD = {"home": home, "services": services, "packages": packages, "about": about, "contact": contact, "account": account}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Gloock&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap" rel="stylesheet">')

LANGS = ["en"]  # English only (Dec 30). The Arabic copy stays in T/SERVICES in case it comes back.

def shine(c, file, alt, w, h, cls=""):
    """Logo image with the identity's blue glow and a moving gloss highlight."""
    src = c.asset(file)
    return (f'<span class="shine {cls}" style="--m:url({src})"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}"'
            f'{"" if alt else " aria-hidden=true"}></span>')

def body(c):
    return header(c) + f'<main id="main">{BUILD[c.page](c)}</main>' + footer(c)

def write_site():
    for lang in LANGS:
        for page in ALL_PAGES:
            c = Ctx(lang, page, False)
            t = c.t
            path = FILE[page]
            doc = f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"][page])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta name="theme-color" content="#000B28">
<meta property="og:type" content="website"><meta property="og:title" content="{e(t["title"][page])}"><meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{c.asset("og-image.jpg")}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{c.asset("favicon.png")}"><link rel="apple-touch-icon" href="{c.asset("apple-touch-icon.png")}">
{FONTS}
<link rel="stylesheet" href="{c.asset("css/style.css")}">
</head>
<body data-page="{page}">
{body(c)}
<script src="{c.asset("js/main.js")}"></script>
<script src="{c.asset("js/auth-config.js")}"></script>
<script src="{c.asset("js/auth.js")}"></script>
</body>
</html>
'''
            out = os.path.join(ROOT, path)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(doc)

HOT = ('<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener(\'DOMContentLoaded\',r)).then(()=>document.querySelectorAll(\'input,textarea,select\').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test([\'\',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,\'\'].join().replace(/[A-Z]+/g,c=>\' \'+c)))was[e.id]=v(e)}));let n=0;for(const x of[\'keydown\',\'pointerdown\'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener(\'input\',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of[\'input\',\'change\'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>')

def write_preview():
    views = []
    for lang in LANGS:
        for page in ALL_PAGES:
            c = Ctx(lang, page, True)
            views.append(f'<div class="view" id="v-{lang}-{page}" data-lang="{lang}" data-title="{e(c.t["title"][page])}" dir="{c.t["dir"]}" lang="{lang}">{body(c)}</div>')
    doc = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASCEND website preview</title>
<meta name="claude:search" content="A preview of an English agency website for a media buying and marketing agency. Visitors browse services, public prices with a package builder, an about page and a free ads audit request form. Dark navy design with a metallic logo and a blue line of light, in the style of a modern agency landing site.">
<link rel="icon" type="image/png" href="assets/favicon.png">
{FONTS}
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-preview="1">
{"".join(views)}
<script src="assets/js/main.js"></script>
<script src="assets/js/auth-config.js"></script>
<script src="assets/js/auth.js"></script>
{HOT}
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, "_preview"), exist_ok=True)
    open(os.path.join(ROOT, "_preview", "index.html"), "w", encoding="utf-8").write(doc)

if __name__ == "__main__":
    write_site()
    write_preview()
    print("built")

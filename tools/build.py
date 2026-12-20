#!/usr/bin/env python3
"""Generator for the static ewmc.ca site (ncg-ewmc). Run: python3 tools/build.py"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "East to West Mining and Construction Solutions Inc."
IMG = "assets/images/"

def e(s): return html.escape(s, quote=True)

UI = {
 "en": dict(
  lang="en-CA", skip_nav="Skip to navigation", skip_main="Skip to main content", menu="Menu",
  group="Le Groupe GESTNORD", home="Home",
  nav=[("enterprise",""),("produc","produc/"),("services","services/"),("news","news/"),("careers","careers/"),("contact-us","contact-us/")],
  navlabels={"enterprise":"Enterprise","produc":"Products","services":"Services","news":"News","careers":"Careers","contact-us":"Contact Us"},
  products=[("Oem parts","produc/part-supplies-lubes/"),("Supplies","produc/supplies/"),("Ford Parts","produc/ford-parts/"),("Alfagomma Hydraulic","produc/alfagomma-hydraulic/")],
  services=[("Labor service","services/labor-service/"),("Saaq service","services/saaq-service/"),("Sauvageau Service","services/sauvageau-service/")],
  sitemap="Sitemap", contact="Contact Us", rights="All rights reserved.",
  learn="Learn More", contactus="Contact Us", contactservice="Contact Service", read="Continue reading", back="Back to list",
 ),
 "fr": dict(
  lang="fr-CA", skip_nav="Aller à la navigation", skip_main="Aller au contenu principal", menu="Menu",
  group="Le Groupe GESTNORD", home="Accueil",
  nav=[("enterprise",""),("produc","produc/"),("services","services/"),("news","news/"),("careers","careers/"),("contact-us","contact-us/")],
  navlabels={"enterprise":"Entreprise","produc":"Produits","services":"Services","news":"Nouvelles","careers":"Carrières","contact-us":"Contactez-nous"},
  products=[("Pièces d’origine","produc/part-supplies-lubes/"),("Fournitures","produc/supplies/"),("Pièces Ford","produc/ford-parts/"),("Hydraulique Alfagomma","produc/alfagomma-hydraulic/")],
  services=[("Service de main-d’œuvre","services/labor-service/"),("Service SAAQ","services/saaq-service/"),("Service Sauvageau","services/sauvageau-service/")],
  sitemap="Plan du site", contact="Contactez-nous", rights="Tous droits réservés.",
  learn="En savoir plus", contactus="Contactez-nous", contactservice="Communiquer avec le service", read="Lire la suite", back="Retour à la liste",
 ),
}

DIVISIONS = [("East to West Mining and Construction Solutions inc.","https://ewmc.ca/"),
             ("Lesage Transport Ltée","https://lesagetransport.ca/"),
             ("Immofer Investissements Inc.","https://immofer.ca/")]

ICO_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.5 15.5 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
ICO_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/></svg>'
ICO_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>'
ICO_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8h3.3z"/></svg>'
ICO_LI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.9 8.5H3.6V20h3.3V8.5zM5.3 3.5a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8zM20.4 13.4c0-3.1-1.7-4.6-3.9-4.6-1.8 0-2.6 1-3 1.7V8.5H10v11.5h3.4v-6c0-1.6.3-3.1 2.2-3.1s1.9 1.7 1.9 3.2V20h3.4v-6.6h-.5z"/></svg>'
MAP_URL = "https://www.google.com/maps/place/34+Rue+du+Camp,+Fermont,+QC+G0G+1J0/@52.8045953,-67.0980276,16z"

class Ctx:
    def __init__(self, lang, path):
        self.lang = lang
        self.path = path
        self.depth = path.count("/")
        self.root = "../" * self.depth if self.depth else "./"
        self.L = self.root + lang + "/"
        self.other = "en" if lang == "fr" else "fr"
        self.sub = path[len(lang) + 1:]
    def l(self, sub): return self.L + sub
    def a(self, asset): return self.root + asset
    def alt(self): return self.root + self.other + "/" + self.sub

def section_of(sub):
    if sub.startswith("produc"): return "produc"
    if sub.startswith("services"): return "services"
    if sub.startswith("nous-embauchons"): return "news"
    if sub in ("", "enterprise/"): return "enterprise"
    return sub.strip("/")

def header(c, h1, crumbs, hero_extra=""):
    u = UI[c.lang]
    cur = section_of(c.sub)
    nav = []
    for key, sub in u["nav"]:
        label = u["navlabels"][key]
        aria = ' aria-current="page"' if key == cur else ""
        cls = ' class="current"' if key == cur else ""
        children = u["products"] if key == "produc" else u["services"] if key == "services" else None
        li = f'<li{cls}><a href="{c.l(sub)}"{aria}>{e(label)}</a>'
        if children:
            li += '<ul class="sub">' + "".join(f'<li><a href="{c.l(s)}">{e(t)}</a></li>' for t, s in children) + '</ul>'
        nav.append(li + "</li>")
    divs = "".join(f'<li><a href="{h}" rel="noopener">{e(n)}</a></li>' for n, h in DIVISIONS)
    lang = (f'<div class="lang"><a href="{c.l(c.sub)}" aria-current="true" lang="{u["lang"]}">{c.lang.upper()}</a>'
            f'<a href="{c.alt()}" lang="{UI[c.other]["lang"]}">{c.other.upper()}</a></div>')
    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{c.l("")}">{e(u["home"])}</a>']
        for t, s in crumbs[:-1]:
            parts.append(f'<a href="{c.l(s)}">{e(t)}</a>')
        parts.append(f'<b>{e(crumbs[-1][0])}</b>')
        crumb_html = '<p class="crumbs">' + " / ".join(parts) + "</p>"
    return f'''<a class="skip" href="#site-nav">{u["skip_nav"]}</a>
<a class="skip" href="#main-content">{u["skip_main"]}</a>
<div class="topbar"><div class="container">
<a class="glogo" href="https://gestnord.ca/" rel="noopener"><img src="{c.a(IMG)}gestnord-logo-wide.png" alt="Groupe GESTNORD" width="92" height="29"></a>
<div class="group"><button type="button" aria-expanded="false" aria-haspopup="true">{e(u["group"])}</button><ul>{divs}</ul></div>
</div></div>
<div class="site-top">
<header class="header"><div class="container">
<a class="brand" href="{c.l("")}"><img src="{c.a(IMG)}logo-ewmc-white.png" alt="{SITE}" width="250" height="54"></a>
<button class="menu-toggle" aria-controls="site-nav" aria-expanded="false">{u["menu"]}</button>
<nav class="nav" id="site-nav" aria-label="Menu"><ul>{"".join(nav)}</ul></nav>
{lang}
</div></header>
<section class="hero"><div class="container"><h1>{e(h1)}</h1>{crumb_html}{hero_extra}</div></section>
</div>'''

def footer(c):
    u = UI[c.lang]
    n = u["navlabels"]
    sm = [f'<li><a href="{c.l("")}">{e(n["enterprise"])}</a></li>', f'<li><a href="{c.l("produc/")}">{e(n["produc"])}</a></li>']
    sm += [f'<li class="sub"><a href="{c.l(s)}">{e(t)}</a></li>' for t, s in u["products"]]
    sm += [f'<li><a href="{c.l("services/")}">{e(n["services"])}</a></li>']
    sm += [f'<li class="sub"><a href="{c.l(s)}">{e(t)}</a></li>' for t, s in u["services"]]
    sm += [f'<li><a href="{c.l(s)}">{e(n[k])}</a></li>' for k, s in (("news","news/"),("careers","careers/"),("contact-us","contact-us/"))]
    return f'''<footer class="footer"><div class="container">
<div class="cols3">
<div><a href="{c.l("")}"><img class="logo" src="{c.a(IMG)}logo-ewmc-white.png" alt="{SITE}" width="230" height="50" loading="lazy"></a></div>
<div><h5>{e(u["sitemap"])}</h5><ul>{"".join(sm)}</ul></div>
<div><h5>{e(u["contact"])}</h5><p>34 Rue du Camp, Fermont, QC G0G 1J0<br><a href="tel:+15145006017">(514) 500-6017</a></p><p><a href="mailto:info@ewmc.ca">info@ewmc.ca</a></p></div>
</div>
<div class="copy"><span>© 2024 <a href="https://gestnord.ca/" rel="noopener">Le Groupe GESTNORD Inc.</a></span><span>{e(u["rights"])}</span></div>
</div></footer>
<script src="{c.a("assets/site.js")}"></script>'''

def page(lang, sub, title, h1, desc, crumbs, body, hero_extra="", band=""):
    c = Ctx(lang, f"{lang}/{sub}")
    u = UI[lang]
    other = c.other
    return f'''<!doctype html>
<html lang="{u["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} - {SITE}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{c.a("favicon.ico")}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{c.a("favicon-32.png")}">
<link rel="icon" type="image/png" sizes="192x192" href="{c.a("favicon-192.png")}">
<link rel="apple-touch-icon" href="{c.a("apple-touch-icon.png")}">
<link rel="alternate" hreflang="{u["lang"]}" href="./">
<link rel="alternate" hreflang="{UI[other]["lang"]}" href="{c.alt()}">
<link rel="stylesheet" href="{c.a("assets/site.css")}">
</head>
<body>
{header(c, h1, crumbs, hero_extra)}
{band}
<main id="main-content">
{body}
</main>
{footer(c)}
</body>
</html>
'''

def img(c, name, alt, cls="", lazy=True):
    cl = f' class="{cls}"' if cls else ""
    lz = " loading=\"lazy\"" if lazy else ""
    return f'<img{cl} src="{c.a(IMG)}{name}" alt="{e(alt)}"{lz}>'

def btn(href, label, primary=False, ext=False):
    return f'<a class="btn{" primary" if primary else ""}" href="{href}"{" rel=\"noopener\"" if ext else ""}>{e(label)}</a>'

def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------- content
T = {
"en": {
 "enterprise": dict(title="Enterprise", h1="Enterprise",
  desc="East to West Mining and Construction Solutions Inc. — maintenance, parts, supplies and service vehicles for the mining industry in Fermont, Québec.",
  band_text="Get your free consulting and estimate for your project!", band_btn="Contact us today",
  welcome="Welcome to the East to west Mining and construction solutions website! Explore our comprehensive solutions tailored to meet your project needs with excellence and reliability. Whether you're seeking maintenance services, construction solutions, or granular products, we're here to support you every step of the way. Enjoy your visit!",
  services_h="Services & Solutions",
  services_p="Lesage Transport offers comprehensive solutions for all your project needs, from maintenance and construction to granular product services. With a commitment to excellence and reliability, we deliver efficient and effective solutions tailored to ensure your project's success. Trust Lesage Transport as your partner for seamless execution and dependable service, every step of the way.",
  blocks=[
   ("Maintenance Labour", ["EWMC primarily offers mechanic maintenance services to mining industry and its suppliers. Our value proposition is simply this: exceptional work completed by skilled, certified and/or experienced personnel, including mechanics, welders and labourers.", "Our team completes both short-term jobs and long-term contracts for our trusted clients at one of two locations, either at our service center in Fermont located at or on-site at the client’s place of business."], "maintenance-worker.jpg", "services/labor-service/", False),
   ("Parts", ["EWMC has a very unique method of sourcing parts, supplies and inputs, such as oils and lubricants – and at record delivery times.", "Whether for light-duty or heavy-duty vehicles, heavy and specialized machinery, hydraulic hoses and fittings and any related supplies, EWMC receives everything quickly, so repairs and maintenance are completed without delay."], "parts-combine.jpg", "produc/part-supplies-lubes/", True),
   ("Service Vehicules", ["Our fleet of service vehicles are comprehensively equipped to respond to the majority of on-site and roadside service calls, including compressor, tools and impacts, advanced OCM diagnostics and programming, welding, oils and lubricants and more."], "service-truck.jpg", "services/", False),
   ("Emergency and roadside", ["Despite frequent long-term and on-call operations on-site, EWMC reserves a portion of its service trucks for emergency and roadside assistance. EWMC is available 24 hours daily, all year round, to respond to emergency calls, between Baie-Comeau and Happy Valley-Goose Bay."], "emergency-roadside.jpg", "services/", True),
  ],
  about_h="About Us",
  about_p="At East to West Mining Construction Solution, we pride ourselves on being a leading provider of comprehensive solutions for a wide range of project needs. With years of industry experience, our team is committed to meeting and exceeding our clients' expectations. We understand the importance of efficiency, safety, and customer satisfaction, and strive to uphold these values in every project. As part of GESTNORD Investments, we believe in the importance of our employees as our greatest asset. We are dedicated to creating an environment where talent is nurtured, creativity is encouraged, and professional growth is paramount. When you join our team, you can expect a supportive and collaborative work culture that fosters personal and professional development. Welcome to East to West Mining Construction Solution, where excellence is our standard and your success is our priority.",
  hiring="We're hiring",
  hiring_p="Join GESTNORD Investments to be part of a dynamic team shaping multiple industries. We seek talented individuals who share our passion for excellence, innovation, and growth. Explore our job opportunities and take your career to the next level with us. We look forward to welcoming you to our team! For information on available jobs at Lesage Transport, visit the GESTNORD website. We offer diverse opportunities across mining, construction, transportation, and real estate investment sectors.",
  view_careers="View careers page", apply="Apply online",
  news_h="Most Recent News"),
 "produc": dict(title="Products", desc="Products from East to West Mining and Construction Solutions: OEM parts, supplies, Ford parts and Alfagomma hydraulic.",
  rows=[("OEM Parts","produc/part-supplies-lubes/"),("Supplies","produc/supplies/"),("Ford parts","produc/ford-parts/"),("Alfagomma Hydraulic","produc/alfagomma-hydraulic/")],
  row_p="Mechanical Maintenance division offers advanced repair, maintenance and diagnostic services for light and heavy duty vehicles of mining companies and their suppliers. Our services are offered at our Fermont Service Center, on roadside and on-site at our mining client premesis."),
 "parts": dict(title="Oem parts", h="Parts", crumb="Oem parts",
  desc="Parts services from East to West Mining and Construction Solutions: general parts, shipping, handling and delivery.",
  p="We provide parts services, allowing our clients to access a wide range of components for their projects without the need for long-term investment or ownership. Our inventory includes various types of parts tailored to different construction, maintenance, or operational needs. Whether you require specific components, general parts, or specialized items, we offer flexible options to suit your requirements. Our parts services include shipping, handling, and delivery, ensuring that you receive what you need, when you need it.",
  g1="Parts – General", g1_items=["Non-Inventory","Chargeback"],
  g2="Parts-Shipping,handing and delivery", g2_items=["Shipping","Handing","Delivery"]),
 "supplies": dict(title="Supplies", h="Supplies", desc="Supply services from East to West Mining and Construction Solutions: parts, supplies and lubricants.",
  p="We provide supply services, allowing our clients to access a wide range of parts, supplies, and lubricants for their projects without the need for long-term investment or permanent stock ownership. Our supply inventory includes various types of parts and consumables tailored to different construction, maintenance, or operational needs. Whether you require specific parts, general supplies, or specialized lubricants, we offer flexible options to meet your requirements. Our supply services also include the shipping, handling, and delivery of products, ensuring that you receive what you need, when you need it.",
  g1="Shop Supplies (former)", g1_items=["Shop supplies"]),
 "ford": dict(title="Ford Parts", h="Fort Parts", desc="Genuine Ford parts from East to West Mining and Construction Solutions.",
  p="At East & West Mining Construction, we provide top-quality genuine Ford parts for your equipment. With our extensive inventory and expertise, we offer reliable solutions tailored to your maintenance and repair needs. Trust our commitment to quality and customer satisfaction to keep your equipment running smoothly."),
 "alfa": dict(title="Alfagomma Hydraulic", h="Alfagomma Hydraulic", desc="Alfagomma hydraulic hoses and fittings from East to West Mining and Construction Solutions.",
  p="At East & West Mining Construction, we offer premium Alfagomma hydraulic parts for your machinery. With Alfagomma's renowned quality and reliability, our hydraulic parts ensure optimal performance and durability for your equipment. Trust our commitment to excellence to keep your operations running smoothly."),
 "services": dict(title="Services", desc="Services from East to West Mining and Construction Solutions: labor service, SAAQ service and Sauvageau service.",
  rows=[("Labor service","services/labor-service/","The Labor Service is crucial for effective human resource management within our organization. It focuses on recruitment, employee training and development, and ensures compliance with labor laws. Our mission is to create a harmonious and productive work environment, promote employee well-being, and optimize HR processes to support the company's strategic goals."),
        ("SAAQ service","services/saaq-service/","The SAAQ Service is dedicated to ensuring effective human resource management within our organization. Our focus includes recruitment, employee training and development, and ensuring compliance with labor laws. Our mission is to foster a harmonious and productive work environment, promote employee well-being, and optimize HR processes to support SAAQ's strategic objectives."),
        ("Sauvageau service","services/sauvageau-service/","The Sauvageau Service is dedicated to ensuring effective human resource management within our organization. Our focus includes recruitment, employee training and development, and ensuring compliance with labor laws. Our mission is to foster a harmonious and productive work environment, promote employee well-being, and optimize HR processes to support Sauvageau's strategic objectives.")]),
 "labor": dict(title="Labor service", desc="Labour, towing and labor rental services from East to West Mining and Construction Solutions.",
  blocks=[
   dict(h="Labour", img="maintenance-worker.jpg", p="At East to West Mining and Contruction Solutions inc. , we offer skilled labor to support our clients' projects. Whether it's excavation, equipment operation, or other construction-related tasks, our team is here to assist you in executing your projects efficiently and effectively. Please, contact us to request a quote.", cols="c4",
        items=[("Operation","operator.jpg",["Regular"]),("Maintenance Mechanic","mechanic.jpg",["Regular"]),("Welding","welder.jpg",["Regular"]),("Driling equipment maintenance","machinist.jpg",["Regular"])]),
   dict(h="Towing", img="towing.jpg", p="Our towing service provides fast and reliable assistance for both heavy and light vehicles. We ensure safe and efficient interventions, addressing your transport and breakdown needs. With our expertise, your vehicles are in good hands.", cols="c4",
        items=[("Heavy","construction-workers.jpg",["Regular"]),("Light","mechanic.jpg",["Regular"])]),
   dict(h="Labor rental", img="labor-rental.jpg", p="Our labor rental service provides skilled professionals to meet your needs in maintenance, equipment operations, welding, and more. We ensure reliable expertise and optimal flexibility for your projects, guaranteeing efficiency and quality service.", cols="c4",
        items=[("Rental-Daily","construction-workers.jpg",["Regular"]),("Rental – Mechanic","mechanic.jpg",["Regular"]),("Rental – Welder","welder.jpg",["Regular"]),("Rental – Machinist","machinist.jpg",["Regular"]),("Rental-Small Equipment","parts-shelves.jpg",["Regular"])]),
  ]),
 "saaq": dict(title="Saaq service", h="SAAQ service", desc="SAAQ services from East to West Mining and Construction Solutions: vehicle stickers, fees and inspections.",
  p="The Société de l'assurance automobile du Québec (SAAQ) offers various services to support businesses like East to West Mining and Construction Solutions.",
  groups=[("Thumbnail","saaq-inspection.png",["Service – SAAQ –Vehicle sticker","Service – SAAQ – Trailer sticker"]),
          ("Cost","saaq-cost.jpg",["Service – SAAQ – Cleaning fees","Service – SAAQ – Inspection fees with travel","Service – SAAQ – Reinspection fees for compliance purposes"]),
          ("inspection","saaq-checklist.jpg",["Service – SAAQ – Heavy vehicle inspection","Service – SAAQ – Light vehicle inspection","Service – SAAQ – Semi-trailer inspection","Service – SAAQ – Trailer inspection"])]),
 "sauvageau": dict(title="Sauvageau Service", desc="Sauvageau Service — East to West Mining and Construction Solutions."),
 "news": dict(title="News", desc="News from East to West Mining and Construction Solutions.",
  post_title="Nous embauchons", excerpt="Nous sommes à la recherche d’excellents candidats pour remplir plusieurs postes, incluant des mécani...", day="15", mon="Mar"),
 "post": dict(title="Nous embauchons", h1="Blog", cat="Embauche", by="Posted by", date="On 2018-03-15",
  desc="Nous embauchons — East to West Mining and Construction Solutions is looking for mechanics, heavy equipment operators, welders and supervisors.",
  paras=["Nous sommes à la recherche d’excellents candidats pour remplir plusieurs postes, incluant des mécaniciens et opérateurs de machinerie lourde, ainsi que des soudeurs et superviseurs.",
         "East to West Mining and Construction Solutions est fier d’annoncer que nous sommes en forte croissance. Notre succès continu demande la participation de la main d’oeuvre expérimentée et qualifiée.",
         "En tant que compagnie nationale, nous recherchons des candidats de haute qualité provenant de l’industrie minière et de la construction. Consultez notre site web régulièrement pour les postes disponibles et notre page Facebook pour les actualités récentes."],
  jobs_h="Postes disponibles:", jobs=["Mécaniciens","Opérateurs de machinerie lourde","Soudeurs","Superviseurs de chantier minier","Superviseurs de chantier de construction"]),
 "careers": dict(title="Careers", desc="Careers at GESTNORD — East to West Mining and Construction Solutions.",
  nav1="GESTNORD as an employer", nav2="Careers at GESTNORD",
  h1="GESTNORD as an Employer",
  intro="At GESTNORD Investments, we believe that our employees are our greatest asset. As an employer, we strive to create an environment where talent is nurtured, creativity is encouraged, and professional growth is paramount. Here’s what you can expect when you join our team:",
  why="Why Choose Us?",
  f1=[("Commitment to Excellence","Join a team that sets high standards and strives for continuous improvement. Excellence is at the core of our culture, whether you’re working on projects, collaborating with colleagues, or interacting with clients."),
      ("Supportive Work Environment","Work alongside talented professionals in a supportive environment where collaboration and teamwork are valued. Our inclusive culture encourages open communication and the sharing of ideas."),
      ("Professional Development","Invest in your growth and development with training programs, mentorship opportunities, and resources. Whether you’re a recent graduate or an experienced professional, we support your journey to success.")],
  f2=[("Work-Life Balance","We prioritize your well-being while achieving business goals. Enjoy a supportive environment that helps you balance your personal and professional life effectively."),
      ("Impactful Work","Make a meaningful difference in driving the company’s success and impacting industries. Whether in strategic decision-making or operational activities, your work matters."),
      ("Opportunities for Advancement","Grow your career with opportunities for advancement and recognition of hard work. Internal mobility allows you to take on new challenges and expand your responsibilities.")],
  join_h="Join the Family!",
  join_p="Join us at GESTNORD Investments and become part of a dynamic team that is shaping the future of multiple industries. We are always looking for talented individuals who share our passion for excellence, innovation, and growth. Explore our current job opportunities and take the next step in your career with us. We look forward to welcoming you to our team!",
  h2="Careers at GESTNORD",
  p2="All information about available jobs at East to West can now be found on the GESTNORD website. At GESTNORD Investments, we offer a wide range of opportunities across our diverse portfolio, including roles in mining, construction, transportation, and real estate investment. Explore how you can grow your career with us and make a significant impact in your field. Join us to be part of a team that values excellence, innovation, and professional development.",
  card_h="GESTNORD",
  card_p="Join a team at the forefront of mining and construction, offering innovative solutions and unparalleled expertise. Explore career opportunities that allow you to contribute to high-quality projects and make a lasting impact in the industry. We are looking for professionals who are passionate about safety, sustainability, and delivering excellence. Here, you will have the chance to work on cutting-edge projects that shape the future of mining and construction.",
  learn="Learn more", apply="Apply online"),
 "contact": dict(title="Contact Us", desc="Contact East to West Mining and Construction Solutions — 34 Rue du Camp, Fermont, QC.",
  h="East to West",
  p1="We value open communication and are here to assist you with any inquiries or information you may need. Whether you're a potential client, partner, investor, or just interested in learning more about East to West Mining and Construction Solutions and our portfolio of companies, we're ready to connect with you. We invite you to contact our head office for any informtaion regarding",
  link="East to West Mining and Construction solutions",
  head="Head Office", head_p="Learn more about our services and what we can do for you!",
  social="Our Socials",
  social_p="Stay connected with East to West Mining and Construction solutions through our social media channels. Follow us to get the latest updates on our projects, company news, and industry insights. We value engaging with our community and stakeholders, and our social platforms are the perfect place to start a conversation, share ideas, and stay informed about our ongoing initiatives. Join us online to see behind-the-scenes glimpses of our work and to participate in discussions about industry trends and innovations.",
  handle="@East to West Mining and Construction Solution on all platforms."),
},
}

T["fr"] = {
 "enterprise": dict(title="Entreprise", h1="Entreprise",
  desc="East to West Mining and Construction Solutions inc. — entretien, pièces, fournitures et véhicules de service pour l’industrie minière à Fermont (Québec).",
  band_text="Obtenez une consultation et une estimation gratuites pour votre projet!", band_btn="Contactez-nous dès aujourd’hui",
  welcome="Bienvenue sur le site d’East to West Mining and Construction Solutions! Découvrez nos solutions complètes, conçues pour répondre aux besoins de votre projet avec excellence et fiabilité. Que vous recherchiez des services d’entretien, des solutions de construction ou des produits granulaires, nous sommes là pour vous accompagner à chaque étape. Bonne visite!",
  services_h="Services et solutions",
  services_p="East to West Mining and Construction Solutions offre des solutions complètes pour tous les besoins de votre projet, de l’entretien et de la construction aux services de produits granulaires. Soucieux d’offrir excellence et fiabilité, nous proposons des solutions efficaces et efficientes, adaptées pour assurer la réussite de votre projet. Faites confiance à East to West comme partenaire pour une exécution sans faille et un service fiable, à chaque étape.",
  blocks=[
   ("Main-d’œuvre en entretien", ["EWMC offre principalement des services d’entretien mécanique à l’industrie minière et à ses fournisseurs. Notre proposition de valeur est simple : un travail exceptionnel réalisé par du personnel qualifié, certifié et expérimenté, notamment des mécaniciens, des soudeurs et des manœuvres.", "Notre équipe réalise aussi bien des travaux à court terme que des contrats à long terme pour ses clients de confiance, à l’un ou l’autre de deux endroits : à notre centre de service de Fermont ou directement sur le site du client."], "maintenance-worker.jpg", "services/labor-service/", False),
   ("Pièces", ["EWMC dispose d’une méthode bien particulière pour s’approvisionner en pièces, en fournitures et en intrants, comme les huiles et les lubrifiants — et ce, dans des délais de livraison records.", "Qu’il s’agisse de véhicules légers ou lourds, de machinerie lourde et spécialisée, de boyaux et de raccords hydrauliques ou de toute fourniture connexe, EWMC reçoit tout rapidement, afin que les réparations et l’entretien soient effectués sans délai."], "parts-combine.jpg", "produc/part-supplies-lubes/", True),
   ("Véhicules de service", ["Notre flotte de véhicules de service est entièrement équipée pour répondre à la majorité des appels de service sur le site et en bord de route : compresseur, outils et clés à chocs, diagnostic et programmation électroniques avancés, soudage, huiles et lubrifiants, et plus encore."], "service-truck.jpg", "services/", False),
   ("Urgence et assistance routière", ["Malgré de fréquentes opérations à long terme et sur appel sur les sites, EWMC réserve une partie de ses camions de service aux urgences et à l’assistance routière. EWMC est disponible 24 heures sur 24, toute l’année, pour répondre aux appels d’urgence entre Baie-Comeau et Happy Valley-Goose Bay."], "emergency-roadside.jpg", "services/", True),
  ],
  about_h="À propos de nous",
  about_p="Chez East to West Mining and Construction Solutions, nous sommes fiers d’être un fournisseur de premier plan de solutions complètes pour un large éventail de besoins de projets. Forte de nombreuses années d’expérience dans l’industrie, notre équipe s’engage à répondre aux attentes de ses clients et à les dépasser. Nous comprenons l’importance de l’efficacité, de la sécurité et de la satisfaction de la clientèle, et nous nous efforçons de respecter ces valeurs dans chaque projet. En tant que membre de GESTNORD Investissements, nous croyons que nos employés sont notre plus grande richesse. Nous avons à cœur de créer un environnement où le talent est cultivé, où la créativité est encouragée et où la croissance professionnelle est primordiale. En vous joignant à notre équipe, vous découvrirez une culture de travail solidaire et collaborative qui favorise le développement personnel et professionnel. Bienvenue chez East to West Mining and Construction Solutions, où l’excellence est notre norme et votre réussite, notre priorité.",
  hiring="Nous embauchons",
  hiring_p="Joignez-vous à GESTNORD Investissements pour faire partie d’une équipe dynamique qui façonne plusieurs industries. Nous recherchons des personnes talentueuses qui partagent notre passion pour l’excellence, l’innovation et la croissance. Découvrez nos offres d’emploi et faites passer votre carrière au niveau supérieur avec nous. Au plaisir de vous accueillir dans notre équipe! Pour en savoir plus sur les postes disponibles, visitez le site Web de GESTNORD. Nous offrons diverses possibilités dans les secteurs des mines, de la construction, du transport et de l’investissement immobilier.",
  view_careers="Voir la page carrières", apply="Postuler en ligne",
  news_h="Nouvelles récentes"),
 "produc": dict(title="Produits", desc="Produits d’East to West Mining and Construction Solutions : pièces d’origine, fournitures, pièces Ford et hydraulique Alfagomma.",
  rows=[("Pièces d’origine","produc/part-supplies-lubes/"),("Fournitures","produc/supplies/"),("Pièces Ford","produc/ford-parts/"),("Hydraulique Alfagomma","produc/alfagomma-hydraulic/")],
  row_p="Notre division d’entretien mécanique offre des services avancés de réparation, d’entretien et de diagnostic pour les véhicules légers et lourds des sociétés minières et de leurs fournisseurs. Nos services sont offerts à notre centre de service de Fermont, en bord de route et sur les sites de nos clients miniers."),
 "parts": dict(title="Pièces d’origine", h="Pièces", crumb="Pièces d’origine",
  desc="Services de pièces d’East to West Mining and Construction Solutions : pièces générales, expédition, manutention et livraison.",
  p="Nous offrons des services de pièces qui permettent à nos clients d’accéder à un large éventail de composants pour leurs projets, sans avoir à investir à long terme ni à en être propriétaires. Notre inventaire comprend divers types de pièces adaptées à différents besoins de construction, d’entretien ou d’exploitation. Que vous ayez besoin de composants précis, de pièces générales ou d’articles spécialisés, nous offrons des options flexibles adaptées à vos exigences. Nos services de pièces comprennent l’expédition, la manutention et la livraison, afin que vous receviez ce dont vous avez besoin, au moment où vous en avez besoin.",
  g1="Pièces – Général", g1_items=["Hors inventaire", "Refacturation"],
  g2="Pièces – Expédition, manutention et livraison", g2_items=["Expédition", "Manutention", "Livraison"]),
 "supplies": dict(title="Fournitures", h="Fournitures", desc="Services de fournitures d’East to West Mining and Construction Solutions : pièces, fournitures et lubrifiants.",
  p="Nous offrons des services de fournitures qui permettent à nos clients d’accéder à un large éventail de pièces, de fournitures et de lubrifiants pour leurs projets, sans avoir à investir à long terme ni à conserver un stock permanent. Notre inventaire de fournitures comprend divers types de pièces et de consommables adaptés à différents besoins de construction, d’entretien ou d’exploitation. Que vous ayez besoin de pièces précises, de fournitures générales ou de lubrifiants spécialisés, nous offrons des options flexibles pour répondre à vos exigences. Nos services de fournitures comprennent également l’expédition, la manutention et la livraison des produits, afin que vous receviez ce dont vous avez besoin, au moment où vous en avez besoin.",
  g1="Fournitures d’atelier", g1_items=["Fournitures d’atelier"]),
 "ford": dict(title="Pièces Ford", h="Pièces Ford", desc="Pièces Ford d’origine offertes par East to West Mining and Construction Solutions.",
  p="Chez East to West Mining and Construction Solutions, nous fournissons des pièces Ford d’origine de qualité supérieure pour votre équipement. Grâce à notre vaste inventaire et à notre expertise, nous offrons des solutions fiables adaptées à vos besoins d’entretien et de réparation. Faites confiance à notre engagement envers la qualité et la satisfaction de la clientèle pour assurer le bon fonctionnement de votre équipement."),
 "alfa": dict(title="Hydraulique Alfagomma", h="Hydraulique Alfagomma", desc="Boyaux et raccords hydrauliques Alfagomma offerts par East to West Mining and Construction Solutions.",
  p="Chez East to West Mining and Construction Solutions, nous offrons des pièces hydrauliques Alfagomma haut de gamme pour votre machinerie. Reconnues pour leur qualité et leur fiabilité, les pièces hydrauliques Alfagomma assurent un rendement optimal et une grande durabilité à votre équipement. Faites confiance à notre engagement envers l’excellence pour assurer le bon fonctionnement de vos opérations."),
 "services": dict(title="Services", desc="Services d’East to West Mining and Construction Solutions : main-d’œuvre, service SAAQ et service Sauvageau.",
  rows=[("Service de main-d’œuvre","services/labor-service/","Notre service de main-d’œuvre met à votre disposition du personnel qualifié pour soutenir vos projets : opération d’équipement, entretien mécanique, soudage et entretien d’équipement de forage. Nous offrons également des services de remorquage et de location de main-d’œuvre, à la journée ou selon vos besoins."),
        ("Service SAAQ","services/saaq-service/","Notre service SAAQ vous accompagne dans vos démarches liées à la Société de l’assurance automobile du Québec : vignettes de véhicule et de remorque, frais de service et inspections de véhicules lourds, de véhicules légers, de semi-remorques et de remorques."),
        ("Service Sauvageau","services/sauvageau-service/","Renseignez-vous sur notre service Sauvageau. Communiquez avec notre équipe pour en savoir plus sur ce service et sur la façon dont nous pouvons répondre aux besoins de votre projet.")]),
 "labor": dict(title="Service de main-d’œuvre", desc="Services de main-d’œuvre, de remorquage et de location de main-d’œuvre d’East to West Mining and Construction Solutions.",
  blocks=[
   dict(h="Main-d’œuvre", img="maintenance-worker.jpg", p="Chez East to West Mining and Construction Solutions inc., nous offrons une main-d’œuvre qualifiée pour soutenir les projets de nos clients. Qu’il s’agisse d’excavation, d’opération d’équipement ou d’autres tâches liées à la construction, notre équipe est là pour vous aider à réaliser vos projets de façon efficace et efficiente. Communiquez avec nous pour demander une soumission.", cols="c4",
        items=[("Opération","operator.jpg",["Régulier"]),("Mécanicien d’entretien","mechanic.jpg",["Régulier"]),("Soudage","welder.jpg",["Régulier"]),("Entretien d’équipement de forage","machinist.jpg",["Régulier"])]),
   dict(h="Remorquage", img="towing.jpg", p="Notre service de remorquage offre une assistance rapide et fiable pour les véhicules lourds et légers. Nous assurons des interventions sécuritaires et efficaces pour répondre à vos besoins de transport et de dépannage. Grâce à notre expertise, vos véhicules sont entre bonnes mains.", cols="c4",
        items=[("Lourd","construction-workers.jpg",["Régulier"]),("Léger","mechanic.jpg",["Régulier"])]),
   dict(h="Location de main-d’œuvre", img="labor-rental.jpg", p="Notre service de location de main-d’œuvre met à votre disposition des professionnels qualifiés pour répondre à vos besoins en entretien, en opération d’équipement, en soudage et plus encore. Nous assurons une expertise fiable et une flexibilité optimale pour vos projets, gage d’efficacité et de qualité de service.", cols="c4",
        items=[("Location – À la journée","construction-workers.jpg",["Régulier"]),("Location – Mécanicien","mechanic.jpg",["Régulier"]),("Location – Soudeur","welder.jpg",["Régulier"]),("Location – Machiniste","machinist.jpg",["Régulier"]),("Location – Petit équipement","parts-shelves.jpg",["Régulier"])]),
  ]),
 "saaq": dict(title="Service SAAQ", h="Service SAAQ", desc="Services SAAQ d’East to West Mining and Construction Solutions : vignettes, frais et inspections.",
  p="La Société de l’assurance automobile du Québec (SAAQ) offre divers services pour soutenir les entreprises comme East to West Mining and Construction Solutions.",
  groups=[("Vignettes","saaq-inspection.png",["Service – SAAQ – Vignette de véhicule","Service – SAAQ – Vignette de remorque"]),
          ("Coûts","saaq-cost.jpg",["Service – SAAQ – Frais de nettoyage","Service – SAAQ – Frais d’inspection avec déplacement","Service – SAAQ – Frais de réinspection aux fins de conformité"]),
          ("Inspection","saaq-checklist.jpg",["Service – SAAQ – Inspection de véhicule lourd","Service – SAAQ – Inspection de véhicule léger","Service – SAAQ – Inspection de semi-remorque","Service – SAAQ – Inspection de remorque"])]),
 "sauvageau": dict(title="Service Sauvageau", desc="Service Sauvageau — East to West Mining and Construction Solutions.",
  p="Pour en savoir plus sur notre service Sauvageau, communiquez avec notre équipe."),
 "news": dict(title="Nouvelles", desc="Nouvelles d’East to West Mining and Construction Solutions.",
  post_title="Nous embauchons", excerpt="Nous sommes à la recherche d’excellents candidats pour remplir plusieurs postes, incluant des mécani...", day="15", mon="Mars"),
 "post": dict(title="Nous embauchons", h1="Blogue", cat="Embauche", by="Publié par", date="Le 2018-03-15",
  desc="Nous embauchons — East to West Mining and Construction Solutions est à la recherche de mécaniciens, d’opérateurs de machinerie lourde, de soudeurs et de superviseurs.",
  paras=["Nous sommes à la recherche d’excellents candidats pour remplir plusieurs postes, incluant des mécaniciens et opérateurs de machinerie lourde, ainsi que des soudeurs et superviseurs.",
         "East to West Mining and Construction Solutions est fier d’annoncer que nous sommes en forte croissance. Notre succès continu demande la participation de la main d’oeuvre expérimentée et qualifiée.",
         "En tant que compagnie nationale, nous recherchons des candidats de haute qualité provenant de l’industrie minière et de la construction. Consultez notre site web régulièrement pour les postes disponibles et notre page Facebook pour les actualités récentes."],
  jobs_h="Postes disponibles:", jobs=["Mécaniciens","Opérateurs de machinerie lourde","Soudeurs","Superviseurs de chantier minier","Superviseurs de chantier de construction"]),
 "careers": dict(title="Carrières", desc="Carrières chez GESTNORD — East to West Mining and Construction Solutions.",
  nav1="GESTNORD comme employeur", nav2="Carrières chez GESTNORD",
  h1="GESTNORD comme employeur",
  intro="Chez GESTNORD Investissements, nous croyons que nos employés sont notre plus grande richesse. Comme employeur, nous nous efforçons de créer un environnement où le talent est cultivé, où la créativité est encouragée et où la croissance professionnelle est primordiale. Voici ce à quoi vous pouvez vous attendre en vous joignant à notre équipe :",
  why="Pourquoi nous choisir?",
  f1=[("Engagement envers l’excellence","Joignez-vous à une équipe qui établit des normes élevées et vise l’amélioration continue. L’excellence est au cœur de notre culture, que vous travailliez sur des projets, collaboriez avec vos collègues ou interagissiez avec les clients."),
      ("Milieu de travail stimulant","Travaillez aux côtés de professionnels talentueux dans un environnement où la collaboration et le travail d’équipe sont valorisés. Notre culture inclusive encourage la communication ouverte et le partage d’idées."),
      ("Développement professionnel","Investissez dans votre croissance et votre développement grâce à des programmes de formation, à des occasions de mentorat et à diverses ressources. Que vous soyez un nouveau diplômé ou un professionnel expérimenté, nous soutenons votre parcours vers la réussite.")],
  f2=[("Conciliation travail-vie personnelle","Nous accordons la priorité à votre bien-être tout en atteignant nos objectifs d’affaires. Profitez d’un environnement favorable qui vous aide à concilier efficacement votre vie personnelle et votre vie professionnelle."),
      ("Travail porteur de sens","Contribuez de façon significative à la réussite de l’entreprise et ayez un impact sur les industries. Qu’il s’agisse de décisions stratégiques ou d’activités opérationnelles, votre travail compte."),
      ("Possibilités d’avancement","Faites progresser votre carrière grâce à des possibilités d’avancement et à la reconnaissance du travail bien fait. La mobilité interne vous permet de relever de nouveaux défis et d’élargir vos responsabilités.")],
  join_h="Joignez-vous à la famille!",
  join_p="Joignez-vous à GESTNORD Investissements et faites partie d’une équipe dynamique qui façonne l’avenir de plusieurs industries. Nous sommes toujours à la recherche de personnes talentueuses qui partagent notre passion pour l’excellence, l’innovation et la croissance. Découvrez nos offres d’emploi actuelles et franchissez la prochaine étape de votre carrière avec nous. Au plaisir de vous accueillir dans notre équipe!",
  h2="Carrières chez GESTNORD",
  p2="Toute l’information sur les postes disponibles chez East to West se trouve désormais sur le site Web de GESTNORD. Chez GESTNORD Investissements, nous offrons un large éventail de possibilités dans l’ensemble de notre portefeuille diversifié, notamment des postes dans les mines, la construction, le transport et l’investissement immobilier. Découvrez comment vous pouvez faire progresser votre carrière avec nous et avoir un impact significatif dans votre domaine. Joignez-vous à une équipe qui valorise l’excellence, l’innovation et le développement professionnel.",
  card_h="GESTNORD",
  card_p="Joignez-vous à une équipe à l’avant-garde des secteurs minier et de la construction, qui offre des solutions novatrices et une expertise inégalée. Découvrez des possibilités de carrière qui vous permettront de contribuer à des projets de grande qualité et d’avoir un impact durable dans l’industrie. Nous recherchons des professionnels passionnés par la sécurité, la durabilité et l’excellence. Vous aurez ici la chance de travailler sur des projets de pointe qui façonnent l’avenir des mines et de la construction.",
  learn="En savoir plus", apply="Postuler en ligne"),
 "contact": dict(title="Contactez-nous", desc="Contactez East to West Mining and Construction Solutions — 34, rue du Camp, Fermont (Québec).",
  h="East to West",
  p1="Nous accordons une grande importance à une communication ouverte et nous sommes là pour répondre à toutes vos demandes ou questions. Que vous soyez un client potentiel, un partenaire, un investisseur ou simplement intéressé à en savoir plus sur East to West Mining and Construction Solutions et notre portefeuille d’entreprises, nous sommes prêts à communiquer avec vous. Nous vous invitons à communiquer avec notre siège social pour toute information concernant",
  link="East to West Mining and Construction Solutions",
  head="Siège social", head_p="Apprenez-en plus sur nos services et sur ce que nous pouvons faire pour vous!",
  social="Nos réseaux sociaux",
  social_p="Restez en contact avec East to West Mining and Construction Solutions grâce à nos réseaux sociaux. Suivez-nous pour obtenir les dernières nouvelles sur nos projets, sur l’entreprise et sur l’industrie. Nous accordons de l’importance aux échanges avec notre communauté et nos parties prenantes, et nos plateformes sociales sont l’endroit idéal pour entamer une conversation, partager des idées et rester informé de nos initiatives en cours. Joignez-vous à nous en ligne pour découvrir les coulisses de notre travail et participer aux discussions sur les tendances et les innovations de l’industrie.",
  handle="@East to West Mining and Construction Solutions sur toutes les plateformes."),
}

# ---------------------------------------------------------------- page bodies
CAREERS_URL = "https://gestnord.ca/careers/"

def news_card(c, lang):
    t = T[lang]["news"]; u = UI[lang]
    return f'''<article class="news-card"><div class="thumbwrap"><a href="{c.l("nous-embauchons/")}">{img(c,"news-nous-embauchons.jpg",t["post_title"])}</a><span class="date"><b>{t["day"]}</b>{t["mon"]}</span></div>
<h3><a href="{c.l("nous-embauchons/")}">{e(t["post_title"])}</a></h3><p>{e(t["excerpt"])}</p><a class="more" href="{c.l("nous-embauchons/")}">{e(u["read"])}</a></article>'''

def build_enterprise(lang, sub):
    c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["enterprise"]; u = UI[lang]
    band = f'<div class="band"><div class="container"><p>{e(t["band_text"])}</p>{btn(c.l("contact-us/"), t["band_btn"])}</div></div>'
    blocks = []
    for h, ps, im, more, right in t["blocks"]:
        blocks.append(f'''<div class="split{" img-right" if right else ""}"><div class="media">{img(c, im, h)}</div>
<div><h3>{e(h)}</h3>{"".join(f"<p>{e(p)}</p>" for p in ps)}{btn(c.l(more), u["learn"], True)}{btn(c.l("contact-us/"), u["contactus"])}</div></div>''')
    body = f'''<section class="section tight"><div class="container"><p class="intro">{e(t["welcome"])}</p></div></section>
<hr class="rule">
<section class="section"><div class="container">
<h2 class="big">{e(t["services_h"])}</h2><p class="intro">{e(t["services_p"])}</p>
<div class="banner" style="margin-top:30px">{img(c,"services-roadwork.jpg",t["services_h"])}</div>
{"".join(blocks)}
</div></section>
<hr class="rule">
<section class="section about"><div class="container">
<h2 class="big">{e(t["about_h"])}</h2><p class="lead">{e(t["about_p"])}</p>
<div class="hiring"><div class="media">{img(c,"about-equipment.jpg",t["hiring"])}</div>
<div><p class="label">{e(t["hiring"])}</p><p>{e(t["hiring_p"])}</p>{btn(c.l("careers/"), t["view_careers"], True)}{btn(CAREERS_URL, t["apply"], ext=True)}</div></div>
</div></section>
<hr class="rule">
<section class="section"><div class="container"><h2 class="big">{e(t["news_h"])}</h2><div class="news-grid" style="margin-top:30px">{news_card(c, lang)}</div></div></section>'''
    crumbs = [("Enterprise" if lang == "en" else "Entreprise", "enterprise/")]
    return page(lang, sub, t["title"], t["h1"], t["desc"], crumbs, body, band=band)

def build_overview(lang, key, sub):
    c = Ctx(lang, f"{lang}/{sub}"); t = T[lang][key]; u = UI[lang]
    rows = []
    for r in t["rows"]:
        name, link = r[0], r[1]
        p = r[2] if len(r) > 2 else t["row_p"]
        rows.append(f'''<div class="row"><a class="tile" href="{c.l(link)}">{img(c,"logo-ewmc-stacked.png",name)}</a>
<div><h3>{e(name)}</h3><p>{e(p)}</p>{btn(c.l(link), u["learn"], True)}{btn(c.l("contact-us/"), u["contactus"])}</div></div>''')
    label = u["navlabels"]["produc" if key == "produc" else "services"]
    body = f'<section class="section"><div class="container"><div class="rows">{"".join(rows)}</div></div></section>'
    return page(lang, sub, t["title"], label, t["desc"], [(label, sub)], body)

def group_html(c, title, im, items):
    lis = "".join(f"<li>{e(i)}</li>" for i in items)
    return f'<div class="item"><h4>{e(title)}</h4>{img(c, im, title, "thumb")}<ul class="acc">{lis}</ul></div>'

def build_parts(lang):
    sub = "produc/part-supplies-lubes/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["parts"]; u = UI[lang]
    body = f'''<section class="section detail"><div class="container">
<h2>{e(t["h"])}</h2><p class="lead">{e(t["p"])}</p>
<div class="banner">{img(c,"maintenance-worker.jpg",t["h"])}</div>
<div class="block cols c3">
{group_html(c, t["g1"], "operator.jpg", t["g1_items"])}
{group_html(c, t["g2"], "shipping-delivery.jpg", t["g2_items"])}
</div>
<p>{btn(c.l("contact-us/"), u["contactservice"], True)}</p>
</div></section>'''
    P = u["navlabels"]["produc"]
    return page(lang, sub, t["title"], t["title"], t["desc"], [(P, "produc/"), (t["crumb"], sub)], body)

def build_supplies(lang):
    sub = "produc/supplies/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["supplies"]; u = UI[lang]
    body = f'''<section class="section detail"><div class="container">
<h2>{e(t["h"])}</h2><p class="lead">{e(t["p"])}</p>
<div class="banner">{img(c,"supplies-truck.jpg",t["h"])}</div>
<div class="block cols c4">{group_html(c, t["g1"], "supplies-trailer.jpg", t["g1_items"])}</div>
<p>{btn(c.l("contact-us/"), u["contactservice"], True)}</p>
</div></section>'''
    P = u["navlabels"]["produc"]
    return page(lang, sub, t["title"], t["title"], t["desc"], [(P, "produc/"), (t["title"], sub)], body)

def build_simple_product(lang, key, sub, im):
    c = Ctx(lang, f"{lang}/{sub}"); t = T[lang][key]; u = UI[lang]
    body = f'''<section class="section detail"><div class="container">
<h2>{e(t["h"])}</h2><p class="lead">{e(t["p"])}</p>
<div class="banner">{img(c, im, t["h"])}</div>
<p>{btn(c.l("contact-us/"), u["contactservice"], True)}</p>
</div></section>'''
    P = u["navlabels"]["produc"]
    return page(lang, sub, t["title"], t["title"], t["desc"], [(P, "produc/"), (t["title"], sub)], body)

def build_labor(lang):
    sub = "services/labor-service/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["labor"]; u = UI[lang]
    out = []
    for b in t["blocks"]:
        items = "".join(f'<div class="item"><h4>{e(n)}</h4>{img(c, im, n, "thumb")}<ul class="acc">{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for n, im, xs in b["items"])
        out.append(f'''<div class="block"><h2>{e(b["h"])}</h2><p class="lead">{e(b["p"])}</p><div class="banner">{img(c, b["img"], b["h"])}</div>
<div class="cols {b["cols"]}">{items}</div>
<p style="margin-top:24px">{btn(c.l("contact-us/"), u["contactservice"], True)}</p></div>''')
    S = u["navlabels"]["services"]
    body = f'<section class="section detail"><div class="container">{"".join(out)}</div></section>'
    return page(lang, sub, t["title"], t["title"], t["desc"], [(S, "services/"), (t["title"], sub)], body)

def build_saaq(lang):
    sub = "services/saaq-service/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["saaq"]; u = UI[lang]
    groups = "".join(group_html(c, g, im, items) for g, im, items in t["groups"])
    body = f'''<section class="section detail"><div class="container">
<h2>{e(t["h"])}</h2><p class="lead">{e(t["p"])}</p>
<div class="banner">{img(c,"saaq-mechanic.jpg",t["h"])}</div>
<div class="block cols c3">{groups}</div>
<p>{btn(c.l("contact-us/"), u["contactservice"], True)}</p>
</div></section>'''
    S = u["navlabels"]["services"]
    return page(lang, sub, t["title"], t["title"], t["desc"], [(S, "services/"), (t["title"], sub)], body)

def build_sauvageau(lang):
    sub = "services/sauvageau-service/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["sauvageau"]; u = UI[lang]
    S = u["navlabels"]["services"]
    if lang == "fr":
        inner = f'<p class="lead">{e(t["p"])}</p><p>{btn(c.l("contact-us/"), u["contactservice"], True)}</p>'
    else:
        inner = ""  # the source page is empty apart from its title
    body = f'<section class="section detail"><div class="container">{inner}</div></section>'
    return page(lang, sub, t["title"], t["title"], t["desc"], [(S, "services/"), (t["title"], sub)], body)

def build_news(lang):
    sub = "news/"; t = T[lang]["news"]; c = Ctx(lang, f"{lang}/{sub}")
    body = f'<section class="section"><div class="container"><div class="news-grid">{news_card(c, lang)}</div></div></section>'
    return page(lang, sub, t["title"], t["title"], t["desc"], [(t["title"], sub)], body)

def build_post(lang):
    sub = "nous-embauchons/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["post"]; u = UI[lang]
    paras = "".join(f"<p>{e(p)}</p>" for p in t["paras"])
    jobs = "".join(f"<li>{e(j)}</li>" for j in t["jobs"])
    body = f'''<section class="section"><div class="container"><article class="post">
<p><a class="more" href="{c.l("news/")}">{e(t["cat"])}</a></p>
<h2>{e(t["title"])}</h2>
<p class="meta">{e(t["by"])} Adam Normand · {e(t["date"])}</p>
{img(c,"news-nous-embauchons.jpg",t["title"],"featured")}
{paras}
<p>{e(t["jobs_h"])}</p><ul class="jobs">{jobs}</ul>
<p><a href="https://www.facebook.com/eastwestmining" rel="noopener">https://www.facebook.com/eastwestmining</a></p>
<p class="back"><a class="more" href="{c.l("news/")}">{e(u["back"])}</a></p>
</article></div></section>'''
    return page(lang, sub, t["title"], t["h1"], t["desc"], [(t["cat"], ""), (t["title"], sub)], body)

def build_careers(lang):
    sub = "careers/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["careers"]
    hero_extra = f'<p class="subnav"><a href="#whychooseus">{e(t["nav1"])}</a><a href="#careers">{e(t["nav2"])}</a></p>'
    feats = lambda fs: '<div class="features">' + "".join(f'<div class="feature"><h4>{e(a)}</h4><p>{e(b)}</p></div>' for a, b in fs) + '</div>'
    body = f'''<section class="section" id="whychooseus"><div class="container center">
<h2 class="big">{e(t["h1"])}</h2><p class="intro" style="margin:0 auto">{e(t["intro"])}</p>
<div style="text-align:left"><h3 style="margin-top:30px">{e(t["why"])}</h3>{feats(t["f1"])}
<h3 style="margin-top:34px">{e(t["why"])}</h3>{feats(t["f2"])}</div>
<div style="text-align:left;margin-top:34px"><h3>{e(t["join_h"])}</h3><p>{e(t["join_p"])}</p></div>
</div></section>
<hr class="rule">
<section class="section" id="careers"><div class="container center">
<h2 class="big">{e(t["h2"])}</h2><p class="intro" style="margin:0 auto">{e(t["p2"])}</p>
<div class="careers-row" style="text-align:left"><div class="tile">{img(c,"gestnord-logo-white.png","GESTNORD")}</div>
<div><h3>{e(t["card_h"])}</h3><p>{e(t["card_p"])}</p>{btn(CAREERS_URL, t["learn"], True, ext=True)}{btn(CAREERS_URL, t["apply"], ext=True)}</div></div>
</div></section>'''
    return page(lang, sub, t["title"], t["title"], t["desc"], [(t["title"], sub)], body, hero_extra=hero_extra)

def build_contact(lang):
    sub = "contact-us/"; c = Ctx(lang, f"{lang}/{sub}"); t = T[lang]["contact"]
    addr = "34 Rue du Camp, Fermont, QC G0G 1J0"
    body = f'''<section class="section detail"><div class="container center">
<h2 class="big">{e(t["h"])}</h2>
<p class="intro" style="margin:0 auto">{e(t["p1"])} <a href="{c.l("")}">{e(t["link"])}</a></p>
<div class="contact-grid" style="text-align:left">
<div><p class="small-title">{e(t["head"])}</p><p>{e(t["head_p"])}</p>
<ul class="contact-list">
<li><span class="ico">{ICO_PHONE}</span><a href="tel:+15145006017">514 500-6017</a></li>
<li><span class="ico">{ICO_MAIL}</span><a href="mailto:info@ewmc.ca">info@ewmc.ca</a></li>
<li><span class="ico">{ICO_PIN}</span><a href="{MAP_URL}" rel="noopener">{addr}</a></li>
</ul></div>
<div><p class="small-title">{e(t["social"])}</p><p>{e(t["social_p"])}</p><p>{e(t["handle"])}</p>
<div class="socials"><a href="https://www.facebook.com/eastwestmining" rel="noopener" aria-label="Facebook">{ICO_FB}</a><a href="https://www.linkedin.com/company/eastwestmining/" rel="noopener" aria-label="LinkedIn">{ICO_LI}</a></div></div>
</div>
</div></section>'''
    return page(lang, sub, t["title"], t["title"], t["desc"], [(t["title"], sub)], body)

# ---------------------------------------------------------------- redirects
def redirect(rel_dir, target, label):
    write(rel_dir + "index.html", f'''<!DOCTYPE html><html lang="fr-CA"><head><meta charset="utf-8"><title>Redirection</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head><body><p><a href="{target}">{e(label)}</a></p></body></html>
''')

CONTENT_SUBS = ["", "enterprise/", "produc/", "produc/part-supplies-lubes/", "produc/supplies/", "produc/ford-parts/",
                "produc/alfagomma-hydraulic/", "services/", "services/labor-service/", "services/saaq-service/",
                "services/sauvageau-service/", "news/", "careers/", "contact-us/", "nous-embauchons/"]

def up(rel_dir):
    d = rel_dir.count("/")
    return "../" * d if d else "./"

ROOT_INDEX = """<!doctype html>
<html lang="fr-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>East to West Mining and Construction Solutions Inc.</title>
<meta http-equiv="refresh" content="0; url=./fr/">
<link rel="canonical" href="./fr/">
<link rel="alternate" hreflang="fr-CA" href="./fr/">
<link rel="alternate" hreflang="en-CA" href="./en/">
<link rel="icon" href="./favicon.ico" sizes="any">
<script>location.replace("./fr/");</script>
</head>
<body>
<p><a href="./fr/">East to West Mining and Construction Solutions Inc. — Français</a> · <a href="./en/">English</a></p>
</body>
</html>
"""

def build_all():
    for lang in ("fr", "en"):
        write(f"{lang}/index.html", build_enterprise(lang, ""))
        write(f"{lang}/enterprise/index.html", build_enterprise(lang, "enterprise/"))
        write(f"{lang}/produc/index.html", build_overview(lang, "produc", "produc/"))
        write(f"{lang}/services/index.html", build_overview(lang, "services", "services/"))
        write(f"{lang}/produc/part-supplies-lubes/index.html", build_parts(lang))
        write(f"{lang}/produc/supplies/index.html", build_supplies(lang))
        write(f"{lang}/produc/ford-parts/index.html", build_simple_product(lang, "ford", "produc/ford-parts/", "ford-ranger.jpg"))
        write(f"{lang}/produc/alfagomma-hydraulic/index.html", build_simple_product(lang, "alfa", "produc/alfagomma-hydraulic/", "alfagomma-hydraulic.jpg"))
        write(f"{lang}/services/labor-service/index.html", build_labor(lang))
        write(f"{lang}/services/saaq-service/index.html", build_saaq(lang))
        write(f"{lang}/services/sauvageau-service/index.html", build_sauvageau(lang))
        write(f"{lang}/news/index.html", build_news(lang))
        write(f"{lang}/nous-embauchons/index.html", build_post(lang))
        write(f"{lang}/careers/index.html", build_careers(lang))
        write(f"{lang}/contact-us/index.html", build_contact(lang))
        # splash "Maintenance" page that WordPress served at /fr/ and /en/ -> home
        redirect(f"{lang}/maintenance/", "../", "East to West Mining and Construction Solutions")
    write("index.html", ROOT_INDEX)
    for sub in CONTENT_SUBS[1:] + ["maintenance/"]:
        tgt = "fr/" + ("" if sub in ("enterprise/", "maintenance/") else sub)
        redirect(sub, up(sub) + tgt, "East to West Mining and Construction Solutions")
    legacy = {
        "services/mechanical-maintenance/": "fr/services/labor-service/",
        "mechanical-maintenance/": "fr/services/labor-service/",
        "services/part-supplies-lubes/": "fr/produc/part-supplies-lubes/",
        "services/service-truck-roadside/": "fr/services/",
        "service-truck-roadside/": "fr/services/",
        "category/embauche/": "fr/news/",
        "fr/category/embauche/": "fr/news/",
        "en/category/embauche/": "en/news/",
    }
    for src, tgt in legacy.items():
        redirect(src, up(src) + tgt, "East to West Mining and Construction Solutions")
    write(".nojekyll", "")

if __name__ == "__main__":
    build_all()
    print("built")

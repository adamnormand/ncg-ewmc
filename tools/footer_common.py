# Shared Groupe GESTNORD footer (Gestnord template) for the division sites.
import html, os
e = html.escape

T = {
 "fr": dict(coords="Coordonnées", contact="Contact", divs="Nos divisions",
            rights="© Le Groupe GESTNORD Inc.", privacy="Politique de confidentialité", all_rights="Tous droits réservés.",
            about="{name} est un membre fier du Groupe GESTNORD, société de portefeuille diversifiée basée à Fermont qui sert quelques industries complémentaires dans le nord du Québec, de l’Ontario et du Nunavut."),
 "en": dict(coords="Contact details", contact="Contact", divs="Our divisions",
            rights="© Le Groupe GESTNORD Inc.", privacy="Privacy policy", all_rights="All rights reserved.",
            about="{name} is a proud member of Le Groupe GESTNORD Inc., a diversified holding company based in Fermont that serves several complementary industries in northern Quebec, Ontario and Nunavut."),
}
PRIVACY = {"fr": "https://gestnord.ca/politique-de-confidentialite/", "en": "https://gestnord.ca/en/politique-de-confidentialite/"}
DIVS = [("gnor", "Le Groupe GESTNORD", "https://gestnord.ca/"),
        ("ewmc", "East to West Mining Solutions", "https://ewmc.ca/"),
        ("lesa", "Lesage Transport", "https://lesagetransport.ca/"),
        ("immo", "Immofer Investissements", "https://immofer.ca/")]

SITES = {
 "immo": dict(
   name="Immofer Investissements Inc.", logo="logo-immofer-white.svg", alt="Immofer", lw=170, lh=61,
   map="https://www.google.com/maps/place/Immofer/@52.8045953,-67.0980276,15z/data=!4m6!3m5!1s0x4cf533f0b88c0001:0xc89fc51311e4179f!8m2!3d52.8045953!4d-67.0980276!16s%2Fg%2F11vytndqkv?entry=ttu",
   postal="G0G 1C0", tel="tel:+15818400112", phone="581-840-0112", email="info@immofer.ca",
   social=[("LinkedIn", "https://www.linkedin.com/company/immofer/about/")],
   nav={"fr": [("enterprise/", "Entreprise"), ("services/", "Services"), ("careers/", "Carrières"), ("contact-us/", "Contactez-nous")],
        "en": [("enterprise/", "Enterprise"), ("services/", "Services"), ("careers/", "Careers"), ("contact-us/", "Contact Us")]},
   credit={"fr": 'Photo d&#x27;en-tête : <a href="https://commons.wikimedia.org/wiki/File:Ville_de_Fermont.JPG" rel="noopener">Ville de Fermont</a>, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">CC BY-SA 3.0</a>',
           "en": 'Hero photo : <a href="https://commons.wikimedia.org/wiki/File:Ville_de_Fermont.JPG" rel="noopener">Ville de Fermont</a>, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">CC BY-SA 3.0</a>'}),
 "lesa": dict(
   name="Lesage Transport Ltée", logo="logo-lesage-white.png", alt="Lesage Transport", lw=190, lh=50,
   map="https://www.google.com/maps/search/?api=1&query=34+rue+du+Camp%2C+Fermont%2C+QC+G0G+1C0",
   postal="G0G 1C0", tel="tel:+14182873833", phone="(418) 287-3833", email="info@lesagetransport.ca",
   social=[("Facebook", "https://www.facebook.com/lesagetransport.ca/"), ("LinkedIn", "https://www.linkedin.com/company/lesagetransport/")],
   nav={"fr": [("enterprise/", "Entreprise"), ("services/", "Services"), ("careers2/", "Carrières"), ("contact-us-2/", "Contactez-nous")],
        "en": [("enterprise/", "Enterprise"), ("services/", "Services"), ("careers2/", "Careers"), ("contact-us-2/", "Contact us")]}),
 "ewmc": dict(
   name="East to West Mining and Construction Solutions Inc.", logo="logo-ewmc-white.png", alt="East to West Mining and Construction Solutions Inc.", lw=230, lh=50,
   map="https://www.google.com/maps/place/34+Rue+du+Camp,+Fermont,+QC+G0G+1J0/@52.8045953,-67.0980276,16z",
   postal="G0G 1J0", tel="tel:+15145006017", phone="(514) 500-6017", email="info@ewmc.ca",
   social=[("Facebook", "https://www.facebook.com/gestnord"), ("LinkedIn", "https://www.linkedin.com/company/gestnord/about/")],
   nav={"fr": [("", "Entreprise"), ("produc/", "Produits"), ("services/", "Services"), ("careers/", "Carrières"), ("contact-us/", "Contactez-nous")],
        "en": [("", "Enterprise"), ("produc/", "Products"), ("services/", "Services"), ("careers/", "Careers"), ("contact-us/", "Contact Us")]}),
}

def footer_html(site, lang, root, L):
    """root: relative prefix to site root (e.g. '../../'); L: prefix to language home (e.g. '../')."""
    s = SITES[site]; t = T[lang]
    home = L
    social = ""
    if s["social"]:
        social = '<br><span class="footer-social">' + ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in s["social"]) + '</span>'
    nav = "".join(f'<li><a href="{L}{p}">{e(lbl)}</a></li>' for p, lbl in s["nav"][lang])
    divs = ""
    for key, name, url in DIVS:
        if key == site:
            divs += f'<li><a href="{home}">{e(name)}</a></li>'
        else:
            divs += f'<li><a href="{url}" target="_blank" rel="noopener">{e(name)}</a></li>'
    credit = ""
    if "credit" in s:
        credit = f'<span class="photo-credit">{s["credit"][lang]}</span>'
    about = t["about"].format(name=s["name"])
    return f'''<footer class="site-footer"><div class="container footer-grid">
  <div class="footer-brand"><a href="{home}"><img src="{root}assets/images/{s["logo"]}" alt="{e(s["alt"])}" width="{s["lw"]}" height="{s["lh"]}" loading="lazy"></a><p>{e(about)}</p></div>
  <div><h3>{e(t["coords"])}</h3><address><a href="{s["map"]}" target="_blank" rel="noopener">34, rue du Camp,<br>Fermont (Québec)<br>{s["postal"]}</a><br><a href="{s["tel"]}">{s["phone"]}</a><br><a href="mailto:{s["email"]}">{s["email"]}</a>{social}</address></div>
  <div><h3>{e(t["contact"])}</h3><ul>{nav}</ul></div>
  <div><h3>{e(t["divs"])}</h3><ul>{divs}</ul></div>
</div>
<div class="container footer-bottom"><span>{e(t["rights"])}</span><a href="{PRIVACY[lang]}" target="_blank" rel="noopener">{e(t["privacy"])}</a><span>{e(t["all_rights"])}</span>{credit}</div>
</footer>'''

CSS = '''
/* ===== Footer: same single-level Groupe GESTNORD footer as gestnord.ca / ncg-gnor ===== */
.site-footer{background:#0a0a0a url("images/footer-bg.jpg") center/cover no-repeat;color:#bdbdbd;padding:64px 0 0;font-size:.92rem;position:relative;line-height:1.65}
.site-footer::before{content:"";position:absolute;inset:0;background:rgba(0,0,0,.55)}
.site-footer .container{position:relative;width:min(1220px,100% - 40px)}
.footer-grid{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.2fr;gap:36px;padding-bottom:40px}
.footer-brand img{width:250px;max-width:100%;height:auto;margin-bottom:18px}
.site-footer h3{color:#fff;text-transform:uppercase;font-size:.85rem;letter-spacing:.1em;margin:0 0 14px;font-weight:700;line-height:1.15}
.site-footer p{margin:0 0 1em}
.site-footer a{color:#bdbdbd;text-decoration:none}
.site-footer a:hover{color:#fff}
.site-footer ul{list-style:none;margin:0;padding:0}
.site-footer li{margin:0 0 6px}
.site-footer address{font-style:normal}
.footer-bottom{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;border-top:1px solid rgba(255,255,255,.15);padding:18px 0;font-size:.82rem}
.footer-bottom .photo-credit{flex-basis:100%;text-align:center;font-size:.7rem;opacity:.6;margin-top:-6px}
.footer-bottom .photo-credit a{color:inherit;text-decoration:underline}
@media (max-width:980px){.footer-grid{grid-template-columns:1fr 1fr}}
@media (max-width:600px){.footer-grid{grid-template-columns:1fr}}
'''

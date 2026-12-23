#!/usr/bin/env python3
"""Generateur du site Ateliers Bigata (Python 3, sans dependance).

    python3 tools/build.py

Les textes sont dans tools/pages.py, au format [[francais||english||russe]].
Le script ecrit les pages FR a la racine, EN dans en/, RU dans ru/,
le sitemap, robots.txt et les redirections des anciennes adresses .html.
Ne pas modifier a la main les fichiers index.html generes.
"""
import datetime, html, json, os, re, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from pages import PAGES, NAV, SITE  # noqa: E402

LANGS = ("fr", "en", "ru")
LOCALE = {"fr": "fr_FR", "en": "en_US", "ru": "ru_RU"}
TODAY = datetime.date.today().isoformat()


def pick(text, lang):
    """Garde la langue voulue dans chaque [[fr||en||ru]]."""
    def one(m):
        parts = m.group(1).split("||")
        if len(parts) != 3:
            raise SystemExit("Traduction incomplete : " + m.group(0)[:120])
        return parts[LANGS.index(lang)].strip()
    return re.sub(r"\[\[(.*?)\]\]", one, text, flags=re.S)


def typo(markup, lang):
    """Espaces insecables francaises, uniquement dans le texte visible."""
    if lang == "ru":
        return re.sub(r">[^<]+<", lambda m: re.sub(r"(\d) (\d{3}\b|м²|минут|техник|недель|рабочих)", "\\1\u00a0\\2", m.group(0)), markup)
    if lang != "fr":
        return markup
    out, skip = [], False
    for part in re.split(r"(<[^>]+>)", markup):
        if part.startswith("<"):
            if re.match(r"<(script|style)", part): skip = True
            elif re.match(r"</(script|style)", part): skip = False
        elif not skip:
            part = part.replace("« ", "«\u00a0"); part = re.sub(r" ([?!:;»])", "\u00a0\\1", part)
            part = re.sub(r"(\d) (\d{3})\b", "\\1\u202f\\2", part)
            part = re.sub(r"(\d) (m²|jours|semaines|minutes|techniciens)", "\\1\u00a0\\2", part)
        out.append(part)
    return "".join(out)


def path_of(slug, lang):
    return ("" if lang == "fr" else lang + "/") + (slug + "/" if slug else "")


def url_of(slug, lang):
    return SITE["url"] + path_of(slug, lang)


def resolve(markup, slug, lang):
    """@slug -> lien relatif vers la page, ~/ -> dossier assets."""
    up = "../" * path_of(slug, lang).count("/")
    lang_up = "../" * (1 if slug else 0)
    def link(m):
        target, tail = m.group(1), m.group(2) or ""
        href = lang_up + (target + "/" if target != "home" else "")
        return 'href="%s%s"' % (href or "./", tail)
    markup = re.sub(r'(?<=[ -])href="@([a-z0-9-]+)([?#][^"]*)?"', link, markup)
    return markup.replace("~/", up + "assets/")


def json_ld(page, lang):
    slug = page["slug"]
    org = {
        "@type": ["Organization", "LocalBusiness"], "@id": SITE["url"] + "#organization",
        "name": "Ateliers Bigata", "legalName": "SAS Ateliers Bigata", "url": SITE["url"],
        "logo": SITE["url"] + "assets/img/logo-brand.png", "image": SITE["url"] + "assets/img/og-bigata.jpg",
        "foundingDate": "1942", "telephone": "+33556286170", "email": SITE["email"],
        "description": pick(SITE["about"], lang),
        "numberOfEmployees": {"@type": "QuantitativeValue", "value": 50},
        "address": {"@type": "PostalAddress", "streetAddress": "ZAC Mermoz, 10 rue Jean-Baptiste Perrin",
                    "postalCode": "33320", "addressLocality": "Eysines", "addressRegion": "Nouvelle-Aquitaine", "addressCountry": "FR"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "12:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "13:00", "closes": "17:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "12:00"}],
        "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": n, **({"identifier": i} if i else {})}
                          for n, i in (("EASA Part 145", "FR.145.0238"), ("FAA Part 145", "B1GY360N"), ("US DOT hydrostatic test", "RIN C968"),
                                       ("ISO 9001", ""), ("EN 9110", ""), ("EN 9120", ""))],
        "knowsAbout": [pick(k, lang) for k in SITE["knows"]],
    }
    web = {"@type": "WebPage", "@id": url_of(slug, lang) + "#page", "url": url_of(slug, lang), "name": pick(page["title"], lang),
           "description": pick(page["desc"], lang), "inLanguage": lang, "dateModified": TODAY,
           "isPartOf": {"@id": SITE["url"] + "#website"}, "about": {"@id": SITE["url"] + "#organization"}}
    graph = [org, {"@type": "WebSite", "@id": SITE["url"] + "#website", "url": SITE["url"], "name": "Ateliers Bigata",
                   "publisher": {"@id": SITE["url"] + "#organization"}, "inLanguage": list(LANGS)}, web]
    if slug:
        trail = [("", "[[Accueil||Home||Главная]]")] + page.get("parents", []) + [(slug, page["crumb"])]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "name": pick(t, lang), "item": url_of(s, lang)} for n, (s, t) in enumerate(trail)]})
    if page.get("service"):
        graph.append({"@type": "Service", "name": pick(page["service"], lang), "description": pick(page["desc"], lang),
                      "url": url_of(slug, lang), "provider": {"@id": SITE["url"] + "#organization"}})
    if page.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": pick(q, lang), "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", pick(a, lang))}}
            for q, a in page["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def render(page, lang):
    slug, noindex = page["slug"], page.get("noindex")
    esc = lambda s: html.escape(pick(s, lang), quote=True)
    head = ['<!DOCTYPE html>', '<html lang="%s">' % lang, '<head>', '<meta charset="UTF-8">']
    if slug == "404":
        head.append('<script>document.write(\'<base href="\'+(/github\\.io$/.test(location.hostname)?"/"+location.pathname.split("/")[1]+"/":"/")+\'">\')</script>')
    head += ['<meta name="viewport" content="width=device-width, initial-scale=1">',
             '<title>%s</title>' % esc(page["title"]), '<meta name="description" content="%s">' % esc(page["desc"])]
    if noindex:
        head.append('<meta name="robots" content="noindex, follow">')
    else:
        head.append('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">')
    if slug != "404":
        head.append('<link rel="canonical" href="%s">' % url_of(slug, lang))
        for l in LANGS:
            head.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, url_of(slug, l)))
        head.append('<link rel="alternate" hreflang="x-default" href="%s">' % url_of(slug, "en"))
    head += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="Ateliers Bigata">',
             '<meta property="og:locale" content="%s">' % LOCALE[lang],
             '<meta property="og:title" content="%s">' % esc(page["title"]), '<meta property="og:description" content="%s">' % esc(page["desc"]),
             '<meta property="og:url" content="%s">' % url_of(slug, lang),
             '<meta property="og:image" content="%sassets/img/og-bigata.jpg">' % SITE["url"],
             '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
             '<meta name="twitter:card" content="summary_large_image">', '<meta name="theme-color" content="#20264F">',
             '<link rel="icon" href="~/img/logo-mark.png" type="image/png">']
    if page.get("photo"):
        p = page["photo"]
        head.append('<link rel="preload" as="image" href="~/img/photos/{0}-hero.webp" imagesrcset="~/img/photos/{0}-hero-sm.webp {1}w, ~/img/photos/{0}-hero.webp {2}w" imagesizes="100vw" fetchpriority="high">'.format(*p))
    head += ['<link rel="preload" as="font" type="font/woff2" href="~/fonts/%s.woff2" crossorigin>' % ("golos-cyrillic" if lang == "ru" else "archivo-latin"),
             '<link rel="stylesheet" href="~/css/main.css">',
             '<script>document.documentElement.className="js"</script>',
             '<script type="application/ld+json">%s</script>' % json_ld(page, lang), '</head>']

    def nav_link(s, label):
        cur = ' aria-current="page"' if s == slug or s in [x for x, _ in page.get("parents", [])] else ""
        return '<a href="@%s"%s>%s</a>' % (s, cur, label)

    up = "../" * path_of(slug, lang).count("/")
    names = {"fr": "Français", "en": "English", "ru": "Русский"}
    switch = "".join('<a href="%s" hreflang="%s" lang="%s" aria-label="%s"%s>%s</a>' % (
        (path_of("", l) if slug == "404" else up + path_of(slug, l)) or "./", l, l, names[l], ' aria-current="true"' if l == lang else "", l.upper()) for l in LANGS)
    body = ['<body>', '<a class="skip" href="#main">[[Aller au contenu||Skip to content||К содержанию]]</a>',
            '<header class="site-header"><div class="wrap header-inner">',
            '<a class="brand" href="@home" aria-label="Ateliers Bigata, [[accueil||home||главная]]"><img class="brand-logo" src="~/img/logo-brand-light.png" alt="Ateliers Bigata" width="252" height="136"></a>',
            '<nav class="nav" id="primary-nav" aria-label="[[Menu principal||Main menu||Главное меню]]">', "".join(nav_link(s, t) for s, t in NAV),
            '<div class="nav-lang lang-switch">%s</div></nav>' % switch,
            '<div class="header-cta"><div class="lang-switch" role="group" aria-label="[[Langue||Language||Язык]]">%s</div>' % switch,
            '<a class="btn btn--primary btn--sm" href="@contact?intent=capabilities">[[Demander un devis||Request a quote||Запросить цену]]</a>',
            '<button class="nav-toggle" aria-label="[[Ouvrir le menu||Open menu||Открыть меню]]" aria-controls="primary-nav" aria-expanded="false"><span></span><span></span><span></span></button></div>',
            '</div></header>', '<main id="main">', page["body"], '</main>', SITE["footer"],
            '<script src="~/js/i18n.js" defer></script>', '<script src="~/js/main.js" defer></script>', '</body>', '</html>', '']
    out = "\n".join(head) + "\n" + "\n".join(body)
    out = re.sub(r"%ROWS:(\w+):(\d+)%", lambda m: rows(m.group(1), int(m.group(2))), out).replace("%PNLIST%", pn_list() if "%PNLIST%" in out else "")
    out = pick(out, lang).replace("%YEAR%", str(datetime.date.today().year))
    return typo(resolve(out, slug if slug != "404" else "", lang), lang)


CAP = json.load(open(os.path.join(ROOT, "assets/data/capabilities.json"), encoding="utf-8"))
INV = json.load(open(os.path.join(ROOT, "assets/data/inventory.json"), encoding="utf-8"))
FAMILY = {"35": "[[Oxygène||Oxygen||Кислород]]", "26": "[[Feu||Fire||Пожар]]", "25": "[[Cabine||Cabin||Салон]]", "52": "[[Portes||Doors||Двери]]", "32": "[[Train et flotteurs||Landing gear and floats||Шасси и поплавки]]"}
WORK = {"OVERHAUL": "[[Révision complète||Overhaul||Капитальный ремонт]]", "REPAIR": "[[Réparation||Repair||Ремонт]]", "INSPECTION": "[[Contrôle||Inspection||Проверка]]", "BENCH TEST": "[[Test au banc||Bench test||Испытание на стенде]]",
        "HYDRAULIC TEST": "[[Essai hydraulique||Hydraulic test||Гидравлическое испытание]]", "HYDROSTATIC TEST": "[[Essai hydrostatique||Hydrostatic test||Гидростатическое испытание]]", "TOP UP": "[[Remise à niveau||Top up||Дозаправка]]"}
STATE = {"NEW": "[[Neuf||New||Новое]]", "OVERHAULED": "[[Révisé||Overhauled||После ремонта]]"}


def rows(kind, count):
    """Premieres lignes ecrites dans la page ; main.js prend le relais (meme gabarit)."""
    out = ""
    for r in (CAP if kind == "capabilities" else INV)[:count]:
        pn = html.escape(r[0])
        ask = '<a class="ask" href="@contact?intent=%s&amp;pn=%s">[[Demander||Ask||Запросить]]</a>'
        if kind == "capabilities":
            cells = [html.escape(r[2]), "%s <small>ATA %s</small>" % (FAMILY[r[3]], r[3]), WORK[r[5]], "EASA %s<br>FAA %s" % (r[4], r[6]), ask % ("capabilities", urllib.parse.quote(r[0]))]
        else:
            cells = [str(r[2]), '<span class="state state--%s">%s</span>' % (r[3].lower(), STATE[r[3]]), ask % ("spare-parts", urllib.parse.quote(r[0]))]
        out += '<tr><td><b class="pn">%s</b></td><td>%s</td>%s</tr>' % (pn, html.escape(r[1]), "".join("<td>%s</td>" % c for c in cells))
    return out


def pn_list():
    """Toutes les references en texte : lisible par les moteurs et par Ctrl+F."""
    out = '<div class="pn-list">'
    for ata, name in FAMILY.items():
        groups = {}
        for r in CAP:
            if r[3] == ata:
                groups.setdefault(r[1].capitalize(), []).append(r[0])
        total = sum(map(len, groups.values()))
        out += '<details><summary><h3>%s <small>ATA %s, %s [[références||part numbers||позиций]]</small></h3></summary><dl>%s</dl></details>' % (
            name, ata, '[[%s||%s||%s]]' % ('{:,}'.format(total).replace(',', '\u202f'), '{:,}'.format(total), '{:,}'.format(total).replace(',', '\u00a0')), "".join("<dt>%s</dt><dd>%s</dd>" % (html.escape(d), html.escape(", ".join(dict.fromkeys(p)))) for d, p in sorted(groups.items())))
    return out + "</div>"


def write(rel, text):
    dest = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    count = 0
    for page in PAGES:
        if page["slug"] == "404":
            write("404.html", render(page, "fr")); count += 1
            continue
        for lang in LANGS:
            write(path_of(page["slug"], lang) + "index.html", render(page, lang)); count += 1
        if page["slug"]:
            write(page["slug"] + ".html", '<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><title>Ateliers Bigata</title>'
                  '<link rel="canonical" href="%s"><meta name="robots" content="noindex"><script>location.replace("%s/"+location.search+location.hash)</script>'
                  '<meta http-equiv="refresh" content="0; url=%s/"></head><body><a href="%s/">Ateliers Bigata</a></body></html>\n'
                  % (url_of(page["slug"], "fr"), page["slug"], page["slug"], page["slug"]))
    urls = []
    for page in PAGES:
        if page.get("noindex"):
            continue
        for lang in LANGS:
            alts = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, url_of(page["slug"], l)) for l in LANGS)
            alts += '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url_of(page["slug"], "en")
            urls.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (url_of(page["slug"], lang), TODAY, alts))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: %ssitemap.xml\n" % SITE["url"])
    print("%d pages, %d adresses dans le sitemap" % (count, len(urls)))


if __name__ == "__main__":
    main()

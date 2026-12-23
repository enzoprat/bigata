#!/usr/bin/env python3
"""Controle statique du site genere : python3 tools/check.py"""
import glob, html, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
sys.path.insert(0, "tools"); from build import PAGES
bad = []; titles = {}; descs = {}
files = [("" if l == "fr" else l + "/") + ("index.html" if p["slug"] in ("", "home") else p["slug"] + ("/index.html" if p["slug"] != "404" else ".html")) for p in PAGES for l in ("fr", "en", "ru")]
files = [f for f in files if os.path.exists(f)]
ids = {f: set(re.findall(r'\bid="([^"]+)"', open(f, encoding="utf-8").read())) for f in files}
for f in files:
    s = open(f, encoding="utf-8").read(); say = lambda m: bad.append(f"{f}: {m}")
    lang = f[:2] if f[:3] in ("en/", "ru/") else "fr"
    vis = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", s, flags=re.S)))
    for t in ("[[", "||", "]]", "%ROWS", "%PN", "%YEAR", "None", "undefined"):
        if t in s: say("reste " + t)
    if re.search("[\u2013\u2014]", s): say("tiret long")
    if s.count("<h1") != 1: say("h1 x%d" % s.count("<h1"))
    if f'<html lang="{lang}"' not in s: say("lang")
    t = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1)); d = html.unescape(re.search(r'name="description" content="(.*?)"', s).group(1))
    if "noindex" not in s:
        if not 30 <= len(t) <= 65: say(f"title {len(t)} {t}")
        if not 70 <= len(d) <= 165: say(f"desc {len(d)}")
        if s.count("hreflang=") < 4: say("hreflang")
        if not re.search(r'rel="canonical"', s): say("canonical")
    for k, v, n in ((t, titles, "title"), (d, descs, "desc")):
        if k in v and "404" not in f and lang == v[k][1]: say(f"{n} en double avec {v[k][0]}")
        v[k] = (f, lang)
    lv = [int(x) for x in re.findall(r"<h([1-6])", re.sub(r'<footer.*', '', s, flags=re.S))]
    for a, b in zip(lv, lv[1:]):
        if b > a + 1: say(f"titres h{a} puis h{b}"); break
    i = re.findall(r'\bid="([^"]+)"', s)
    if len(i) != len(set(i)): say("id en double " + str({x for x in i if i.count(x) > 1}))
    for m in re.findall(r"<img\b[^>]*>", s):
        if " alt=" not in m or " width=" not in m: say("img " + m[:90])
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            g = json.loads(j); flat = html.unescape(vis)
            for n in g.get("@graph", [g]):
                for q in n.get("mainEntity", []) if n.get("@type") == "FAQPage" else []:
                    if re.sub(r"\s+", " ", q["name"]) not in re.sub(r"\s+", " ", flat): say("FAQ absente du texte: " + q["name"])
        except ValueError as e: say("json-ld " + str(e))
    if lang != "ru" and re.search("[а-яА-Я]{3}", vis): say("cyrillique: " + re.search("[а-яА-Я ]{3,40}", vis).group(0))
    if lang == "en" and re.search(r"\b(nous|votre|avec|pour|les|des)\b", vis): say("francais: " + re.search(r".{20}\b(nous|votre|avec|pour|les|des)\b.{20}", vis, re.S).group(0))
    s = re.sub(r"<script>.*?</script>", "", s)
    refs = re.findall(r'(?:href|src|data-src|data-href)="([^"]+)"', s) + [u.split()[0] for x in re.findall(r'srcset="([^"]+)"', s) for u in x.split(",")]
    for u in refs:
        if re.match(r"(https?:|mailto:|tel:|data:)", u): continue
        path, _, frag = html.unescape(u).partition("#"); path = path.split("?")[0]
        tgt = os.path.normpath(os.path.join(os.path.dirname(f), path)) if path else f
        if f == "404.html" and path.startswith("/"): tgt = path.lstrip("/").replace("bigata/", "", 1) or "."
        if os.path.isdir(tgt): tgt = os.path.normpath(os.path.join(tgt, "index.html"))
        if not os.path.exists(tgt): say("lien casse " + u)
        elif frag and tgt in ids and frag not in ids[tgt]: say("ancre " + u)
print(len(files), "pages controlees,", len(bad), "anomalies"); print("\n".join(sorted(set(bad))[:70])); sys.exit(bool(bad))

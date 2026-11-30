#!/usr/bin/env python3
"""Erzeugt die italienischen und englischen Seiten (it/, en/) aus den deutschen Seiten.

Aufruf im Hauptordner:  python3 tools/build_translations.py
Die Übersetzungen stehen in tools/translations.json (deutscher Text -> it/en).
Deutsche Texte ohne Eintrag bleiben unverändert und werden am Ende aufgelistet.
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DATA = json.load(open('tools/translations.json', encoding='utf-8'))
TEXTS = DATA['texts']
LANGS = {'de': 'Deutsch', 'it': 'Italiano', 'en': 'English'}
LABEL = {'de': 'Sprache', 'it': 'Lingua', 'en': 'Language'}
# Namen, Marken und Adressen, die absichtlich nicht übersetzt werden
KEEP = re.compile(r'^(Greener Living|Partner|Mobirise|LinaHAUS|BioLogik Systems|Horizon Europe|LIFE|'
                  r'European Social Fund Plus|Tiny Forests|Food Forest|Community Building|Conto Termico 3\.0|'
                  r'Previous|Next|E-mail:?|.*@.*|"Nature is.*|Henry Thoreau.*|Partner – Greener Living|'
                  r'[A-ZÄÖÜ][\wäöüé.]+( [A-ZÄÖÜ][\wäöü]+){1,2}(, Düsseldorf)?)$')
EXTERNAL = {'en': {
    'https://sensor.community/de/': 'https://sensor.community/en/',
    'https://floraincognita.de/': 'https://floraincognita.com/',
    'https://tinyforest.earthwatch.org.uk/de/': 'https://tinyforest.earthwatch.org.uk/tiny-forest-research',
    'https://www.dbu.de/foerderung/projektfoerderung/': 'https://www.dbu.de/en/promotion/project-funding/',
}}
SWITCH = re.compile(r'<li class="nav-item dropdown lang-switch">.*?</div></li>', re.S)
missing = {}


def switcher(page, lang):
    def href(target):
        if target == lang:
            return page
        if lang == 'de':
            return f'{target}/{page}'
        return f'../{page}' if target == 'de' else f'../{target}/{page}'
    items = ''.join(f'<a class="text-white dropdown-item text-primary display-4" href="{href(l)}" lang="{l}" hreflang="{l}">{name}</a>'
                    for l, name in LANGS.items())
    return (f'<li class="nav-item dropdown lang-switch"><a class="nav-link link text-white dropdown-toggle display-4" href="#" '
            f'data-toggle="dropdown-submenu" aria-expanded="false" aria-label="{LABEL[lang]}">{lang.upper()}</a>'
            f'<div class="dropdown-menu">{items}</div></li>')


def with_switcher(src, page, lang):
    src = SWITCH.sub('', src)
    i = src.index('</ul>', src.index('class="navbar-nav'))
    return src[:i] + switcher(page, lang) + src[i:]


def tr(text, lang, page, attr=False):
    key = re.sub(r'\s+', ' ', text).strip()
    if not key or not re.search(r'[A-Za-zÄÖÜäöüß]', html.unescape(key)):
        return text
    new = TEXTS.get(key, {}).get(lang)
    if new is None:
        if not KEEP.match(key):
            missing.setdefault(key, set()).add(f'{lang}/{page}')
        return text
    if attr:
        new = new.replace('"', '&quot;')
    lead = text[:len(text) - len(text.lstrip())]
    return lead + new + text[len(text.rstrip()):]


def translate(src, page, lang):
    s = with_switcher(src, page, lang)
    s = s.replace('<html lang="de">', f'<html lang="{lang}">', 1)
    a, b = s.index('<body'), s.index('<script')
    head, body, tail = s[:a], s[a:b], s[b:]
    nav = SWITCH.search(body).group(0)
    body = body.replace(nav, '\0')
    block = None
    if page == 'page1.html':
        block = re.search(r'<blockquote>.*?</blockquote>', body, re.S).group(0)
        body = body.replace(block, '\1')
    body = re.sub(r'>([^<>]+)<', lambda m: '>' + tr(m.group(1), lang, page) + '<', body)
    body = re.sub(r'\b(alt|title)="([^"]+)"', lambda m: f'{m.group(1)}="{tr(m.group(2), lang, page, True)}"', body)
    body = body.replace('\0', nav)
    if block:
        body = body.replace('\1', '<blockquote>' + DATA['page1_blockquote'][lang] + '</blockquote>')
    head = re.sub(r'(<title>)(.*?)(</title>)', lambda m: m.group(1) + tr(m.group(2), lang, page) + m.group(3), head)
    head = re.sub(r'(<meta name="description" content=")(.*?)(">)',
                  lambda m: m.group(1) + tr(m.group(2), lang, page, True) + m.group(3), head)
    s = head + body + tail
    for old, new in EXTERNAL.get(lang, {}).items():
        s = s.replace(f'href="{old}"', f'href="{new}"')
    s = s.replace('"assets/', '"../assets/').replace('url(assets/', 'url(../assets/')
    return s


pages = sorted(glob.glob('*.html'))
for page in pages:
    src = open(page, encoding='utf-8', newline='').read()
    de = with_switcher(src, page, 'de')
    open(page, 'w', encoding='utf-8', newline='').write(de)
    for lang in ('it', 'en'):
        os.makedirs(lang, exist_ok=True)
        open(f'{lang}/{page}', 'w', encoding='utf-8', newline='').write(translate(de, page, lang))
print(f'{len(pages)} Seiten, Sprachen: de, it, en')
if missing:
    print('Ohne Übersetzung (bleiben deutsch):')
    for k, v in missing.items():
        print(' -', k[:90], sorted(v)[:2])
    sys.exit(1)

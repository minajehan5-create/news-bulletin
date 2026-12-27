"""Helpers for the apps that carry a page of the site inside them."""
import base64
import re
import urllib.request
from pathlib import Path


def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read().decode('utf-8')


def swap(text, old, new):
    """Replaces a part that must be there exactly once: if the site changed, stop instead of shipping a wrong copy."""
    assert text.count(old) == 1, f'found {text.count(old)} times: {old[:80]}'
    return text.replace(old, new)


def own_fonts(page, app, fonts):
    """Puts the fonts in the page (from the @fontsource packages) in place of Google's link, so it needs no network."""
    css = ''
    for package, sets, weights in fonts:
        folder = Path(app) / 'node_modules/@fontsource' / package
        for s in sets:
            for w in weights:
                one = (folder / f'{s}-{w}.css').read_text()
                name = re.search(r'url\(\./files/([\w-]+\.woff2)\)', one)[1]
                data = base64.b64encode((folder / 'files' / name).read_bytes()).decode()
                one = re.sub(r'src:[^;]+;', f'src: url(data:font/woff2;base64,{data}) format("woff2");', one)
                css += re.sub(r'/\*.*?\*/', '', one, flags=re.S)
    page, n = re.subn(r'<link[^>]*href="https://fonts\.googleapis\.com[^>]*>', lambda m: f'<style>{css}</style>', page)
    assert n == 1 and css.count('@font-face') == css.count('data:font'), 'the font link changed'
    return page

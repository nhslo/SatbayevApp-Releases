#!/usr/bin/env python3
"""Write an HTML contact sheet of every logo the way the app draws it.

One-colour SVG files are tinted with the card colour (or with the text colour
on a dark card when the brand colour is too dark), ``*.color.svg`` files keep
their own colours and raster files sit on a white plate.

Usage: python perks/logo_sheet.py sheet.html
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIZES = (24, 32, 40, 48)
THEMES = (('light', '#ffffff', '#1b1b1f'), ('dark', '#1c1c1e', '#f2f2f4'))


def luminance(colour):
    values = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
               for v in values)
    return .2126 * r + .7152 * g + .0722 * b


def mark(card, size, theme, text):
    logo = card.get('logo')
    colour = card.get('color', '#1E3A8A')
    box = f'width:{size}px;height:{size}px'
    if not logo:
        letter = html.escape(str(card['provider'])[:1])
        return (f'<span class="letter" style="{box};background:{colour};'
                f'font-size:{size // 2}px">{letter}</span>')
    uri = (ROOT / logo).as_uri()
    if logo.endswith('.color.svg'):
        return f'<img src="{uri}" style="{box}">'
    if logo.endswith('.svg'):
        tint = text if theme == 'dark' and luminance(colour) < .08 else colour
        return (f'<span style="{box};background:{tint};-webkit-mask:url({uri}) '
                f'center/contain no-repeat;mask:url({uri}) center/contain '
                'no-repeat"></span>')
    return f'<img src="{uri}" style="{box};background:#fff;border-radius:25%">'


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    items = [json.loads(p.read_text(encoding='utf-8'))
             for p in ROOT.glob('items/*/*.json')]
    items.sort(key=lambda i: (i['order'], i['id']))
    cells = []
    for theme, background, text in THEMES:
        rows = ''.join(
            f'<div><p>{html.escape(card["id"])}</p>'
            + ''.join(mark(card, s, theme, text) for s in SIZES) + '</div>'
            for card in items)
        cells.append(f'<section style="background:{background};color:{text}">'
                     f'{rows}</section>')
    Path(sys.argv[1]).write_text(
        '<!doctype html><meta charset="utf-8"><title>Logos</title><style>'
        'body{margin:0;font:11px sans-serif}section{display:grid;padding:8px;'
        'grid-template-columns:repeat(6,1fr);gap:6px}p{margin:0 0 4px}'
        'span,img{display:inline-block;margin-right:6px;vertical-align:middle;'
        'object-fit:contain}.letter{color:#fff;text-align:center;'
        'border-radius:25%;line-height:1.9}</style>' + ''.join(cells),
        encoding='utf-8')


if __name__ == '__main__':
    main()

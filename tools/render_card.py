#!/usr/bin/env python3
"""Offline, dependency-free Runtime Familiars identity card renderer.

Reads PACKAGE.json and optional PRESENTATION/VISUAL_IDENTITY.json. Does not
infer appearance from personality or generate images. Emits safe standalone SVG.
"""
import argparse
import html
import json
import re
from pathlib import Path

PALETTES = {
    'dark': dict(bg='#101915', panel='#1f3027', foreground='#f2e9d8', muted='#bdd0b8', accent='#abd49b', border='#54715b'),
    'light': dict(bg='#ede8da', panel='#d9dfd1', foreground='#26372b', muted='#536a55', accent='#365d3e', border='#91a18b'),
}

def e(value):
    return html.escape(str(value), quote=True)

def read_json(path):
    with Path(path).open(encoding='utf-8') as handle:
        return json.load(handle)

def validate_hex(value):
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        raise ValueError('Expected six-digit hex color')
    return value

def render(pack_dir, output, theme='dark'):
    pack_dir = Path(pack_dir)
    meta = read_json(pack_dir / 'PACKAGE.json')
    if not isinstance(meta, dict) or not meta.get('display_name'):
        raise ValueError('PACKAGE.json must have a display_name')
    visual_path = pack_dir / 'PRESENTATION' / 'VISUAL_IDENTITY.json'
    visual = read_json(visual_path) if visual_path.is_file() else {}
    if not isinstance(visual, dict):
        raise ValueError('VISUAL_IDENTITY.json must contain an object')
    colors = PALETTES[theme].copy()
    override = visual.get('card', {}).get('accent') if isinstance(visual.get('card', {}), dict) else None
    if override:
        colors['accent'] = validate_hex(override)
    name = str(meta['display_name'])[:48]
    description = str(meta.get('short_description', 'Portable AI identity pack'))
    author = ', '.join(str(x) for x in meta.get('authors', []))[:80]
    pack_slug = str(meta.get('pack', 'identity'))[:48]
    version = str(meta.get('version', ''))[:24]
    name_lines = [name[i:i+20] for i in range(0, len(name), 20)][:2]
    name_svg = ''.join(f'<text x="40" y="{492 + i*35}" font-size="30" font-weight="650">{e(part)}</text>' for i,part in enumerate(name_lines))
    desc_lines = []
    line = ''
    for word in description.split():
        if len(line)+len(word)+1 > 39:
            if line:
                desc_lines.append(line)
            line = word
        else:
            line = (line + ' ' + word).strip()
    if line:
        desc_lines.append(line)
    desc_svg = ''.join(f'<text x="40" y="{568+i*21}" font-size="15">{e(part)}</text>' for i,part in enumerate(desc_lines[:3]))
    c=colors
    artwork = '''<g fill="none" stroke="{accent}" stroke-width="2" opacity=".72"><circle cx="200" cy="265" r="106"/><circle cx="200" cy="265" r="80" stroke-dasharray="3 9"/><path d="M200 141V389 M76 265H324 M112 177L288 353 M288 177L112 353" opacity=".35"/></g><path d="M200 197 C166 216 170 246 200 257 C230 246 234 216 200 197 M200 257V331 M200 290L170 317 M200 290L230 317" stroke="{accent}" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="200" cy="265" r="5" fill="{accent}"/>'''.format(**c)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="680" viewBox="0 0 400 680" role="img" aria-label="Identity pack card for {e(name)}">
  <rect width="400" height="680" rx="16" fill="{c['bg']}"/>
  <rect x="14" y="14" width="372" height="652" rx="11" fill="none" stroke="{c['border']}" stroke-width="2"/>
  <g font-family="ui-sans-serif,system-ui,Arial,sans-serif" fill="{c['foreground']}">
    <text x="40" y="60" font-size="15" font-weight="700" letter-spacing="3">RF / {e(pack_slug.upper())}</text>
    <text x="360" y="60" font-size="14" text-anchor="end" fill="{c['muted']}">v{e(version)}</text>
    <rect x="40" y="88" width="320" height="350" rx="8" fill="{c['panel']}"/>
    {artwork}
    <text x="200" y="415" font-size="11" letter-spacing="2" text-anchor="middle" fill="{c['muted']}">PORTRAIT NOT ASSIGNED</text>
    {name_svg}
    <text x="40" y="548" font-size="11" letter-spacing="2.5" fill="{c['accent']}">AI IDENTITY PACK</text>
    <g fill="{c['muted']}">{desc_svg}</g>
    <path d="M40 632H360" stroke="{c['border']}"/>
    <text x="40" y="652" font-size="12" fill="{c['muted']}">{e(author)}</text>
  </g>
</svg>'''
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg, encoding='utf-8')
    return output

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pack', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--theme', choices=PALETTES, default='dark')
    args=parser.parse_args()
    print(render(args.pack, args.output, args.theme))

if __name__=='__main__':
    main()

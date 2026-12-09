#!/usr/bin/env python3
"""Apply up to five optional independent raster portraits to approved static banner SVGs."""
import argparse
import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLOTS = [('cat','CAT'), ('woodland','WOODLAND'), ('construct','CONSTRUCT'), ('human','HUMAN'), ('other','OTHER')]
EXTENSIONS = ('.png', '.webp', '.jpg', '.jpeg')
ALLOWED_MIME = {'image/png', 'image/webp', 'image/jpeg'}
GENERATED_IMAGE_RE = re.compile(r'<image data-slot="(?:cat|woodland|construct|human|other)"[^>]*/>')

def read_raster(portraits_dir, stem):
    matches = [portraits_dir / (stem + ext) for ext in EXTENSIONS if (portraits_dir / (stem + ext)).is_file()]
    if not matches:
        return None
    if len(matches) != 1:
        raise ValueError(f'Multiple portraits for {stem}; choose one format')
    path = matches[0]
    if path.stat().st_size > 8 * 1024 * 1024:
        raise ValueError(f'Portrait is larger than 8 MiB: {path}')
    mime = mimetypes.guess_type(path.name)[0]
    if mime not in ALLOWED_MIME:
        raise ValueError(f'Unsupported portrait MIME type: {path}')
    return mime, base64.b64encode(path.read_bytes()).decode('ascii')

def apply_portraits(svg, portraits_dir):
    # Remove only previously embedded, specifically named slot images; vector fallback stays intact.
    svg = GENERATED_IMAGE_RE.sub('', svg)
    if portraits_dir is None:
        return svg
    portraits_dir = Path(portraits_dir)
    for stem, title in SLOTS:
        data = read_raster(portraits_dir, stem)
        if data is None:
            continue
        mime, encoded = data
        # Overlay artwork inside its existing card while retaining specimen heading and footer.
        marker = f'>{title}</text><text x="24" y="328"'
        if svg.count(marker) != 1:
            raise ValueError(f'Expected one {title} card in the original banner')
        image = f'<image data-slot="{stem}" x="16" y="56" width="236" height="219" preserveAspectRatio="xMidYMid slice" href="data:{mime};base64,{encoded}"/>'
        # Image is inserted before the title, so it appears over only the original vector figure.
        svg = svg.replace(f'<text x="24" y="303"', image + '<text x="24" y="303"', 1) if stem == 'cat' else insert_in_card(svg, title, image)
    return svg

def insert_in_card(svg, title, image):
    marker = f'>{title}</text><text x="24" y="328"'
    at = svg.index(marker)
    start = svg.rfind('<text x="24" y="303"', 0, at)
    if start < 0:
        raise ValueError(f'Could not find art insertion point for {title}')
    return svg[:start] + image + svg[start:]

def banner(theme, portraits_dir=None, root=ROOT):
    if theme not in ('dark', 'light'):
        raise ValueError('Unknown theme')
    path = Path(root) / 'assets' / f'runtime-familiars-banner-{theme}.svg'
    return apply_portraits(path.read_text(encoding='utf-8'), portraits_dir)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--portraits-dir', type=Path, default=None, help='Directory containing cat/woodland/construct/human/other raster portraits')
    args = parser.parse_args()
    for theme in ('dark', 'light'):
        path = ROOT / 'assets' / f'runtime-familiars-banner-{theme}.svg'
        path.write_text(banner(theme, args.portraits_dir), encoding='utf-8')
        print(path)

if __name__ == '__main__':
    main()

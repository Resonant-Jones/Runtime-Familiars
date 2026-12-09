#!/usr/bin/env python3
"""Compile an auditable prompt from explicitly approved visual metadata; no AI API calls."""
import argparse
import json
from pathlib import Path

def compile_prompt(pack):
    pack=Path(pack)
    visual=json.loads((pack/'PRESENTATION'/'VISUAL_IDENTITY.json').read_text(encoding='utf-8'))
    package=json.loads((pack/'PACKAGE.json').read_text(encoding='utf-8'))
    appearance=visual.get('appearance', {})
    direction=visual.get('art_direction', {})
    attributes=[f'{key.replace("_", " ")}: {value}' for key,value in appearance.items() if isinstance(value, str)]
    avoids=direction.get('avoid', [])
    lines=[f"Original character portrait of {package['display_name']}.",
           'Creator-approved physical description: ' + '; '.join(attributes) + '.',
           'Art direction: ' + str(direction.get('style','editorial character illustration')) + '.',
           'Palette: ' + ', '.join(direction.get('palette', [])) + '.',
           'Avoid: ' + ', '.join(avoids) + '.',
           'One recognizable embodied character, no text, no trading card border, no logos.',
           'This prompt is a creative input, not evidence of an approved appearance or completed render.']
    return '\n'.join(lines)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pack', type=Path)
    args=parser.parse_args()
    print(compile_prompt(args.pack))

import base64
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from tools.render_card import render
from tools.compile_visual_prompt import compile_prompt
from tools.build_banner import banner, apply_portraits

class CardTest(unittest.TestCase):
    def test_escaping_and_theme(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            (root/'PACKAGE.json').write_text(json.dumps({'display_name':'Moss <script>alert(1)</script>', 'pack':'moss', 'version':'1.0.0', 'authors':['R&C'], 'short_description':'Lovely <test>'}))
            output=root/'card.svg'
            render(root,output,'light')
            data=output.read_text()
            ET.fromstring(data)
            self.assertIn('&lt;script&gt;',data)
            self.assertNotIn('<script>',data)
            self.assertIn('PORTRAIT NOT ASSIGNED',data)

    def test_prompt_from_approved_metadata(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            (root/'PACKAGE.json').write_text('{"display_name":"Moss"}')
            (root/'PRESENTATION').mkdir()
            (root/'PRESENTATION'/'VISUAL_IDENTITY.json').write_text('{"appearance":{"form":"bipedal"},"art_direction":{"style":"ink","palette":["green"],"avoid":["hats"]}}')
            self.assertIn('bipedal',compile_prompt(root))
            self.assertIn('Avoid: hats',compile_prompt(root))

    def test_banner_themes(self):
        for theme in ('dark','light'):
            svg=banner(theme)
            ET.fromstring(svg)
            self.assertEqual(svg.count('RF / SPECIMEN'),5)
            self.assertEqual(svg.count('FORM IS NOT FORMAT'),5)

    def test_optional_independent_portrait(self):
        png=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAusB9Y9NhmAAAAAASUVORK5CYII=')
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            (root/'cat.png').write_bytes(png)
            first=apply_portraits(banner('dark'),root)
            self.assertIn('data:image/png;base64,',first)
            self.assertEqual(first.count('data-slot='),1)
            ET.fromstring(first)
            again=apply_portraits(first,root)
            self.assertEqual(again.count('data-slot='),1)
            ET.fromstring(again)

if __name__=='__main__': unittest.main()

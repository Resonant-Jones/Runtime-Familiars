# Runtime Familiars README presentation

This patch is an optional presentation layer, not a change to SPEC.md or any character definition.

- Run: `python3 -m unittest discover -s tests -p test_render_card.py`
- Run: `python3 tools/validate.py packs/moss` (requires PyYAML)
- The README uses `assets/familiar-cards-banner.webp` for its illustrated hero in both themes; the original SVG banners remain available for optional rendering.
- To replace the five illustrated specimens in the SVG banners with separate, authorized portraits, place PNG/JPEG/WebP files named cat, woodland, construct, human, other in assets/portraits/specimens and run: `python3 tools/build_banner.py --portraits-dir assets/portraits/specimens`
- Inspect dark and light themes and mobile README rendering before merging.

The illustrated README hero has maintainer approval; the artwork remains illustrative rather than a source of canonical character definitions.

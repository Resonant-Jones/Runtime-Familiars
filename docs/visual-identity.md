# Visual identity presentation (optional, non-normative)

Runtime Familiars standardizes portable AI identity packs, not a mandatory character art style. This document describes an **optional presentation convention**. It does not modify `SPEC.md` or character runtime semantics.

## Source of truth

1. Authored character definitions and their explicit appearance descriptions are authoritative.
2. A creator-approved `PRESENTATION/VISUAL_IDENTITY.json` records an art direction, not a behavioral directive.
3. Machine-suggested appearance details must be visibly marked as proposals, never quietly promoted into canon.
4. Approved portraits are optional. A missing portrait must remain visibly unassigned, never an invented species or implied official illustration.

## Suggested file structure

```text
pack/
├── PACKAGE.json
└── PRESENTATION/
    ├── VISUAL_IDENTITY.json  # optional, creator-controlled
    ├── portrait.png          # optional, creator-approved
    └── card.svg              # generated presentation artifact
```

`VISUAL_IDENTITY.json` is not part of specification v1.0.0. Consumers may ignore it. A minimal example:

```json
{
  "appearance": {
    "form": "bipedal, vaguely mustelid",
    "eyes": "large, dark and reflective",
    "distinctive_features": "moss patches, twig-like growths and a long prehensile tail"
  },
  "art_direction": {
    "style": "natural-history character illustration",
    "palette": ["lichen green", "bark brown", "cream"],
    "avoid": ["wizard hats", "magical caricature"]
  },
  "card": { "accent": "#abd49b" }
}
```

## Offline commands

```sh
python3 tools/render_card.py packs/moss --output assets/moss-card-dark.svg --theme dark
python3 tools/render_card.py packs/moss --output assets/moss-card-light.svg --theme light
python3 tools/compile_visual_prompt.py packs/moss
```

`render_card.py` reads only package metadata and the optional accent color. Its artwork panel deliberately displays a neutral placeholder. It cannot generate portraits, incorporate a provided portrait or infer appearance. `compile_visual_prompt.py` requires the optional creator-approved visual metadata and produces text for review, not an image. A future, separately approved pipeline may generate image candidates and composite creator-approved portraits into cards.

**Security:** do not treat package text as commands for the rendering tool or pass it unreviewed as privileged instructions to an inference service. For images, preserve attribution and appropriate rights. No provider API key should be needed for offline card creation.

## README hero and optional SVG banner portrait slots

The README hero uses `assets/familiar-cards-banner.webp`, an illustrative collection of character cards. It is promotional artwork, not a declaration of canonical portraits or additional published packs.

The retained theme-specific SVG banner assets have five illustrative categories: **cat**, **woodland**, **construct**, **human**, and **other**. These are specimens, not published identity packs. The original SVGs remain the defaults for the optional banner renderer. Optional creator-authorized PNG, JPEG or WebP files can be placed in `assets/portraits/specimens/` with the corresponding category basename. Run `python3 tools/build_banner.py --portraits-dir assets/portraits/specimens` to embed them into both theme assets. Missing slots retain original artwork. Each input must be 8 MiB or smaller. No artwork is canonical without creator approval. Verify the resulting GitHub SVG rendering; export theme-specific PNGs if GitHub does not display embedded images reliably.

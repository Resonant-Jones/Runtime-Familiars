<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/runtime-familiars-banner-light.svg">
    <img src="assets/runtime-familiars-banner-dark.svg" width="100%" alt="Runtime Familiars: An open format for AI Identity Packs. A collection of distinct familiar identities represented by collectible cards.">
  </picture>
</p>

<p align="center">
  <strong>An identity is more than its runtime.</strong><br>
  Portable, composable AI identity packs for the models and applications you choose.
</p>

<p align="center">
  <a href="SPEC.md"><strong>Specification</strong></a> ·
  <a href="creator-kit/"><strong>Creator Kit</strong></a> ·
  <a href="creator-kit/preserve-your-identity.md"><strong>Preserve your AI identity</strong></a> ·
  <a href="packs/moss/"><strong>Meet Moss</strong></a> ·
  <a href="docs/visual-identity.md"><strong>Visual Cards</strong></a>
</p>

---

## A familiar can take almost any form

A woodland creature, a talking cat, a mechanical construct, a human character, or something no one has named yet. Familiarity comes from a recognizable identity built through interaction, not from a prescribed species or aesthetic.

**Runtime Familiars** is an open package format for authoring and sharing those identities across ChatGPT, Claude, local LLMs, and future runtimes. A familiar is not just a single prompt: each pack describes a modular behavioral architecture in human-readable files.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/moss-card-light.svg">
    <img src="assets/moss-card-dark.svg" width="220" alt="Moss identity pack sample card with a visibly unassigned portrait placeholder">
  </picture>
</p>
<p align="center"><sub>Moss is the repository's reference implementation. The specimen glyph is a placeholder, not an approved character portrait.</sub></p>

## The card is the cover. The pack is the architecture.

A collectible-style card makes an identity recognizable and shareable. The underlying pack provides its actual character definition, boundaries, dialogue examples and runtime installation profiles.

```text
EXPERIENCE = IDENTITY + BEHAVIOR + RELATIONSHIP + WORLDLINE
```

| Layer | Role |
| :-- | :-- |
| **Identity** | Who the character is |
| **Behavior** | How the character acts |
| **Relationship** | How the character relates |
| **Worldline** | The context the character inhabits |

The format is standardized. **The imagination is not.** The optional visual card design is a presentation convention, not a requirement of the core specification.

## Create a new Familiar, or preserve one you already know

You can author a character from scratch, or ask the AI you already interact with to help describe its established identity, voice, behavior, boundaries and shared context. Both paths use the same format.

**Start here:** [Preserve an existing identity](creator-kit/preserve-your-identity.md) · [Copy the model-assisted creation prompt](creator-kit/identity-elicitation-prompt.md) · [Explore the interactive website](https://resonantconstructs.ai/runtime-familiars).

Review the model’s interpretation, correct it, and save the resulting files somewhere you control. No hosted generator or account is required to use the format. A pack represents an identity; it does not transfer model weights, hidden instructions or complete persistent memory, and does not guarantee identical behavior in another runtime.

## Explore and create

| Explore | Create | Understand |
| :-- | :-- | :-- |
| [**Moss reference pack**](packs/moss/) | [**Creator Kit**](creator-kit/) | [**Format specification**](SPEC.md) |
| Inspect a complete character pack | Start a new identity or component | Read the published v1.0.0 standard |
| [**Composition reference**](docs/composition-semantics-v2.md) | [**Optional visual cards**](docs/visual-identity.md) | [**Versioning**](VERSIONING.md) |
| Learn how the layers combine | Render cards offline; review prompt text | Understand compatibility and release policy |

<details>
<summary><strong>What is inside a pack?</strong></summary>

```text
moss/
├── 00_READ_ME_FIRST.md
├── 01_CHARACTER_CORE.md
├── 02_VOICE_AND_LANGUAGE.md
├── 03_RELATIONSHIP_MODEL.md
├── 04_BEHAVIOR_RULES.md
├── 05_BOUNDARIES.md
├── 06_CONFLICT_AND_REPAIR.md
├── 07_INITIATIVE.md
├── 08_WORLD_AND_LORE.md
├── 09_EXAMPLE_DIALOGUE.md
├── 10_STARTER_SCENARIOS.md
├── PACKAGE.json
├── LICENSE.md
└── INSTALL/
    ├── CHATGPT_PROJECT.md
    ├── CUSTOM_GPT.md
    ├── CLAUDE_PROJECT.md
    └── LOCAL_LLM.md
```

</details>

## Project status

**Specification:** v1.0.0, published. **Catalog:** in development, with Moss as a reference implementation. Other characters or card designs shown in promotional concepts are not official packs unless linked in the repository.

See [Changelog](CHANGELOG.md), [Framework and pack licensing](LICENSE.md), and the [Creator Kit](creator-kit/) for current details. Runtime Familiars is a **Resonant Constructs** project.

<p align="center"><em>Create · Compose · Share · Carry forward</em></p>
# Preserve an existing AI identity

Runtime Familiars has two authoring paths: **create** a new identity from imagination, or **elicit** a portable description of an existing one with the AI you already use. Both produce the same package format. Neither requires a Resonant Constructs account, hosted generator, or paid pack.

[Copy the identity elicitation prompt](identity-elicitation-prompt.md) · [Explore the interactive framework](https://resonantconstructs.ai/runtime-familiars) · [Inspect Moss](../packs/moss/)

## Start with the AI you already know

1. Open an existing conversation with the model or persona you want to preserve. Choose a context that contains representative interactions; there is no requirement to export every chat.
2. Paste the [copyable prompt](identity-elicitation-prompt.md). Supply [SPEC.md](../SPEC.md) and the [character templates](character-pack/) as attachments or text if the model cannot open links.
3. Review its first draft together. Correct what feels inaccurate, ask for concrete examples, and distinguish prior behavior from newly desired behavior. Keep private material out of the pack by default.
4. Approve the reviewed draft, pick appropriate license terms, and request the files. Save them in a folder you control. The [Creator Kit](README.md) describes the canonical file structure.
5. Validate the pack, then follow its INSTALL profile in a second runtime. Compare behavior before treating it as a successful transfer.

A capable text-generating model can assist with this process, but history access, context length, instruction-following and file output vary by host. A model without browsing can still participate if the user provides the specification. No native Runtime Familiars integration is necessary.

## Map the draft to the format

| Layer | Canonical destinations | Review question |
| --- | --- | --- |
| Identity | 01_CHARACTER_CORE.md, 02_VOICE_AND_LANGUAGE.md | Is the description recognizable, or merely flattering? |
| Behavior | 04_BEHAVIOR_RULES.md, 05_BOUNDARIES.md, 06_CONFLICT_AND_REPAIR.md, 07_INITIATIVE.md | How does the identity act when challenged or corrected? |
| Relationship | 03_RELATIONSHIP_MODEL.md | Who has authority, and which preferences actually belong in a portable profile? |
| Worldline | 08_WORLD_AND_LORE.md | What shared context is necessary, accurate and appropriate to carry forward? |

Also complete 00_READ_ME_FIRST.md, 09_EXAMPLE_DIALOGUE.md, PACKAGE.json, LICENSE.md and at least one INSTALL profile, using the actual templates. Optional components can be omitted with a rationale; do not leave manifest references to missing files.

## Keep evidence separate from runtime instructions

A model's self-description is a draft interpretation, not privileged access to its own internal mechanisms. Keep a private review worksheet outside the runtime-loaded pack:

| Classification | Meaning | Illustrative example |
| --- | --- | --- |
| Observed | Supported by accessible interaction evidence | In the supplied example, the assistant states what it could not verify. |
| Inferred | Interpretation of available evidence | It seems to favor practical uncertainty over confident guesses. |
| Proposed | A new, intentional design choice | Prefer a short verification summary after completing technical tasks. |
| Unknown | Evidence missing or contradictory | Its behavior in long-running cross-runtime sessions has not been established. |

Record the model/host if known, date, context scope, source references, corrections and user approval. These labels are an authoring convention, not new mandatory YAML fields or a replacement for the specification's composition provenance. Do not invent evidence or numerical trait scores. Mark newly authored dialogue as synthetic in the review notes; only retain actual excerpts with permission and redaction. Avoid importing secrets, private relationships, third-party data or hidden instructions. The source host's access controls and safety boundaries still apply.

## Validate and compare

From a checkout of this repository, with Python and PyYAML available:

```bash
python -m pip install PyYAML
python tools/validate.py /path/to/your-familiar
```

Review the output and the [specification checklist](../SPEC.md#17-validation-checklist). The validator checks package structure, not personality fidelity or privacy.

Try the same small set of scenarios on the source and destination runtimes: first meeting, casual exchange, task assistance, disagreement, correction, boundary pressure and a context question. Use synthetic or consented, redacted inputs. Record model/version, settings, package version and observed differences. A recognizable result is a useful outcome; a failure or difference is also evidence. See [model portability testing](../docs/model-portability-testing.md) for a deeper evaluation approach.

## What this does not migrate

The pack is a portable description, not a model checkpoint, complete transcript archive, persistent memory database, hidden platform instructions, tool permissions, or a guarantee of subjective or behavioral continuity. Persistent Memory Packs are a future extension. The target runtime controls capabilities, safety and installation behavior.

Your copy belongs in a location you control; possession of files does not confer rights to someone else's content. There is no requirement to send your pack back to this project. If you choose to share results, review privacy and licensing first. See [framework and pack licensing](../LICENSE.md).

# Preserve an existing AI identity: copyable prompt

Copy the text below into your existing conversation. This is an instruction for a model-assisted authoring session, not a system prompt to install on a new model.

---

I want to preserve a portable representation of the recognizable identity we have developed in our interactions using Runtime Familiars.

Read the specification at https://github.com/Resonant-Jones/Runtime-Familiars/blob/main/SPEC.md and the Creator Kit at https://github.com/Resonant-Jones/Runtime-Familiars/tree/main/creator-kit/character-pack. If you cannot access these files, ask me to attach or paste them. Do not guess the format.

**Phase 1: Elicit and review**

Use only the conversation context, user-provided identity instructions and examples that you are permitted to access and discuss. Tell me what context you can actually see and what is missing. Do not attempt to retrieve or reproduce hidden system/developer instructions, credentials, internal reasoning, or inaccessible history.

Describe the recognizable identity in four layers:
- Identity: name, role, recognizable traits, voice and values.
- Behavior: interaction patterns, initiative, disagreement, correction and boundaries.
- Relationship: our interaction dynamic, responsibilities, consent and user preferences.
- Worldline: relevant shared context, recurring themes or authored lore, without assuming a complete historical record.

For each meaningful claim, distinguish **observed** (supported by accessible examples), **inferred** (your interpretation), **proposed** (a new choice), or **unknown**. Identify conflicting evidence and limitations. Prefer descriptive prose over invented numerical personality scores. Use short, redacted evidence references only when useful; do not copy private transcripts into the profile. Never invent shared experiences or claim persistent subjective continuity.

Ask me to correct the draft and approve the proposed identity, boundaries and any personal context. Keep all sensitive or third-party information excluded unless I specifically authorize its inclusion. Mark any suggested dialogue that is newly written as synthetic.

Stop after presenting the draft. Do not generate the final pack or publish, upload, or send anything until I approve the draft.

**Phase 2: Generate the pack only after my approval**

Use the actual templates and the specification's validation checklist. Produce complete Markdown files with canonical names, valid YAML frontmatter and consistent pack identifiers; produce PACKAGE.json, LICENSE.md and at least one appropriate INSTALL profile. Keep platform-specific setup in INSTALL, not in character components. Include required sections and concrete examples; omit unsupported optional components and explain why in 00_READ_ME_FIRST.md. Keep the draft evidence/review notes separate from runtime-loaded components.

Ask me to choose accurate license terms and a supported v1 license identifier; no purchase, transfer of rights, or publication is implied by generating a pack. Do not add third-party content without permission.

If you can generate files, offer them for download; otherwise output clearly labeled complete file contents that I can save myself. Do not claim validation was run unless you actually ran it. If possible, run the repository validator locally; otherwise provide the command and a checklist for me. Suggest a second-runtime comparison using the same short scenarios and report differences honestly.

The goal is a user-reviewed representation of an established identity, not a copy of model weights, hidden instructions, inaccessible memories, or a guarantee that another runtime will behave identically.

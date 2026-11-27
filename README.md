# ST67 Configuration Builder

English · [Русский](README.ru.md)

![ST67 PODBOR by Studio 67. Interlocking titanium and teal modules, with an orange component in place.](assets/st67-podbor.jpg)

ST67 Configuration Builder turns system setup into an interactive configurator. Explore features and choose what you need, just as you would when configuring a car. Each option comes with a plain-language explanation. Codex turns your selections into a configuration plan covering compatibility, version requirements, external services, and ways to verify the result.

**Developer** · Studio 67  
**Author** · [Master V](https://github.com/RomanovVIII)

## Install

Download or clone this repository. Copy the entire [podbor](skills/podbor) folder into your Codex skills directory. For a user-wide installation the resulting path is `~/.agents/skills/podbor/SKILL.md`. For one project use `.agents/skills/podbor/` in its root. Start a new Codex chat and type `$podbor`. [Codex agent skills](https://developers.openai.com/codex/skills/)

## Try it

While discussing a system, say **“Build a configuration picker”** or **“Сделай подбор комплектации”**. An explicit request also works:

```text
$podbor
```

If the system is already clear, Codex uses the conversation. In a blank chat the skill asks which system you want to configure.

1. Browse the sections and choose the outcomes that matter. All options start unselected. You can return to any section.
2. Open **My configuration**, review the full selection and add requirements in your own words.
3. Choose **Suggest settings**. Codex maps your choices to the product's settings and flags incompatible features or missing prerequisites. Omitted choices stay open. Applying the plan takes a separate request.

For example, in a video editor you might ask for smoother playback while keeping export quality. The picker can offer preview resolution and proxy media, then turn those choices into editor-specific settings.

## Requirements

The interactive picker uses Python 3.9+ (standard library) and a Codex client with inline interactive HTML support. The client can return your selection to the chat. If direct submission is unavailable, the review screen provides text to copy. Clients without an interactive view use numbered choices. The picker follows the language of the conversation.

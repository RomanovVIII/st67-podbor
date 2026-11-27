# Picker catalog

The catalog is a UTF-8 JSON object. `system` is the actual product or workflow. Put the known version or an explicitly qualified assumption in `version`. Use the user's language for all labels and descriptions. Keep sections and groups in display order. Every `id` identifies one option across the entire catalog; use concise stable ASCII IDs. Put dependencies and preview labels in the visible descriptions, for example “Requires the paid edition”. In chat, cite the product documentation used to map these choices to settings.

```json
{
  "system": "My backup tool",
  "version": "Edition or verified release",
  "language": "en",
  "sections": [
    {"title": "Recovery", "groups": [
      {"title": "Recovery goals", "mode": "many", "options": [
        {"id": "restore-file", "title": "Restore individual files", "detail": "Recover an earlier copy of one file."},
        {"id": "test-restore", "title": "Check recovery", "detail": "Restore a sample in a separate location."}
      ]}
    ]}
  ]
}
```

Use `one` for mutually exclusive options. Every group is optional. Use `many` for independent choices. Russian and English interface text is built in. For other languages supply a `ui` object translating the following complete set of strings (braces mark substitutions):

```json
{"review":"My configuration","next":"Next","back":"Back","send":"Suggest settings","clear":"Clear choice","notes":"Other requirements","empty":"No options selected","copy":"Copy the selection into the chat","count":"Selected: {n}","request":"Propose settings for my selection. Leave skipped options open. Explain compatibility and verification. Design only.","unspecified":"Version unspecified"}
```

Build again after editing the catalog. Saved choices are scoped to the exact catalog so the UI cannot silently substitute a new meaning for a previous choice.

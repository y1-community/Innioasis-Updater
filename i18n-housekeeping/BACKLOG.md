# Backlog

Ordered for the next localisation passes. Nothing here is a behaviour change
to the updater, flashing, or the site runtime.

## Done in this pass

- Coverage checker `scripts/i18n/check_catalogs.py` and the read-only workflow
  `.github/workflows/check-i18n-catalogs.yml`.
- 656 placeholder, URL, and code-sample mismatches repaired. One non-string
  catalog entry removed (`pl` had `"reviewed": true` inside `strings`).
- 38 install and safety sentences added for the 29 launch languages that did
  not already have them. Polish already had them and was not rewritten.
  The text lives in `i18n/reviewed/safety-install.json` and in the catalogs.

## P1 — live install copy that is still English

Polish has hundreds of install-guide sentences the other launch catalogs lack.
Many of those keys are an older wording than the HTML now in `install/`.
The next batch should re-read the current English install pages, translate
those exact sentences, and not spend effort on keys that no longer appear as
text nodes.

`bn`, `ms`, and `fil` are the thin launch catalogs (about 1.2% of the source
list, against about 7% for German, French, Japanese, and the others). They
need the shared shell and the install warnings as a set, not another handful
of strings on top of an empty catalog.

## P1 — the long tail

229 of 275 catalogs cover under 1% of `i18n/strings/en.json` (84,359 strings).
Most of that list is generated firmware, release-note, and README text.
`scripts/i18n/translate.py` is already the incremental job for it
(`.github/workflows/update-translations.yml`). Hand-translating that list is
not a reviewable batch.

## P2 — reviewed bundle versus catalogs

`i18n/reviewed/toolbar-donations-goals.json` and `core-ui.json` disagree with
the catalogs for many launch languages (often tens of strings). The Polish
retranslation is newer than the bundle. `scripts/i18n/seed_catalogs.py`
overwrites a catalog value whenever the bundle differs, and it rewrites the
whole file. Do not run it as a cleanup. Reconcile one language at a time and
do not replace a reviewed Polish string with the older bundle.

## P2 — static locale HTML

3,723 committed `_<locale>.html` copies exist (41 suffixes). `install/` has
none, so install guides depend on the runtime catalog. Suffix aliases are
duplicated and easy to edit out of sync: `ja`/`jp`, `ko`/`kr`, `zh-CN`/`zh-cn`,
`zh-TW`/`zh-tw`, `pt-BR`/`pt-br`, `pt-PT`/`pt-pt`. Decide which suffix is
canonical before regenerating pages. Regenerating them is out of scope for a
catalog-only change.

## P2 — English variants

`en`, `en-GB`, `en-US`, `en-AU`, `en-CA`, `en-IN`, and `en-NZ` are allowed to
match the source. The checker does not call that a gap. A spelling pass
(colour/color and similar) is separate work.

## P3 — catalog shape

- App message ids from updater-ce-neo (`nav_home`, `action_unpacking_fmt`, …)
  sit in the same `strings` object as site sentences. The checker skips them
  because the English template is not the key. Splitting them out would stop
  the next audit from mixing the two.
- `identical_gap` on Polish (270) is mostly version titles (`Y2Linux 1.0 Beta …`),
  menu paths, the label `Install / Restore`, and source keys that are already
  not English (`Cette page est également disponible en français.`). Do not
  "translate" that list until the metric ignores titles and non-English keys.
- Broken brand masks that were already in a few catalogs (`[[0]`, `[[2]`) are
  still there when the original brand could not be recovered. They are not
  site source sentences with a `{placeholder}`.
- Extraction fragments that start with a comma or a full stop should be fixed
  in the pages, not translated as if they were headings.

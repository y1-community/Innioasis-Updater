# Backlog

Ordered for the next localisation passes. Nothing here is a behaviour change
to the updater, flashing, or the site runtime.

## Done in batch 1

- Coverage checker `scripts/i18n/check_catalogs.py` and the read-only workflow
  `.github/workflows/check-i18n-catalogs.yml`.
- 656 placeholder, URL, and code-sample mismatches repaired. One non-string
  catalog entry removed (`pl` had `"reviewed": true` inside `strings`).
- 38 install and safety sentences added for the 29 launch languages that did
  not already have them. Polish already had them and was not rewritten.
  The text lives in `i18n/reviewed/safety-install.json` and in the catalogs.

## Done in batch 2

- 34 complete install-guide sentences that were still English in every launch
  catalog, including Polish. They are the text nodes repeated on the current
  `install/*.html` pages: the stock-restore backup warning (about 30 pages),
  the stable-versus-nightly release choice for Y1 and Y2, the Y1/Y2 scatter
  and stock-restore links, the Y1 Type A / Type B note, the computer-setup
  block (driver, USB permissions, OS targets, SP Flash Tool on a Mac, the
  disconnect warning), and the Solar full-replacement warning.
- Stored in `i18n/reviewed/install-guide-chrome.json` and in the 30 launch
  catalogs. No other catalog was edited. The checker was not changed.
- Coverage of `i18n/strings/en.json` (84,359 strings) moved by 34 keys on each
  of those 30 locales. Bands did not change. See `INVENTORY.md`.

## Done in batch 3

- 32 install-guide sentences that were still English in every launch catalog,
  including Polish. They are the same four Y1 lines with only the model
  display name swapped, for Innioasis / Timmkoo G1, G3, G5, Q3, and Q5, and
  for Innioasis PR1, R1, and SR1: the stable-versus-nightly release choice,
  the manual-recovery line, the stock-restore link, and the "Select …" line.
  Each appears on 3 install pages.
- Stored in `i18n/reviewed/install-guide-models.json` and in the 30 launch
  catalogs. No other catalog was edited. The checker was not changed.
- Coverage of `i18n/strings/en.json` (84,359 strings) moved by 32 keys on each
  of those 30 locales. Bands did not change. See `INVENTORY.md`.

## Done in batch 4

- 117 shared site-shell strings that other launch catalogs already had, filled
  for the thin launch catalogs `bn`, `ms`, and `fil`. They are navigation,
  footer, language-picker, landing, toolbar, and repeated install-chrome
  labels. Creator titles, SEO dumps, and comma- or full-stop-leading
  fragments were left out.
- Stored in `i18n/reviewed/site-shell-thin-launch.json`. Catalogs were updated
  only where a key was missing or still identical to English. Existing
  translations were not overwritten. Polish was not edited.
- The same missing keys were filled in `pt-BR` (28), `da` (6), `fi` (3), and
  `no` (5) without replacing a value that already differed from English.
- Coverage of `i18n/strings/en.json` (84,359 strings): `bn` 1.52% → 1.65%,
  `ms` 1.40% → 1.53%, `fil` 1.31% → 1.45%. Bands did not change. See
  `INVENTORY.md`.

## P1 — live install copy that is still English

Sentences that start with a comma or a full stop are still English on about
26 install pages (the link splits a paragraph into two text nodes). Fix those
in the pages. Do not translate the fragment as if it were a heading.

`bn`, `ms`, and `fil` now have this install set and the batch 4 site-shell
set. They are still the thin launch catalogs (1.65%, 1.53%, and 1.45% of the
source list, against about 7% for German, French, Japanese, and the others).
The next thin-catalog pass should take the remaining shared hub and landing
sentences that are still English in those three catalogs, including landing
copy that the other launch catalogs also still lack.

A5, D1, Q3E, and Q8 do not use those four lines in the current extract. Their
longer one-off hub sentences stay with the long tail.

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

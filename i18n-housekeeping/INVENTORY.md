# Inventory

Measured on this branch with `python3 scripts/i18n/check_catalogs.py`.
The source list is `i18n/strings/en.json`: **84,359** English strings.
There are **275** catalog files in `i18n/catalogs/`.

## What a row means

- **translated**: the catalog has a non-empty value different from the English key.
- **same_ok**: the value matches the English key on purpose. English variants (`en`, `en-GB`, `en-US`, `en-AU`, `en-CA`, `en-IN`, `en-NZ`) count every match here. Other locales count a match only when the key is a product name, file name, URL, code sample, or another identifier from `protectedTerms`.
- **same_gap**: the value is still the English key and it is not in the intentional set. This count also includes version titles and source keys that were never English (see caveats).
- **missing**: the key is absent. Missing keys do not fail the checker.
- **cover**: `(translated + same_ok) / 84359`.

Placeholder, URL, and markup mismatches are not part of the coverage percentage. Before this branch the checker found **656** of them and **1** non-string entry (`pl`, `"reviewed": true` inside `strings`). After the repair the same command reports **0** mismatches and **0** syntax errors.

## Batch 1, launch languages

These are the locales in `CORE_LOCALES` in `scripts/i18n/translate.py`, plus the coverage of the whole source list. The safety batch adds 38 install sentences to every locale except Polish, which already had them. Nine of those sentences are not in `en.json` (the extract is behind a few live pages), so the translated count rises by less than 38. Polish copy was not edited; the catalog only lost a boolean `reviewed` field that had been stored inside `strings`, and its `count` was set to the real number of entries.

| Locale | Translated before | Translated after | same_gap before | same_gap after | Missing before | Missing after | Cover before | Cover after | Mismatches before | Mismatches after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 5758 | 5787 | 3 | 3 | 78577 | 78548 | 6.85% | 6.88% | 2 | 0 |
| fr | 6120 | 6149 | 2 | 2 | 78206 | 78177 | 7.29% | 7.33% | 2 | 0 |
| es | 6007 | 6036 | 2 | 2 | 78318 | 78289 | 7.16% | 7.19% | 4 | 0 |
| pt-BR | 5227 | 5255 | 2 | 2 | 79118 | 79089 | 6.21% | 6.24% | 1 | 0 |
| it | 5959 | 5987 | 2 | 2 | 78368 | 78339 | 7.10% | 7.13% | 6 | 0 |
| nl | 6006 | 6033 | 3 | 3 | 78310 | 78281 | 7.17% | 7.20% | 4 | 0 |
| pl | 6181 | 6181 | 270 | 270 | 77439 | 77439 | 7.88% | 7.88% | 0 | 0 |
| ru | 6162 | 6191 | 1 | 1 | 78171 | 78142 | 7.33% | 7.37% | 3 | 0 |
| uk | 6011 | 6039 | 1 | 1 | 78315 | 78286 | 7.16% | 7.20% | 1 | 0 |
| tr | 5941 | 5969 | 2 | 2 | 78385 | 78356 | 7.08% | 7.11% | 3 | 0 |
| ar | 6184 | 6213 | 1 | 1 | 78127 | 78098 | 7.39% | 7.42% | 1 | 0 |
| he | 6047 | 6075 | 0 | 0 | 78285 | 78256 | 7.20% | 7.23% | 1 | 0 |
| fa | 6044 | 6072 | 3 | 3 | 78267 | 78238 | 7.22% | 7.25% | 1 | 0 |
| hi | 6177 | 6204 | 0 | 0 | 78141 | 78112 | 7.37% | 7.41% | 4 | 0 |
| bn | 1162 | 1191 | 2 | 2 | 83170 | 83141 | 1.41% | 1.44% | 4 | 0 |
| id | 5882 | 5909 | 0 | 0 | 78455 | 78426 | 7.00% | 7.03% | 2 | 0 |
| ms | 1068 | 1097 | 3 | 3 | 83270 | 83241 | 1.29% | 1.32% | 0 | 0 |
| fil | 993 | 1022 | 5 | 5 | 83343 | 83314 | 1.20% | 1.23% | 0 | 0 |
| vi | 5936 | 5965 | 1 | 1 | 78402 | 78373 | 7.06% | 7.09% | 1 | 0 |
| th | 6148 | 6177 | 2 | 2 | 78175 | 78146 | 7.33% | 7.36% | 0 | 0 |
| ja | 6143 | 6171 | 1 | 1 | 78183 | 78154 | 7.32% | 7.35% | 3 | 0 |
| ko | 6077 | 6105 | 2 | 2 | 78248 | 78219 | 7.24% | 7.28% | 5 | 0 |
| zh-CN | 6176 | 6204 | 1 | 1 | 78144 | 78115 | 7.37% | 7.40% | 3 | 0 |
| zh-TW | 6169 | 6197 | 1 | 1 | 78151 | 78122 | 7.36% | 7.39% | 3 | 0 |
| sv | 5661 | 5689 | 2 | 2 | 78678 | 78649 | 6.73% | 6.77% | 1 | 0 |
| da | 5537 | 5565 | 6 | 6 | 78794 | 78765 | 6.59% | 6.62% | 1 | 0 |
| fi | 5943 | 5971 | 3 | 3 | 78392 | 78363 | 7.07% | 7.10% | 1 | 0 |
| no | 5693 | 5721 | 3 | 3 | 78640 | 78611 | 6.78% | 6.81% | 1 | 0 |
| cs | 5753 | 5780 | 1 | 1 | 78587 | 78558 | 6.84% | 6.88% | 5 | 0 |
| ro | 5750 | 5777 | 3 | 3 | 78583 | 78554 | 6.84% | 6.88% | 6 | 0 |

## Batch 2, launch languages

Remeasured on `main` (`a87e6d72`) before this branch, then again after adding 34 install-guide sentences. The source list is still **84,359** strings in `i18n/strings/en.json` and **275** catalogs. Every one of the 34 sentences is a key in that list, so each launch catalog's translated count rises by 34. `same_gap` does not move. Mismatches stay **0**. The checker and the workflow were not changed.

The sentences are the complete text nodes shared by the current `install/*.html` pages: the stock-restore backup warning, the stable-versus-nightly choice for Y1 and Y2, the Y1 and Y2 scatter and stock-restore links, the Y1 Type A / Type B note, the computer-setup block, and the Solar full-replacement warning. They are stored in `i18n/reviewed/install-guide-chrome.json`. Polish is included; those exact sentences were not in `pl.json`. Other catalogs were not edited.

| Locale | Translated before | Translated after | same_gap before | same_gap after | Missing before | Missing after | Cover before | Cover after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 5787 | 5821 | 3 | 3 | 78548 | 78514 | 6.88% | 6.93% |
| fr | 6149 | 6183 | 2 | 2 | 78177 | 78143 | 7.33% | 7.37% |
| es | 6036 | 6070 | 2 | 2 | 78289 | 78255 | 7.19% | 7.23% |
| pt-BR | 5255 | 5289 | 2 | 2 | 79089 | 79055 | 6.24% | 6.29% |
| it | 5987 | 6021 | 2 | 2 | 78339 | 78305 | 7.13% | 7.17% |
| nl | 6033 | 6067 | 3 | 3 | 78281 | 78247 | 7.20% | 7.24% |
| pl | 6181 | 6215 | 270 | 270 | 77439 | 77405 | 7.88% | 7.92% |
| ru | 6191 | 6225 | 1 | 1 | 78142 | 78108 | 7.37% | 7.41% |
| uk | 6039 | 6073 | 1 | 1 | 78286 | 78252 | 7.20% | 7.24% |
| tr | 5969 | 6003 | 2 | 2 | 78356 | 78322 | 7.11% | 7.15% |
| ar | 6213 | 6247 | 1 | 1 | 78098 | 78064 | 7.42% | 7.46% |
| he | 6075 | 6109 | 0 | 0 | 78256 | 78222 | 7.23% | 7.27% |
| fa | 6072 | 6106 | 3 | 3 | 78238 | 78204 | 7.25% | 7.29% |
| hi | 6204 | 6238 | 0 | 0 | 78112 | 78078 | 7.41% | 7.45% |
| bn | 1191 | 1225 | 2 | 2 | 83141 | 83107 | 1.44% | 1.48% |
| id | 5909 | 5943 | 0 | 0 | 78426 | 78392 | 7.03% | 7.07% |
| ms | 1097 | 1131 | 3 | 3 | 83241 | 83207 | 1.32% | 1.36% |
| fil | 1022 | 1056 | 5 | 5 | 83314 | 83280 | 1.23% | 1.27% |
| vi | 5965 | 5999 | 1 | 1 | 78373 | 78339 | 7.09% | 7.13% |
| th | 6177 | 6211 | 2 | 2 | 78146 | 78112 | 7.36% | 7.40% |
| ja | 6171 | 6205 | 1 | 1 | 78154 | 78120 | 7.35% | 7.39% |
| ko | 6105 | 6139 | 2 | 2 | 78219 | 78185 | 7.28% | 7.32% |
| zh-CN | 6204 | 6238 | 1 | 1 | 78115 | 78081 | 7.40% | 7.44% |
| zh-TW | 6197 | 6231 | 1 | 1 | 78122 | 78088 | 7.39% | 7.43% |
| sv | 5689 | 5723 | 2 | 2 | 78649 | 78615 | 6.77% | 6.81% |
| da | 5565 | 5599 | 6 | 6 | 78765 | 78731 | 6.62% | 6.66% |
| fi | 5971 | 6005 | 3 | 3 | 78363 | 78329 | 7.10% | 7.14% |
| no | 5721 | 5755 | 3 | 3 | 78611 | 78577 | 6.81% | 6.85% |
| cs | 5780 | 5814 | 1 | 1 | 78558 | 78524 | 6.88% | 6.92% |
| ro | 5777 | 5811 | 3 | 3 | 78554 | 78520 | 6.88% | 6.92% |

## Batch 3, launch languages

Remeasured on `main` (`40266507`) before this branch, then again after adding 32 install-guide sentences. The source list is still **84,359** strings in `i18n/strings/en.json` and **275** catalogs. Every one of the 32 sentences is a key in that list, so each launch catalog's translated count rises by 32. `same_gap` does not move. Mismatches stay **0**. The checker and the workflow were not changed.

The sentences are the same four Y1 lines with only the model display name swapped, for Innioasis / Timmkoo G1, G3, G5, Q3, and Q5, and for Innioasis PR1, R1, and SR1: the stable-versus-nightly release choice, the manual-recovery line, the stock-restore link, and the "Select …" line. Each appears on 3 install pages. They are stored in `i18n/reviewed/install-guide-models.json`. Polish is included; those exact sentences were not in `pl.json`. Other catalogs were not edited. InnioasisY1Themes and updater-ce-neo do not store these sentences.

| Locale | Translated before | Translated after | same_gap before | same_gap after | Missing before | Missing after | Cover before | Cover after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 5821 | 5853 | 3 | 3 | 78514 | 78482 | 6.93% | 6.96% |
| fr | 6183 | 6215 | 2 | 2 | 78143 | 78111 | 7.37% | 7.40% |
| es | 6070 | 6102 | 2 | 2 | 78255 | 78223 | 7.23% | 7.27% |
| pt-BR | 5289 | 5321 | 2 | 2 | 79055 | 79023 | 6.29% | 6.32% |
| it | 6021 | 6053 | 2 | 2 | 78305 | 78273 | 7.17% | 7.21% |
| nl | 6067 | 6099 | 3 | 3 | 78247 | 78215 | 7.24% | 7.28% |
| pl | 6215 | 6247 | 270 | 270 | 77405 | 77373 | 7.92% | 7.96% |
| ru | 6225 | 6257 | 1 | 1 | 78108 | 78076 | 7.41% | 7.45% |
| uk | 6073 | 6105 | 1 | 1 | 78252 | 78220 | 7.24% | 7.28% |
| tr | 6003 | 6035 | 2 | 2 | 78322 | 78290 | 7.15% | 7.19% |
| ar | 6247 | 6279 | 1 | 1 | 78064 | 78032 | 7.46% | 7.50% |
| he | 6109 | 6141 | 0 | 0 | 78222 | 78190 | 7.27% | 7.31% |
| fa | 6106 | 6138 | 3 | 3 | 78204 | 78172 | 7.29% | 7.33% |
| hi | 6238 | 6270 | 0 | 0 | 78078 | 78046 | 7.45% | 7.48% |
| bn | 1225 | 1257 | 2 | 2 | 83107 | 83075 | 1.48% | 1.52% |
| id | 5943 | 5975 | 0 | 0 | 78392 | 78360 | 7.07% | 7.11% |
| ms | 1131 | 1163 | 3 | 3 | 83207 | 83175 | 1.36% | 1.40% |
| fil | 1056 | 1088 | 5 | 5 | 83280 | 83248 | 1.27% | 1.31% |
| vi | 5999 | 6031 | 1 | 1 | 78339 | 78307 | 7.13% | 7.17% |
| th | 6211 | 6243 | 2 | 2 | 78112 | 78080 | 7.40% | 7.44% |
| ja | 6205 | 6237 | 1 | 1 | 78120 | 78088 | 7.39% | 7.43% |
| ko | 6139 | 6171 | 2 | 2 | 78185 | 78153 | 7.32% | 7.35% |
| zh-CN | 6238 | 6270 | 1 | 1 | 78081 | 78049 | 7.44% | 7.48% |
| zh-TW | 6231 | 6263 | 1 | 1 | 78088 | 78056 | 7.43% | 7.47% |
| sv | 5723 | 5755 | 2 | 2 | 78615 | 78583 | 6.81% | 6.84% |
| da | 5599 | 5631 | 6 | 6 | 78731 | 78699 | 6.66% | 6.70% |
| fi | 6005 | 6037 | 3 | 3 | 78329 | 78297 | 7.14% | 7.18% |
| no | 5755 | 5787 | 3 | 3 | 78577 | 78545 | 6.85% | 6.89% |
| cs | 5814 | 5846 | 1 | 1 | 78524 | 78492 | 6.92% | 6.95% |
| ro | 5811 | 5843 | 3 | 3 | 78520 | 78488 | 6.92% | 6.96% |

## Where the strings live

| Location | Role |
| --- | --- |
| `i18n/strings/en.json` | Source keys for the coverage denominator (84,359). Generated by `scripts/i18n/extract_strings.py`. |
| `i18n/strings/ui.json` | 1,727 strings harvested from the JS shell. |
| `i18n/worklists/modals.json` | 98 dock and donation strings. Launch catalogs already contain almost all of them. |
| `i18n/reviewed/core-ui.json`, `toolbar-donations-goals.json` | Hand-reviewed bundles. They disagree with the catalogs in places; see the backlog. |
| `i18n/reviewed/safety-install.json` | The 38 install and safety sentences added in batch 1, 29 languages. |
| `i18n/reviewed/install-guide-chrome.json` | The 34 install-guide sentences added in batch 2, 30 launch languages including Polish. |
| `i18n/reviewed/install-guide-models.json` | The 32 other-model install-guide sentences added in batch 3, 30 launch languages including Polish. |
| `i18n/reviewed/site-shell-thin-launch.json` | The 117 site-shell strings added in batch 4 for `bn`, `ms`, and `fil`, plus missing keys in `pt-BR`, `da`, `fi`, and `no`. |
| `i18n/catalogs/*.json` | Runtime lookup. Keys are English source text, plus updater-ce-neo message ids mixed in. |
| `i18n/locales.json` | Locale registry, including `dir` for RTL. |
| `docs/i18n-glossary-pl.md` | Polish style guide from the retranslation. Not changed here. |
| `*_<locale>.html` | 3,723 committed static copies across 41 suffixes. `install/` has **0** locale copies, so those guides are translated at runtime from the catalog. |

Static suffix aliases that duplicate another code: `jp` (121) beside `ja` (124), `kr` (54) beside `ko` (124), `zh-cn` (53) beside `zh-CN` (124), `zh-tw` (53) beside `zh-TW` (124), `pt-br` (53) beside `pt-BR` (76), `pt-pt` (53) beside `pt-PT` (57).

Coverage bands after batch 1, and still after batches 2, 3, and 4: **22** catalogs at 7% or more, **21** between 5% and 7%, **3** between 1% and 5% (`bn` 1.65%, `ms` 1.53%, `fil` 1.45%), **229** under 1%. The batch 4 keys move the thin catalogs by about 0.13 percentage points, so no catalog changes band.

## Batch 4, thin launch catalogs

Remeasured on `main` (`6edd70a755`) before this branch, then again after adding 117 site-shell strings. The source list is still **84,359** strings in `i18n/strings/en.json` and **275** catalogs. `Browse firmware` is in the reviewed bundle and in the catalogs, but it is not a key in the current `en.json`, so the translated count rises by one less than the number of catalog keys added. Mismatches stay **0**. The checker and the workflow were not changed.

The strings are shared navigation, footer, language-picker, landing, toolbar, and repeated install-chrome labels that German, Indonesian, Hindi, or Japanese already translated. They are stored in `i18n/reviewed/site-shell-thin-launch.json`. Catalogs were updated only where a key was missing or still identical to English. Polish was not edited. Other launch catalogs were left unchanged except for missing keys in `pt-BR`, `da`, `fi`, and `no`.

| Locale | Translated before | Translated after | same_gap before | same_gap after | Missing before | Missing after | Cover before | Cover after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bn | 1257 | 1364 | 2 | 2 | 83075 | 82968 | 1.52% | 1.65% |
| ms | 1163 | 1274 | 3 | 3 | 83175 | 83064 | 1.40% | 1.53% |
| fil | 1088 | 1204 | 5 | 4 | 83248 | 83133 | 1.31% | 1.45% |
| pt-BR | 5321 | 5349 | 2 | 1 | 79023 | 78996 | 6.32% | 6.36% |
| da | 5631 | 5637 | 6 | 6 | 78699 | 78693 | 6.70% | 6.71% |
| fi | 6037 | 6040 | 3 | 3 | 78297 | 78294 | 7.18% | 7.19% |
| no | 5787 | 5792 | 3 | 3 | 78545 | 78540 | 6.89% | 6.89% |

The other 23 launch locales kept the batch 3 counts.

## All catalogs after batch 4

Unchanged locales keep the batch 3 counts.

| Locale | Catalog keys | Translated | same_ok | same_gap | Missing | Cover | Mismatches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| aa | 1684 | 583 | 15 | 1 | 83760 | 0.71% | 0 |
| ab | 1694 | 595 | 14 | 0 | 83750 | 0.72% | 0 |
| ace | 1683 | 581 | 16 | 1 | 83761 | 0.71% | 0 |
| ach | 1588 | 492 | 12 | 2 | 83853 | 0.60% | 0 |
| af | 1634 | 532 | 16 | 1 | 83810 | 0.65% | 0 |
| ak | 1690 | 587 | 17 | 1 | 83754 | 0.72% | 0 |
| alz | 1580 | 483 | 12 | 3 | 83861 | 0.59% | 0 |
| am | 1683 | 584 | 13 | 1 | 83761 | 0.71% | 0 |
| ar-SA | 1928 | 751 | 33 | 1 | 83574 | 0.93% | 0 |
| ar | 7985 | 6279 | 47 | 1 | 78032 | 7.50% | 0 |
| as | 1692 | 591 | 16 | 0 | 83752 | 0.72% | 0 |
| av | 1704 | 605 | 14 | 0 | 83740 | 0.73% | 0 |
| awa | 1692 | 593 | 14 | 0 | 83752 | 0.72% | 0 |
| ay | 1702 | 602 | 15 | 0 | 83742 | 0.73% | 0 |
| az | 1640 | 540 | 15 | 0 | 83804 | 0.66% | 0 |
| ba | 1702 | 603 | 14 | 0 | 83742 | 0.73% | 0 |
| bal | 1697 | 598 | 14 | 0 | 83747 | 0.73% | 0 |
| ban | 1684 | 582 | 16 | 1 | 83760 | 0.71% | 0 |
| bbc | 1690 | 588 | 16 | 1 | 83754 | 0.72% | 0 |
| bci | 1683 | 580 | 17 | 1 | 83761 | 0.71% | 0 |
| be | 1656 | 560 | 13 | 1 | 83785 | 0.68% | 0 |
| bem | 1700 | 599 | 15 | 1 | 83744 | 0.73% | 0 |
| ber-Latn | 1688 | 587 | 15 | 1 | 83756 | 0.71% | 0 |
| ber | 1698 | 599 | 14 | 0 | 83746 | 0.73% | 0 |
| bew | 1615 | 518 | 15 | 0 | 83826 | 0.63% | 0 |
| bg | 1657 | 558 | 14 | 0 | 83787 | 0.68% | 0 |
| bho | 1704 | 605 | 14 | 0 | 83740 | 0.73% | 0 |
| bik | 1591 | 495 | 12 | 2 | 83850 | 0.60% | 0 |
| bm-Nkoo | 1702 | 603 | 14 | 0 | 83742 | 0.73% | 0 |
| bm | 1691 | 591 | 14 | 1 | 83753 | 0.72% | 0 |
| bn-IN | 1871 | 718 | 22 | 2 | 83617 | 0.88% | 0 |
| bn | 2571 | 1364 | 25 | 2 | 82968 | 1.65% | 0 |
| bo | 1693 | 590 | 16 | 2 | 83751 | 0.72% | 0 |
| br | 1622 | 524 | 15 | 1 | 83819 | 0.64% | 0 |
| bs | 1590 | 490 | 15 | 3 | 83851 | 0.60% | 0 |
| bts | 1625 | 525 | 15 | 0 | 83819 | 0.64% | 0 |
| btx | 1688 | 585 | 16 | 2 | 83756 | 0.71% | 0 |
| bua | 1670 | 572 | 13 | 0 | 83774 | 0.69% | 0 |
| ca | 1631 | 527 | 16 | 3 | 83813 | 0.64% | 0 |
| ce | 1704 | 605 | 14 | 0 | 83740 | 0.73% | 0 |
| ceb | 1598 | 495 | 16 | 5 | 83843 | 0.61% | 0 |
| cgg | 1686 | 583 | 16 | 2 | 83758 | 0.71% | 0 |
| ch | 1607 | 507 | 16 | 2 | 83834 | 0.62% | 0 |
| chk | 1682 | 580 | 16 | 1 | 83762 | 0.71% | 0 |
| chm | 1558 | 467 | 10 | 0 | 83882 | 0.57% | 0 |
| ckb | 1670 | 572 | 16 | 0 | 83771 | 0.70% | 0 |
| cnh | 1589 | 487 | 17 | 3 | 83852 | 0.60% | 0 |
| co | 1585 | 483 | 16 | 4 | 83856 | 0.59% | 0 |
| crh-Latn | 1689 | 588 | 16 | 0 | 83755 | 0.72% | 0 |
| crh | 1703 | 604 | 14 | 0 | 83741 | 0.73% | 0 |
| crs | 1602 | 505 | 15 | 0 | 83839 | 0.62% | 0 |
| cs | 7255 | 5846 | 20 | 1 | 78492 | 6.95% | 0 |
| cv | 1676 | 578 | 13 | 0 | 83768 | 0.70% | 0 |
| cy | 1646 | 546 | 14 | 1 | 83798 | 0.66% | 0 |
| da | 7055 | 5637 | 23 | 6 | 78693 | 6.71% | 0 |
| de-AT | 6647 | 5070 | 17 | 1 | 79271 | 6.03% | 0 |
| de-CH | 6647 | 5070 | 17 | 1 | 79271 | 6.03% | 0 |
| de | 7643 | 5853 | 21 | 3 | 78482 | 6.96% | 0 |
| din | 1694 | 591 | 18 | 0 | 83750 | 0.72% | 0 |
| doi | 1704 | 606 | 13 | 0 | 83740 | 0.73% | 0 |
| dov | 1625 | 524 | 15 | 1 | 83819 | 0.64% | 0 |
| dv | 1688 | 590 | 13 | 0 | 83756 | 0.71% | 0 |
| dyu | 1688 | 585 | 16 | 2 | 83756 | 0.71% | 0 |
| dz | 1704 | 601 | 16 | 2 | 83740 | 0.73% | 0 |
| ee | 1684 | 581 | 17 | 1 | 83760 | 0.71% | 0 |
| el | 7146 | 5741 | 18 | 1 | 78599 | 6.83% | 0 |
| en-AU | 198 | 0 | 141 | 0 | 84218 | 0.17% | 0 |
| en-CA | 198 | 0 | 141 | 0 | 84218 | 0.17% | 0 |
| en-GB | 1196 | 1 | 141 | 0 | 84217 | 0.17% | 0 |
| en-IN | 198 | 0 | 141 | 0 | 84218 | 0.17% | 0 |
| en-NZ | 198 | 0 | 141 | 0 | 84218 | 0.17% | 0 |
| en-US | 1202 | 1 | 146 | 0 | 84212 | 0.17% | 0 |
| en | 244 | 0 | 148 | 0 | 84211 | 0.18% | 0 |
| eo | 1656 | 554 | 15 | 2 | 83788 | 0.67% | 0 |
| es-419 | 6951 | 5270 | 26 | 2 | 79061 | 6.28% | 0 |
| es-AR | 6914 | 5269 | 26 | 2 | 79062 | 6.28% | 0 |
| es-ES | 6914 | 5269 | 26 | 2 | 79062 | 6.28% | 0 |
| es-MX | 6914 | 5269 | 26 | 2 | 79062 | 6.28% | 0 |
| es | 8031 | 6102 | 32 | 2 | 78223 | 7.27% | 0 |
| et | 1646 | 544 | 15 | 2 | 83798 | 0.66% | 0 |
| eu | 1637 | 535 | 15 | 2 | 83807 | 0.65% | 0 |
| fa-AF | 1665 | 561 | 15 | 1 | 83782 | 0.68% | 0 |
| fa | 7623 | 6138 | 46 | 3 | 78172 | 7.33% | 0 |
| ff | 1684 | 581 | 16 | 2 | 83760 | 0.71% | 0 |
| fi | 7518 | 6040 | 22 | 3 | 78294 | 7.19% | 0 |
| fil | 1303 | 1204 | 18 | 4 | 83133 | 1.45% | 0 |
| fj | 1685 | 584 | 15 | 2 | 83758 | 0.71% | 0 |
| fo | 1683 | 581 | 16 | 2 | 83760 | 0.71% | 0 |
| fon | 1683 | 580 | 17 | 2 | 83760 | 0.71% | 0 |
| fr-BE | 6949 | 5302 | 25 | 3 | 79029 | 6.31% | 0 |
| fr-CA | 7317 | 5640 | 28 | 2 | 78689 | 6.72% | 0 |
| fr-CH | 6949 | 5302 | 25 | 3 | 79029 | 6.31% | 0 |
| fr | 8110 | 6215 | 31 | 2 | 78111 | 7.40% | 0 |
| fur | 1661 | 559 | 17 | 1 | 83782 | 0.68% | 0 |
| fy | 1593 | 491 | 18 | 3 | 83847 | 0.60% | 0 |
| ga | 1659 | 560 | 14 | 1 | 83784 | 0.68% | 0 |
| gaa | 1682 | 581 | 15 | 2 | 83761 | 0.71% | 0 |
| gd | 1636 | 537 | 14 | 1 | 83807 | 0.65% | 0 |
| gl | 1637 | 536 | 14 | 3 | 83806 | 0.65% | 0 |
| gn | 1683 | 583 | 16 | 0 | 83760 | 0.71% | 0 |
| gom | 1692 | 595 | 13 | 0 | 83751 | 0.72% | 0 |
| gu | 1673 | 572 | 15 | 2 | 83770 | 0.70% | 0 |
| gv | 1677 | 575 | 16 | 2 | 83766 | 0.70% | 0 |
| ha | 1646 | 545 | 14 | 3 | 83797 | 0.66% | 0 |
| haw | 1622 | 525 | 16 | 0 | 83818 | 0.64% | 0 |
| he | 6572 | 6141 | 28 | 0 | 78190 | 7.31% | 0 |
| hi | 7741 | 6270 | 43 | 0 | 78046 | 7.48% | 0 |
| hil | 1586 | 487 | 14 | 4 | 83854 | 0.59% | 0 |
| hmn | 1610 | 503 | 15 | 8 | 83833 | 0.61% | 0 |
| hr | 1621 | 524 | 15 | 1 | 83819 | 0.64% | 0 |
| hrx | 1677 | 575 | 16 | 2 | 83766 | 0.70% | 0 |
| ht | 1628 | 527 | 15 | 2 | 83815 | 0.64% | 0 |
| hu | 7250 | 5852 | 19 | 2 | 78486 | 6.96% | 0 |
| hy | 1663 | 563 | 14 | 2 | 83780 | 0.68% | 0 |
| iba | 1678 | 576 | 16 | 2 | 83765 | 0.70% | 0 |
| id | 7397 | 5975 | 24 | 0 | 78360 | 7.11% | 0 |
| ig | 1642 | 542 | 14 | 2 | 83801 | 0.66% | 0 |
| ilo | 1681 | 574 | 16 | 7 | 83762 | 0.70% | 0 |
| is | 1636 | 536 | 15 | 1 | 83807 | 0.65% | 0 |
| it-CH | 6913 | 5251 | 25 | 5 | 79078 | 6.25% | 0 |
| it | 7950 | 6053 | 31 | 2 | 78273 | 7.21% | 0 |
| iu-Latn | 1670 | 594 | 16 | 0 | 83749 | 0.72% | 0 |
| iu | 1675 | 599 | 15 | 1 | 83744 | 0.73% | 0 |
| iw | 1648 | 551 | 14 | 2 | 83792 | 0.67% | 0 |
| ja | 8174 | 6237 | 33 | 1 | 78088 | 7.43% | 0 |
| jam | 424 | 294 | 32 | 39 | 83994 | 0.39% | 0 |
| jv | 605 | 523 | 15 | 4 | 83817 | 0.64% | 0 |
| jw | 605 | 523 | 15 | 4 | 83817 | 0.64% | 0 |
| ka | 1620 | 546 | 12 | 2 | 83799 | 0.66% | 0 |
| kac | 1649 | 571 | 17 | 1 | 83770 | 0.70% | 0 |
| kek | 1656 | 579 | 16 | 1 | 83763 | 0.71% | 0 |
| kg | 1650 | 572 | 16 | 2 | 83769 | 0.70% | 0 |
| kha | 656 | 576 | 16 | 1 | 83766 | 0.70% | 0 |
| kk | 640 | 561 | 15 | 1 | 83782 | 0.68% | 0 |
| kl | 670 | 589 | 16 | 2 | 83752 | 0.72% | 0 |
| km | 627 | 552 | 13 | 2 | 83792 | 0.67% | 0 |
| kn | 644 | 564 | 15 | 2 | 83778 | 0.69% | 0 |
| ko | 7057 | 6171 | 33 | 2 | 78153 | 7.35% | 0 |
| kr | 666 | 585 | 16 | 2 | 83756 | 0.71% | 0 |
| kri | 651 | 569 | 16 | 3 | 83771 | 0.69% | 0 |
| ktu | 669 | 589 | 16 | 1 | 83753 | 0.72% | 0 |
| ku | 585 | 502 | 18 | 2 | 83837 | 0.62% | 0 |
| kv | 679 | 602 | 14 | 0 | 83743 | 0.73% | 0 |
| ky | 614 | 534 | 15 | 2 | 83808 | 0.65% | 0 |
| la | 532 | 442 | 21 | 9 | 83887 | 0.55% | 0 |
| lb | 572 | 491 | 17 | 4 | 83847 | 0.60% | 0 |
| lg | 633 | 552 | 16 | 2 | 83789 | 0.67% | 0 |
| li | 584 | 499 | 20 | 2 | 83838 | 0.62% | 0 |
| lij | 656 | 576 | 16 | 1 | 83766 | 0.70% | 0 |
| lmo | 650 | 570 | 16 | 1 | 83772 | 0.69% | 0 |
| ln | 648 | 567 | 17 | 1 | 83774 | 0.69% | 0 |
| lo | 604 | 530 | 12 | 2 | 83815 | 0.64% | 0 |
| lt | 614 | 534 | 15 | 2 | 83808 | 0.65% | 0 |
| ltg | 664 | 586 | 15 | 0 | 83758 | 0.71% | 0 |
| lua | 564 | 490 | 13 | 1 | 83855 | 0.60% | 0 |
| luo | 671 | 587 | 15 | 6 | 83751 | 0.71% | 0 |
| lus | 675 | 598 | 13 | 1 | 83747 | 0.72% | 0 |
| lv | 621 | 540 | 16 | 2 | 83801 | 0.66% | 0 |
| mad | 585 | 509 | 15 | 1 | 83834 | 0.62% | 0 |
| mai | 673 | 594 | 15 | 1 | 83749 | 0.72% | 0 |
| mak | 588 | 512 | 16 | 0 | 83831 | 0.63% | 0 |
| mam | 577 | 505 | 12 | 0 | 83842 | 0.61% | 0 |
| mfe | 588 | 513 | 15 | 0 | 83831 | 0.63% | 0 |
| mg | 574 | 493 | 18 | 3 | 83845 | 0.61% | 0 |
| mh | 532 | 449 | 13 | 10 | 83887 | 0.55% | 0 |
| mi | 618 | 537 | 16 | 2 | 83804 | 0.66% | 0 |
| min | 662 | 581 | 16 | 2 | 83760 | 0.71% | 0 |
| mk | 634 | 555 | 14 | 2 | 83788 | 0.67% | 0 |
| ml | 643 | 564 | 14 | 2 | 83779 | 0.69% | 0 |
| mn | 628 | 549 | 15 | 1 | 83794 | 0.67% | 0 |
| mni-Mtei | 676 | 600 | 13 | 0 | 83746 | 0.73% | 0 |
| mr | 634 | 554 | 15 | 2 | 83788 | 0.67% | 0 |
| ms-Arab | 665 | 579 | 16 | 1 | 83763 | 0.71% | 0 |
| ms | 1419 | 1274 | 18 | 3 | 83064 | 1.53% | 0 |
| mt | 595 | 513 | 17 | 2 | 83827 | 0.63% | 0 |
| mwr | 657 | 582 | 15 | 0 | 83762 | 0.71% | 0 |
| my | 593 | 519 | 12 | 2 | 83826 | 0.63% | 0 |
| ndc-ZW | 652 | 573 | 15 | 1 | 83770 | 0.70% | 0 |
| ne | 632 | 556 | 14 | 2 | 83787 | 0.68% | 0 |
| new | 679 | 602 | 14 | 0 | 83743 | 0.73% | 0 |
| nhe | 572 | 497 | 15 | 0 | 83847 | 0.61% | 0 |
| nl-BE | 884 | 733 | 33 | 3 | 83590 | 0.91% | 0 |
| nl | 6759 | 6099 | 42 | 3 | 78215 | 7.28% | 0 |
| no | 6191 | 5792 | 24 | 3 | 78540 | 6.89% | 0 |
| nr | 610 | 529 | 16 | 2 | 83812 | 0.65% | 0 |
| nso | 656 | 575 | 16 | 2 | 83766 | 0.70% | 0 |
| nus | 656 | 575 | 16 | 2 | 83766 | 0.70% | 0 |
| ny | 616 | 538 | 14 | 1 | 83806 | 0.65% | 0 |
| oc | 608 | 532 | 15 | 1 | 83811 | 0.65% | 0 |
| om | 661 | 580 | 17 | 1 | 83761 | 0.71% | 0 |
| or | 646 | 569 | 14 | 0 | 83776 | 0.69% | 0 |
| os | 649 | 573 | 13 | 0 | 83773 | 0.69% | 0 |
| pa-Arab | 665 | 587 | 15 | 0 | 83757 | 0.71% | 0 |
| pa-PK | 204 | 133 | 11 | 2 | 84213 | 0.17% | 0 |
| pa | 633 | 554 | 14 | 2 | 83789 | 0.67% | 0 |
| pag | 541 | 463 | 14 | 5 | 83877 | 0.57% | 0 |
| pam | 521 | 438 | 15 | 9 | 83897 | 0.54% | 0 |
| pap | 588 | 511 | 15 | 2 | 83831 | 0.62% | 0 |
| pl | 7930 | 6247 | 469 | 270 | 77373 | 7.96% | 0 |
| ps | 631 | 553 | 14 | 1 | 83791 | 0.67% | 0 |
| pt-BR | 6056 | 5349 | 13 | 1 | 78996 | 6.36% | 0 |
| pt-PT | 6525 | 5842 | 19 | 0 | 78498 | 6.95% | 0 |
| pt | 6841 | 5971 | 22 | 1 | 78365 | 7.10% | 0 |
| qu | 649 | 568 | 16 | 2 | 83773 | 0.69% | 0 |
| rn | 646 | 566 | 15 | 2 | 83776 | 0.69% | 0 |
| ro | 6243 | 5843 | 25 | 3 | 78488 | 6.96% | 0 |
| rom | 594 | 515 | 15 | 1 | 83828 | 0.63% | 0 |
| ru | 8176 | 6257 | 25 | 1 | 78076 | 7.45% | 0 |
| rw | 616 | 539 | 14 | 0 | 83806 | 0.66% | 0 |
| sa | 669 | 592 | 14 | 0 | 83753 | 0.72% | 0 |
| sah | 639 | 566 | 13 | 0 | 83780 | 0.69% | 0 |
| sat-Latn | 673 | 595 | 15 | 0 | 83749 | 0.72% | 0 |
| sat | 678 | 601 | 14 | 0 | 83744 | 0.73% | 0 |
| scn | 640 | 559 | 16 | 2 | 83782 | 0.68% | 0 |
| sd | 645 | 566 | 14 | 2 | 83777 | 0.69% | 0 |
| se | 590 | 514 | 12 | 1 | 83832 | 0.62% | 0 |
| sg | 656 | 574 | 17 | 2 | 83766 | 0.70% | 0 |
| shn | 655 | 576 | 16 | 0 | 83767 | 0.70% | 0 |
| si | 623 | 547 | 12 | 1 | 83799 | 0.66% | 0 |
| sk | 607 | 528 | 14 | 2 | 83815 | 0.64% | 0 |
| sl | 611 | 535 | 15 | 1 | 83808 | 0.65% | 0 |
| sm | 609 | 528 | 16 | 2 | 83813 | 0.64% | 0 |
| sn | 523 | 439 | 20 | 5 | 83895 | 0.54% | 0 |
| so | 612 | 533 | 14 | 2 | 83810 | 0.65% | 0 |
| sq | 617 | 537 | 15 | 2 | 83805 | 0.65% | 0 |
| sr-Latn | 204 | 136 | 10 | 0 | 84213 | 0.17% | 0 |
| sr | 679 | 602 | 14 | 0 | 83743 | 0.73% | 0 |
| ss | 661 | 581 | 16 | 1 | 83761 | 0.71% | 0 |
| st | 608 | 528 | 15 | 2 | 83814 | 0.64% | 0 |
| su | 618 | 537 | 15 | 3 | 83804 | 0.65% | 0 |
| sus | 535 | 459 | 13 | 3 | 83884 | 0.56% | 0 |
| sv | 6138 | 5755 | 19 | 2 | 78583 | 6.84% | 0 |
| sw-KE | 204 | 133 | 11 | 2 | 84213 | 0.17% | 0 |
| sw | 617 | 537 | 15 | 2 | 83805 | 0.65% | 0 |
| szl | 6260 | 5913 | 28 | 2 | 78416 | 7.04% | 0 |
| ta | 652 | 572 | 15 | 2 | 83770 | 0.70% | 0 |
| tcy | 666 | 590 | 13 | 0 | 83756 | 0.71% | 0 |
| te | 640 | 560 | 15 | 2 | 83782 | 0.68% | 0 |
| tet | 585 | 510 | 14 | 1 | 83834 | 0.62% | 0 |
| tg | 640 | 561 | 14 | 2 | 83782 | 0.68% | 0 |
| th | 7003 | 6243 | 34 | 2 | 78080 | 7.44% | 0 |
| ti | 658 | 579 | 16 | 0 | 83764 | 0.71% | 0 |
| tiv | 669 | 588 | 16 | 2 | 83753 | 0.72% | 0 |
| tk | 618 | 541 | 14 | 0 | 83804 | 0.66% | 0 |
| tl | 561 | 484 | 13 | 4 | 83858 | 0.59% | 0 |
| tn | 657 | 577 | 16 | 1 | 83765 | 0.70% | 0 |
| to | 657 | 576 | 16 | 2 | 83765 | 0.70% | 0 |
| tpi | 571 | 496 | 15 | 0 | 83848 | 0.61% | 0 |
| tr | 6676 | 6035 | 32 | 2 | 78290 | 7.19% | 0 |
| trp | 664 | 584 | 17 | 0 | 83758 | 0.71% | 0 |
| ts | 645 | 565 | 16 | 1 | 83777 | 0.69% | 0 |
| tt | 645 | 568 | 14 | 0 | 83777 | 0.69% | 0 |
| tum | 654 | 574 | 15 | 2 | 83768 | 0.70% | 0 |
| ty | 654 | 573 | 18 | 0 | 83768 | 0.70% | 0 |
| tyv | 640 | 567 | 13 | 0 | 83779 | 0.69% | 0 |
| udm | 649 | 573 | 13 | 0 | 83773 | 0.69% | 0 |
| ug | 566 | 493 | 11 | 2 | 83853 | 0.60% | 0 |
| uk | 6558 | 6105 | 33 | 1 | 78220 | 7.28% | 0 |
| ur | 643 | 564 | 15 | 1 | 83779 | 0.69% | 0 |
| uz | 608 | 530 | 15 | 0 | 83814 | 0.65% | 0 |
| ve | 657 | 576 | 16 | 2 | 83765 | 0.70% | 0 |
| vec | 583 | 510 | 13 | 0 | 83836 | 0.62% | 0 |
| vi | 6441 | 6031 | 20 | 1 | 78307 | 7.17% | 0 |
| war | 629 | 551 | 16 | 2 | 83790 | 0.67% | 0 |
| wo | 651 | 570 | 15 | 3 | 83771 | 0.69% | 0 |
| xh | 639 | 559 | 15 | 2 | 83783 | 0.68% | 0 |
| yi | 655 | 579 | 13 | 0 | 83767 | 0.70% | 0 |
| yo | 620 | 541 | 14 | 2 | 83802 | 0.66% | 0 |
| yua | 582 | 507 | 12 | 3 | 83837 | 0.62% | 0 |
| yue | 663 | 586 | 14 | 0 | 83759 | 0.71% | 0 |
| zap | 660 | 580 | 16 | 1 | 83762 | 0.71% | 0 |
| zh-CN | 8194 | 6270 | 39 | 1 | 78049 | 7.48% | 0 |
| zh-HK | 5943 | 5297 | 33 | 2 | 79027 | 6.32% | 0 |
| zh-TW | 7164 | 6263 | 39 | 1 | 78056 | 7.47% | 0 |
| zu | 630 | 550 | 15 | 2 | 83792 | 0.67% | 0 |

## Caveats

- `same_gap` is not a pure "still in English" list. Version titles (`Y2Linux 1.0 Beta 9.3.18`), the button label `Install / Restore`, and keys that are already another language (`Cette page est également disponible en français.`) land there when the value equals the key.
- Message ids from updater-ce-neo are inside the catalog files but are not part of the 84,359. The checker does not compare their braces to the id.
- A few repaired format strings got a missing `{placeholder}` appended when the original mask token had been deleted entirely. The placeholder is present and the checker accepts it; word order around that token may be awkward.
- Nine of the new safety sentences are in the Polish catalog and on older or split page text, but not in the current `en.json`. They are in the locale catalogs anyway, because the runtime looks up the exact text node.
- Coverage of the whole source list stays near 7% for a full launch language because most of the 84,359 strings are generated firmware and release pages. This pass does not pretend to close that gap.
- Batch 3 fills the G1, G3, G5, Q3, Q5, PR1, R1, and SR1 copies of the Y1 release, recovery, stock-restore, and Select lines. Sentences that start with a comma or a full stop are still not translated. A5, D1, Q3E, and Q8 do not have those four lines in the current `en.json`.
- Batch 4 fills shared shell strings for `bn`, `ms`, and `fil`. Landing sentences that are still English in German, French, and the other launch catalogs were left for a later pass. `Browse firmware` is in the thin catalogs after this batch and is not in the current `en.json`.

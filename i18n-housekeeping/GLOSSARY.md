# Glossary

Terms for the innioasis.app catalogs (`i18n/catalogs/<locale>.json`).
Polish has its own reviewed guide and stays the authority for `pl`:
[`docs/i18n-glossary-pl.md`](../docs/i18n-glossary-pl.md). This file does not
replace that retranslation.

The related repositories `y1-community/InnioasisY1Themes` and
`y1-community/updater-ce-neo` are not edited from this tree. updater-ce-neo
stores app UI as message ids (`nav_home`, `action_unpacking_fmt`) in
`assets/i18n/<locale>.json`. Those ids were copied into the site catalogs
beside the English-keyed site strings. They are app strings, not site
sentences. Do not translate the id, and do not treat braces inside the
value as a mismatch against the id.

## Leave unchanged

Keep these as written, including inside a translated sentence:

- Product and tool names from `i18n/config.json` `protectedTerms`: Innioasis,
  Innioasis Updater, Updater CE, Timmkoo, Rockbox, Rockbox-Y1, Rockbox-Y2,
  Solar, Rondo, Classy, Inniclassic, Koensayr, Y2Player, Y2Linux, Better-Y,
  SP Flash Tool, MTKClient, MediaTek, and the model codes Y1, Y2, G1, G3, G5,
  PR1, R1, D1, Q3, Q5, A5, SR1.
- The SP Flash Tool button **Download** and the app action **Install / Restore**.
  They are labels on the tool, not verbs to localise. "Press Download" keeps
  the word Download.
- File names and tokens: `rom.zip`, `scatter.txt`, `.zip`, APK, ROM, USB,
  microSD, Type A, Type B.
- Placeholders exactly: `{amount}`, `{count}`, `{period}`, `{supporter}`, and
  the same shape for any other `{name}`. URLs stay byte-for-byte.
- Code samples (`<script>`, `<iframe>`, `<package>`, `rom_<model>.zip`). If a
  catalog translated one of these, put the English source back.

`firmware` stays the word firmware in Polish. Other launch languages already
use their own word in the catalogs (German Firmware, French firmware, Japanese
ファームウェア, Chinese 固件 / 韌體, Russian прошивка). Match the existing
catalog, do not invent a second term.

`scatter` is the file type (`scatter.txt`), not the verb "to scatter". Keep
the word scatter (German Scatter-Datei, Polish plik scatter, Chinese scatter
文件). Do not use a word that means "dispersed" or "strewn". `nightly` is the
test-channel option in Updater CE (Nightly-Builds). Do not translate it as
"during the night".

Model display names stay verbatim, including the slash in
`Innioasis / Timmkoo G1`, `G3`, `G5`, `Q3`, and `Q5`, and in `Innioasis PR1`,
`Innioasis R1`, and `Innioasis SR1`. Do not translate the slash or drop
Timmkoo. Case endings already used after Y1 and Y2 stay on the model code
(Finnish `G1:n`, Turkish `G1'i`).

## Wording already used for shared UI

Use the catalog's existing short form when a new sentence names the same thing.
"Original Software" and "Download" as measured in the launch catalogs:

| Locale | Original Software | Download (the verb, not the SP Flash Tool button) |
| --- | --- | --- |
| de | Original-Software | Herunterladen |
| fr | Logiciel d'origine | Télécharger |
| es | Software original | Descargar |
| pt-BR | Software original | Baixar |
| it | Software originale | Scarica |
| nl | Originele software | Downloaden |
| pl | oryginalne oprogramowanie (prose) | Pobierz |
| ru | Заводское ПО | Скачать |
| uk | Заводське ПЗ | Завантажити |
| tr | Orijinal yazılım | İndir |
| ar | البرنامج الأصلي | تنزيل |
| he | תוכנה מקורית | הורדה |
| fa | نرم‌افزار اصلی | دانلود |
| hi | मूल सॉफ़्टवेयर | डाउनलोड |
| bn | মূল সফটওয়্যার | ডাউনলোড |
| id | Perangkat lunak asli | Unduh |
| ms | Perisian Asal | Muat turun |
| fil | Orihinal na Software | I-download |
| vi | Phần mềm gốc | Tải xuống |
| th | ซอฟต์แวร์ดั้งเดิม | ดาวน์โหลด |
| ja | 純正ソフトウェア | ダウンロード |
| ko | 원본 소프트웨어 | 다운로드 |
| zh-CN | 原厂软件 | 下载 |
| zh-TW | 原廠軟體 | 下載 |
| sv | Originalprogramvara | Ladda ner |
| fi | Alkuperäinen ohjelmisto | Lataa |
| no | Original programvare | Last ned |
| cs | Původní software | Stáhnout |
| ro | Software original | Descarcă |

Polish button and safety tone are specified in the Polish guide: informal ty,
imperative buttons, firmware untranslated, theme as motyw, warnings kept as
strong as the English. Do not soften "do not unplug", "charge first", or
"wrong model can make the controls worse" in any language.

## Tone for the launch languages

Match the voice already in each catalog:

- German: Sie. French: vous. Spanish: tú. Portuguese (Brazil): você.
  Italian: tu. Dutch: je / imperative. Russian and Ukrainian: вы / ви.
  Turkish: siz. Japanese: です/ます. Chinese: 请 / 不要, not a softer maybe.

Right-to-left catalogs (ar, he, fa, and the other `dir: rtl` locales in
`i18n/locales.json`) keep placeholders and product names in logical order.
Do not reverse a sentence to "fix" display, and do not wrap a name in extra markup.

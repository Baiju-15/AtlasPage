# AtlasPage 3.0

Use one original annotated textbook page as the visual reference for each lesson. The default is a flat portrait image with straight edges. For the three original topics, a plain command requests restoration. New subjects inherit the closest design with fresh copy and artwork.

| [Democracy](assets/originals/democracy.webp) | [Panchayati Raj](assets/originals/panchayati-raj.webp) | [Westminster vs Presidential](assets/originals/westminster.webp) |
| --- | --- | --- |
| ![Concept](assets/originals/democracy.webp) | ![Institution](assets/originals/panchayati-raj.webp) | ![Comparison](assets/originals/westminster.webp) |
| Definition and floating engraving | Framed panorama | Parallel explanations and matrix |

## Optional precision mode

Use `AP Democracy | precision` for font-based typesetting. The output can differ visually from the original. A PDF request alone preserves the visual default.

For exact English typesetting, use the extracted skill folder. The agent writes a positioned JSON lesson following [the block guide](SKILL.md#using-the-bundled-renderer) and supplies local artwork. Use trusted input only. Install Python 3 and ReportLab. PNG export additionally requires Poppler with pdftoppm on PATH.

```sh
python -m pip install reportlab
python scripts/render.py lesson.json page.pdf --png
```

Omit --png for a PDF alone. The renderer embeds Liberation Serif for print and Caveat for handwritten notes. Their SIL Open Font Licences are in [LICENSE.txt](assets/fonts/LICENSE.txt) and [OFL.txt](assets/fonts/OFL.txt). The renderer checks block bounds, text fit, text collisions and basic glyph coverage. Inspect art placement and final line breaks manually. Use a shaping-capable renderer for Hindi or other unsupported scripts.

For Gemini or another image-only chat, replace the old portable instructions with the new text. Image generation approximates fonts. Uploading the instructions alone cannot run the Python renderer.

## How the layout changes

| Command | Composition |
| --- | --- |
| AP Democracy | Definition inset beside a floating engraving, then features and types |
| AP Panchayati Raj | Stepped title, levels of government and a panoramic village scene |
| AP Westminster vs Presidential | Parallel explanations, comparison table and paired views |
| AP Gravity \| no dropcap | Causal diagram with ordinary opening text |
| AP Gravity \| layout only | Preview the composition in words |
| AP Federalism \| layout=conceptual | Request a concept page explicitly |

The 12 layout choices are conceptual, institutional, comparative, historical, mechanism, anatomical, clinical, chronological, classification, numerical, bilingual and revision. Use the three originals above for visual direction. The arrangement can change with each lesson.

## Start with one command

```text
AP Water cycle | grade 6
```

| Earlier Federalism example | Water Cycle · Grade 6 result |
| --- | --- |
| ![Federalism and the division of powers](assets/federalism.png) | ![Water cycle with labelled arrows](examples/water-cycle.png) |

## Choose a setup

**Skill-capable agents** — Use the included `atlaspage-skill.zip` if your agent accepts a zipped skill folder. Otherwise extract its single `atlaspage/` folder into the agent's skill location. Keep `SKILL.md`, `assets/` and `agents/` together. In an agent that supports explicit invocation, try `@atlaspage Water cycle | grade 6` or `$atlaspage Water cycle | grade 6`.

**ChatGPT, Gemini, Claude and other chat tools** — Start a chat with [AtlasPage.txt](portable/AtlasPage.txt) and all three images from [assets/originals](assets/originals/), or attach the single matching original. Keep them in the same conversation. Then send an AP command. In a new chat, provide the instructions again unless your environment retains them. AP is a conversational shortcut. It works once the instructions are in context.

**Text-only agents** — Add `prompt only` and send the returned prompt and reference to an image generator. Image, file, and PDF support vary by agent. No API keys are needed.

## Commands

| Request | Intended result |
| --- | --- |
| AP Photosynthesis | Illustrated process with directional arrows |
| AP Mitosis vs meiosis \| grade 10 | Matched comparison |
| AP this paragraph \| EN+HI | English text with aligned Hindi meanings |
| AP Human heart \| MBBS | Labelled teaching diagram at medical level |
| AP Fundamental Rights \| UPSC \| PDF | Exam-oriented overview, PDF if supported |
| AP same in Hindi | Translate the last page while preserving its subject |
| AP next | Continue a known sequence |
| AP Water cycle \| prompt only | A renderer prompt with final copy |

Use a specific topic or attach the passage. Say which points must remain verbatim. If a sequence is missing or an abbreviation has several plausible meanings, expect one clarification.

## Adaptive drop caps

AtlasPage now selects the initial of the opening paragraph for each new topic. Restoration preserves the original initial. Changing only the initial preserves the chosen layout.

![Classic, ornate and boxed initials in reading order](assets/drop-caps.png)

| Command | Opening treatment |
| --- | --- |
| AP Water cycle | Plain navy serif by default |
| AP Federalism | White letter on a cobalt square by default |
| AP Mughal Empire | Fine gold edging for an uncrowded history opener |
| AP Democracy \| classic | Force a plain initial |
| AP Geography \| ornate | Request restrained gold details |
| AP Water cycle \| boxed | Request white on cobalt |
| AP Federalism \| no dropcap | Keep ordinary paragraph text |
| AP same \| auto | Return to automatic selection |

Automatic selection considers the subject, letter width, column density and visible page history. In a chat tool, attach the comparison image alongside the selected original when possible. A single lesson uses one opening style.

## Check the result

Try the three civics commands above with `| layout only` first. Look for three distinct compositions. Remove the modifier to render each page. Check that printed text stays serif throughout, handwritten notes point to relevant details and the opening word reads correctly. Verify labels, spelling and factual claims before distribution. The Water Cycle image is an earlier ChatGPT illustration. Results vary by renderer.

## Package contents

- [SKILL.md](SKILL.md) contains the lesson workflow, dimensions, typography, colours, output rules and checks.
- [agents/openai.yaml](agents/openai.yaml) and [assets/icon.svg](assets/icon.svg) provide optional interface metadata.
- The three originals, portable instructions and worked example are linked above.
- [atlaspage-skill.zip](atlaspage-skill.zip) contains only the instructions, metadata, reference assets, renderer, fonts and licences.
- [SHA256SUMS](SHA256SUMS) covers the files in this directory except the checksum list itself. Run `sha256sum -c SHA256SUMS` from this directory to verify them.

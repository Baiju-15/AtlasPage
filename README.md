# AtlasPage

Turn a short request into an illustrated study page with a navy serif title, ink annotations, a central engraving and a one-sentence takeaway. The default output is one flat portrait image in English.

## Start with one command

```text
AP Water cycle | grade 6
```

| Federalism · style reference | Water Cycle · Grade 6 result |
| --- | --- |
| ![Federalism and the division of powers](assets/federalism.png) | ![Water cycle with labelled arrows](examples/water-cycle.png) |

## Choose a setup

**Skill-capable agents** — Use the included `atlaspage-skill.zip` if your agent accepts a zipped skill folder. Otherwise extract its single `atlaspage/` folder into the agent's skill location. Keep `SKILL.md`, `assets/` and `agents/` together. In an agent that supports explicit invocation, try `@atlaspage Water cycle | grade 6` or `$atlaspage Water cycle | grade 6`.

**ChatGPT, Gemini, Claude and other chat tools** — Start a chat with [AtlasPage.txt](portable/AtlasPage.txt) and [federalism.png](assets/federalism.png). Attach both, or paste the instructions and add the image. Then send an AP command. In a new chat, provide the instructions again unless your environment retains them. AP is a conversational shortcut. It works once the instructions are in context.

**Text-only agents** — Add `prompt only` and send the returned prompt and reference to an image generator. Image, file, and PDF support vary by agent. No API keys or dependencies are included.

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

## Check the result

Run the Grade 6 command above. Look for a handwritten question, a single ornamental initial, three distinct cues, a wide illustration with correctly directed arrows, two lower columns and a short answer in the summary. Check that no civics labels or buildings remain. Review spelling, numerical values and source accuracy before distributing any page. The pictures are AI-generated teaching illustrations. Rendering varies by model. The Water Cycle example was generated in ChatGPT. Gemini and Claude have not been independently tested.

## Package contents

- [SKILL.md](SKILL.md) contains the lesson workflow, dimensions, typography, colours, output rules and checks.
- [agents/openai.yaml](agents/openai.yaml) and [assets/icon.svg](assets/icon.svg) provide optional interface metadata.
- The reference, portable instructions and worked example are linked above.
- [atlaspage-skill.zip](atlaspage-skill.zip) contains only the four files needed for skill import.
- [SHA256SUMS](SHA256SUMS) covers the files in this directory except the checksum list itself. Run `sha256sum -c SHA256SUMS` from this directory to verify them.

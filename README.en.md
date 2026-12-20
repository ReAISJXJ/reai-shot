<h1 align="center">
  <img src="docs/assets/reai-shot.svg" width="68" height="68" alt=""><br>
  ReAI Shot
</h1>

<p align="center">
  <strong>Write and review video generation prompts</strong><br>
  By <strong><a href="https://github.com/ReAISJXJ">Reai_qj</a></strong> ·
  <a href="https://github.com/ReAISJXJ/reai-shot/releases/latest">v1.0.0</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="README.md">简体中文</a>
</p>

ReAI Shot is an [Agent Skill](skills/reai-shot/SKILL.md) for **Seedance 2.6, Kling 4.5 Preview and PixVerse V7**. It turns scripts, storyboards and reference materials into video prompts. When adapting a scene to another model, it adjusts shot boundaries, references and sound cues while preserving dialogue and action order.

[Install](#install) · [Quick start](#quick-start) · [Examples](#examples) · [Compare](#prompt-comparison) · [Update](#update)

## Install

Choose one installation method. Writing prompts requires no video platform API key.

### Install with an agent

Send the following to an agent that supports Agent Skills and has access to GitHub and your local files.

```text
Install ReAI Shot for my user account.
https://github.com/ReAISJXJ/reai-shot
Use the skills/reai-shot directory.
Keep any existing install and edits.
Read SKILL.md and report the version
and installation path.
```

In Codex, you can also give `$skill-installer` the [skill directory URL](https://github.com/ReAISJXJ/reai-shot/tree/main/skills/reai-shot).

### Install with the CLI

Run the [skills CLI](https://github.com/vercel-labs/skills#quick-start) from the project root to install the skill for Codex in that project. This requires Node.js 22.20.0 or later and Git.

```sh
npx skills add ReAISJXJ/reai-shot -a codex --project
```

Replace `--project` with `--global` to use the skill in all projects.

<details>
<summary><strong>Install manually from a ZIP</strong></summary>

1. Download [reai-shot-v1.0.0.zip](https://github.com/ReAISJXJ/reai-shot/releases/download/v1.0.0/reai-shot-v1.0.0.zip). Extract the entire `reai-shot` folder.
2. Copy the folder into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` on macOS and Linux. Create the parent directory if needed.
3. Check that `reai-shot/SKILL.md` exists alongside the `references`, `agents` and `scripts` directories.

</details>

## Quick start

Open a new Codex session in the project and invoke `$reai-shot`. The skill defaults to Simplified Chinese. Request English output explicitly.

```text
$reai-shot Write in English for
Kling 4.5, six seconds, one take.
At a small theater, tilt up from a
ticket stub to the usher's face.
Her only line is “Come in.”
No music or captions. Prompt only.
```

**Example output**

```text
One continuous shot in a theater.
0–2.6s | Tilt up from a ticket stub
held between two hands.
2.6–6s | The usher looks up and
softly says “Come in.” Follow her
gaze as the door curtain lifts.
Only her voice and the rustle of
fabric. No score or captions.
```

Paste the resulting prompt into the target video platform. ReAI Shot produces text. It does not upload assets or submit generation jobs.

## Examples

Send any of these requests to your agent. Each title links to the full Chinese prompt. Supply your own reference files and use the labels assigned by the platform.

**Multimodal references** · Seedance 2.6 · [The Night Watchman’s Lamp](examples/lamp-seedance-26.txt)

```text
$reai-shot Seedance 2.6, 12 seconds.
Write a new shot in English.
Use the image for the lamp design,
the video for the wrist motion and
the audio for the watchman's voice.
Only once the lamp lights up does
he whisper “It's on.”
```

**First and last frames** · Kling 4.5 Preview · [The Brass Bell](examples/bell-kling-45.txt)

```text
$reai-shot Kling 4.5, 36 seconds.
Write one continuous take in English.
Start on a shoemaker unlacing a boot.
At 17s a bell rolls out and rings
once. Only after it stops does she
say “There you are.” End on the bell
near the corner of the workbench.
```

**Action timing** · PixVerse V7 · [The Uphill Relay](examples/relay-pixverse-v7.txt)

```text
$reai-shot Write in English for
PixVerse V7. A 60s hand-drawn relay.
Green grips the baton at 19.2s.
Yellow lets go at 19.6s. Keep a
single baton throughout the scene.
Green crosses at 45.3s and slows.
```

[All eight prompts](examples/README.md) · [Camera and sound](skills/reai-shot/references/direction.md) · [Continuity and revisions](skills/reai-shot/references/continuity.md)

## Prompt comparison

All three versions start with the same text brief. In *Through the Crack*, a 45-second scene in 16:9, a potter takes a ceramic shard from a colleague and raises it to the window. Only after sunlight passes through the crack does she say, “Keep it. Mend it for me.”

![A 45-second scene divided into two Seedance clips, five Kling shots and eight PixVerse beats.](docs/assets/timeline.svg)

Each number is a duration in seconds. The orange line marks the end of the handoff at 24 seconds.

| Model and full prompt | The same action, translated from Chinese |
| --- | --- |
| **Seedance 2.6**<br>[24s](examples/kiln-seedance-26-a.txt) + [21s](examples/kiln-seedance-26-b.txt) | Clip 2, `8–12s`<br>Window light traces a warm line through the crack. Her wrist stops. `<soft inhale>` Hold until the entire line is clear. |
| **Kling 4.5 Preview**<br>[5 shots](examples/kiln-kling-45.txt) | `SHOT 3 — 00:24–00:36`<br>The camera rises until the narrow window sits behind the shard. She turns only her wrist. The reflection slips off the glaze and a thread of warm sunlight shines through the crack. |
| **PixVerse V7**<br>[8 beats](examples/kiln-pixverse-v7.txt) | `32.0–36.0s`<br>At 32.4s, sunlight passes through the diagonal crack for the first time, revealing a fine line of warmth. Her fingers steady. She takes a short breath. |

- [Seedance 2.6](skills/reai-shot/references/seedance-26.md) supports 4–30 seconds per clip. This prompt splits the scene into two clips. The second clip starts with the shard already in her left hand. Its local clock resets, so 8 seconds into clip two corresponds to 32 seconds overall.
- [Kling 4.5 Preview](skills/reai-shot/references/kling-45.md) supports 3–45 seconds per generation. The prompt specifies five shots. Shot three follows her hand from over her shoulder. Shot four cuts to her reaction.
- [PixVerse V7](skills/reai-shot/references/pixverse-v7.md) supports 3–60 seconds per generation. The prompt uses eight beats, with light at 32.4 seconds and dialogue at 37 seconds. One shot can span several beats.

<details>
<summary><strong>Try the shared brief</strong></summary>

```text
$reai-shot Write English prompts for
Seedance 2.6, Kling 4.5 Preview and
PixVerse V7. Text only, 45s, 16:9.
A potter in white stands by a kiln,
holding one shard in his right hand.
From the table, a potter in blue
asks “Throw it out?” and walks over.
He lets go only when her left hand
holds it securely. At 24s she has
the shard at her chest. She raises
it to a window and turns her wrist.
Only once light shines through the
crack does she say “Keep it. Mend
it for me.” End on that thin line
of light. No music or captions.
Use the fewest generations possible.
Give one prompt per generation.
```

</details>

Duration ranges were checked on December 20, 2026 and may vary by platform. This comparison covers prompt structure. No video was generated to evaluate timing or quality.

## Update

For a CLI project installation, list installed skills and update just ReAI Shot from the project root.

```sh
npx skills list --project -a codex
npx skills update reai-shot --project
```

For a user-wide installation, use `--global`. If you installed with an agent or ZIP, check the [releases](https://github.com/ReAISJXJ/reai-shot/releases), back up local edits and replace the skill folder at the original path. README-only changes require no reinstall.

## Development and contributions

The optional [offline checker](skills/reai-shot/references/checks.md) checks time ranges, dialogue and reference labels using the Python 3.10+ standard library. Run the tests and build the ZIP from the repository root.

```sh
python -X utf8 -B -m unittest discover -s tests -v
python -X utf8 tools/package.py
```

To report a problem, [open an issue](https://github.com/ReAISJXJ/reai-shot/issues) with the model version, interface, steps to reproduce and expected behavior. Remove private assets, account details and credentials.

## License and attribution

© 2026 **[Reai_qj](https://github.com/ReAISJXJ)** ([@ReAISJXJ](https://github.com/ReAISJXJ)). The [MIT License](LICENSE) permits modification, redistribution and commercial use. Keep the copyright and permission notices with copies or substantial portions. Ordinary prompts and videos made with the skill require no extra credit or watermark.

[Attribution and rights](skills/reai-shot/NOTICE.md) · [Citation](CITATION.cff)

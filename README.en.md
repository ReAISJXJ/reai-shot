# ReAI Shot

**Video Prompt Director** · Created by **[Reai_qj](https://github.com/ReAISJXJ)** · GitHub **[@ReAISJXJ](https://github.com/ReAISJXJ)** · [Attribution and rights](skills/reai-shot/NOTICE.md)

[中文](README.md) · [Skill ZIP](https://github.com/ReAISJXJ/reai-shot/releases/latest) · [Prompt examples](examples/README.md) · [MIT](LICENSE)

An independent Agent Skill for writing, revising and translating video prompts across **Seedance 2.6**, **Kling 4.5 Preview** and **PixVerse V7**. It preserves dialogue, shot intent and physical continuity while adapting reference roles, sound cues and timing to the selected interface. The guides and examples are in Chinese. Ask for English output when needed.

The skill works from local instructions. It does not require a second director skill, vendor credentials or a video submission. The text checker is optional.

## Install for Codex

Run this in a project directory with Node.js and Git available.

```sh
npx skills add ReAISJXJ/reai-shot --skill reai-shot -a codex --project
```

For user-wide installation, use `--global` in place of `--project`. For manual installation, copy [skills/reai-shot](skills/reai-shot) or the `reai-shot` folder in the [release ZIP](https://github.com/ReAISJXJ/reai-shot/releases/latest) to `~/.agents/skills/`. The entry point should be `~/.agents/skills/reai-shot/SKILL.md`. Back up any existing customization first. Reopen the session if discovery has not refreshed.

## Try it

> $reai-shot Write an English prompt for a 36-second Kling 4.5 Preview shot. The first image shows a shoemaker unlacing a boot. The last image shows a brass bell on the workbench. At 17 seconds it rolls out of the tongue and rings once. Only then does she whisper “There you are.” Keep the camera moving continuously. No score or captions.

For each independent generation, expect a copyable prompt with setup details outside it when needed. If an endpoint cannot satisfy a hard constraint, the skill explains the tradeoff. An explicit instruction such as “diagnose only” or “rewrite just the final four seconds” limits the response.

## One 45-second scene, three treatments

A potter receives a single broken shard. Only when sunlight passes through the crack does she decide to keep it. Compare the sample prompts and the model notes, checked on 2026-12-20.

| Target | Manual duration | Example |
| --- | --- | --- |
| [Seedance 2.6](skills/reai-shot/references/seedance-26.md) | 4–30 s | [24 s](examples/kiln-seedance-26-a.txt) + [21 s](examples/kiln-seedance-26-b.txt) with a cut after the handoff |
| [Kling 4.5 Preview](skills/reai-shot/references/kling-45.md) | 3–45 s | [Five shots](examples/kiln-kling-45.txt) in one generation |
| [PixVerse V7](skills/reai-shot/references/pixverse-v7.md) | 3–60 s | [Eight timed beats](examples/kiln-pixverse-v7.txt) including the instant the crack catches the light |

Check the active interface for current availability. Each guide links to primary sources and notes web/API differences. These examples are text only. No rendered output or timing accuracy is claimed.

## Offline checks

From the repository root, use Python 3.10+ with the standard library.

```sh
python -X utf8 skills/reai-shot/scripts/check_prompt.py examples/relay-pixverse-v7.txt --model pixverse --seconds 60 --no-refs
python -X utf8 -B -m unittest discover -s tests -v
python -X utf8 tools/package.py
```

The [checker](skills/reai-shot/references/checks.md) reads one UTF-8 prompt with a main time range at the start of each beat. It can flag gaps, overlaps, quote mismatches, label discrepancies and some explicit cuts. It cannot judge acting, physics, lip sync or vendor acceptance. The packaging command builds a standalone ZIP and a SHA-256 checksum file in `dist/`.

## Attribution and rights

© 2026 [Reai_qj (ReAISJXJ)](https://github.com/ReAISJXJ). The [MIT License](LICENSE) permits commercial use, modification and redistribution. Retain the copyright and permission notices with copies or substantial portions. Ordinary prompts and videos created with this tool require no added credit or watermark. Third-party services and assets remain subject to their own terms. See the [notice](skills/reai-shot/NOTICE.md) and [citation metadata](CITATION.cff).

For contributions, include the model version, interface and a minimal reproduction without private assets. This independent project is unaffiliated with the model providers.

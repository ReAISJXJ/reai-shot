<h1 align="center"><img src="docs/assets/reai-shot.svg" width="56" height="56" alt=""><br>ReAI Shot</h1>

<p align="center">
  <strong>Video prompt director</strong> · Skill version <strong>v2.7.0</strong><br>
  Created and maintained by <strong><a href="https://github.com/ReAISJXJ">Reai_qj</a></strong> ·
  <a href="LICENSE">MIT</a> · <a href="README.md">简体中文</a>
</p>

Give ReAI Shot a script, storyboard, reference materials or a draft prompt. Specify the target model and what you want changed. The skill coordinates action, camera movement, dialogue and sound, delivering a separate prompt for each generation.

A single [Agent Skill](skills/reai-shot/SKILL.md) includes guides for **Seedance 2.6, Kling 4.5 Preview, PixVerse V7 and HappyWan**.

## Install with an agent

Send this request to an agent with access to GitHub and your local skills directory.

```text
Install ReAI Shot for me from
github.com/ReAISJXJ/reai-shot
Follow the README on main.
Verify the version and path.
```

[Download skill ZIP](https://github.com/ReAISJXJ/reai-shot/releases/download/v2.7.0/reai-shot-v2.7.0.zip) · [Install or upgrade](#install-or-upgrade) · [Verify installation](#verify-installation) · [Releases](https://github.com/ReAISJXJ/reai-shot/releases)

## Supported models

In Codex, invoke `$reai-shot` and specify the model, the role of each reference and the output you need. For multiple models, the skill adapts the same scene and dialogue to each one. With no model or platform specified, it defaults to Seedance 2.6. The guides are in Chinese. Ask for English output when needed.

| Model guide | How prompts are organized |
| --- | --- |
| [Seedance 2.6](skills/reai-shot/references/seedance-26.md) | Separate new shots, edits and extensions. Assign frame, motion and voice references, then split longer sequences at natural breaks. |
| [Kling 4.5 Preview](skills/reai-shot/references/kling-45.md) | Connect first and last frames through blocking and camera movement. Distinguish editorial cuts from phases of a continuous take. |
| [PixVerse V7](skills/reai-shot/references/pixverse-v7.md) | Align motion, sound and camera cues on a timeline. Distinguish web references from Fusion labels. |
| [HappyWan](skills/reai-shot/references/happywan.md) | Assign references by media type and separate scene layout from opening composition. Plan multiple shots, clay previews, audio edits, gap filling and bidirectional extensions. |

**Writing and revision.** Start with a brief, convert a storyboard, adapt a prompt across models or review just one passage. Preserve dialogue, action order and opening and closing states. See [camera and sound](skills/reai-shot/references/direction.md) and [continuity and revisions](skills/reai-shot/references/continuity.md).

**Scope.** The skill produces text. It does not upload media or submit generation jobs. No video provider API key is required. Check your platform for available modes and duration limits.

## Install or upgrade

### Instructions for installing agents

1. Take the complete [skills/reai-shot directory](https://github.com/ReAISJXJ/reai-shot/tree/main/skills/reai-shot) from `main` or the requested tag. Install this single directory with its internal structure intact.
2. Use the agent's configured user directory or the project's `.agents/skills/` for a project-only installation. Locate any existing copy and its installation method before creating another.
3. Skip identical files. Preserve differences unless the user requested an upgrade, then back up the old copy first. Leave other skills and project configuration intact.
4. [Verify the installation](#verify-installation). Report the version, path, any missing or changed files, and the backup location when applicable.

### Using npx

The [skills CLI](https://github.com/vercel-labs/skills#quick-start) requires Node.js 22.20.0 or later and Git. Run this from the Codex project root. Replace `--project` with `--global` for a user-wide installation.

```sh
npx skills add ReAISJXJ/reai-shot -a codex --project
```

To update just ReAI Shot, back up local edits and run the following in the original scope.

```sh
npx skills update reai-shot --project
```

### Upgrade with an agent

```text
Update my existing ReAI Shot from
github.com/ReAISJXJ/reai-shot
Keep the original install path.
Back up local changes, verify the
version and report the backup path.
```

<details>
<summary><strong>Install or upgrade with the local script</strong></summary>

Extract the [source archive](https://github.com/ReAISJXJ/reai-shot/archive/refs/heads/main.zip). Run the following from its root with Python 3.10 or later. The script uses only the standard library. Set `--dest` to the parent directory that holds your skills.

```sh
python -B tools/install.py --dest "~/.agents/skills"
```

The [installer](tools/install.py) preserves a differing installation by default. Append `--update` to verify the new files, move a differing copy into a `reai-shot-backup-*` directory beside the skills directory and install the new version. It prints the backup location. Use the original CLI to update managed links.

</details>

<details>
<summary><strong>Install the standalone ZIP manually</strong></summary>

Download the [skill ZIP](https://github.com/ReAISJXJ/reai-shot/releases/download/v2.7.0/reai-shot-v2.7.0.zip), extract it and copy the entire `reai-shot` folder into your skills directory. Before upgrading, back up the old folder outside the skill search path.

For Codex, use `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` on macOS and Linux. The entry point should be `reai-shot/SKILL.md`. The standalone package contains the runtime files. The installer ships with the repository source.

</details>

## Verify installation

Run this read-only check from the same source checkout used for installation. Set `--dest` to the actual parent directory.

```sh
python -B tools/install.py --dest "~/.agents/skills" --check
```

`OK reai-shot v2.7.0 | 12/12` means all 12 required files match that checkout. Without a local checkout, open a new session and ask your agent to verify the following.

- The available skills include `reai-shot` at the intended path.
- In `SKILL.md`, `metadata.version` is `2.7.0` and the author is `Reai_qj`.
- The agent can read `agents/openai.yaml`, the four model guides, shared references and [offline checker](skills/reai-shot/references/checks.md).

If discovery fails, check the installation scope and look for a nested `reai-shot/reai-shot` folder. Then reopen the session.

## Version and attribution

Created and maintained by **[Reai_qj](https://github.com/ReAISJXJ)** (GitHub [@ReAISJXJ](https://github.com/ReAISJXJ)).

The skill follows the original Seedance prompt director’s development history. The last documented predecessor was v2.6.4. **v2.7.0** adds HappyWan and expands shot validation. [v1.0.0](https://github.com/ReAISJXJ/reai-shot/releases/tag/v1.0.0) remains the historical tag for the first public GitHub release.

The [MIT License](LICENSE) permits modification, commercial use and redistribution. Keep the copyright and permission notices with copies or substantial portions. Ordinary prompts and videos made with the skill require no extra credit or watermark. Third-party assets and services remain subject to their own terms.

[Attribution and rights](skills/reai-shot/NOTICE.md) · [Citation](CITATION.cff) · [Report an issue](https://github.com/ReAISJXJ/reai-shot/issues)

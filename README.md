<h1 align="center"><img src="docs/assets/reai-shot.svg" width="68" height="68" alt=""><br>ReAI Shot</h1>

<p align="center">
  <strong>视频生成提示词编写与校对工具</strong><br>
  作者 <strong><a href="https://github.com/ReAISJXJ">Reai_qj</a></strong> ·
  <a href="https://github.com/ReAISJXJ/reai-shot/releases/tag/v1.0.0">v1.0.0</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="README.en.md">English</a>
</p>

ReAI Shot 是一款面向 **Seedance 2.6、Kling 4.5 Preview 和 PixVerse V7** 的 [Agent Skill](skills/reai-shot/SKILL.md)。它将脚本、分镜和参考素材整理成视频提示词，可按目标模型调整镜头划分、素材引用和声画时序，同时保留原始对白和动作顺序。

[安装](#安装) · [快速开始](#快速开始) · [使用示例](#使用示例) · [提示词对比](#提示词对比) · [更新](#更新)

## 安装

以下三种方式任选其一。编写提示词无需配置视频平台 API 密钥。

### 通过 Agent 安装

将以下指令发送给支持 Agent Skills 且可访问 GitHub 和本地文件的智能体。

```text
请为当前用户安装 ReAI Shot。
github.com/ReAISJXJ/reai-shot
技能位于 skills/reai-shot 目录。
如已安装，请保留本地修改。
核对 SKILL.md，返回版本和路径。
```

在 Codex 中，可使用 `$skill-installer` 从 [技能目录](https://github.com/ReAISJXJ/reai-shot/tree/main/skills/reai-shot) 安装。

### 通过命令行安装

在项目根目录运行 [skills CLI](https://github.com/vercel-labs/skills#quick-start)，将技能安装到当前 Codex 项目。需要 Node.js 22.20.0 或更高版本及 Git。

```sh
npx skills add ReAISJXJ/reai-shot -a codex --project
```

如需在所有项目中使用，将 `--project` 换成 `--global`。

<details>
<summary><strong>手动安装 ZIP</strong></summary>

1. 下载 [reai-shot-v1.0.0.zip](https://github.com/ReAISJXJ/reai-shot/releases/download/v1.0.0/reai-shot-v1.0.0.zip)，解压后保留完整的 `reai-shot` 文件夹。
2. 将该文件夹复制到 Codex 的用户技能目录。Windows 使用 `%USERPROFILE%\.agents\skills`，macOS 和 Linux 使用 `~/.agents/skills`。目录不存在时先创建。
3. 检查 `reai-shot/SKILL.md` 是否存在。`references`、`agents` 和 `scripts` 应与 `SKILL.md` 同级。

</details>

## 快速开始

在已安装技能的项目里新建 Codex 会话，输入 `$reai-shot` 和拍摄要求。

```text
$reai-shot 可灵 4.5，6 秒。
小剧场入口，一镜到底。
镜头从票根抬到售票员的脸。
她只说“请进。”无配乐、无字幕。
只输出视频提示词。
```

**示例输出**

```text
室内小剧场，一个连续镜头。
0–2.6s｜从两手间的票根缓缓抬镜。
2.6–6s｜售票员抬头，轻声说“请进。”
镜头随她的目光移向门边，门帘掀开。
只留人声和门帘声，无配乐、无字幕。
```

将输出正文粘贴到对应的视频平台。ReAI Shot 只生成文本，不上传素材或提交视频生成任务。

## 使用示例

将下列指令发送给 Agent，点击片名查看对应的完整提示词。使用参考素材时，请提供自己的文件，并将示例标签替换为实际标签。

**多模态参考** · Seedance 2.6 · [值夜人的灯](examples/lamp-seedance-26.txt)

```text
$reai-shot Seedance 2.6，12 秒。
参考以下素材新拍一条横屏近景。
@图片1 提供灯的外形。
@视频1 提供拧开关的速度。
@音频1 提供值夜人的音色。
灯亮后，值夜人才低声说“亮了。”
```

**首尾帧控制** · Kling 4.5 Preview · [鞋舌里的铜铃](examples/bell-kling-45.txt)

```text
$reai-shot 可灵 4.5，36 秒。
一镜到底，从鞋匠解鞋带的首帧开始。
第 17 秒，铜铃从鞋舌滚出。
落桌只响一声，停在窗边。
等铃停稳，她才说“还在这儿。”
尾帧是桌角的铜铃，双手留在后景。
```

**动作时序** · PixVerse V7 · [接力上坡](examples/relay-pixverse-v7.txt)

```text
$reai-shot PixVerse V7，60 秒。
手绘接力，全程只有一根接力棒。
19.2 秒，绿衫左手抓牢接力棒。
19.6 秒，黄衫松开右手。
45.3 秒，绿衫右脚过线，逐步减速。
```

[全部 8 份提示词](examples/README.md) · [镜头与声音](skills/reai-shot/references/direction.md) · [连续性与局部修订](skills/reai-shot/references/continuity.md)

## 提示词对比

三个版本使用同一份纯文本输入。**《透光》** 全长 45 秒，画幅为 16:9。女陶工从同伴手中接过一片瓷，举向窗户。看见日光穿过裂缝后，她才说“留着，补给我。”

![《透光》45 秒时间轴。Seedance 分两次生成，Kling 安排五个镜头，PixVerse 标记八个时间段。](docs/assets/timeline.svg)

图中每格的数字表示时长，单位为秒。第 24 秒，女陶工已经接稳瓷片。橙线标出这个交接点。

| 模型与全文 | 同一动作的提示词节选 |
| --- | --- |
| **Seedance 2.6**<br>[24s](examples/kiln-seedance-26-a.txt) + [21s](examples/kiln-seedance-26-b.txt) | 第二段 `8–12秒`<br>窗光穿过裂缝，显出一线暖光。她手腕停住，`<轻吸气>`，镜头停到能看清整道亮线。 |
| **Kling 4.5 Preview**<br>[5 个镜头](examples/kiln-kling-45.txt) | `SHOT 3 — 00:24–00:36`<br>镜头跟着抬高，直到窄窗来到瓷片背后。她只转动手腕，釉面反光滑开，一线暖色日光从裂缝穿出来。 |
| **PixVerse V7**<br>[8 个时间段](examples/kiln-pixverse-v7.txt) | `32.0–36.0s`<br>在 32.4s，日光第一次穿过斜裂缝，透出极细的暖线。手指停稳，她短短吸了口气。 |

- [Seedance 2.6](skills/reai-shot/references/seedance-26.md) 单条 4–30 秒，示例按交接动作分成两条。第二条从左手已接稳瓷片开始，重新计时。第 8 秒对应全片第 32 秒。
- [Kling 4.5 Preview](skills/reai-shot/references/kling-45.md) 单条 3–45 秒，示例在一条提示词中安排五个镜头。第三镜从肩后跟随抬手动作，第四镜切回面部反应。
- [PixVerse V7](skills/reai-shot/references/pixverse-v7.md) 单条 3–60 秒，示例把整场戏划成八个时间段。第 32.4 秒透光，第 37 秒开口，连续动作可以跨越多个时间段。

<details>
<summary><strong>复用同一份输入</strong></summary>

```text
$reai-shot 分别为 Seedance 2.6、
Kling 4.5 Preview 和 PixVerse V7
编写同一场戏的提示词。
45 秒，16:9，写实陶坊，纯文生。
白围裙站在窑边，右手拿着一片瓷。
蓝围裙在桌边问“要扔吗？”，走近。
她左手接稳后，他才松手。
第 24 秒，她已把瓷片拿在胸前。
她抬手，将瓷片对着窄窗轻轻转动。
光透过裂缝，她才说“留着，补给我。”
最后停在亮线上。无配乐、无字幕。
尽量少分段，每次生成单独给出正文。
```

</details>

时长范围于 2026-12-20 核对，实际选项以所用平台为准。本例仅比较提示词结构，未实测视频生成效果。

## 更新

使用 CLI 安装后，可在项目根目录查看安装状态，并单独更新 ReAI Shot。

```sh
npx skills list --project -a codex
npx skills update reai-shot --project
```

全局安装请改用 `--global`。通过 Agent 或 ZIP 安装的用户可对照 [发布记录](https://github.com/ReAISJXJ/reai-shot/releases)，备份本地修改后，在原路径替换技能目录。仅更新 README 时无需重装。

## 开发与贡献

[离线检查器](skills/reai-shot/references/checks.md) 使用 Python 3.10+ 标准库，可检查时间轴、对白和素材标签。在源码仓库根目录执行以下命令运行测试并构建安装包。

```sh
python -X utf8 -B -m unittest discover -s tests -v
python -X utf8 tools/package.py
```

如需报告问题，请在 [Issues](https://github.com/ReAISJXJ/reai-shot/issues) 提供模型版本、使用入口、复现步骤和预期结果。请移除未公开素材、账户信息和密钥。

## 许可证与署名

© 2026 **[Reai_qj](https://github.com/ReAISJXJ)**（[@ReAISJXJ](https://github.com/ReAISJXJ)）。本项目采用 [MIT 许可证](LICENSE)，允许修改、再分发和商用。复制项目或其实质性部分时须保留版权与许可声明。使用本工具创作的普通提示词和成片无需额外署名或水印。

[署名与权益](skills/reai-shot/NOTICE.md) · [引用信息](CITATION.cff)

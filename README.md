<h1 align="center"><img src="docs/assets/reai-shot.svg" width="56" height="56" alt=""><br>ReAI Shot</h1>

<p align="center">
  <strong>视频提示词导演</strong> · 技能版本 <strong>v2.7.0</strong><br>
  作者与维护者 <strong><a href="https://github.com/ReAISJXJ">Reai_qj</a></strong> ·
  <a href="LICENSE">MIT</a> · <a href="README.en.md">English</a>
</p>

把剧本、分镜、参考素材或已有提示词交给 ReAI Shot，指定目标模型和要改的部分。它会整理人物动作、镜头调度、对白和声音，按每次生成分别交付可直接粘贴的提示词。

只需安装一个 [Agent Skill](skills/reai-shot/SKILL.md)，即可使用 **Seedance 2.6、Kling 4.5 Preview、PixVerse V7 和 HappyWan** 四份模型指南。

## 一句话安装

将这段话发给可以访问 GitHub 和本地技能目录的 Agent。

```text
请从 github.com/ReAISJXJ/reai-shot
按 main 分支的 README 为当前用户
安装 ReAI Shot，核验版本和安装路径。
```

[下载 ZIP](https://github.com/ReAISJXJ/reai-shot/releases/download/v2.7.0/reai-shot-v2.7.0.zip) · [安装与升级](#安装与升级) · [验证安装](#验证安装) · [版本记录](https://github.com/ReAISJXJ/reai-shot/releases)

## 支持的模型

在 Codex 中输入 `$reai-shot`，说明模型、素材用途和交付要求。指定多个模型时，技能按同一份剧情和对白分别编排。未指定模型且没有其他线索时，默认使用 Seedance 2.6。

| 模型指南 | 提示词组织方式 |
| --- | --- |
| [Seedance 2.6](skills/reai-shot/references/seedance-26.md) | 先区分参考新拍、原片编辑和续拍，再分配首尾帧、动作与音色参考。长段按动作和对白的衔接处分段。 |
| [Kling 4.5 Preview](skills/reai-shot/references/kling-45.md) | 从首帧推演动作如何到达尾帧。逐镜安排人物走位、镜头路径与切点，一镜到底按连续动作编排。 |
| [PixVerse V7](skills/reai-shot/references/pixverse-v7.md) | 用时间段和关键时点对齐动作、声音与镜头，区分网页素材引用和 Fusion 标签。 |
| [HappyWan](skills/reai-shot/references/happywan.md) | 按类型绑定图像、视频和音频，分开处理场景参考与首镜构图。支持多镜头、白模预演、声音编辑、片段补间和双向延长的提示词。 |

**编写与修改。** 可从文字起稿、将分镜转成提示词、跨模型改写，或只检查指定片段。已有稿件按要求保留人物关系、对白原句、动作顺序和首尾状态。详见[场面与声音](skills/reai-shot/references/direction.md)及[衔接与返修](skills/reai-shot/references/continuity.md)。

**生成范围。** ReAI Shot 交付文本，由用户在视频平台生成。技能本身不上传素材、不提交生成任务，写提示词无需视频平台密钥。各平台的可用模式与时长以实际入口为准。

## 安装与升级

### 给执行安装的 Agent

1. 从 [main 分支](https://github.com/ReAISJXJ/reai-shot/tree/main/skills/reai-shot) 获取完整的 `skills/reai-shot/`。用户指定版本时取对应标签。只安装这一个目录，保留内部文件结构。
2. 个人安装使用当前 Agent 已配置的技能目录。仅供项目使用时选择项目内的 `.agents/skills/`。已有同名技能时先查明原路径和安装方式，避免重复加载。
3. 内容一致时跳过。发现差异时保留原文件，按用户的升级要求备份后更新。保留其他技能和项目配置。
4. 按[验证安装](#验证安装)核对版本、路径和文件。报告缺失或不同的文件，升级时同时给出备份位置。

### 使用 npx

使用 [skills CLI](https://github.com/vercel-labs/skills#quick-start) 需要 Node.js 22.20.0 或更高版本和 Git。在目标项目根目录执行安装命令。要在所有项目中使用，请将下列命令中的 `--project` 改为 `--global`。

```sh
npx skills add ReAISJXJ/reai-shot -a codex --project
```

只更新已安装的 ReAI Shot 时，先备份本地修改，再执行以下命令。

```sh
npx skills update reai-shot --project
```

### 交给 Agent 升级

```text
请从 github.com/ReAISJXJ/reai-shot
更新已安装的 ReAI Shot。
沿用原路径，先备份我的改动。
更新后核验版本，返回结果和备份位置。
```

<details>
<summary><strong>使用本地脚本安装或升级</strong></summary>

下载并解压[仓库源码](https://github.com/ReAISJXJ/reai-shot/archive/refs/heads/main.zip)，在仓库根目录执行。需要 Python 3.10 或更高版本，无第三方依赖。`--dest` 指向存放各个技能的父目录。

```sh
python -B tools/install.py --dest "~/.agents/skills"
```

[安装脚本](tools/install.py)默认保留有差异的旧版。需要升级时，在同一命令末尾加 `--update`。脚本先核对新版文件，再把有差异的旧目录移到技能搜索目录旁的 `reai-shot-backup-*` 文件夹，并显示备份路径。通过 CLI 管理的链接请沿用原安装工具升级。

</details>

<details>
<summary><strong>手动安装 ZIP</strong></summary>

下载[独立技能包](https://github.com/ReAISJXJ/reai-shot/releases/download/v2.7.0/reai-shot-v2.7.0.zip)，解压后将整个 `reai-shot` 文件夹复制到目标技能目录。升级前将旧文件夹备份到技能目录之外。

Codex 的用户技能目录在 Windows 下为 `%USERPROFILE%\.agents\skills`，在 macOS 和 Linux 下为 `~/.agents/skills`。最终入口应为 `reai-shot/SKILL.md`。独立包只包含运行所需文件，安装脚本随仓库源码提供。

</details>

## 验证安装

在安装时使用的源码仓库根目录运行只读检查。将 `--dest` 换成实际安装的父目录。

```sh
python -B tools/install.py --dest "~/.agents/skills" --check
```

看到 `OK reai-shot v2.7.0 | 12/12` 表示 12 个必要文件均与该份源码一致。未下载源码时，可在新会话中让 Agent 检查以下项目。

- 技能列表中能找到 `reai-shot`，实际路径指向预期目录。
- `SKILL.md` 的 `metadata.version` 为 `2.7.0`，作者为 `Reai_qj`。
- `agents/openai.yaml`、四份模型指南、公共参考文件和[离线检查器](skills/reai-shot/references/checks.md)均可读取。

文件齐全但技能未出现时，检查安装范围和是否多套了一层同名目录，再重新打开会话。

## 版本与署名

**[Reai_qj](https://github.com/ReAISJXJ)**（GitHub [@ReAISJXJ](https://github.com/ReAISJXJ)）开发与维护。

技能版本沿用原 Seedance 提示词导演的迭代记录。可核实的历史版本为 v2.6.4，本次加入 HappyWan 并扩展分镜校验，版本为 **v2.7.0**。[v1.0.0](https://github.com/ReAISJXJ/reai-shot/releases/tag/v1.0.0) 保留为 GitHub 首次公开发布的历史标签。

本项目采用 [MIT 许可证](LICENSE)。可修改、商用和再分发，复制项目或实质性部分时须保留版权及许可声明。普通提示词和成片无需额外署名或水印。第三方素材与模型服务适用各自条款。

[署名与权益](skills/reai-shot/NOTICE.md) · [引用信息](CITATION.cff) · [问题反馈](https://github.com/ReAISJXJ/reai-shot/issues)

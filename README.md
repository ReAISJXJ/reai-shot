# Seedance · 视频提示词导演

[English](README.en.md) · [下载技能 ZIP](https://github.com/ReAISJXJ/seedance-skill/releases/latest) · [可复制示例](examples/README.md) · [MIT 许可](LICENSE)

用 `$seedance` 把一段戏、几张参考图或一条待修的视频，写成 **Seedance 2.6、Kling 4.5 Preview、PixVerse V7** 各自适用的提示词。可以只写一条，也可以把同一场戏迁移到三种模型，保留对白、动作顺序和首尾状态。

这是独立的 Agent Skill。日常写词只需能读取技能文件的智能体。无需另装导演技能、配置 API 密钥或安装 Python。技能不自动上传素材或提交视频任务。

## 同一片瓷，三种写法

> $seedance 用 16:9 拍 45 秒。白围裙始终在窑边，右手夹着一片瓷。蓝围裙从桌边问“要扔吗？”，走近用左手接过。迎光看清裂缝后，她才说“留着，补给我。”最后停在透光的裂纹。只要现场声，不加字幕。分别写给三个模型，尽量一次生成。

| 模型 | 这场戏怎么拍 | 直接打开正文 |
| --- | --- | --- |
| PixVerse V7 | 一条 45 秒。交接和裂缝透光分别给时间提示，切点写明 | [8 个时间段](examples/kiln-pixverse-v7.txt) |
| Kling 4.5 Preview | 一条 45 秒。用 5 镜跟着同一片瓷，保留拿稳再松手的过程 | [5 镜连戏](examples/kiln-kling-45.txt) |
| Seedance 2.6 | 两条共 45 秒。第一条在交接后停住，第二条从她左手已拿稳开始 | [24 秒](examples/kiln-seedance-26-a.txt) + [21 秒](examples/kiln-seedance-26-b.txt) |

拆成两条独立文生时，人物或器物外观可能漂移。有实际回片就按前一条的真实尾态重新核对。以上均为写作示例，尚未进行平台视频生成评测。

## 安装

在目标项目目录执行以下命令。需要 Node.js 与 Git。

```sh
npx skills add ReAISJXJ/seedance-skill --skill seedance -a codex --project
```

要让所有本地项目都能用，将 `--project` 换成 `--global`。也可以在 [Releases](https://github.com/ReAISJXJ/seedance-skill/releases/latest) 下载名为 `seedance-v版本号.zip` 的附件，把其中的 `seedance` 目录解压到用户目录下的 `.agents/skills/`，或从源码复制 [skills/seedance](skills/seedance)。确认最终结构为 `.agents/skills/seedance/SKILL.md`。已有同名自定义版时先备份，避免安装多份同名技能。未刷新时重新打开会话。

## 直接试用

- **一镜到底**　`$seedance 可灵 4.5，A 首图、C 尾图、B 给中间动作。单次 36 秒，17 秒铜铃落桌，响了才说“还在这儿。”只给素材放法和可复制正文。`
- **改原片**　`$seedance 方舟 Seedance 2.6，@视频1 是 22 秒横屏。只把 12 到 17 秒右边保安的别针改成 @图片1 的样子。保留原声和其他人的别针。`
- **节拍和视点**　`$seedance PixVerse V7，60 秒二维接力。19.2 秒接手，19.6 秒放手，45.3 秒过线。只保留风声、脚步和呼吸。`
- **只修一处**　`$seedance 检查这版提示词里为什么铃声没响人物就回头。只重写有问题的时间段，其他句子保持原样。`

默认用简体中文交付，摄影术语可附英文。可指定全英文或全中文。默认无配乐、无额外字幕，用户指定音乐、字幕或静音时按要求改写。

## 版本与入口

以下是 2026-12-20 核对的常规单条手动时长。网页版、API、第三方接入与灰度权限可能不同，点击指南可查看官方依据与已知差异。

| 生成目标 | 单条时长 | 重点 |
| --- | --- | --- |
| [Seedance 2.6](skills/seedance/references/seedance-26.md) | 4–30 秒 | 区分参考新拍、原片编辑和延长，分清首尾帧与全模态参考 |
| [Kling 4.5 Preview](skills/seedance/references/kling-45.md) | 3–45 秒 | 网页 Keyframes 用文本、首帧或首尾帧，中间姿势写入过程 |
| [PixVerse V7](skills/seedance/references/pixverse-v7.md) | 3–60 秒 | 关键时刻可用 0.1 秒提示，区分网页引用与 Fusion 标签 |

[场面与声音](skills/seedance/references/direction.md)涵盖接触、轴线、表演、镜位和声画同步。[衔接与返修](skills/seedance/references/continuity.md)涵盖长片分段、循环、跨模型迁移和局部修改。模型名属于各自提供方，本项目为独立社区工具。

## 可选的本地检查

Python 3.10+，仅用标准库。以下命令从仓库根目录执行。

```sh
python -X utf8 skills/seedance/scripts/check_prompt.py examples/bell-kling-45.txt --model kling --seconds 36 --one-take --line "还在这儿。" --no-refs
python -X utf8 -B -m unittest discover -s tests -v
python -X utf8 tools/package.py
```

[检查器用法](skills/seedance/references/checks.md)说明支持的时间格式、原句与标签核对。它无法验证真实口型、动作、声音或平台受理结果。打包命令将独立技能 ZIP 和 SHA-256 校验清单写入 `dist/`。

## 贡献

如遇入口更新，请在 [Issues](https://github.com/ReAISJXJ/seedance-skill/issues) 附上模型、入口、日期、官方依据和最短可复现文字。请移除未公开素材、账户信息与密钥。修改时同步更新对应指南、示例与测试。代码、指南和原创文字示例按 [MIT](LICENSE) 提供。

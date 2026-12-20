# 示例索引

ReAI Shot · 作者 [Reai_qj](https://github.com/ReAISJXJ) · [MIT](../LICENSE) · [署名与权益](../skills/reai-shot/NOTICE.md)

[回到项目](../README.md) · [模型选择](../skills/reai-shot/SKILL.md)

每个 TXT 文件只放一条生成的提示词。端图、声线和其他参考素材按下表准备，包内没有实拍素材。带素材的示例展示写法，使用时请替换成自己实际上传后得到的标签。时间戳是表演和拍摄目标，示例未生成视频。

## 一场 45 秒的戏

《透光》是同一个纯文字场景的三种改写。蓝围裙在桌边先问“要扔吗？”，走近用左手接过白围裙右手里那片瓷。她看到日光透过斜裂纹后才说“留着，补给我。”均为 16:9，保留现场声，去掉配乐和字幕。

| 复制正文 | 入口与设置 | 看哪一个细节 |
| --- | --- | --- |
| [PixVerse V7](kiln-pixverse-v7.txt) | 文生，45 秒 | 19.6 秒两人共同托住，32.4 秒裂缝透光。八个时间段中有连续运动，也有明写的切点 |
| [可灵 4.5 Preview](kiln-kling-45.txt) | 网页 Keyframes，首尾槽均空，45 秒 | 第二镜由跟行转到手部近景，接稳再松手 |
| [Seedance 2.6 上段](kiln-seedance-26-a.txt) | 文生，24 秒 | 交接完成后，她左手拿瓷片停在胸前 |
| [Seedance 2.6 下段](kiln-seedance-26-b.txt) | 文生，21 秒 | 从已完成的状态切至肩后，不再演一次交接 |

## 四种控制任务

| 复制正文 | 入口与设置 | 素材与使用条件 |
| --- | --- | --- |
| [接力上坡](relay-pixverse-v7.txt) | PixVerse V7 文生，16:9，60 秒 | 无素材。二维手绘，多镜跟拍，交棒、人物减速与风向连续 |
| [鞋舌里的铜铃](bell-kling-45.txt) | 可灵 4.5 Preview 网页 Keyframes，36 秒 | 首图是鞋匠解鞋带，尾图为桌角铜铃与后景双手。第 17 秒的姿势由文字引导 |
| [值夜人的灯](lamp-seedance-26.txt) | Seedance 2.6 全模态参考，横屏，12 秒 | 图片1管灯，视频1给手腕速度，音频1给声线。内容是新拍 |
| [铁盒里的纸星](label-pixverse-fusion.txt) | PixVerse V7 Fusion，9:16，15 秒 | 参考名 `Tin` 是铁盒图，`Move` 是手部视频，`Beat` 是敲击音轨。若需原生声音，指定 `generate_audio_switch=true` |

## 检查一条多参考稿

在仓库根目录执行

```sh
python -X utf8 skills/reai-shot/scripts/check_prompt.py examples/label-pixverse-fusion.txt --model pixverse --seconds 15 --one-take --fusion --ref "@Tin" --ref "@Move" --ref "@Beat"
```

若标签改成了 `@tin` 或缺少后面的半角空格，检查器会指出对应问题。它只核对文本，不访问文件里提到的素材。

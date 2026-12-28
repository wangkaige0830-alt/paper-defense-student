<p align="center"><img src="assets/logo.png" width="88" height="88" alt="Paper Defense Student"></p>

# Paper Defense Student · 论文答辩模拟

[English](README.md) · [下载免费版 v1.0.0](https://github.com/wangkaige0830-alt/paper-defense-student/archive/refs/tags/v1.0.0.zip) · **[在 Agensi 购买 Pro · 一次性 US$9.90](https://www.agensi.io/skills/paper-defense-student-pro)**

**想把论文弄懂，先用免费版。** 你当导师，随时打断 Codex，让它拿出原文、公式或实验记录来回答。**想练习自己上台答辩，选 Pro。** 你当学生，Codex 会根据你的回答继续追问。两版都支持中英文。

## 免费版和 Pro 有什么区别？

| 使用场景 | 免费版 · MIT 开源 | Pro · 一次性购买 |
| --- | --- | --- |
| 听论文汇报、随时打断、要求标明出处 | 支持 | 支持 |
| 推导公式、查代码、用已有数据复算表格 | 支持 | 支持 |
| 答辩复盘 | 在对话中总结纠错和待核实的问题 | 另有分项评分和改进计划 |
| 自己练习作答 | 由你主导提问 | AI 导师或五种模拟委员视角，每次只问一道题 |
| 检查自己是否真正理解 | 可以要求换一种方式解释 | 针对回答给提示，再换一道新题让你独立作答 |
| 英语练习 | 英文或双语讲解 | 分开评价科学内容和英语表达 |
| 保存进度和材料 | 通过对话历史回顾 | 按需保存并恢复记录，导出证据表、题库和复习手册 |

**[在 Agensi 购买 Pro · US$9.90 买断](https://www.agensi.io/skills/paper-defense-student-pro)** · [先用免费样例练习](REHEARSAL.md)

本仓库和安装脚本只包含免费版。Pro 单独销售，目前为 Beta 版。委员会由同一个模型模拟，练习分数不能预测答辩能否通过。结构化导出需要 Python 3.9 或更高版本，PDF 导出还需要 ReportLab。两版均可能消耗所用 AI 服务的额度。

## 同一张表，两种练法

[虚构论文](examples/paper.md)中，表 1 写着覆盖率为 90%。给你[十条预测记录](examples/predictions.csv)，你能解释这个数字吗？

**免费版 · 你问学生**

> **你**　两个站点的覆盖率都达到了 90% 吗？
>
> **Codex**　没有。按公式 1，A 站命中 1/2，B 站命中 8/8。合并计算是 9/10，得到 90%。但表 1 写的是两个站点等权平均，按这个口径计算应为 (50% + 100%)/2 = 75%。

**Pro · 导师问你**

> **Codex**　你的 90% 是怎么算出来的？
>
> **你**　十次预测中，有九次的实际值落在预测区间里。
>
> **Codex**　其中八次预测来自 B 站。按你的算法，B 站占多大权重？按表头的定义，它又应该占多少？

Pro 还支持专项审查、分层教学和英语训练。选择正式模拟时，AI 会把纠错和评分留到最后的复盘环节。

## 安装免费版

[下载免费版 ZIP](https://github.com/wangkaige0830-alt/paper-defense-student/archive/refs/tags/v1.0.0.zip)，解压后进入含 install.py 的目录。在 Windows PowerShell 运行以下命令，需要 Python 3.9 或更高版本。

    py -3 install.py

macOS 和 Linux 使用 `python3 install.py`。没有 Python 时，把 skills 下整个 paper-defense-student 文件夹复制到用户主目录的 .agents/skills/ 下。Windows 最终路径应为 `%USERPROFILE%\.agents\skills\paper-defense-student\SKILL.md`。

只想在一个已有项目中启用时，改用 `py -3 install.py --project "C:\Research"`。安装程序不会覆盖旧版本。更新前将旧文件夹移到技能目录外备份。卸载时只移除该技能文件夹。

## 第一次汇报

在 Codex 打开论文项目，新建对话。把示例文件名换成实际文件名。

    $paper-defense-student 我是导师，你是学生。以 draft.pdf 为准，通读正文和附录，核对相关代码、配置和结果。先说明哪些材料已读、哪些无法核实。用中文汇报研究问题、主要贡献、最关键的证据和一个局限，然后停下来等我问。

想直接提问时可以跳过开场。

    $paper-defense-student 只根据正文和附录回答。式（4）为什么成立？从上一步开始逐项推导，说明每个符号、单位和成立条件。

| 你说的话 | 学生应当怎么做 |
| --- | --- |
| 先准备，不要汇报 | 只说明准备情况和证据缺口 |
| 这个数怎么来的 | 查表头、脚注、分母和原始记录，能复算就列出过程 |
| 这能证明方法更好吗 | 检查对照、统计检验和结论边界 |
| 没听懂 | 换一种表达，用小例子解释，再回到原文 |
| 继续汇报 | 从被打断的位置接着讲 |
| 复盘 | 列出已纠正的说法、未解决问题和最小核查步骤 |
| 退出答辩 | 结束角色扮演 |

如果只有 PDF，可以核实作者写了什么。要确认实际运行结果，还需要能关联到版本的配置、日志或预测记录。默认只读，不自动训练或改稿。模型仍可能误读材料，重要结论请核对原始依据。使用前确认所在机构允许将材料交给当前模型和工具处理。

免费版采用 [MIT 许可证](LICENSE)。本项目独立开发，与 OpenAI 无隶属关系。

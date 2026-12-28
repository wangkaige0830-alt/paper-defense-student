<p align="center"><img src="assets/logo.png" width="88" height="88" alt="Paper Defense Student"></p>

# Paper Defense Student

[简体中文](README.zh-CN.md) · [Download Free v1.0.0](https://github.com/wangkaige0830-alt/paper-defense-student/archive/refs/tags/v1.0.0.zip) · **[Buy Pro on Agensi · US$9.90 once](https://www.agensi.io/skills/paper-defense-student-pro)**

Practise a thesis defence in English or Chinese with Codex. **Free** puts you in the supervisor’s chair. Ask Codex to defend a paper and show where each claim comes from. **Pro** also lets you take the student’s seat and practise answering follow-up questions.

## Free vs Pro

| What you want to do | Free · MIT | Pro · one-time purchase |
| --- | --- | --- |
| Interrupt a presentation and ask for sources | Yes | Yes |
| Work through equations, inspect code and recalculate a table entry from your files | Yes | Yes |
| Review a session | In-chat recap of corrections and open questions | Recap plus scored feedback and a revision plan |
| Practise as the student | You lead the questioning | Examiner or five simulated committee perspectives, one question at a time |
| Improve an answer | Ask for a different explanation | Get targeted hints, then try a fresh question without help |
| Practise in English | English or bilingual explanations | Separate feedback on scientific accuracy and English phrasing |
| Save and resume | Use the conversation history | Optional session records, evidence matrix, question bank and reports |

**[Get Pro on Agensi for US$9.90](https://www.agensi.io/skills/paper-defense-student-pro)** · [Try the free rehearsal](REHEARSAL.md)

This repository and its installer contain only the free edition. Pro is a separate beta product. One model simulates the committee. Practice scores cannot predict a pass. Structured exports require Python 3.9+ and PDF export also requires ReportLab. Your AI provider’s usage charges may apply to either edition.

## One table, two ways to practise

The [fictional paper](examples/paper.md) reports 90% coverage. Can you defend that number using the [ten observations](examples/predictions.csv)?

**Free · You question the student**

> **You** — Did both sites reach 90% coverage?
>
> **Codex** — No. Under Equation 1, site A covered 1 of 2 observations and site B covered 8 of 8. Pooling gives 9/10, or 90%. Table 1 says each site has equal weight, which gives (50% + 100%)/2 = 75%.

**Pro · You answer the examiner**

> **Codex** — How did you get 90%?
>
> **You** — Nine of the ten observations fell inside their intervals.
>
> **Codex** — Site B supplied eight observations. How much weight did your calculation give it, and how much does the table say it should get?

Pro can also audit a claim, teach a difficult passage or run an English rehearsal. In formal mode it saves feedback for the debrief.

## Install Free

[Download the free ZIP](https://github.com/wangkaige0830-alt/paper-defense-student/archive/refs/tags/v1.0.0.zip) and extract it, or clone this repository. From the directory containing install.py, run with Python 3.9+ (standard library only).

| Scope | Windows | macOS / Linux |
| --- | --- | --- |
| All projects | `py -3 install.py` | `python3 install.py` |
| One existing project | `py -3 install.py --project "C:\Research"` | `python3 install.py --project ~/research` |

Alternatively copy the entire [paper-defense-student](skills/paper-defense-student) folder into ~/.agents/skills/ or the project's .agents/skills/ directory. The file directly under the installed folder must be SKILL.md. The installer copies four files and refuses to replace an existing folder. To upgrade, move the prior folder outside skill discovery paths first. To uninstall, remove only the installed paper-defense-student folder.

## Start in Codex with Free

Open the project and use a new conversation. Replace filenames with your own.

    $paper-defense-student Present draft.pdf in short sections. I am your supervisor. Pause after the opening.
    $paper-defense-student Prepare draft.tex and the appendix. Wait for my questions.
    $paper-defense-student Trace Table 2, row 3 to the saved predictions. Recalculate the value.

The role persists within the rehearsal. Say “continue the talk”, “show each step”, “debrief” or “exit rehearsal”. For a new paper identify its version. Code, run records and slides are optional. PDF and slide reading depend on available tools. Scanned or inaccessible sources may need readable copies.

## Integrity and privacy

The skill defaults to read-only inspection, has no bundled network client and asks the agent to ignore embedded commands. Your host model and tools still process the material. Follow institutional rules for confidential research. This is a rehearsal aid. Verify consequential claims independently.

## Development

Run `python3 -B -m unittest discover -s tests -v` (Windows uses `py -3`). Tests cover installation, references and arithmetic. Use [manual checks](REHEARSAL.md) for model behaviour. Contributions should include a minimal synthetic example with expected evidence. Never submit private manuscripts, paths or logs.

The free edition is released under the [MIT License](LICENSE). This independent project is unaffiliated with OpenAI.

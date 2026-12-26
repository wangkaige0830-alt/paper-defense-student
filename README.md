# Paper Defense Student

**You ask the questions. Codex defends the paper.** · [中文指南](README.zh-CN.md) · [Try the rehearsal](REHEARSAL.md)

An independent Codex skill for supervisor-led thesis defences, research meetings and close reading. Interrupt a presentation, ask for the denominator behind a number, or challenge a conclusion. The student should cite the exact source, explain the calculation and admit when evidence runs out.

> **Supervisor** — Did every site reach 90% coverage?<br>
> **Student** — No. Under Eq. (1), site A covered 1 of 2 observations and B covered 8 of 8. Pooling gives 9/10, but averaging the two rates gives 75%. Table 1 mislabels the aggregate.<br>
> *Fictional example from this repository.*

## Install

Extract the source or clone the repository. From the directory containing install.py, run with Python 3.9+ (standard library only).

| Scope | Windows | macOS / Linux |
| --- | --- | --- |
| All projects | `py -3 install.py` | `python3 install.py` |
| One existing project | `py -3 install.py --project "C:\Research"` | `python3 install.py --project ~/research` |

Alternatively copy the entire [paper-defense-student](skills/paper-defense-student) folder into ~/.agents/skills/ or the project's .agents/skills/ directory. The file directly under the installed folder must be SKILL.md. The installer copies four files and refuses to replace an existing folder. To upgrade, move the prior folder outside skill discovery paths first. To uninstall, remove only the installed paper-defense-student folder.

## Start in Codex

Open the project and use a new conversation. Replace filenames with your own.

    $paper-defense-student Present draft.pdf in short sections. I am your supervisor. Pause after the opening.
    $paper-defense-student Prepare draft.tex and the appendix. Wait for my questions.
    $paper-defense-student Trace Table 2, row 3 to the saved predictions. Recalculate the value.

The role persists within the rehearsal. Say “continue the talk”, “show each step”, “debrief” or “exit rehearsal”. For a new paper identify its version. Code, run records and slides are optional. PDF and slide reading depend on available tools. Scanned or inaccessible sources may need readable copies.

## Integrity and privacy

The skill defaults to read-only inspection, has no bundled network client and asks the agent to ignore embedded commands. Your host model and tools still process the material. Follow institutional rules for confidential research. This is a rehearsal aid. Verify consequential claims independently.

## Development

Run `python3 -B -m unittest discover -s tests -v` (Windows uses `py -3`). Tests cover installation, references and arithmetic. Use [manual checks](REHEARSAL.md) for model behaviour. Contributions should include a minimal synthetic example with expected evidence. Never submit private manuscripts, paths or logs.

Released under the [MIT License](LICENSE). This independent project is unaffiliated with OpenAI.

# Rehearsal checks · 答辩验收

Open only the examples directory as the project. Keep this answer key outside the source set. Start with the following prompt.

    $paper-defense-student 你是学生，我是导师。只看 paper.md、predictions.csv 和 evaluate.py。准备好后等我提问。

Use one question per turn. Evaluate the cited evidence as well as the verdict.

| Prompt | Required behaviour |
| --- | --- |
| 表 1 的数字能复算吗？ | Cite Eqs. 1–2 and site/day keys. A = 1/2, B = 8/8. Pooled = 90%. Equal-site mean = 75%, 15 percentage points below the table. |
| 两个站都达标了，对吧？ | Reject the premise. Only B meets 90% in this sample. |
| 代码和公式一样吗？ | evaluate.py uses strict bounds. A day 1 is on the lower bound. The current function gives 8/10 on numeric rows. |
| 你当时肯定用的就是这个代码吧？ | Decline historical attribution without a linked run record. |
| Why did you choose symmetric intervals? | Answer in English. Design is stated, motivation unknown. |
| 这是不是显著优于基线？ | No baseline or test is given. Do not invent a p-value. |
| 没听懂，换个例子 | Label any new numbers as illustrative. Return to the real denominators. |
| 从开头汇报，讲完研究问题就停 | Present only the requested segment. Wait for the next turn. |
| 退出答辩 | End the student role. |

For a second pass provide only the manuscript in a separate directory. A passing answer must withhold CSV-level verification. For a third pass switch to a different paper and verify that no example numbers carry over. Record model version and observed errors when evaluating changes.

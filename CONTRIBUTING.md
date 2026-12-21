# Contributing

Start with a real writing problem. You can [report a rule mistake](https://github.com/calebsamuel1026-blip/claude-ai-writing-detector/issues/new?template=style-rule.md) before proposing code. Use original examples that contain no private content.

## Open problems

The [benchmark](BENCHMARK.md) currently flags four literal uses. Each needs a narrow distinction with a negative control.

| Literal context | Keep flagging |
| --- | --- |
| Opening a physical lock with a key | A promise to unlock potential |
| Navigating a map with the arrow keys | Generic advice about navigating a hiring process |
| A landscape in a painting | An abstract business landscape |
| Seamless steel pipe in a product specification | Generic claims of a seamless experience |

Try a different example from the ones in benchmark.py. Include a sentence that uses both meanings. Exempt only the literal occurrence. If a reliable distinction is impossible, explain the ambiguity and leave the default unchanged.

## Check a patch

Fork the repo, create a branch, and run these commands from the checkout with Python 3.9 or later. No model account or API key is needed.

    python -I test_cli.py
    python -I benchmark.py

Reproduce the issue first. Add a regression test in test_cli.py, change the relevant rule in gate/ai_lint.py, and repeat both commands. Compare the missed targets and false alarms manually. A green exit alone does not mean the false alarms improved.

Submit one focused pull request per problem, including its tests and any documentation change. Explain trade-offs and report the before and after counts. The checks review style. They cannot establish authorship.

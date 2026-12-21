# Local style regression benchmark

Run `python -I benchmark.py` from a checkout. Python reads only the local rule file, phrase list and invented fixtures. The JSON lists each missed target and each literal-use false alarm. The command exits 1 for missed targets. Review the false alarm list manually when editing rules.

At commit 44fd1d0 the phrase-list rule matched all 404 unique entries in isolation. This checks the loader and matching boundaries. The list is an input to the rule, so this check cannot establish accuracy on unseen text.

The second check uses 20 original pairs. A stock construction should trigger a review. Its paired alternative should pass when used literally. All 20 intended triggers fired. Eight of 20 alternatives also fired. Three involve financial leverage used as a noun. The other five concern literal uses of unlock, navigate, landscape, robust and seamless. One sentence may trip multiple rules.

This is a deliberately difficult set chosen after reading the rules. These counts describe the fixtures alone. They cannot establish authorship or estimate real-world error rates. The benchmark does not run the Claude reviewer. Before broadening exceptions, add a matched counterexample that should continue triggering the rule.

## Finance rule revision

Using the same fixtures, the revised lint reduced literal false alarms from 8 to 4 out of 20. All 404 phrase checks and 20 intended triggers still pass. The remaining literal alarms concern a lock, a map, a painting and steel. Run `python -I test_cli.py` for eight CLI tests including seven finance controls and eight promotional controls. Two mixed examples check that a literal use cannot hide a separate violation in the same input. These are development results on known examples. Independent validation remains open.

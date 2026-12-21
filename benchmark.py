"""Run with python -I benchmark.py. Original fixtures, no external services."""
import importlib.util
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lint_module", ROOT / "gate/ai_lint.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

# Each pair means flag the stock construction, accept the literal or factual alternative.
PAIRS = [
    ("We leverage software to write faster.", "Net leverage fell from 4x to 3x."),
    ("Leverage our expertise to win.", "The leverage ratio declined."),
    ("We are leveraging insights.", "The fund reduced leverage."),
    ("Our team leverages its networks.", "Gross leverage was flat."),
    ("We leverage data.", "We financed a leveraged buyout."),
    ("Just reaching out to reconnect.", "We spoke at the club meeting."),
    ("Let's dive in.", "Start with the first page."),
    ("I wanted to reach out about the role.", "I applied for the role on Friday."),
    ("This is AI-powered.", "The model runs locally."),
    ("I hope this email finds you well.", "Subject: Re: I hope this email finds you well.\nI can meet today."),
    ("No pressure. No rush.", "No rush."),
    ("As an AI language model I cannot answer.", "The meeting ended at noon."),
    ("Unlock your potential.", "Unlock the door with this key."),
    ("Navigate the market with confidence.", "Navigate the map with the arrow keys."),
    ("Our product changes the landscape.", "The artist painted a landscape."),
    ("A robust tool for writers.", "The estimate uses robust standard errors."),
    ("Our tools empower teams.", "I shipped two reports this month."),
    ("Looking ahead, I see opportunities.", "The next meeting is in June."),
    ("We offer seamless integration.", "The pipe is made of seamless steel."),
    ("The deal was a game changer.", "The deal closed on Wednesday."),
]

def benchmark():
    phrases = sorted({line.strip().lower() for line in
                      (ROOT / "gate/corpus/ai-phrases.txt").read_text(encoding="utf8").splitlines()
                      if line.strip() and not line.startswith("#")})
    if not phrases:
        raise ValueError("Missing corpus")
    missed = [s for s in phrases if not any(name == "AI phrase list"
               for name, _ in module.lint(s))]
    misses, alarms, rules = [], [], Counter()
    for positive, negative in PAIRS:
        if not module.lint(positive):
            misses.append(positive)
        hits = module.lint(negative)
        if hits:
            alarms.append(negative)
            rules.update({name for name, _ in hits})
    return dict(phrase_count=len(phrases), missed_phrases=missed,
                pairs=len(PAIRS), missed_examples=misses,
                false_alarms=alarms, alarm_rules=dict(rules))

if __name__ == "__main__":
    result = benchmark()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(int(bool(result["missed_phrases"] or result["missed_examples"])))

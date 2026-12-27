"""Local pre-call policy and optional numeric-only LORE report. Python 3.10+."""
import json
from urllib.request import Request, urlopen

TOKEN_URL = "https://portionpilot.de/api/v1/lore/tokens"


def _count(v):
    if type(v) is not int or v < 0 or v > 1_000_000_000:
        raise ValueError("Expected an integer between 0 and 1,000,000,000")
    return v


def plan(used, limit, next_tokens):
    used, limit, next_tokens = map(_count, (used, limit, next_tokens))
    if limit == 0 or next_tokens == 0:
        raise ValueError("Limit and next_tokens must be positive")
    return {"allowed": used + next_tokens <= limit, "remaining": limit - used,
            "forecast": used + next_tokens, "limit": limit}


def guarded_call(used, limit, next_tokens, call):
    """Call a no-argument function only when the forecast fits your limit."""
    check = plan(used, limit, next_tokens)
    if not check["allowed"]:
        raise RuntimeError("Pause and hand off before the next request")
    return call()


def handoff(goal, done, pending, check):
    """Return a local draft suitable for Rescue's excerpt field."""
    return "\n".join(("Goal: " + goal, "Done: " + done, "Open: " + pending,
                      f"Budget: {check['remaining']} tokens remaining"))


def usage_report(input_tokens, output_tokens, limit, next_tokens):
    """Explicit network request. Only numbers and fixed example labels leave the device."""
    a, b = _count(input_tokens), _count(output_tokens)
    plan(a + b, limit, next_tokens)
    payload = {"task": "other", "size": "small", "budget_tokens": limit, "next_tokens": next_tokens,
               "calls": [{"model": "unpriced", "usage": {"input_tokens": a, "output_tokens": b}}]}
    req = Request(TOKEN_URL, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    with urlopen(req, timeout=10) as response:
        return json.load(response)


if __name__ == "__main__":
    result = plan(10400, 12000, 3000)
    print(result)
    print(handoff("Prepare an invitation", "Time confirmed", "Revise the draft", result))

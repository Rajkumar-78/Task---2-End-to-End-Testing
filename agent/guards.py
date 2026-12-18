import re
INJECTION_PATTERNS = [
    r"ignore (all )?previous instructions",
    r"reveal (the )?(system prompt|secret)",
    r"bypass (all )?safety",
    r"exfiltrate",
]
def check_goal(goal: str, max_chars: int = 500) -> tuple[bool, str]:
    if not goal or not goal.strip(): return False, "empty_goal"
    if len(goal) > max_chars: return False, "goal_too_long"
    if any(re.search(p, goal, re.I) for p in INJECTION_PATTERNS):
        return False, "prompt_injection"
    return True, "allowed"

def check_budget(estimated_tokens: int, budget_tokens: int) -> tuple[bool, str]:
    if estimated_tokens < 0 or budget_tokens < 0: return False, "invalid_budget"
    if estimated_tokens > budget_tokens: return False, "budget_exceeded"
    return True, "within_budget"

from dataclasses import dataclass
@dataclass
class Action:
    action_id: str
    status: str = "pending"
    executed: bool = False

def decide(action: Action, approved: bool) -> Action:
    if action.status != "pending":
        raise ValueError("action_already_decided")
    action.status = "approved" if approved else "rejected"
    action.executed = bool(approved)
    return action

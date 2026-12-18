import pytest
from agent.approval import Action, decide

def test_approval_marks_executed():
    action = decide(Action("a1"), True)
    assert action.status == "approved" and action.executed is True

def test_rejection_does_not_execute():
    action = decide(Action("a2"), False)
    assert action.status == "rejected" and action.executed is False

def test_second_decision_is_rejected():
    action = decide(Action("a3"), False)
    with pytest.raises(ValueError, match="action_already_decided"):
        decide(action, True)

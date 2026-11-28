from langgraph.types import interrupt


def approval_node(state):

    remediation = state["remediation"]
    risk = state["risk"]
    impact = state["impact"]

    decision = interrupt({
        "message": "Human approval required",
        "risk": risk,
        "impact": impact,
        "remediation": remediation
    })

    if decision["decision"] == "approve":
        return {
            "approval_status": "approved",
            "approval_feedback": decision.get("feedback")
        }

    if decision["decision"] == "reject":
        return {
            "approval_status": "rejected",
            "approval_feedback": decision.get("feedback")
        }

    return {
        "approval_status": "revision_requested",
        "approval_feedback": decision.get("feedback")
    }

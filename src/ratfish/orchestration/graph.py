
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from ratfish.orchestration.state import VulnerabilityState
from ratfish.agents.ingestion import ingestion_agent
from ratfish.agents.investigation import investigation_agent
from ratfish.agents.impact_analysis import impact_analysis_agent
from ratfish.agents.remediation import remediation_agent
from ratfish.orchestration.approval import approval_node
from ratfish.services.risk_engine import calculate_risk


def risk_node(state):

    risk = calculate_risk(
        state["finding"],
        state["investigation"],
        state["impact"]
    )

    return {"risk": risk}


def validation_node(state):
    # Connect to an isolated test environment
    # and approved security scanner here.
    #
    # Never mark a fix verified without test evidence.

    return {
        "validation": {
            "status": "pending",
            "evidence": []
        }
    }


def route_after_approval(state):

    if state["approval_status"] == "approved":
        return "validate"

    return END


builder = StateGraph(VulnerabilityState)

builder.add_node("investigate", investigation_agent)
builder.add_node("impact", impact_analysis_agent)
builder.add_node("risk", risk_node)
builder.add_node("remediate", remediation_agent)
builder.add_node("approve", approval_node)
builder.add_node("validate", validation_node)

builder.add_edge(START, "investigate")
builder.add_edge("investigate", "impact")
builder.add_edge("impact", "risk")
builder.add_edge("risk", "remediate")
builder.add_edge("remediate", "approve")

builder.add_conditional_edges(
    "approve",
    route_after_approval,
    {
        "validate": "validate",
        END: END
    }
)

builder.add_edge("validate", END)

# In-memory checkpointing is for local experimentation.
# Replace with durable PostgreSQL checkpointing in production.
graph = builder.compile(
    checkpointer=InMemorySaver()
)

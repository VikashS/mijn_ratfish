import os
from langchain_openai import ChatOpenAI
from ratfish.schemas.vulnerability import RemediationPlan

llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL"),
    temperature=0
)


def remediation_agent(state):

    prompt = f"""
    Create a remediation proposal.

    Finding:
    {state["finding"]}

    Investigation:
    {state["investigation"]}

    Business impact:
    {state["impact"]}

    Risk:
    {state["risk"]}

    Provide:
    1. Recommended remediation.
    2. Target dependency version if verified.
    3. Ordered remediation steps.
    4. Possible compatibility risks.
    5. Rollback considerations.

    Do not invent a patched version.
    If no verified fix is available, explain that.

    This is a proposal only. No production changes.
    """

    result = llm.with_structured_output(
        RemediationPlan
    ).invoke(prompt)

    return {"remediation": result.model_dump()}

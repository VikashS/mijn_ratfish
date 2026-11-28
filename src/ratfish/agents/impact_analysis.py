import os
from langchain_openai import ChatOpenAI
from ratfish.schemas.vulnerability import ImpactAssessment

llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL"),
    temperature=0
)


def impact_analysis_agent(state):

    finding = state["finding"]
    investigation = state["investigation"]

    # Replace this with a database/API lookup.
    business_context = {
        "application": finding["application_name"],
        "criticality": finding["asset_criticality"],
        "internet_exposed": finding["internet_exposed"],
        "business_owner": "Unknown",
        "data_classification": "Unknown",
        "dependencies": []
    }

    prompt = f"""
    Prepare a technical and business impact assessment.

    Vulnerability:
    {finding}

    Investigation:
    {investigation}

    Business context:
    {business_context}

    Explain:
    1. Potential technical consequences.
    2. Potential business consequences.
    3. Affected business services.
    4. What additional information is required.

    Distinguish confirmed facts from potential scenarios.
    Never assume that a data breach or service disruption
    has actually occurred.
    """

    result = llm.with_structured_output(
        ImpactAssessment
    ).invoke(prompt)

    return {"impact": result.model_dump()}

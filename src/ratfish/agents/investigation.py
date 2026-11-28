import os
from langchain_openai import ChatOpenAI
from ratfish.schemas.vulnerability import InvestigationResult

llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL"),
    temperature=0
)


def investigation_agent(state):

    finding = state["finding"]

    prompt = f"""
    Investigate this vulnerability using only
    the evidence supplied below.

    Vulnerability:
    {finding}

    Determine:
    1. Whether the installed version is affected.
    2. Whether the vulnerability is confirmed.
    3. What exploitation evidence is available.
    4. What information is missing.

    Never invent CVE details or exploit evidence.
    If evidence is insufficient, say so explicitly.
    """

    result = llm.with_structured_output(
        InvestigationResult
    ).invoke(prompt)

    return {
        "investigation": result.model_dump()
    }

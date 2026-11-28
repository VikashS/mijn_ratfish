from typing import TypedDict, Optional


class VulnerabilityState(TypedDict, total=False):

    finding: dict

    investigation: dict
    impact: dict
    risk: dict
    remediation: dict
    validation: dict

    approval_status: str
    approval_feedback: Optional[str]

    workflow_status: str
    errors: list[str]

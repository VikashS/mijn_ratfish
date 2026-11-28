
from ratfish.schemas.vulnerability import Vulnerability


def ingestion_agent(raw: dict) -> dict:

    finding = Vulnerability(
        finding_id=raw["id"],
        cve_id=raw.get("cve"),

        package_name=raw.get("package"),
        installed_version=raw.get("installed_version"),
        fixed_version=raw.get("fixed_version"),

        asset_id=raw["asset_id"],
        application_name=raw["application"],

        scanner=raw["scanner"],
        scanner_severity=raw["severity"],

        internet_exposed=raw.get(
            "internet_exposed", False
        ),

        asset_criticality=raw.get(
            "asset_criticality", "medium"
        ),

        evidence=raw.get("evidence", [])
    )

    return {"finding": finding.model_dump()}

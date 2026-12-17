"""Owner and assignee edges declared on the ingest sources (CONN-PLANE-AGENT-CONNECTOR-CONTENT-R005)."""

from __future__ import annotations

from pathlib import Path

import pytest
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.model import EntityRef
from scion_sdk.ingest.source_sync import _edges

import plane_agent

ONTOLOGY = Path(plane_agent.__file__).parent / "ontology" / "plane.ttl"


def _domain_and_range(name: str) -> tuple[str, str] | None:
    parts = ONTOLOGY.read_text(encoding="utf-8").split(
        f"\n:{name} a owl:ObjectProperty"
    )
    if len(parts) == 1:
        return None  # a core property: the pack references it and does not declare it
    block = parts[1]
    block = block.split(" .\n")[0]
    import re

    def term(kind: str) -> str:
        return re.search(rf"rdfs:{kind} (?:core)?:(\w+)", block).group(1)

    return term("domain"), term("range")


def _no_refusal(record_id: str, code: str, contract: str) -> None:
    """The SDK reports a refused link key here; these records carry only valid keys."""
    raise AssertionError(f"link key refused for {record_id}: {code} ({contract})")


@pytest.mark.spec("CONN-PLANE-AGENT-CONNECTOR-CONTENT-R005")
def test_every_declared_edge_is_an_ontology_property_of_its_record_type() -> None:
    declaration = load_declaration("plane_agent")
    seen = set()
    for source in declaration.sources:
        for edge in source.edges:
            declared = _domain_and_range(edge.relationship)
            assert declared in (None, (source.record_type, edge.target_type))
            assert edge.target_type in declaration.schema_mappings
            seen.add((source.source_id, edge.relationship))
    assert seen == {
        ("projects", "projectLedBy"),
        ("work-items", "assignedTo"),
        ("work-items", "workItemOfProject"),
    }


@pytest.mark.spec("CONN-PLANE-AGENT-CONNECTOR-CONTENT-R005")
def test_project_and_work_item_references_become_lead_assignee_and_project_edges() -> (
    None
):
    declaration = load_declaration("plane_agent")
    project = {"id": "p1", "project_lead": "u1"}
    item = {"id": "w1", "assignees": ["u1", "u2"], "project": "p1"}
    leads = {
        (r.relationship, r.target)
        for _, r in _edges("p1", project, declaration.source("projects"), _no_refusal)
    }
    items = {
        (r.relationship, r.target)
        for _, r in _edges("w1", item, declaration.source("work-items"), _no_refusal)
    }
    assert leads == {("projectLedBy", "user:u1")}
    assert items == {
        ("assignedTo", "user:u1"),
        ("assignedTo", "user:u2"),
        ("workItemOfProject", EntityRef(id="p1", stream="projects")),
    }

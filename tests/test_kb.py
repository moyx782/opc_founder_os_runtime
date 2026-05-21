from opc_runtime.application.kb_service import KBService
from opc_runtime.domain.models import DocumentIn, EvidenceIn


def test_kb_add_document_and_evidence(tmp_path):
    svc = KBService(tmp_path / "test.sqlite")
    doc = svc.add_document(DocumentIn(project_id="p1", title="policy", summary="summary"))
    ev = svc.add_evidence(EvidenceIn(project_id="p1", claim="policy supports tech transfer", total_score=20))
    state = svc.state("p1")
    assert state["documents"][0]["id"] == doc.id
    assert state["evidence_items"][0]["id"] == ev.id

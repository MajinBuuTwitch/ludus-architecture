from pathlib import Path
from hashlib import sha256
from pypdf import PdfReader, PdfWriter
from pypdf.constants import PageLabelStyle

def assemble(root):
    paths = [root / f for f in ("front.pdf", "canonical-v2.pdf", "part-iv.pdf")]
    readers = [PdfReader(path) for path in paths]
    counts = [len(r.pages) for r in readers]
    if counts != [1, 83, 14]:
        raise ValueError(f"Unexpected section lengths: {counts}")
    book = PdfWriter()
    for path in paths:
        book.append(str(path), import_outline=False)
    book.add_metadata({"/Title": "The Ludus Architecture, Version 3.0 — An Auditable Workflow for Human-Directed Multi-Model Work", "/Author": "Gregory Mandarano (WickedAI)", "/Subject": "Methodology and case study: When a Research Agent Withdraws", "/Keywords": "agentic workflows, human oversight, provenance, case study"})
    book.set_page_label(0, 0, style=PageLabelStyle.LOWERCASE_ROMAN)
    book.set_page_label(1, 83, style=PageLabelStyle.DECIMAL)
    book.set_page_label(84, 97, style=PageLabelStyle.DECIMAL, prefix="IV-")
    book.add_outline_item("Version 3.0 — Abstract and edition guide", 0)
    prior = book.add_outline_item("Version 2.0 — Preserved edition", 1)
    for title, old_page in [("Part I. The architecture in operation", 2), ("Part II. The evolution of the architecture", 36), ("Part III. The unread archive", 68), ("Supplement. The Lanista Prompt", 76), ("Appendix F. Sources for Parts II and III", 83)]:
        book.add_outline_item(title, old_page, parent=prior)
    current = book.add_outline_item("Part IV. When a research agent withdraws", 84)
    for title, page in [("IV.1 Setting and research question",1), ("IV.2 Materials and method",2), ("IV.3 The mathematical work before withdrawal",2), ("IV.4 The last calculation and the failed filing",3), ("IV.5 What changed during the conversation",5), ("IV.6 Competing explanations and their evidentiary limits",6), ("Who wrote the words under ‘User Requests’?",11), ("IV.7 Consequences for a recoverable research workflow",12), ("IV.8 Limitations and conclusion",13), ("Evidence and availability; three approved excerpts",14)]:
        book.add_outline_item(title, 83 + page, parent=current)
    target = root / "The_Ludus_Architecture_v3.0.pdf"
    with target.open("xb") as stream:
        book.write(stream)
    result = PdfReader(target)
    assert len(result.pages) == sum(counts)
    for i, previous in enumerate(readers[1].pages, 1):
        assert previous.get_contents().get_data() == result.pages[i].get_contents().get_data(), i
    assert result.page_labels[0] == "i" and result.page_labels[84] == "IV-1"
    assert "Evidence and availability" in "".join(p.extract_text() for p in result.pages[96:])
    print(f"{len(result.pages)} pages, 83 original page streams identical, SHA256 {sha256(target.read_bytes()).hexdigest()}")
if __name__ == "__main__":
    assemble(Path(__file__).resolve().parent)

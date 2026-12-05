"""RAG and institutional knowledge academy."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "engineering" / "rag"
OUT.mkdir(parents=True, exist_ok=True)

MODULES = [
    ("why-rag", "Why retrieval, and when it fails", "database",
     "Hallucination, grounding and the cases where retrieval is the wrong tool.",
     [("The problem RAG addresses", ["A model answers from what it learned during training plus what is in the prompt. If your policy changed last month, it is not in the weights.",
       "Retrieval puts approved text into the prompt at question time, so the answer can be grounded in a document you control."],
      ["Grounding means the answer can be traced to a source.", "Retrieval does not change the model's judgement.", "Freshness comes from your index, not from the model."],
      "Why can a model not know this month's policy?"),
      ("When retrieval helps", ["Retrieval helps when answers live in a bounded corpus: policies, manuals, contracts, product documentation, case files.",
       "It helps most when the user needs a citation and when the corpus changes more often than the model."],
      ["A defined corpus beats the open web.", "Citations build trust.", "Access control must travel with the chunks."],
      "What makes a corpus a good fit for retrieval?"),
      ("When retrieval is the wrong tool", ["If the task needs arithmetic over transactions, use a query, not a language model. If the answer must be exact, use a rules engine.",
       "Retrieval also fails when the corpus is contradictory, unowned or full of scans nobody can read."],
      ["Do not use RAG for calculations.", "Contradictory documents produce contradictory answers.", "Unreadable scans are a data problem first."],
      "Name a task that should not be solved with retrieval."),
      ("The pipeline in one picture", ["Ingest, clean, chunk, embed, index, retrieve, rerank, build context, answer, cite, evaluate.",
       "Each stage has an owner and a failure mode. Most bad answers come from ingestion and chunking, not from the model."],
      ["Garbage in, confident garbage out.", "Evaluate each stage separately.", "Log the sources used for every answer."],
      "Which stage usually causes a bad citation?")]),
    ("ingestion", "Ingestion and chunking", "layers",
     "Turning documents into retrievable passages without losing meaning.",
     [("Documents and extraction", ["PDFs, scans, spreadsheets and email all behave differently. Extraction quality decides what the model can see.",
       "Keep the page or section reference with the text so a citation can point somewhere real."],
      ["Run OCR where the text layer is missing.", "Preserve headings and tables.", "Store the source URI with every chunk."],
      "What must travel with extracted text?"),
      ("Cleaning", ["Remove headers, footers, page numbers and duplicated boilerplate. Fix broken hyphenation and encoding.",
       "Do not remove structure: headings carry meaning and help the reader verify the answer."],
      ["Strip noise, keep structure.", "Record what was removed.", "Keep the original file."],
      "Why keep the original after cleaning?"),
      ("Chunking", ["Chunks are the unit of retrieval. Too small and they lose context; too large and they bury the answer in noise.",
       "Split on structure first: headings, sections, clauses. Use overlap to avoid cutting a sentence in half."],
      ["Aim for one idea per chunk.", "Carry the document title into each chunk.", "Test sizes against real questions."],
      "What is the cost of chunks that are too large?"),
      ("Metadata and versions", ["Metadata makes retrieval useful: source, section, date, owner, classification, version.",
       "When a document changes, retire the old chunks rather than adding new ones beside them."],
      ["Date every chunk.", "Mark classification for access control.", "Retire superseded versions explicitly."],
      "Why must superseded versions be removed?")]),
    ("retrieval", "Retrieval and ranking", "search",
     "Embeddings, hybrid search, reranking and permissions.",
     [("Embeddings and vector search", ["An embedding turns text into a vector so similar meanings sit near each other. Vector search finds passages that are close to the question.",
       "It handles paraphrase well and exact identifiers badly."],
      ["Good for meaning, weak for codes and names.", "Embedding models must match the index.", "Re-embed when you change the model."],
      "Which query does keyword search handle better than vectors?"),
      ("Keyword and hybrid search", ["Keyword search matches exact terms, codes and names. Hybrid combines both scores and often beats either alone.",
       "For policy documents full of clause numbers, hybrid is usually the safest default."],
      ["Combine lexical and semantic scores.", "Weight them and test.", "Keep exact-match paths for identifiers."],
      "Why do clause numbers need keyword matching?"),
      ("Reranking", ["A reranker reads the question and each candidate passage and scores relevance more carefully. It is slower than retrieval but improves the top few results.",
       "Retrieve broadly, rerank narrowly, then send only the best passages to the model."],
      ["Retrieve 20, rerank to 5.", "Reranking costs latency.", "Measure the gain before adding it."],
      "What does reranking trade away for accuracy?"),
      ("Permissions in retrieval", ["Every chunk inherits the access rules of its source. Filtering after retrieval is too late if the text has already entered the prompt.",
       "Filter before ranking, by user group and classification."],
      ["Filter on the way in, not the way out.", "Test with a user who should see nothing.", "Log the filter applied."],
      "Why is post-retrieval filtering unsafe?")]),
    ("answers", "Answers, citations and evaluation", "check-circle",
     "Turning passages into a defensible answer.",
     [("Building context", ["Put the question first, then the passages with source labels. Keep instructions separate from retrieved text.",
       "More context is not better: irrelevant passages increase confusion and cost."],
      ["Label every passage.", "Keep the top few, not the top twenty.", "Repeat the question after long context."],
      "Why keep retrieved text separate from instructions?"),
      ("Citations and abstention", ["A citation should let a reader open the source and find the sentence. If no passage supports an answer, the system should say so.",
       "Abstention is a feature. A confident guess is worse than a clear gap."],
      ["Cite the passage, not the document only.", "Allow 'not found in the corpus'.", "Never cite a document the user cannot open."],
      "What should the system do when the corpus is silent?"),
      ("Evaluation", ["Measure retrieval separately from answering: did the right passage appear, and did the answer use it faithfully?",
       "Use labelled questions, a small human review and a fixed rubric. Track changes after every index or model update."],
      ["Precision and recall for retrieval.", "Faithfulness and citation accuracy for answers.", "Regression tests on every release."],
      "Which two things must be measured separately?"),
      ("Security", ["Retrieved text is untrusted input. A document can contain instructions aimed at the model.",
       "Keep write tools away from the answering path, and require approval for any action the answer proposes."],
      ["Treat documents as data.", "No tool calls from retrieved text.", "Log the sources and the answer."],
      "Why is a poisoned document a security risk?")]),
]

TOOLS_URL = "/engineering/rag/playground/"


def hub():
    route = [(f"/engineering/rag/{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in MODULES]
    body = f"""
<section class="cy-section">
{strip([("database", "Four modules", "Sixteen lessons"), ("search", "Chunk explorer", "See how splitting changes retrieval"),
        ("check-circle", "Citations", "Answers that can be checked"), ("lock", "Permissions", "Filtered before the prompt")])}
<p class="cy-lede">Retrieval grounded answers are only as good as the corpus, the chunks and the filter. This course covers the pipeline, the failure modes and the evaluation that keeps it honest.</p>
{steps(route)}
</section>
<section class="cy-section" id="tool">
<p class="cy-kicker">Practice</p><h2>Chunk explorer</h2>
{cards([(TOOLS_URL, "search", "Tool", "Chunk and retrieval explorer",
        "Paste a document, change chunk size and overlap, then see which passages a keyword query would retrieve and how they would be cited.")])}
{callout("A demonstration, not an engine",
         "The explorer uses keyword scoring in the page. Production retrieval uses embeddings, hybrid scoring and reranking, which need a server. The point is to see how chunking changes what can be found.", "warn")}
</section>
<section class="cy-section">
<h2>Related</h2>
<p>For the security side, read <a href="/ai-cybersecurity/level-4/">LLM security</a>. For the infrastructure, see <a href="/local-ai/enterprise/">local AI for organisations</a>.</p>
</section>"""
    return page("RAG and institutional knowledge academy | DigiTransact AI",
                "A free four-module course on retrieval-augmented generation: ingestion, chunking, embeddings, hybrid search, reranking, citations, evaluation and security.",
                "/engineering/rag/", body, kicker="Engineering academy",
                h1="Answers that <em>cite the source</em>",
                lede="A practical course on retrieval-augmented generation for institutional knowledge, with an explorer that shows how chunking changes what can be found.",
                ld='{"@context":"https://schema.org","@type":"Course","name":"RAG and Institutional Knowledge Academy","description":"Four modules on retrieval-augmented generation, chunking, retrieval, citations, evaluation and security.","url":"https://digitransact.net/engineering/rag/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
                current="/engineering/")


def module_page(i, m):
    slug, title, ic, summary, lessons = m
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="/engineering/rag/{MODULES[i-1][0]}/">← {esc(MODULES[i-1][1])}</a>')
    if i + 1 < len(MODULES):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/engineering/rag/{MODULES[i+1][0]}/">{esc(MODULES[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), ("database", "Pipeline stage", "One part of the chain"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/engineering/rag/">All modules</a></div>
</section>"""
    return page(f"{title} | RAG academy | DigiTransact AI", summary, f"/engineering/rag/{slug}/", body,
                kicker=f"Module {i+1} of {len(MODULES)}", h1=title, lede=summary, current="/engineering/")


def playground():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Paste a document, choose a chunk size and overlap, then ask a question. The page splits the text, scores each chunk against your words and shows what would be cited.</p>
<div class="tool" id="explorer">
<p class="cy-kicker">Explorer</p><h3>Chunking and retrieval</h3>
<form class="tool-form" data-rag-form>
  <div class="tool-field" style="grid-column:1/-1"><label for="r-text">Document text</label>
    <textarea id="r-text" name="text" rows="6" style="min-height:8rem;padding:.5rem;border:1px solid var(--line);border-radius:.4rem;background:var(--paper);color:var(--ink);font:inherit">Our refund policy allows a full refund within 14 days of purchase when the item is unused and in its original packaging. Refunds are paid to the original payment method within five working days. Delivery fees are not refunded unless the item was faulty. Faulty items can be returned within 30 days and repaired, replaced or refunded at the customer's choice. Business customers on annual contracts are covered by a separate service agreement. Disputes are handled by the customer care team in the first instance.</textarea></div>
  <div class="tool-field"><label for="r-size">Chunk size (words)</label><input id="r-size" name="size" type="number" min="10" max="120" step="5" value="30"></div>
  <div class="tool-field"><label for="r-overlap">Overlap (words)</label><input id="r-overlap" name="overlap" type="number" min="0" max="60" step="5" value="8"></div>
  <div class="tool-field"><label for="r-query">Question</label><input id="r-query" name="query" value="How long do refunds take and are delivery fees refunded?"></div>
</form>
<div class="tool-out" data-rag-out aria-live="polite"><p class="cy-small">Change a value to split the text.</p></div>
</div>
{callout("What changes as you move the sliders",
         "Small chunks retrieve precisely but lose context. Large chunks keep context but bury the answer. Overlap keeps sentences whole at the cost of duplicate matches.")}
</section>"""
    return page("Chunk and retrieval explorer | DigiTransact AI",
                "Split a document into chunks, change overlap and see which passages a query would retrieve and how they would be cited.",
                TOOLS_URL, body, kicker="RAG academy", h1="Chunk and retrieval explorer",
                lede="See how splitting decisions change what a question can find.",
                scripts=["/engineering/rag/rag.js"], current="/engineering/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODULES):
        d = OUT / m[0]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "playground").mkdir(exist_ok=True)
    (OUT / "playground" / "index.html").write_text(playground(), encoding="utf8")
    print("rag", 1 + len(MODULES) + 1, "pages")


if __name__ == "__main__":
    build()

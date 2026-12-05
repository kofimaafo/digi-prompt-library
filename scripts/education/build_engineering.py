from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "engineering"
OUT.mkdir(exist_ok=True)

AREAS = [
    ("/engineering/mcp/", "lock", "Four modules", "MCP and tool integration",
     "Hosts, clients, servers, tools, resources, prompts, a first server, and the security controls that keep it bounded. Includes a configuration builder."),
    ("/engineering/rag/", "database", "Four modules", "RAG and institutional knowledge",
     "Ingestion, chunking, embeddings, hybrid search, reranking, citations, evaluation and permissions. Includes a chunk explorer."),
    ("/engineering/evaluation/", "flask", "Four modules", "AI evaluation and guardrails",
     "Test sets, rubrics, guardrails, red teaming, monitoring and audit evidence. Includes a test plan builder."),
]

body = f"""
<section class="cy-section">
{strip([("layers", "Three academies", "Twelve modules, 48 lessons"),
        ("wrench", "Three tools", "Configuration, chunking, evaluation planning"),
        ("check-circle", "No credentials", "Everything runs in the page"),
        ("lock", "Security threaded", "Every module names the boundary")])}
<p class="cy-lede">Technical courses for people who have to build and defend the system, not just describe it. Each academy is four modules, sixteen lessons and one working tool.</p>
{cards(AREAS)}
</section>
<section class="cy-section">
<h2>How the three fit together</h2>
{flow(["Connect", "Retrieve", "Answer", "Test", "Monitor"])}
<p>MCP connects the model to systems. RAG grounds answers in approved documents. Evaluation proves the result behaves before and after release. Reading them in that order matches how a real deployment is built.</p>
{callout("What these courses assume",
         "Comfort with a terminal, JSON and one programming language. They teach the design and the controls, not a specific vendor's SDK.")}
</section>
<section class="cy-section">
<h2>Where to go next</h2>
<p>For attacks and defences, use the <a href="/ai-cybersecurity/level-4/">LLM security level</a> and the <a href="/ai-cybersecurity/lab/prompt-injection/">injection lab</a>. For private deployment, read <a href="/local-ai/">Local AI</a>.</p>
</section>"""

(OUT / "index.html").write_text(page(
    "AI engineering academies: MCP, RAG and evaluation | DigiTransact AI",
    "Three free technical academies on Model Context Protocol, retrieval-augmented generation and AI evaluation, each with four modules and a working tool.",
    "/engineering/", body, kicker="Engineering",
    h1="Build it, ground it, <em>prove it</em>",
    lede="Three technical academies for the people who deploy AI into real systems, each with a tool you can use without a key.",
    current="/engineering/"), encoding="utf8")
print("engineering hub 1 page")

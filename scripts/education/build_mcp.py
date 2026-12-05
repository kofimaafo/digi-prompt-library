"""MCP and tool integration academy: hub, four modules, configuration builder."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "engineering" / "mcp"
OUT.mkdir(parents=True, exist_ok=True)

MODULES = [
    ("foundations", "What MCP is", "cpu",
     "The protocol, the problem it solves, and the three roles inside a connection.",
     [("A protocol, not a product", ["MCP is an open protocol for connecting an AI client to outside tools and data. It defines messages, capabilities and lifecycles so a client does not need a custom integration per system.",
       "Think of it as a common socket: the model host speaks one protocol, and servers expose tools, resources and prompts through it."],
      ["The client starts the connection, not the server.", "Capabilities are negotiated at start-up.", "Either side can expose features; the client decides what to use."],
      "Name the three roles in an MCP connection."),
      ("Hosts, clients and servers", ["The host is the application a person uses: a desktop assistant, an editor or an agent platform. Inside it, a client manages one connection to one server.",
       "The server wraps a capability: files, a database, an API, a calendar. A host can run several clients at once."],
      ["One client per connection.", "Servers should do one thing well.", "A host may connect to local and remote servers together."],
      "Why does a host run several clients rather than one?"),
      ("Local and remote servers", ["Local servers run on the same machine and are usually started by the client over standard input and output. Remote servers run elsewhere and are reached over the network.",
       "Local is simpler to secure and easier to audit. Remote needs authentication, transport security and rate limits."],
      ["stdio for local processes.", "Streamable HTTP for remote services.", "Older HTTP plus server-sent events deployments still exist."],
      "Which transport suits a server on the same laptop?"),
      ("What a good integration looks like", ["A good server exposes a small, well described set of tools with narrow permissions. It fails loudly, logs without secrets and refuses ambiguous requests.",
       "A bad server exposes a database connection with broad rights and lets the model choose the SQL."],
      ["Narrow tools beat one generic tool.", "Every tool needs a clear description.", "Least privilege applies to servers too."],
      "Why is a single run-any-SQL tool a poor design?")]),
    ("capabilities", "Tools, resources and prompts", "layers",
     "The three capability types and when to use each.",
     [("Tools", ["Tools are actions the model may call, with a JSON schema for arguments and a result. They can read or write, so permissions matter.",
       "Describe the tool as a person would: what it does, when to use it, what it returns and what it will refuse."],
      ["Use verbs in the name: search_orders, not orders.", "Validate every argument server side.", "Return structured errors, not stack traces."],
      "Why must a tool validate arguments the model supplied?"),
      ("Resources", ["Resources are read-only data addressed by a URI: a file, a record, a document. The client decides how to present them.",
       "Resources suit context the user selects, while tools suit actions the model requests."],
      ["Resources carry data; tools carry actions.", "Use stable URIs.", "Keep large resources paginated."],
      "When should a document be a resource rather than a tool?"),
      ("Prompts", ["Prompts are reusable templates a server offers to the user, with arguments and a rendered message. They standardise a workflow rather than an action.",
       "They are user-invoked, which makes them safer than letting the model compose instructions from scratch."],
      ["Prompts are user-facing, not model-chosen.", "Version them like code.", "Keep them short and parameterised."],
      "Who invokes a prompt in the MCP design?"),
      ("Schemas and errors", ["Arguments and results are described with JSON Schema. Clients use the schema to build the call; servers enforce it.",
       "Errors should distinguish invalid input, missing permission and upstream failure, so the model can recover without guessing."],
      ["Describe required fields and formats.", "Use errors the model can act on.", "Never return secrets in an error."],
      "What should an error tell the caller?")]),
    ("server", "Building and connecting a server", "wrench",
     "From a first tool to a working connection in a client.",
     [("Start with one tool", ["Pick one narrow capability: read a file, search a small table, fetch a status. Write it, test it directly, then expose it.",
       "The first version should be callable from a script without any model in the loop, so you know the logic is sound."],
      ["Test the function before the protocol.", "Return plain data structures.", "Log the call, not the secret."],
      "Why test the tool without a model first?"),
      ("Transports and lifecycle", ["Local servers are launched by the client and speak JSON-RPC over stdio. Remote servers listen over Streamable HTTP and handle sessions.",
       "The handshake negotiates protocol version and capabilities. A client should degrade gracefully if a server offers less."],
      ["stdout is the protocol channel: never print debug output there.", "Send logs to stderr.", "Close cleanly on shutdown."],
      "What breaks if a stdio server prints to stdout?"),
      ("Connecting a client", ["Most clients read a JSON configuration listing servers, commands and environment variables. Add the server, restart, then confirm the tools appear.",
       "Test one call from the client interface and read the server log for the same request."],
      ["Keep secrets in the environment, not the config file.", "Use absolute paths.", "One server per capability is easier to debug."],
      "Where should an API key live?"),
      ("Shipping it", ["Pin dependencies, document the permissions, provide a health check and a way to revoke access. Treat the server as production software.",
       "Version the tool schemas; changing one silently breaks clients."],
      ["Pin versions.", "Document scopes and data touched.", "Provide an audit log."],
      "Why do tool schemas need versioning?")]),
    ("security", "Security and permissions", "shield",
     "The attacks this protocol invites, and the controls that reduce them.",
     [("Prompt injection through tools", ["Anything a tool returns can carry instructions. A web page, an email or a database field can tell the model to do something else.",
       "Treat tool output as untrusted input and keep instructions and data separate in the client."],
      ["Never let retrieved text change system rules.", "Mark external content as data.", "Require approval for consequential tools."],
      "Why is a returned document a security boundary?"),
      ("Least privilege and approval", ["Give each server the narrowest scope that works: read-only where possible, one table rather than a database, one calendar rather than an account.",
       "Write actions should require explicit human approval, not just a tool description."],
      ["Separate read and write tools.", "Scope tokens per server.", "Log who approved what."],
      "How do you limit a compromised server's blast radius?"),
      ("Authentication for remote servers", ["Remote servers need transport security, client authentication and authorisation scopes. OAuth is common; static keys are not enough.",
       "Tokens should be short lived and bound to a user and a scope."],
      ["TLS everywhere.", "Short-lived tokens.", "Revocation must work."],
      "What must accompany a remote server token?"),
      ("Audit and monitoring", ["Log tool calls, arguments, results and approvals, with sensitive fields redacted. Alert on unusual volume or new tools.",
       "A tool list that changes without a deploy is a signal worth investigating."],
      ["Log the call and the approver.", "Redact secrets and personal data.", "Alert on new or changed tools."],
      "Which change should trigger an alert?")]),
]

TOOLS_URL = "/engineering/mcp/builder/"


def hub():
    route = [(f"/engineering/mcp/{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in MODULES]
    body = f"""
<section class="cy-section">
{strip([("lock", "Four modules", "Sixteen short lessons"), ("wrench", "Config builder", "Generates a working client configuration"),
        ("shield", "Security first", "Permissions, approval and audit"), ("check-circle", "No key needed", "Everything runs in the page")])}
<p class="cy-lede">Model Context Protocol is how AI clients reach business systems without a bespoke integration each time. This course covers the protocol, the three capability types, a first server and the controls that make it safe.</p>
{steps(route)}
</section>
<section class="cy-section" id="tool">
<p class="cy-kicker">Practice</p><h2>Configuration builder</h2>
{cards([(TOOLS_URL, "wrench", "Tool", "MCP client configuration builder",
        "Generate a client configuration, a tool schema and a security checklist for a local or remote server.")])}
{callout("What this course does not do",
         "It does not connect to a real system from your browser. The builder writes configuration you copy into your own client, where you control the credentials.", "warn")}
</section>
<section class="cy-section">
<h2>Before you start</h2>
<p>You should be comfortable with a terminal, JSON and one programming language. If you need the basics, start with <a href="/vibe-coding/">Vibe Coding</a> or <a href="/ai-cybersecurity/level-5/">agent and MCP security</a>.</p>
</section>"""
    return page("MCP and tool integration academy | DigiTransact AI",
                "A free four-module course on Model Context Protocol: hosts, clients, servers, tools, resources, prompts, first server and security controls, with a configuration builder.",
                "/engineering/mcp/", body, kicker="Engineering academy",
                h1="Connect AI to <em>real systems</em>, safely",
                lede="A practical course on Model Context Protocol, from the handshake to permissions, with a builder that produces a client configuration you can test.",
                ld='{"@context":"https://schema.org","@type":"Course","name":"MCP and Tool Integration Academy","description":"Four modules on Model Context Protocol, tools, resources, prompts, server building and security.","url":"https://digitransact.net/engineering/mcp/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
                current="/engineering/")


def module_page(i, m):
    slug, title, ic, summary, lessons = m
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="/engineering/mcp/{MODULES[i-1][0]}/">← {esc(MODULES[i-1][1])}</a>')
    if i + 1 < len(MODULES):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/engineering/mcp/{MODULES[i+1][0]}/">{esc(MODULES[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), ("lock", "Permissions", "Every tool is a boundary"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/engineering/mcp/">All modules</a></div>
</section>"""
    return page(f"{title} | MCP academy | DigiTransact AI", summary, f"/engineering/mcp/{slug}/", body,
                kicker=f"Module {i+1} of {len(MODULES)}", h1=title, lede=summary, current="/engineering/")


def builder():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Choose a transport, describe the server and generate a client configuration, a tool schema and a checklist. Nothing is sent anywhere.</p>
<div class="tool" id="builder">
<p class="cy-kicker">Builder</p><h3>Client configuration</h3>
<form class="tool-form" data-mcp-form>
  <div class="tool-field"><label for="m-name">Server name</label><input id="m-name" name="name" value="filesystem" spellcheck="false"></div>
  <div class="tool-field"><label for="m-transport">Transport</label>
    <select id="m-transport" name="transport"><option value="stdio">Local (stdio)</option><option value="http">Remote (Streamable HTTP)</option></select></div>
  <div class="tool-field"><label for="m-command">Command</label><input id="m-command" name="command" value="npx" spellcheck="false"></div>
  <div class="tool-field"><label for="m-args">Arguments, comma separated</label><input id="m-args" name="args" value="-y,@modelcontextprotocol/server-filesystem,/Users/you/Documents" spellcheck="false"></div>
  <div class="tool-field"><label for="m-url">Remote URL</label><input id="m-url" name="url" value="https://example.com/mcp" spellcheck="false"></div>
  <div class="tool-field"><label for="m-tool">Tool name</label><input id="m-tool" name="tool" value="search_documents" spellcheck="false"></div>
  <div class="tool-field"><label for="m-env">Environment variables (names)</label><input id="m-env" name="env" value="API_TOKEN" spellcheck="false"></div>
</form>
<div class="tool-out" data-mcp-out aria-live="polite"><p class="cy-small">Change a value to generate the configuration.</p></div>
</div>
{callout("Before you connect it",
         "Start read-only, put secrets in environment variables, log every call and require human approval for anything that writes. A tool the model can call is a permission you have granted.", "warn")}
</section>"""
    return page("MCP configuration builder | DigiTransact AI",
                "Generate an MCP client configuration, a tool schema and a security checklist for a local or remote server.",
                TOOLS_URL, body, kicker="Engineering academy", h1="MCP configuration builder",
                lede="A client configuration, a tool schema and a checklist, generated in the page.",
                scripts=["/engineering/mcp/builder.js"], current="/engineering/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODULES):
        d = OUT / m[0]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "builder").mkdir(exist_ok=True)
    (OUT / "builder" / "index.html").write_text(builder(), encoding="utf8")
    print("mcp", 1 + len(MODULES) + 1, "pages")


if __name__ == "__main__":
    build()

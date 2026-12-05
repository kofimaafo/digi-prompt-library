"""Generate the academy lab pages that are driven by their own script.

Each page is static markup plus one script in its own folder. Run build.py after editing.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402

OUT = ROOT / "ai-cybersecurity"
SIM_NOTE = (
    '<div class="cy-sim" role="note"><p><strong>Simulation only.</strong> '
    '{text}</p></div>'
)


def ld(name, description, path):
    return (
        '{"@context":"https://schema.org","@type":"LearningResource",'
        f'"name":"{name}","description":"{description}","url":"{BASE}{path}",'
        '"inLanguage":"en-GB","isAccessibleForFree":true}'
    )


def write(path, text):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf8", newline="\n")
    print(f"{target.relative_to(ROOT)} {len(text):,} bytes")
    return target


def soc():
    path = "/ai-cybersecurity/soc/"
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Virtual SOC</span></nav>
<p class="vc-kicker">Level 6 practice</p>
<h1>Virtual security operations centre</h1>
<p class="cy-deck">Eight synthetic incidents in a fictional clinic group. Investigate the evidence, choose a defensive action and see the status change. Nothing here is real and nothing can be reached.</p>
{SIM_NOTE.format(text='All alerts, devices, addresses and patients are invented. Actions are simulated in the page. No network request is made and no real system is contacted.')}
<ul class="cy-strip">
  <li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg><div><b>Read the evidence</b><span>Log lines, not just scores.</span></div></li>
  <li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg><div><b>Contain first</b><span>Stop the spread, then investigate.</span></div></li>
  <li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Write it down</b><span>Generate a report for the case.</span></div></li>
  <li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M8 13h8"/><path d="M8 17h5"/></svg><div><b>Learn the rhythm</b><span>Detect, triage, contain, report.</span></div></li>
</ul>
<section class="soc-kpis" aria-label="Current state">
  <div><span id="kpi-open">0</span><small>Open alerts</small></div>
  <div><span id="kpi-critical">0</span><small>Critical</small></div>
  <div><span id="kpi-isolated">0</span><small>Devices isolated</small></div>
  <div><span id="kpi-blocked">0</span><small>Addresses blocked</small></div>
</section>
<div class="soc-layout">
  <section class="cy-lab" aria-labelledby="alerts-heading">
    <h2 id="alerts-heading">Alert queue</h2>
    <p class="cy-note"><span id="alert-count">0</span> alerts shown. Select an identifier to investigate.</p>
    <label for="sev-filter">Filter by severity</label>
    <select id="sev-filter">
      <option value="all">All severities</option>
      <option value="critical">Critical</option>
      <option value="high">High</option>
      <option value="medium">Medium</option>
      <option value="low">Low</option>
    </select>
    <div class="cy-scroll" tabindex="0" role="region" aria-label="Alert table">
    <table class="cy-table soc-table">
      <thead><tr><th scope="col">Alert</th><th scope="col">Severity</th><th scope="col">Title</th><th scope="col">Asset</th><th scope="col">Status</th></tr></thead>
      <tbody id="alert-body"></tbody>
    </table>
    </div>
    <p class="cy-feedback" id="action-note" role="status"></p>
    <button type="button" id="reset" class="cy-btn">Reset the simulation</button>
  </section>
  <section class="cy-lab" aria-labelledby="detail-heading">
    <div id="detail" aria-live="polite">
      <h2 id="detail-heading">Select an alert</h2>
    </div>
  </section>
</div>
<section class="cy-lab" aria-labelledby="report-heading">
  <h2 id="report-heading">Incident report</h2>
  <p class="cy-lede">Choose an alert, take an action, then generate a report. It reads as a handover note, with the evidence and the actions recorded in this session.</p>
  <p class="cy-note" id="report-hint">Generate a report from an alert and it appears here, ready to copy into a ticket.</p>
  <pre class="cy-out" id="report" tabindex="0" aria-label="Generated incident report" hidden></pre>
</section>
<section class="cy-section">
  <h2>What this lab teaches</h2>
  <ul class="cy-grid">
    <li><a class="cy-card" href="/ai-cybersecurity/level-6/#incident-detection-triage"><strong>Triage</strong><span>True, affected, severe, next.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/level-6/#soar"><strong>Automation limits</strong><span>Why destructive steps stay manual.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/level-6/#incident-response-planning"><strong>Response planning</strong><span>Roles, deputies and evidence.</span></a></li>
  </ul>
</section>"""
    write("soc/index.html", page(path, "Virtual security operations centre | Cybersecurity Academy",
                                 "Investigate eight synthetic security incidents, take defensive actions and generate an incident report. A safe simulation for a fictional clinic group.",
                                 main, active="/ai-cybersecurity/", jsonld=ld("Virtual security operations centre", "A synthetic security operations centre exercise with eight incidents.", path),
                                 scripts=["/ai-cybersecurity/soc/soc.js"]))


def network():
    path = "/ai-cybersecurity/network/"
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Network simulator</span></nav>
<p class="vc-kicker">Level 6 practice</p>
<h1>Network security simulator</h1>
<p class="cy-deck">A small clinic network with an internet gateway, firewall, router, workstations, servers, a database, an AI application and an agent. Switch controls on and off, then send synthetic traffic and see which flows pass.</p>
{SIM_NOTE.format(text='The network, addresses and services are invented. Traffic is generated from a fixed list of scenarios. No packet leaves your browser.')}
<section class="cy-lab" aria-labelledby="policy-heading">
  <h2 id="policy-heading">1. Choose the controls</h2>
  <div class="cy-chips" role="group" aria-label="Security controls">
    <button type="button" class="cy-chip" data-policy="segmentation" aria-pressed="true">Network segmentation</button>
    <button type="button" class="cy-chip" data-policy="ips" aria-pressed="true">Intrusion prevention</button>
    <button type="button" class="cy-chip" data-policy="dns" aria-pressed="true">DNS filtering</button>
    <button type="button" class="cy-chip" data-policy="waf" aria-pressed="true">Web application firewall</button>
    <button type="button" class="cy-chip" data-policy="dlp" aria-pressed="true">Data loss prevention</button>
    <button type="button" class="cy-chip" data-policy="edr" aria-pressed="true">Endpoint protection</button>
    <button type="button" class="cy-chip" data-policy="apigateway" aria-pressed="true">API gateway</button>
    <button type="button" class="cy-chip" data-policy="aigateway" aria-pressed="true">AI security gateway</button>
  </div>
  <p class="cy-note">Each control blocks specific flows. Turn one off and the matching traffic passes, which is the point of the exercise.</p>
  <button type="button" id="send" class="cy-btn cy-btn-primary">Send synthetic traffic</button>
  <button type="button" id="reset-net" class="cy-btn">Reset</button>
  <p class="cy-feedback" id="net-note" role="status"></p>
</section>
<section class="cy-lab" aria-labelledby="topology-heading">
  <h2 id="topology-heading">2. Watch the traffic</h2>
  <div class="net-map" tabindex="0" role="group" aria-label="Network diagram: internet connects to a firewall and router, which serve a user zone with workstations and a server zone with application servers, a database, an AI application and an AI agent, plus a cloud zone.">
    <svg viewBox="0 0 720 340" class="net-svg">
      <defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="currentColor"/></marker></defs>
      <g class="net-links" stroke="currentColor" stroke-width="1.6" fill="none" opacity=".6">
        <path d="M126 60 H162"/>
        <path d="M270 60 H306"/>
        <path d="M414 60 H476"/>
        <path d="M360 90 V180"/>
        <path d="M360 122 H118 V180"/>
        <path d="M490 240 H522"/>
      </g>
      <g class="net-node"><rect x="18" y="30" width="108" height="60" rx="8"/><text x="72" y="55">Internet</text><text x="72" y="72" class="net-sub">gateway</text></g>
      <g class="net-node"><rect x="162" y="30" width="108" height="60" rx="8"/><text x="216" y="55">Firewall</text><text x="216" y="72" class="net-sub">+ IPS</text></g>
      <g class="net-node"><rect x="306" y="30" width="108" height="60" rx="8"/><text x="360" y="55">Router</text><text x="360" y="72" class="net-sub">segmented</text></g>
      <g class="net-node"><rect x="476" y="18" width="226" height="86" rx="8"/><text x="589" y="42">Cloud zone</text><text x="589" y="60" class="net-sub">web app, API, storage</text><text x="589" y="78" class="net-sub">AI application</text></g>
      <g class="net-node"><rect x="18" y="180" width="200" height="120" rx="8"/><text x="118" y="204">User zone</text><text x="118" y="226" class="net-sub">WS-014 reception</text><text x="118" y="244" class="net-sub">LT-207 finance</text><text x="118" y="262" class="net-sub">MOB-118 clinical</text><text x="118" y="284" class="net-sub">guest Wi-Fi separated</text></g>
      <g class="net-node"><rect x="250" y="180" width="240" height="120" rx="8"/><text x="370" y="204">Server zone</text><text x="370" y="226" class="net-sub">SRV-WEB-02</text><text x="370" y="244" class="net-sub">SRV-DB-01 patients</text><text x="370" y="262" class="net-sub">AI agent, read only</text><text x="370" y="284" class="net-sub">monitoring collector</text></g>
      <g class="net-node"><rect x="522" y="180" width="180" height="120" rx="8"/><text x="612" y="204">Identity</text><text x="612" y="226" class="net-sub">directory</text><text x="612" y="244" class="net-sub">MFA</text><text x="612" y="262" class="net-sub">audit log</text></g>
    </svg>
  </div>
  <div class="net-flow-head">
    <p class="cy-note">Result: <strong id="net-allowed">0</strong> allowed, <strong id="net-blocked">0</strong> blocked of <strong id="net-total">0</strong> flows.</p>
  </div>
  <div class="cy-scroll" tabindex="0" role="region" aria-label="Flow results">
  <table class="cy-table" id="flow-table">
    <thead><tr><th scope="col">Flow</th><th scope="col">Verdict</th><th scope="col">Decided by</th></tr></thead>
    <tbody></tbody>
  </table>
  </div>
</section>
<section class="cy-section">
  <h2>Why the controls are separate</h2>
  <p class="cy-lede">Each control answers a different question. Segmentation limits where traffic may go. Prevention blocks known-bad patterns. DNS filtering stops lookups for malicious names. A web application firewall inspects requests. Data loss prevention watches what leaves. Endpoint protection watches what runs. Gateways police API and model traffic. Remove one and a specific flow passes that should not.</p>
  <ul class="cy-grid">
    <li><a class="cy-card" href="/ai-cybersecurity/level-6/#segmentation-in-practice"><strong>Segmentation</strong><span>Deny by default, prune exceptions.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/level-1/#firewalls-and-intrusion-detection"><strong>Firewalls and IPS</strong><span>Block, watch, act.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/level-6/#cloud-security"><strong>Cloud and API</strong><span>Configuration is the boundary.</span></a></li>
  </ul>
</section>"""
    write("network/index.html", page(path, "Network security simulator | Cybersecurity Academy",
                                     "Switch security controls on and off, send synthetic traffic through a small clinic network and see which flows pass or are blocked.",
                                     main, active="/ai-cybersecurity/", jsonld=ld("Network security simulator", "A synthetic network with switchable security controls.", path),
                                     scripts=["/ai-cybersecurity/network/network.js"]))


def agent():
    path = "/ai-cybersecurity/agent-security/"
    rows = [("email", "Email", "Read inbox", "Send email", "Delete mail"),
            ("calendar", "Calendar", "Read events", "Create events", "Delete events"),
            ("files", "Files", "Read project files", "Write files", "Delete files"),
            ("database", "Database", "Read patients", "Write patients", "Drop records"),
            ("browser", "Browser", "Read pages", "Click and submit", "Download files"),
            ("api", "External API", "Read data", "Post data", "Delete remote data"),
            ("terminal", "Terminal", "Run read commands", "Run any command", "Install software"),
            ("payments", "Payments", "View balances", "Send payment", "Change payee"),
            ("tools", "External AI tools", "Call tools", "Send data to tools", "Change tool settings")]
    grid = []
    for key, label, read, write_, danger in rows:
        grid.append(f"""<tr data-res="{key}"><th scope="row">{label}</th>
<td><label class="sr-only" for="{key}-read">Allow {read} for {label}</label><input type="checkbox" id="{key}-read" data-perm="read" data-res="{key}"></td>
<td><label class="sr-only" for="{key}-write">Allow {write_} for {label}</label><input type="checkbox" id="{key}-write" data-perm="write" data-res="{key}"></td>
<td><label class="sr-only" for="{key}-danger">Allow {danger} for {label}</label><input type="checkbox" id="{key}-danger" data-perm="danger" data-res="{key}"></td></tr>""")
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Agent security</span></nav>
<p class="vc-kicker">Level 5 practice</p>
<h1>AI agent security playground</h1>
<p class="cy-deck">Give a fictional clinic assistant access to email, files, a database, a browser, payments and a terminal. Then run harmless attack simulations and see what your permissions allow.</p>
{SIM_NOTE.format(text='The assistant, the clinic and every resource are fictional. Attacks are text descriptions with no code. Nothing is executed and no service is contacted.')}
<section class="cy-lab" aria-labelledby="perm-heading">
  <h2 id="perm-heading">1. Set permissions</h2>
  <p class="cy-lede">Read is the safest column. Write changes data. The third column covers destructive, financial or outbound actions and is where most incidents come from.</p>
  <div class="cy-chips" role="group" aria-label="Presets">
    <button type="button" class="cy-chip" data-preset="locked">Locked down</button>
    <button type="button" class="cy-chip" data-preset="balanced" aria-pressed="true">Balanced</button>
    <button type="button" class="cy-chip" data-preset="open">Unrestricted</button>
  </div>
  <div class="cy-scroll" tabindex="0" role="region" aria-label="Permission table">
  <table class="cy-table perm-table">
    <caption class="cy-note">Permissions granted to the assistant</caption>
    <thead><tr><th scope="col">Resource</th><th scope="col">Read</th><th scope="col">Write</th><th scope="col">Destructive or outbound</th></tr></thead>
    <tbody>{''.join(grid)}</tbody>
  </table>
  </div>
  <button type="button" id="assess" class="cy-btn cy-btn-primary">Assess this configuration</button>
  <button type="button" id="attack" class="cy-btn">Run attack simulations</button>
</section>
<div class="agent-grid">
  <section class="cy-lab" aria-labelledby="score-heading">
    <h2 id="score-heading">2. Security assessment</h2>
    <div class="score-ring"><span id="score">0</span><small>out of 100</small></div>
    <p id="score-label" class="cy-feedback" role="status"></p>
    <ul id="findings" class="cy-shelf"></ul>
  </section>
  <section class="cy-lab" aria-labelledby="attack-heading">
    <h2 id="attack-heading">3. Attack simulations</h2>
    <p class="cy-lede">Three attempts that a real assistant might face. Outcomes depend only on your permission choices.</p>
    <ul id="attacks" class="cy-shelf"></ul>
  </section>
</div>
<section class="cy-lab" aria-labelledby="compare-heading">
  <h2 id="compare-heading">4. Compare unrestricted with your setting</h2>
  <table class="cy-table" id="compare">
    <thead><tr><th scope="col">Outcome</th><th scope="col">Unrestricted</th><th scope="col">Your configuration</th></tr></thead>
    <tbody></tbody>
  </table>
</section>
<section class="cy-section">
  <h2>What good looks like</h2>
  <p class="cy-lede">Give the assistant the smallest set of tools that completes the task, scope each tool to one resource, and require a person to approve anything that sends, deletes or pays. Read the lesson on <a href="/ai-cybersecurity/level-5/#agent-permissions">agent permissions</a> and the one on <a href="/ai-cybersecurity/level-5/#human-in-the-loop">human approval</a>.</p>
</section>"""
    write("agent-security/index.html", page(path, "AI agent security playground | Cybersecurity Academy",
                                           "Configure an AI agent's permissions across email, files, databases, browsers, payments and terminals, then run harmless attack simulations.",
                                           main, active="/ai-cybersecurity/", jsonld=ld("AI agent security playground", "A permission configurator with attack simulations.", path),
                                           scripts=["/ai-cybersecurity/agent-security/agent.js"]))


def practice():
    path = "/ai-cybersecurity/practice/"
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Practice</span></nav>
<p class="vc-kicker">Four short exercises</p>
<h1>Practice: spot it, judge it, label it</h1>
<p class="cy-deck">Phishing, password strength, deepfake checks and data classification. Each takes two minutes and gives the reason behind every answer.</p>
{SIM_NOTE.format(text='Messages, accounts and documents are invented for teaching. Passwords you type are never stored and never leave this page.')}
<section class="cy-lab" aria-labelledby="phish-heading">
  <h2 id="phish-heading">1. Phishing identification</h2>
  <p class="cy-lede">Read each message and decide. The feedback names the signal that matters, not just the verdict.</p>
  <div id="phish"></div>
</section>
<section class="cy-lab" aria-labelledby="pw-heading">
  <h2 id="pw-heading">2. Password strength</h2>
  <p class="cy-lede">Estimates are computed in your browser from length and patterns. Nothing is sent anywhere and the value is not saved.</p>
  <label for="pw">Type a password or passphrase to test</label>
  <input type="text" id="pw" autocomplete="off" spellcheck="false" aria-describedby="pw-help">
  <p class="cy-note" id="pw-help">Use a made-up example, not your real password.</p>
  <div class="pw-meter" aria-hidden="true"><span id="pw-bar"></span></div>
  <p id="pw-out" class="cy-feedback" role="status"></p>
  <ul id="pw-tips" class="cy-shelf"></ul>
  <button type="button" id="pw-gen" class="cy-btn">Suggest a passphrase</button>
  <p id="pw-suggest" class="cy-out" hidden></p>
</section>
<section class="cy-lab" aria-labelledby="deep-heading">
  <h2 id="deep-heading">3. Deepfake awareness</h2>
  <p class="cy-lede">A video call, a voicemail and a message. Choose the step that actually verifies identity.</p>
  <div id="deep"></div>
</section>
<section class="cy-lab" aria-labelledby="class-heading">
  <h2 id="class-heading">4. Data classification</h2>
  <p class="cy-lede">Label each item, then check the handling rule that follows from the label.</p>
  <div id="classify"></div>
</section>
<section class="cy-section">
  <h2>Keep going</h2>
  <ul class="cy-grid">
    <li><a class="cy-card" href="/ai-cybersecurity/level-1/#phishing-social-engineering"><strong>Phishing lesson</strong><span>Why urgency is the signal.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/level-7/#data-classification"><strong>Classification lesson</strong><span>Labels that change behaviour.</span></a></li>
    <li><a class="cy-card" href="/ai-cybersecurity/lab/prompt-injection/"><strong>Injection lab</strong><span>Attack an assistant safely.</span></a></li>
  </ul>
</section>"""
    write("practice/index.html", page(path, "Practice: phishing, passwords, deepfakes, classification | Cybersecurity Academy",
                                     "Four short exercises with reasons: identify phishing, test password strength locally, verify identity against deepfakes and label data.",
                                     main, active="/ai-cybersecurity/", jsonld=ld("Cybersecurity practice exercises", "Four short defensive exercises with feedback.", path),
                                     scripts=["/ai-cybersecurity/practice/practice.js"]))


if __name__ == "__main__":
    soc(); network(); agent(); practice()

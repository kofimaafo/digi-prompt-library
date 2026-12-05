/* MCP configuration builder. Deterministic, client side. */
(() => {
  'use strict';
  const form = document.querySelector('[data-mcp-form]');
  const out = document.querySelector('[data-mcp-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };

  function block(title, text) {
    const wrap = el('div');
    wrap.append(el('h4', null, title));
    const pre = el('pre'); pre.textContent = text; pre.tabIndex = 0;
    wrap.append(pre);
    return wrap;
  }

  function render() {
    const name = (form.name.value || 'my-server').trim().replace(/[^a-zA-Z0-9_-]/g, '-').toLowerCase();
    const transport = form.transport.value;
    const command = form.command.value.trim();
    const args = form.args.value.split(',').map(s => s.trim()).filter(Boolean);
    const url = form.url.value.trim();
    const tool = (form.tool.value || 'search_documents').trim().replace(/[^a-zA-Z0-9_]/g, '_');
    const envNames = form.env.value.split(',').map(s => s.trim()).filter(Boolean);

    const env = {};
    for (const k of envNames) env[k] = '<set in your shell or secret store>';

    let config;
    if (transport === 'stdio') {
      config = { mcpServers: { [name]: { command: command || 'npx', args, ...(envNames.length ? { env } : {}) } } };
    } else {
      config = { mcpServers: { [name]: { url: url || 'https://example.com/mcp', headers: { Authorization: 'Bearer <token>' } } } };
    }
    const toolSchema = {
      name: tool,
      description: 'Describe in one sentence what this tool does, when to use it and what it returns.',
      inputSchema: {
        type: 'object',
        properties: {
          query: { type: 'string', description: 'What to look for' },
          limit: { type: 'integer', minimum: 1, maximum: 20, default: 5 }
        },
        required: ['query'],
        additionalProperties: false
      }
    };
    const checklist = [
      'Start read-only. Add write tools only after the read path is trusted.',
      'Keep secrets in environment variables or a secret store, never in the config file.',
      'Use absolute paths for local servers and pin the package version.',
      'Send logs to stderr. stdout is the protocol channel for stdio servers.',
      'Describe each tool narrowly: one action, clear arguments, a refusal message.',
      'Require human approval for any tool that moves money, sends messages or changes records.',
      'Log calls, arguments, results and approvers, with secrets redacted.',
      'Test with the official inspector before connecting a business system.'
    ];
    const ul = el('ul');
    checklist.forEach(t => ul.append(el('li', null, t)));

    out.replaceChildren(
      el('h4', null, transport === 'stdio' ? 'Local server configuration' : 'Remote server configuration'),
      block('Client configuration (JSON)', JSON.stringify(config, null, 2)),
      block('Tool definition', JSON.stringify(toolSchema, null, 2)),
      block('Test the server directly', transport === 'stdio'
        ? 'npx -y @modelcontextprotocol/inspector\n# then enter the command and arguments above'
        : 'curl -s ' + (url || 'https://example.com/mcp') + ' \\\n  -H "Authorization: Bearer $TOKEN" \\\n  -H "Content-Type: application/json" \\\n  -d \'{"jsonrpc":"2.0","id":1,"method":"tools/list"}\''),
      el('h4', null, 'Security checklist'),
      ul
    );
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

// Official links derived from the Academy tools source register. See README.
export const platforms = {
  "ChatGPT": {
    "url": "https://help.openai.com/en/articles/9260256-chatgpt-capabilities-overview",
    "recipe": "Work conversationally: ask about missing context and return reviewable file-by-file suggestions. Do not assume access to files or tools."
  },
  "OpenAI Codex": {
    "url": "https://developers.openai.com/codex/quickstart",
    "recipe": "Inspect the local file list first. Propose a small diff and run only approved local tests.",
    "guide": "/vibe-coding/tools/codex/"
  },
  "Claude Code": {
    "url": "https://code.claude.com/docs/en/quickstart",
    "recipe": "Start with a read-only review of the practice directory. Ask before editing any file.",
    "guide": "/vibe-coding/tools/claude-code/"
  },
  "Google AI Studio": {
    "url": "https://ai.google.dev/gemini-api/docs/aistudio-build-mode",
    "recipe": "Prepare a Build mode brief for a preview with synthetic data; defer live integrations.",
    "guide": "/vibe-coding/tools/google-ai-studio/"
  },
  "Google Antigravity": {
    "url": "https://antigravity.google/docs/getting-started",
    "recipe": "Break the work into reviewed stages; list permissions before each stage.",
    "guide": "/vibe-coding/tools/google-antigravity/"
  },
  "Gemini CLI": {
    "url": "https://raw.githubusercontent.com/google-gemini/gemini-cli/main/README.md",
    "recipe": "Confirm access and the current CLI before suggesting commands. Offer a text-only handoff.",
    "guide": "/vibe-coding/tools/gemini-cli/"
  },
  "Cursor": {
    "url": "https://cursor.com/docs",
    "recipe": "Confirm the current editor and agent controls in the guide. Scope edits to the named files.",
    "guide": "/vibe-coding/tools/cursor/"
  },
  "Windsurf": {
    "url": "https://docs.windsurf.com/windsurf/getting-started",
    "recipe": "Check the current desktop guide; plan a local-only change, not a cloud task.",
    "guide": "/vibe-coding/tools/windsurf/"
  },
  "Replit": {
    "url": "https://docs.replit.com/replitai/agent",
    "recipe": "Request an editor plan first, then a preview. Do not publish or provision resources.",
    "guide": "/vibe-coding/tools/replit/"
  },
  "Lovable": {
    "url": "https://docs.lovable.dev/introduction/getting-started",
    "recipe": "Describe one complete customer journey in conversational language before requesting a revision.",
    "guide": "/vibe-coding/tools/lovable/"
  },
  "Bolt.new": {
    "url": "https://support.bolt.new/building/quickstart",
    "recipe": "Ask for a preview of one screen; make one observable revision at a time.",
    "guide": "/vibe-coding/tools/bolt-new/"
  },
  "Vercel v0": {
    "url": "https://v0.dev/docs",
    "recipe": "Specify component states and responsive breakpoints. Review the dashboard preview before adding services.",
    "guide": "/vibe-coding/tools/v0/"
  },
  "GitHub Copilot": {
    "url": "https://docs.github.com/en/copilot/get-started/quickstart",
    "recipe": "Ask a repository question first. Cite supplied paths and provide a patch for review.",
    "guide": "/vibe-coding/tools/github-copilot/"
  },
  "Cline": {
    "url": "https://docs.cline.bot/getting-started/your-first-project",
    "recipe": "Use Plan before Act. Identify the approval point and a checkpoint for rollback.",
    "guide": "/vibe-coding/tools/cline/"
  },
  "Roo Code": {
    "url": "https://raw.githubusercontent.com/RooCodeInc/Roo-Code/main/README.md",
    "recipe": "Migration only: translate the brief into portable requirements for a maintained editor. Do not install or invoke Roo Code.",
    "guide": "/vibe-coding/tools/roo-code/"
  },
  "Kilo Code": {
    "url": "https://kilo.ai/docs",
    "recipe": "Separate diagnosis and implementation into reviewed tasks; confirm the selected mode.",
    "guide": "/vibe-coding/tools/kilo-code/"
  },
  "OpenCode": {
    "url": "https://opencode.ai/docs/",
    "recipe": "Confirm the chosen provider and project folder; ask before adding dependencies.",
    "guide": "/vibe-coding/tools/opencode/"
  },
  "DeepSeek Harness": {
    "url": "https://api-docs.deepseek.com/",
    "recipe": "Return text specifications and local test cases. No harness access, hosting or execution is assumed.",
    "guide": "/vibe-coding/tools/deepseek/"
  },
  "Abacus AI DeepAgent": {
    "url": "https://abacus.ai/help/deepagent",
    "recipe": "Request a synthetic-data app preview. Review data boundaries before enabling integrations.",
    "guide": "/vibe-coding/tools/abacus-deepagent/"
  }
};
export const types='Business website|E-commerce platform|Mobile application|SaaS platform|AI chatbot|AI agent|Educational platform|Management dashboard|Financial application|Agricultural application|Healthcare application|Customer management system|Custom application'.split('|');
export const features='User registration|Authentication|Role-based permissions|Database|Admin dashboard|Search|Notifications|File uploads|Payment processing|Mobile Money|AI integration|Chat functionality|Reporting|Analytics|Appointment booking|Multilingual support|API integration|Offline functionality|Voice interaction|Location services'.split('|');
export const design={style:'Modern minimalist|Corporate professional|Premium luxury|Material Design|Dashboard|Glassmorphism|Mobile-first|Educational|FinTech|Custom design',typography:'System sans|Georgia serif|Monospace',navigation:'Top bar|Sidebar|Bottom tabs',layout:'Single column|Card grid|List and detail',theme:'Light|Dark',buttons:'Solid|Outline',radius:'Square|Soft|Pill'};
export const technologies={frontend:['HTML, CSS and JavaScript','React','Next.js','Vue','Angular'],backend:['None (frontend prototype)','Node.js','Python','FastAPI','Django','PHP'],database:['None (sample data)','Supabase','Firebase','PostgreSQL','MySQL','SQLite','MongoDB'],host:['Vercel','Netlify','Cloudflare','Render','GitHub Pages','Self-hosted server']};
export const focuses={'Master Build':'Plan one complete, testable user journey, then implement its smallest useful slice.','Frontend Development':'Deliver screen structure, event handlers and empty, loading and failure states.','Backend Development':'Specify trusted service boundaries, validation and failure handling. If no backend is selected, propose options without connecting one.','Database Development':'Define entities, relationships, constraints, retention and a reversible migration.','UI Design':'Deliver a responsive screen map, component states, type hierarchy and keyboard order.','API Integration':'Specify contracts, error shapes, timeouts and a mock adapter before connecting a service.','Security Audit':'Review supplied source and design only. Cite evidence for safeguards, gaps and defensive corrections.','Debugging':'Contrast observed and expected behaviour, isolate an ordinary functional defect and propose a regression test.','Testing':'Build a traceable test matrix with fixtures, expected outcomes and honest skipped checks.','Deployment':'Prepare a release and rollback runbook; do not publish.','Application Enhancement':'Identify one reversible improvement, its user value and a regression check.','Autonomous Development Loop':'Use only the bounded local development loop below. Return an iteration log and request review.'};

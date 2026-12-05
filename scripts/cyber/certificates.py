"""Certificate tracks. Eligibility is computed from local progress and assessment scores."""

TRACKS = [
    dict(id="foundations", title="AI Cybersecurity Foundations", level="level-1", lessons=12,
         assessment="personal", statement="completed the Level 1 foundations lessons and the personal readiness assessment."),
    dict(id="appsec", title="AI Application Security", level="level-4", lessons=15,
         assessment="ai-app", statement="completed the LLM security level, including injection, output handling and agency, and the AI application security assessment."),
    dict(id="agents", title="AI Agent and MCP Security", level="level-5", lessons=16,
         assessment="ai-agent", statement="completed the agent and MCP security level and the AI agent security assessment."),
    dict(id="operations", title="AI Cybersecurity Operations", level="level-6", lessons=16,
         assessment="org", statement="completed the security operations level and the organisational readiness assessment."),
    dict(id="governance", title="AI Security Governance", level="level-7", lessons=15,
         assessment="governance", statement="completed the governance level and the AI governance maturity assessment."),
]
ASSESSMENT_NAMES = {
    "personal": "Personal cybersecurity readiness", "org": "Organisational cybersecurity readiness",
    "ai-app": "AI application security", "ai-agent": "AI agent security", "governance": "AI governance maturity",
}

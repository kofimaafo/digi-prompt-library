"""Prompt batch five: 20 entries, library total 175."""

P5 = [
    ("First-line support triage", "Local AI", "Classify these messages into urgent, routine and out of scope, and give the reason in one line each: {MESSAGES}", "MESSAGES"),
    ("Local AI acceptance test", "Local AI", "Write ten acceptance tests for a local assistant serving {TEAM}, each with a pass condition a reviewer can check.", "TEAM"),
    ("Hardware refresh plan", "Local AI", "Plan a three-year hardware refresh for {UNITS} local AI workstations, with costs and the trigger for buying earlier.", "UNITS"),
    ("Text overlay layout", "Visual", "Describe a {RATIO} layout for a poster about {TOPIC} with a headline zone, an image zone and a logo zone.", "RATIO, TOPIC"),
    ("Image review checklist", "Visual", "Write a six-point checklist for reviewing a generated image before it goes to a client in {SECTOR}.", "SECTOR"),
    ("Storyboard from audio", "Visual", "Turn this 20-second voiceover into a four-frame storyboard with shot, action and on-screen text: {VO}", "VO"),
    ("Lip-sync risk", "Visual", "Explain the risks of generating a talking head for {USE_CASE} and the checks before publishing.", "USE_CASE"),
    ("Session prep sheet", "Audio", "Write a one-page prep sheet for recording {GUEST}: questions, timings, consent and backup plan.", "GUEST"),
    ("Transcript to article", "Audio", "Turn this interview transcript into a 500-word article in the speaker's voice, quoting accurately: {TRANSCRIPT}", "TRANSCRIPT"),
    ("Audio delivery spec", "Audio", "List the delivery settings for {PLATFORM}: format, sample rate, loudness, naming and file size.", "PLATFORM"),
    ("Field day plan", "Agribusiness", "Plan a field day for {CROP} farmers: demonstrations, materials, invitations and follow-up.", "CROP"),
    ("Season risk list", "Agribusiness", "List the five biggest risks for {CROP} this season and one cheap mitigation for each.", "CROP"),
    ("Agent float shortfall", "Banking", "Write the steps an agent follows when float runs out during {EVENT}, including what to tell customers.", "EVENT"),
    ("Product terms summary", "Banking", "Summarise these product terms for a customer in 150 words, keeping fees and limits exact: {TERMS}", "TERMS"),
    ("Import file checklist", "Supply chain", "List the documents to assemble before a {GOODS} shipment leaves {ORIGIN}, with the owner of each.", "GOODS, ORIGIN"),
    ("Warehouse layout", "Supply chain", "Suggest a layout for a {SQM} square metre warehouse storing {GOODS}, with picking flow and safety notes.", "SQM, GOODS"),
    ("Source diversity check", "Journalism", "Review this draft for reliance on a single source and list the additional voices needed: {DRAFT}", "DRAFT"),
    ("Broadcast intro", "Journalism", "Write a 20-second broadcast intro for a story about {STORY}, accurate and without hype.", "STORY"),
    ("Investment memo", "Executive", "Write a one-page investment memo for {PROJECT}: problem, option, cost, return, risk and recommendation.", "PROJECT"),
    ("Change communication", "Executive", "Write the staff message announcing {CHANGE}, covering what changes, when, and what support is available.", "CHANGE"),
]

for t, c, p, v in P5:
    assert t and c and p

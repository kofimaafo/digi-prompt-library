"""Prompt batch three: 30 entries, library total 131."""

P3 = [
    ("Inference budget", "Local AI", "Given {REQUESTS} requests a day and {TOKENS} tokens each, size a local server and say where it saturates first.", "REQUESTS, TOKENS"),
    ("Access review", "Local AI", "Write a quarterly access review for a local AI service serving {GROUPS}: who should keep access and what evidence to record.", "GROUPS"),
    ("Vector index backup", "Local AI", "List what to back up for a local RAG service beyond model files, and how to verify the restore.", ""),
    ("Latency budget", "Local AI", "Break a {SECONDS}-second response target into retrieval, inference and review time, and say what to cut first.", "SECONDS"),
    ("Model update policy", "Local AI", "Write a policy for updating local models: who tests, what evidence is kept and when a rollback happens.", ""),
    ("Lighting reference", "Visual", "Describe three lighting setups for {SUBJECT} that suit a documentary look, with direction, hardness and colour temperature.", "SUBJECT"),
    ("Text in images", "Visual", "Write a prompt for an image that must display the words {TEXT} legibly, and explain what to do when it fails.", "TEXT"),
    ("Colour palette brief", "Visual", "Write a prompt that carries the palette {PALETTE} through a scene of {SUBJECT} without looking filtered.", "PALETTE, SUBJECT"),
    ("Aspect reframe", "Visual", "This prompt produced a landscape image: {PROMPT}. Rewrite it for a vertical {RATIO} frame without losing the subject.", "PROMPT, RATIO"),
    ("Stock versus generated", "Visual", "Compare using a stock photograph and a generated image for {USE_CASE}: cost, rights, speed and risk.", "USE_CASE"),
    ("Model release note", "Visual", "Write a model release note for a synthetic person used in {CAMPAIGN}, stating clearly that no real person is depicted.", "CAMPAIGN"),
    ("Shot continuity list", "Visual", "List the continuity items to check between shots of {SCENE}: wardrobe, props, light, time of day and signage.", "SCENE"),
    ("Loudness check", "Audio", "Explain how to check the integrated loudness of this file for {PLATFORM} and what to change if it is outside the target: {FILE}", "PLATFORM, FILE"),
    ("Noise floor test", "Audio", "Describe how to measure the noise floor of a room and decide whether to record or move.", ""),
    ("Diarisation review", "Audio", "List the checks before publishing a transcript with speakers labelled by a tool: {TRANSCRIPT}", "TRANSCRIPT"),
    ("Accent handling", "Audio", "Write guidance for improving recognition of {ACCENT} English without altering the speaker's voice in the deliverable.", "ACCENT"),
    ("Dubbing timing", "Audio", "This translated line runs {SECONDS} seconds longer than the original. Suggest three ways to fit it without losing meaning: {LINE}", "SECONDS, LINE"),
    ("Subtitle accessibility", "Audio", "List what a caption must include beyond speech for {CONTENT}: sounds, music and speaker labels.", "CONTENT"),
    ("Voice licence review", "Audio", "List the licence questions to ask before using a synthetic voice commercially for {USE}.", "USE"),
    ("Radio schedule", "Audio", "Plan a week of radio spots for {CAMPAIGN}: days, times, lengths and one message per spot.", "CAMPAIGN"),
    ("Farm credit question set", "Agribusiness", "Write the questions a loan officer should ask a {CROP} farmer before lending, and what each answer proves.", "CROP"),
    ("Input timing plan", "Agribusiness", "Build a timing plan for applying {INPUT} to {CROP} across the season, with the sign that triggers each application.", "INPUT, CROP"),
    ("Market day plan", "Agribusiness", "Plan a selling day for {PRODUCT}: quantities, price floor, buyer order and what to do with unsold stock.", "PRODUCT"),
    ("Moisture and storage", "Agribusiness", "Explain the relationship between moisture, storage and loss for {CROP}, and the checks a farmer can run without a meter.", "CROP"),
    ("Mobile money float plan", "Banking", "Build a weekly float plan for an agent with {CUSTOMERS} customers and market day on {DAY}.", "CUSTOMERS, DAY"),
    ("Agent fraud script", "Banking", "Write a script for a mobile money agent to question an unusual transfer politely, with three escalation options.", ""),
    ("Loan restructure note", "Banking", "Write the note for a restructure request on {LOAN}: reasons, evidence, options and the recommendation.", "LOAN"),
    ("Complaint trend brief", "Banking", "Summarise this quarter's complaints into three trends and one process change with a measure: {DATA}", "DATA"),
    ("Editorial standards line", "Journalism", "Write a one-line standards note for an article that used AI for transcription, in language a reader understands.", ""),
    ("Executive dashboard fields", "Executive", "List the ten fields a quarterly AI dashboard should show a board, with the source of each number.", ""),
]

for t, c, p, v in P3:
    assert t and c and p

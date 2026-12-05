"""Prompt batch six: 16 entries, library total 191."""

P6 = [
    ("Model comparison brief", "Local AI", "Compare {MODEL_A} and {MODEL_B} for {USE}: quality, licence, hardware, languages and support, in a table with a recommendation.", "MODEL_A, MODEL_B, USE"),
    ("Quota policy", "Local AI", "Write a usage quota policy for a local assistant serving {USERS} staff, with limits, exceptions and who approves them.", "USERS"),
    ("Extraction accuracy test", "Local AI", "Design a test for extracting fields from {DOC_TYPE}, with twenty example values and a pass threshold.", "DOC_TYPE"),
    ("Moodboard brief", "Visual", "Describe a six-image moodboard for {BRAND} covering light, texture, palette and composition, with a prompt per image.", "BRAND"),
    ("Scene continuity sheet", "Visual", "Write a continuity sheet for a three-scene story set in {PLACE}: time of day, wardrobe, props and light direction.", "PLACE"),
    ("Reels hook", "Visual", "Write five opening frames for a {DURATION}-second vertical video about {TOPIC}, each with on-screen text.", "DURATION, TOPIC"),
    ("Session log", "Audio", "Design a session log for a podcast recording day: files, takes, guests, consent and backup location.", ""),
    ("Voice brief", "Audio", "Write a voice brief for {NARRATION} covering age, tone, pace, accent and pronunciation of {TERMS}.", "NARRATION, TERMS"),
    ("Subtitle burn-in decision", "Audio", "Decide whether to burn subtitles into {VIDEO} for {PLATFORM}, weighing accessibility, editability, translation and file size.", "VIDEO, PLATFORM"),
    ("Storage contract", "Agribusiness", "Draft a simple storage agreement for {QUANTITY} of {CROP} with moisture terms, loss sharing and payment.", "QUANTITY, CROP"),
    ("Group savings prompt", "Agribusiness", "Explain how a savings group of {SIZE} farmers should record contributions and loans, with a one-page template.", "SIZE"),
    ("Customer vulnerability note", "Banking", "Write the note a collections officer records when a customer reports hardship, covering facts, options and consent.", ""),
    ("Reconciliation checklist", "Banking", "List the daily reconciliation checks for {PRODUCT} and what to do when a difference is unexplained.", "PRODUCT"),
    ("Freight claim", "Supply chain", "Write a claim letter for damaged {GOODS} on {SHIPMENT}, with the evidence list and a requested remedy.", "GOODS, SHIPMENT"),
    ("Editorial note", "Journalism", "Write an editor's note explaining a change to a published story, without blaming staff.", ""),
    ("Portfolio review", "Executive", "Review this AI portfolio for overlap, cost and risk, and recommend what to stop: {PORTFOLIO}", "PORTFOLIO"),
]

for t, c, p, v in P6:
    assert t and c and p

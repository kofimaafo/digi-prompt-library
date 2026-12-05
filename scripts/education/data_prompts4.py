"""Prompt batch four: 24 entries, library total 155."""

P4 = [
    ("VRAM headroom test", "Local AI", "Given {MODEL} at {QUANT} and {CONTEXT}k context, estimate memory use and say how many concurrent users fit in {VRAM} GB.", "MODEL, QUANT, CONTEXT, VRAM"),
    ("Model retirement", "Local AI", "Write the steps to retire {MODEL} from production: migration, rollback, records and who signs off.", "MODEL"),
    ("Prompt injection test set", "Local AI", "Write eight injection attempts against a local assistant that reads documents, and the expected refusal for each.", ""),
    ("Offline licence note", "Local AI", "Draft a plain-language note for staff explaining what the model licence allows at {ORG}, and what it forbids.", "ORG"),
    ("Backup schedule", "Local AI", "Design a backup schedule for a local assistant with {DATA} GB of index and {CONFIG} config, with restore tests.", "DATA, CONFIG"),
    ("Camera move vocabulary", "Visual", "List twelve camera moves with a one-line description of the feeling each creates, for a {DURATION}-second sequence.", "DURATION"),
    ("Scene from a sentence", "Visual", "Turn this sentence into a three-shot sequence with lens, light and duration: {SENTENCE}", "SENTENCE"),
    ("Product colour accuracy", "Visual", "Explain how to check that a generated product image matches the real colour under {LIGHT}, and what to fix in the prompt.", "LIGHT"),
    ("Alt text for charts", "Visual", "Write alt text for a chart showing {FINDING}, including the comparison and the takeaway.", "FINDING"),
    ("Brand asset set", "Visual", "Plan eight brand assets for {BRAND} that keep one palette and typeface, with the prompt pattern for each.", "BRAND"),
    ("Caption timing review", "Audio", "Check these caption timings against a reading speed of {CPS} characters per second and list the lines to split: {SRT}", "CPS, SRT"),
    ("Studio setup note", "Audio", "Write a one-page setup note for recording {CONTENT} in a small room with a single microphone.", "CONTENT"),
    ("Podcast cold open", "Audio", "Write three cold opens for an episode about {TOPIC}, each under 25 seconds when read aloud.", "TOPIC"),
    ("Newsletter audio version", "Audio", "Turn this newsletter into a four-minute audio script with signposting for listening rather than reading: {TEXT}", "TEXT"),
    ("Subtitle QC", "Audio", "List the quality checks before delivering subtitles to {CLIENT}, including sync, line breaks and speaker labels.", "CLIENT"),
    ("Dubbing glossary", "Audio", "Build a glossary of ten terms for a {SECTOR} project in {LANGUAGE}, with the agreed translation and a note on why.", "SECTOR, LANGUAGE"),
    ("Farm gate price log", "Agribusiness", "Design a weekly price log for {CROP} with buyer, grade, quantity, price and payment terms.", "CROP"),
    ("Irrigation decision", "Agribusiness", "Write the decision rule for irrigating {CROP} using {SIGNAL}, including when to skip.", "CROP, SIGNAL"),
    ("Group training agenda", "Agribusiness", "Write a 90-minute agenda for training {GROUP} on {TOPIC}, with practice and a take-away sheet.", "GROUP, TOPIC"),
    ("Agent commission check", "Banking", "Explain how to verify a mobile money agent's commission statement for a week: what to reconcile and what to escalate.", ""),
    ("Suspicious activity narrative", "Banking", "Draft a factual narrative for this alert without conclusions: {ALERT}. State what is known and what is pending.", "ALERT"),
    ("Fee disclosure test", "Banking", "Review this fee disclosure for clarity and completeness against the product terms: {TEXT}", "TEXT"),
    ("Correction policy", "Journalism", "Write a three-line corrections policy covering timing, visibility and who approves.", ""),
    ("Board question on evidence", "Executive", "Write five questions a board should ask about the evidence behind {CLAIM} in an AI business case.", "CLAIM"),
]

for t, c, p, v in P4:
    assert t and c and p

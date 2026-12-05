from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "country-packs"
CHECKED = "5 December 2026"

PACKS = [
    {
        "id": "ghana", "name": "Ghana", "icon": "map",
        "lede": "Cedis, GRA returns, the Data Protection Commission, BECE and WASSCE, and mobile money as the default payment rail.",
        "strip": [("wallet", "Ghana cedi (GHS)", "Bank of Ghana issues the currency"),
                  ("building", "GRA", "Tax authority for VAT and income tax"),
                  ("lock", "Act 843", "Data Protection Act, 2012"),
                  ("phone", "Mobile money", "The default consumer payment rail")],
        "currency": ("Ghana cedi", "GHS", "₵",
                     "Prices in course examples use cedis. Mobile money wallets hold cedis and dominate small business payments."),
        "tax": [("Standard VAT rate", "15 per cent, plus levies that apply to specific supplies"),
                ("Company income tax", "Sliding rates for smaller companies; standard rate for larger ones"),
                ("Payroll", "PAYE deducted by the employer; SSNIT contributions alongside"),
                ("Filing", "Returns through the Ghana Revenue Authority taxpayer portal")],
        "data": [("Law", "Data Protection Act, 2012 (Act 843)"),
                 ("Regulator", "Data Protection Commission"),
                 ("Registration", "Data controllers must register; renewal applies"),
                 ("Transfers", "Cross-border transfer needs a lawful basis and safeguards")],
        "education": [("Basic", "BECE at the end of junior high school"),
                      ("Senior", "WASSCE, administered by WAEC Ghana"),
                      ("Technical", "TVET certificates through the TVET service"),
                      ("Language", "English is the medium of instruction; local languages in early years")],
        "payments": [("Mobile money", "MTN MoMo, Telecel Cash, AirtelTigo Money"),
                     ("Interbank", "GhIPSS instant payment rails"),
                     ("Cards", "Domestic and international card acceptance"),
                     ("Central bank digital currency", "eCedi pilot, not general circulation")],
        "institutions": [("Ghana Revenue Authority", "https://gra.gov.gh/", "Tax registration, rates and filing"),
                         ("Bank of Ghana", "https://www.bog.gov.gh/", "Currency, payment systems and licensing"),
                         ("Data Protection Commission", "https://dpc.gov.gh/", "Registration and guidance"),
                         ("WAEC Ghana", "https://www.waecgh.org/", "BECE and WASSCE administration"),
                         ("Ghana Statistical Service", "https://statsghana.gov.gh/", "Official statistics for case examples")],
        "angles": ["Price in cedis and quote mobile money fees separately from the product price.",
                   "Use public sector examples that respect Act 843 when handling citizen data.",
                   "For school content, align practice questions to the current WAEC syllabus."],
    },
    {
        "id": "nigeria", "name": "Nigeria", "icon": "map",
        "lede": "Naira, FIRS, the Nigeria Data Protection Act 2023, WAEC, NECO and JAMB, and instant bank transfers at national scale.",
        "strip": [("wallet", "Naira (NGN)", "Central Bank of Nigeria"),
                  ("building", "FIRS", "Federal Inland Revenue Service"),
                  ("lock", "NDPA 2023", "Nigeria Data Protection Act"),
                  ("phone", "Instant transfers", "NIBSS rails and USSD")],
        "currency": ("Nigerian naira", "NGN", "₦",
                     "Examples use naira. Prices and exchange rates move; restate assumptions in any financial model."),
        "tax": [("VAT", "7.5 per cent standard rate"),
                ("Companies income tax", "Federal rate for larger companies; small company relief applies"),
                ("Payroll", "PAYE at state level, with pension contributions"),
                ("Filing", "Returns through the FIRS TaxPro Max portal")],
        "data": [("Law", "Nigeria Data Protection Act, 2023"),
                 ("Regulator", "Nigeria Data Protection Commission"),
                 ("Obligations", "Lawful basis, notices, breach reporting, data protection officers"),
                 ("Transfers", "Adequacy or safeguards for transfers outside Nigeria")],
        "education": [("Senior secondary", "WASSCE through WAEC Nigeria"),
                      ("Alternative", "NECO SSCE"),
                      ("University entry", "JAMB UTME, followed by institution screening"),
                      ("Language", "English medium; Hausa, Yoruba, Igbo and Pidgin in daily use")],
        "payments": [("Bank transfer", "NIBSS instant payment and USSD channels"),
                     ("Wallets", "Mobile money and fintech wallets"),
                     ("Identity", "BVN and NIN linkage for financial services"),
                     ("Cards", "Domestic and international schemes")],
        "institutions": [("Federal Inland Revenue Service", "https://www.firs.gov.ng/", "Tax registration and filing"),
                         ("Central Bank of Nigeria", "https://www.cbn.gov.ng/", "Currency and payment policy"),
                         ("Nigeria Data Protection Commission", "https://ndpc.gov.ng/", "Data protection regulation"),
                         ("JAMB", "https://www.jamb.gov.ng/", "University entry examinations"),
                         ("WAEC Nigeria", "https://www.waecnigeria.org/", "WASSCE administration")],
        "angles": ["Model naira costs with an explicit exchange-rate assumption.",
                   "Test language handling in Hausa, Yoruba, Igbo and Pidgin separately.",
                   "For financial content, distinguish CBN regulation from state-level practice."],
    },
    {
        "id": "kenya", "name": "Kenya", "icon": "map",
        "lede": "Shillings, KRA, the Data Protection Act 2019, KCSE, M-Pesa and an agritech sector that runs on mobile payments.",
        "strip": [("wallet", "Kenyan shilling (KES)", "Central Bank of Kenya"),
                  ("building", "KRA", "Kenya Revenue Authority"),
                  ("lock", "DPA 2019", "Office of the Data Protection Commissioner"),
                  ("phone", "M-Pesa", "Mobile money at national scale")],
        "currency": ("Kenyan shilling", "KES", "KSh",
                     "Examples use shillings. M-Pesa transaction costs are quoted separately from product prices."),
        "tax": [("VAT", "16 per cent standard rate"),
                ("Income tax", "Resident and non-resident bands; turnover tax for small businesses"),
                ("Payroll", "PAYE plus NSSF and SHIF contributions"),
                ("Filing", "Returns through the KRA iTax portal")],
        "data": [("Law", "Data Protection Act, 2019"),
                 ("Regulator", "Office of the Data Protection Commissioner"),
                 ("Obligations", "Registration for some controllers, notices, impact assessments"),
                 ("Transfers", "Adequacy or contractual safeguards for exports")],
        "education": [("Senior secondary", "KCSE through KNEC"),
                      ("Competency-based curriculum", "Continuous assessment alongside national assessments; confirm current arrangements with KNEC"),
                      ("Technical", "TVET institutions and CDACC qualifications"),
                      ("Language", "English and Kiswahili")],
        "payments": [("Mobile money", "M-Pesa, Airtel Money and T-Kash"),
                     ("Bank rails", "PesaLink and RTGS"),
                     ("Government services", "eCitizen payments"),
                     ("Cards", "Domestic and international schemes")],
        "institutions": [("Kenya Revenue Authority", "https://www.kra.go.ke/", "Tax registration and filing"),
                         ("Central Bank of Kenya", "https://www.centralbank.go.ke/", "Currency and payment systems"),
                         ("Office of the Data Protection Commissioner", "https://www.odpc.go.ke/", "Data protection"),
                         ("KNEC", "https://www.knec.ac.ke/", "Examinations and assessments"),
                         ("Safaricom", "https://www.safaricom.co.ke/", "M-Pesa documentation")],
        "angles": ["Treat M-Pesa as the primary rail in any SME workflow.",
                   "For agriculture, use county-level examples and say which county.",
                   "Check KNEC guidance before quoting assessment structures."],
    },
    {
        "id": "united-kingdom", "name": "United Kingdom", "icon": "map",
        "lede": "Pounds, HMRC, UK GDPR and the ICO, GCSE and A-levels, and Open Banking rails.",
        "strip": [("wallet", "Pound sterling (GBP)", "Bank of England"),
                  ("building", "HMRC", "Tax authority"),
                  ("lock", "UK GDPR", "With the Data Protection Act 2018"),
                  ("graduation", "GCSE and A-levels", "Regulated by Ofqual")],
        "currency": ("Pound sterling", "GBP", "£",
                     "Prices include VAT in consumer contexts; business examples usually quote excluding VAT."),
        "tax": [("VAT", "20 per cent standard rate; reduced and zero rates for specific supplies"),
                ("Corporation tax", "Rate depends on profits and reliefs"),
                ("Payroll", "PAYE, National Insurance and pension contributions"),
                ("Filing", "Making Tax Digital and HMRC online services")],
        "data": [("Law", "UK GDPR and the Data Protection Act 2018"),
                 ("Regulator", "Information Commissioner's Office"),
                 ("Obligations", "Lawful basis, records, impact assessments, breach reporting in 72 hours"),
                 ("Transfers", "UK adequacy regulations and international data transfer agreements")],
        "education": [("Secondary", "GCSEs, typically at 16"),
                      ("Advanced", "A-levels and vocational alternatives"),
                      ("Regulation", "Ofqual regulates qualifications and exams"),
                      ("Language", "English; Welsh in Wales")],
        "payments": [("Faster Payments", "Near-instant bank transfers"),
                     ("Bacs", "Direct debit and credit batches"),
                     ("Open Banking", "Account information and payment initiation"),
                     ("Cards", "Debit and credit schemes")],
        "institutions": [("HMRC", "https://www.gov.uk/government/organisations/hm-revenue-customs", "Tax guidance and filing"),
                         ("Information Commissioner's Office", "https://ico.org.uk/", "Data protection guidance"),
                         ("Ofqual", "https://www.gov.uk/government/organisations/ofqual", "Qualification regulation"),
                         ("Bank of England", "https://www.bankofengland.co.uk/", "Monetary policy and payments"),
                         ("Companies House", "https://www.gov.uk/government/organisations/companies-house", "Company records")],
        "angles": ["State whether prices include VAT; this changes the comparison.",
                   "Distinguish UK GDPR from EU GDPR when discussing transfers.",
                   "For public sector examples, note procurement and transparency duties."],
    },
    {
        "id": "united-states", "name": "United States", "icon": "map",
        "lede": "Dollars, the IRS, state-level sales tax and privacy laws, K-12 and SAT or ACT, and ACH and FedNow rails.",
        "strip": [("wallet", "US dollar (USD)", "Federal Reserve"),
                  ("building", "IRS", "Federal tax authority"),
                  ("lock", "No single federal privacy law", "State and sectoral rules apply"),
                  ("graduation", "K-12, SAT and ACT", "College Board and ACT")],
        "currency": ("US dollar", "USD", "$",
                     "There is no national VAT. Sales tax is set by states and localities and varies by address."),
        "tax": [("Sales tax", "State and local rates; no federal VAT"),
                ("Federal income tax", "Graduated brackets, plus state income tax in most states"),
                ("Payroll", "Social Security and Medicare contributions"),
                ("Filing", "Federal returns with the IRS; state returns separately")],
        "data": [("Federal", "FTC Act section 5 on unfair or deceptive practices; sectoral laws such as HIPAA and GLBA"),
                 ("States", "Comprehensive privacy laws in several states, including the CCPA and CPRA in California"),
                 ("Obligations", "Notices, opt-outs, breach reporting and vendor terms vary by state"),
                 ("Transfers", "Contractual safeguards and sectoral rules rather than one national regime")],
        "education": [("School", "K-12, governed by states and districts"),
                      ("University entry", "SAT through the College Board, or ACT"),
                      ("Community", "Two-year colleges with open admission"),
                      ("Language", "English; Spanish widely used")],
        "payments": [("ACH", "Batch bank transfers"),
                     ("FedNow", "Instant payments where the bank participates"),
                     ("Cards", "Credit and debit dominate consumer spending"),
                     ("Wallets", "Bank and fintech wallets")],
        "institutions": [("Internal Revenue Service", "https://www.irs.gov/", "Federal tax guidance"),
                         ("Federal Trade Commission", "https://www.ftc.gov/", "Consumer protection and privacy enforcement"),
                         ("California Attorney General", "https://oag.ca.gov/privacy/ccpa", "CCPA and CPRA guidance"),
                         ("College Board", "https://www.collegeboard.org/", "SAT and AP programmes"),
                         ("ACT", "https://www.act.org/", "ACT assessment")],
        "angles": ["Never quote a single national sales tax rate.",
                   "Name the state when a privacy or employment rule depends on it.",
                   "For healthcare or financial examples, say which sectoral law applies."],
    },
]


def pack_page(p):
    cur, code, sym, note = p["currency"]
    tax_rows = [(esc(a), esc(b)) for a, b in p["tax"]]
    data_rows = [(esc(a), esc(b)) for a, b in p["data"]]
    edu_rows = [(esc(a), esc(b)) for a, b in p["education"]]
    pay_rows = [(esc(a), esc(b)) for a, b in p["payments"]]
    src_rows = [(esc(n), f'<a href="{u}" rel="noopener">{esc(u.replace("https://", "").rstrip("/"))}</a>', esc(c)) for n, u, c in p["institutions"]]
    angles = "".join(f"<li>{esc(a)}</li>" for a in p["angles"])
    body = f"""
<section class="cy-section">
{strip(p["strip"])}
<p class="cy-lede">{esc(p["lede"])}</p>
</section>
<section class="cy-section" id="currency">
<p class="cy-kicker">Money</p><h2>{esc(cur)} ({code})</h2>
<p>{esc(note)}</p>
{table("What to state when you quote a price", ["Item", "Practice"],
       [("Currency", esc(cur) + f" ({code}), symbol {sym}"), ("Tax", "Say whether the price includes tax"),
        ("Fees", "Quote payment and transfer fees separately"), ("Date", "State the date and the rate used")])}
</section>
<section class="cy-section" id="tax">
<p class="cy-kicker">Tax</p><h2>Tax and filing</h2>
{table("Tax facts for case examples", ["Area", "Position"], tax_rows,
       "Rates and thresholds change. Check the authority before quoting a figure in client work.")}
</section>
<section class="cy-section" id="data">
<p class="cy-kicker">Data protection</p><h2>Data protection and privacy</h2>
{table("Data protection at a glance", ["Area", "Position"], data_rows)}
</section>
<section class="cy-section" id="education">
<p class="cy-kicker">Education</p><h2>Schools, exams and entry</h2>
{table("Education landmarks", ["Stage", "Position"], edu_rows)}
</section>
<section class="cy-section" id="payments">
<p class="cy-kicker">Payments</p><h2>How money moves</h2>
{table("Payment rails to design around", ["Rail", "Position"], pay_rows)}
</section>
<section class="cy-section" id="angles">
<p class="cy-kicker">Application</p><h2>What changes in your prompts</h2>
<ul class="edu-points">{angles}</ul>
{callout("Orientation, not advice",
         "This pack orients course examples. It is not legal, tax or financial advice. Every regulated lesson should name the jurisdiction, the effective date and the official source.", "warn")}
</section>
<section class="cy-section" id="sources">
<p class="cy-kicker">Verification</p><h2>Official sources</h2>
{table("Sources checked on " + CHECKED, ["Institution", "Source", "Used for"], src_rows,
       "Links open the institution's own site. Some official sites block automated checks; open them in a browser if a link does not respond.")}
</section>"""
    return page(
        f"AI in {p['name']}: country learning pack | DigiTransact AI",
        f"Currency, tax, data protection, education, payments and official sources for {p['name']}, written for AI course examples and localisation.",
        f"/country-packs/{p['id']}/",
        body,
        kicker="Country pack",
        h1=f"{p['name']} pack",
        lede=p["lede"],
        current="/country-packs/")


def hub():
    rows = []
    for p in PACKS:
        cur = p["currency"]
        rows.append((f'<a href="/country-packs/{p["id"]}/">{esc(p["name"])}</a>', esc(cur[1]),
                     esc(p["tax"][0][1]), esc(p["data"][0][1])))
    cards_ = [(f"/country-packs/{p['id']}/", p["icon"], "Pack", f"{p['name']} pack", p["lede"]) for p in PACKS]
    body = f"""
<section class="cy-section">
{strip([("globe", "Five packs", "Ghana, Nigeria, Kenya, the United Kingdom and the United States"),
        ("wallet", "Five currencies", "Cedis, naira, shillings, pounds and dollars"),
        ("lock", "Sources named", "Every pack lists the official institution"),
        ("refresh", "Checked " + CHECKED, "Rates and rules still change; verify before quoting")])}
<p class="cy-lede">A country pack changes the examples, not the course. Currency, tax, data protection, examinations, payment rails and institutions are separated from universal content so a learner can switch country without losing progress.</p>
{cards(cards_)}
</section>
<section class="cy-section" id="compare">
<p class="cy-kicker">Compare</p><h2>Five jurisdictions side by side</h2>
{table("First facts per pack", ["Country", "Currency", "VAT or sales tax", "Data protection law"], rows,
       "This table is a starting point, not a compliance summary.")}
</section>
<section class="cy-section" id="engine">
<p class="cy-kicker">How it works</p><h2>The pack engine</h2>
{flow(["Universal lesson", "Country layer", "Local example", "Official source", "Review date"])}
<p>Each pack holds the same fields: currency, language notes, tax examples, regulatory references, examinations, local industries, payment systems, institutions and reporting channels. Adding a country means adding data, not rebuilding pages.</p>
{callout("What a pack must never do",
         "It must not invent a rate, a law or an institution. Where a rule is uncertain, the pack says so and links to the authority.", "warn")}
</section>"""
    return page(
        "Country learning packs for AI training | DigiTransact AI",
        "Localised AI course packs for Ghana, Nigeria, Kenya, the United Kingdom and the United States, with currency, tax, data protection, education and payment facts plus official sources.",
        "/country-packs/",
        body,
        kicker="Localisation",
        h1="AI lessons that speak <em>your</em> market",
        lede="Five country packs that swap currencies, regulators, examinations and payment rails without changing the course itself.",
        current="/country-packs/")


def build():
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for p in PACKS:
        d = OUT / p["id"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(pack_page(p), encoding="utf8")
    print("country-packs", len(PACKS) + 1, "pages")


if __name__ == "__main__":
    build()

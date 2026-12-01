"""Long-form guides and the two tax calculators. Same token rules as pagegen.py ([[mills:ID]], [[tax:ID:PRICE]] ...)."""

LEGIS = ("As of this update, bills that passed the Michigan House in May 2026 would change when a sale resets a home's taxable value "
         "(HB 5872) and repeal the state transfer tax (HB 5874–5877). They were referred to a Senate committee in June 2026 and "
         "had not become law. I'll update this page if that changes.")
LEGIS_SRC = ("Michigan Municipal League, House property tax bills (May 2026)", "https://mml.org/inside208/2026/05/21/house-rushes-through-property-tax-cut-bills-without-replacement-revenue/")
CHECK = ('<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="3"/>'
         '<path d="m14 25 7 7 13-15" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def lead_form(uid, heading, blurb, topic, subject, fields, button, done):
    return f"""<div class="lead-card" id="{uid}">
  <h2>{heading}</h2>
  <p>{blurb}</p>
  <form data-lead="{topic}" data-subject="{subject}" novalidate>
    <div class="field"><label for="{uid}-name">Name</label><div class="input"><input id="{uid}-name" name="name" autocomplete="name"></div></div>
    <div class="field"><label for="{uid}-email">Email</label><div class="input"><input id="{uid}-email" name="email" type="email" autocomplete="email"></div></div>
    <div class="field"><label for="{uid}-phone">Phone (optional)</label><div class="input"><input id="{uid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div></div>
    {fields}
    <p class="lead-err" role="alert"></p>
    <button class="btn btn-green" type="submit">{button}</button>
    <p class="fine">Charlie answers these himself, usually the same day.</p>
  </form>
  <div class="lead-done" hidden tabindex="-1">{CHECK}<h3>Got it</h3><p>{done}</p><p class="note lead-preview" hidden>Preview mode: on the live site this goes straight to Charlie's inbox.</p></div>
</div>"""


ADDRESS_FIELD = '<div class="field"><label for="{u}-addr">Property address</label><div class="input"><input id="{u}-addr" name="address" autocomplete="street-address" placeholder="123 Main St, Ypsilanti"></div></div>'

GUIDES = [
# ------------------------------------------------------------------------------------------------ Property tax calculator
{
    "slug": "property-tax-calculator", "name": "Property tax calculator",
    "card": "Every 2025 Washtenaw County millage rate, and what you'll pay the year after you buy.",
    "title": "Washtenaw County Property Tax Calculator (2025 Millage Rates)",
    "description": "Estimate your property taxes after buying in Ann Arbor, Ypsilanti or any Washtenaw County city or township, with every 2025 homestead and non-homestead millage rate.",
    "kicker": "Calculator · Michigan property taxes", "h1": "Washtenaw County property tax calculator",
    "lede": "Pick the city or township and school district, enter a price, and see what you'll actually pay the year after you buy, not what the seller pays now. Every 2025 rate in the county, plus Belleville and Canton.",
    "scripts": ["taxes.js", "taxcalc.js"], "special": "taxcalc",
    "toc": [("calculator", "Calculator"), ("how", "How Michigan taxes work"), ("reset", "Why the seller's bill isn't yours"),
            ("pre", "The homestead exemption"), ("rates", "Every 2025 rate"), ("faq", "Questions")],
    "body": """<h2 id="calculator">Estimate your taxes</h2>
<div class="calc-card" id="taxcalc">
  <div class="fields">
    <div class="field"><label for="tc-price">Purchase price</label><div class="input"><span>$</span><input id="tc-price" inputmode="numeric" value="350,000"></div></div>
    <div class="field"><label for="tc-seller">Seller's current yearly bill (optional)</label><div class="input"><span>$</span><input id="tc-seller" inputmode="numeric" placeholder="from the listing"></div></div>
  </div>
  <div class="field"><label for="tc-place">City or township, and school district</label><div class="input"><select id="tc-place"></select></div>
    <span class="hint">Not sure? The listing's tax record names the city or township and the school district.</span></div>
  <div class="field"><span class="lbl">How will you use it?</span><div class="chips">
    <label><input type="radio" name="tc-use" value="pre" checked><span>My primary home</span></label>
    <label><input type="radio" name="tc-use" value="non"><span>Rental or second home</span></label>
  </div></div>
  <div class="result" aria-live="polite">
    <div class="big"><span>Estimated yearly taxes the year after you buy</span><b id="tc-year">—</b></div>
    <dl>
      <div><dt>Per month (for escrow)</dt><dd id="tc-month">—</dd></div>
      <div><dt>Millage</dt><dd id="tc-mills">—</dd></div>
      <div><dt>Estimated taxable value</dt><dd id="tc-tv">—</dd></div>
      <div><dt>As a share of the price</dt><dd id="tc-eff">—</dd></div>
    </dl>
    <p id="tc-jump"></p>
  </div>
  <p class="small">Estimate only. It assumes taxable value resets to about [[sev]]% of the price the year after a sale and uses 2025 summer and winter millage. Special assessments, drain fees and new millages aren't included.</p>
</div>

<h2 id="how">How property taxes work in Michigan</h2>
<p>Michigan taxes are figured in <b>mills</b>: one mill is $1 for every $1,000 of taxable value. Three numbers matter:</p>
<ul>
<li><b>State equalized value (SEV)</b> is half of what the assessor thinks the house is worth, based on recent sales.</li>
<li><b>Taxable value</b> is what the bill is calculated on. While you own the house, it can only rise by inflation or 5%, whichever is less. For 2026 that cap is <b>[[cpi]]%</b>.</li>
<li><b>Millage</b> is the total of every levy where the house sits: county, city or township, schools, library, community college and voter-approved extras.</li>
</ul>
<p>Most cities and townships send two bills a year, a summer bill and a winter bill. Your lender usually collects for both in your monthly escrow.</p>

<h2 id="reset">Why the seller's tax bill isn't yours</h2>
<p>This is the number that surprises buyers most. Because taxable value is capped while someone owns a house, a long-time owner's taxable value can be far below half the market value. When the house sells, the cap comes off the following year and taxable value <b>resets to the SEV</b>. Your first year is often billed at the seller's level; the year after, it jumps.</p>
<div class="callout"><p><b>Example:</b> a seller who bought years ago pays about $3,800 a year on a $350,000 house in the City of Ann Arbor. After you buy it, the taxable value resets to about $164,500 and the bill becomes about [[tax:a2-city:350000]] a year. Your lender will qualify you on the higher number, so you should budget on it too.</p></div>
<p class="small">[[legis]]</p>

<h2 id="pre">The homestead (principal residence) exemption</h2>
<p>If the house is your primary residence, file Michigan's <b>Principal Residence Exemption affidavit (Form 2368)</b> with the city or township assessor. It exempts you from up to 18 mills of school operating taxes, which is the difference between the two columns in the table below. File by <b>June 1</b> to get it on that year's summer and winter bills, or by <b>November 1</b> for the winter bill. Your title company usually hands you the form at closing. Don't skip it.</p>
<p>Living in one unit of a duplex? You can claim the exemption on the share you live in, usually half.</p>

<h2 id="rates">Every 2025 rate</h2>
<p>Total 2025 millage for every city, township and school district combination in Washtenaw County, plus Belleville, Van Buren and Canton in Wayne County. The last column is the estimated yearly tax on a $300,000 home for a primary residence, the year after a sale.</p>
[[ratetable]]""",
    "aside": lambda: lead_form("taxcheck", "Get the real numbers on a house",
        "Send me an address. I'll pull the actual tax history, the current SEV and what your bill should be after you buy, so there's no surprise in year two.",
        "Tax check", "Tax check request", ADDRESS_FIELD.format(u="taxcheck"), "Check this house", "Charlie will look up the tax record and email you the numbers."),
    "faqs": [
        ("How are property taxes calculated in Michigan?",
         "Taxable value times the total millage, divided by 1,000. Taxable value is capped at inflation or 5% a year while you own the house, then resets to the state equalized value (half of market value) the year after a sale."),
        ("Why do property taxes go up after you buy a house in Michigan?",
         "Because the cap comes off. The seller's taxable value was limited by inflation for years; after a sale it \"uncaps\" to the current state equalized value, usually the year after you close."),
        ("What is a mill?",
         "One mill is $1 of tax for every $1,000 of taxable value. At [[mills:a2-city]] mills, a house with $200,000 of taxable value pays about $10,530 a year."),
        ("Which city has the highest property tax rate in Washtenaw County?",
         "The City of Ypsilanti, at [[mills:ypsi-city]] homestead mills for 2025. The City of Ann Arbor is next at [[mills:a2-city]]."),
        ("How do I file for the homestead exemption in Michigan?",
         "File the Principal Residence Exemption affidavit, Form 2368, with your city or township assessor. File by June 1 for that year's summer and winter taxes, or by November 1 for the winter bill."),
        ("Are property taxes in Michigan changing?",
         "Bills that would change when a sale resets taxable value passed the Michigan House in May 2026 and went to a Senate committee in June. As of this update they hadn't become law."),
    ],
    "sources": [("Transnation Title, 2025 Washtenaw County millage rates", "https://transnationtitle.com/wp-content/uploads/pdfs/millage_rates/2025/WASHTENAW-2025.PDF"),
                ("Transnation Title, 2025 Wayne County millage rates", "https://transnationtitle.com/wp-content/uploads/pdfs/millage_rates/2025/WAYNE-2025.PDF"),
                ("City of Ann Arbor, mills levied for 2025", "https://www.a2gov.org/media/vsdaodpz/principal-real-property-tax-rate-mills-levied-for-2025.pdf"),
                ("City of Ypsilanti, 2026 Board of Review FAQ", "https://cityofypsilanti.com/DocumentCenter/View/5291/2026-FAQ-BOARD-OF-REVIEW-003pdf"), LEGIS_SRC],
    "related": ["michigan-transfer-tax", "first-time-home-buyer-michigan", "ypsilanti-vs-ann-arbor", "pittsfield-township"],
    "cta_title": "Found a house? Let's check its taxes.", "cta_text": "Send me the address and I'll tell you what the bill will really be after you buy, before you write an offer.", "cta_topic": "Buying",
},

# ------------------------------------------------------------------------------------------------ Transfer tax
{
    "slug": "michigan-transfer-tax", "name": "Michigan transfer tax",
    "card": "State and county transfer tax, who pays it, and the exemption most sellers miss.",
    "title": "Michigan Transfer Tax Calculator: Rates, Who Pays & Exemptions",
    "description": "Calculate Michigan's state and county real estate transfer tax ($8.60 per $1,000), see who usually pays it, and check whether your home qualifies for the principal residence exemption.",
    "kicker": "Calculator · Selling in Michigan", "h1": "Michigan transfer tax calculator",
    "lede": "Michigan charges $8.60 for every $1,000 of sale price, and sellers usually pay it. Some sellers don't owe the state's share at all. Here's how to tell if you're one of them.",
    "scripts": ["transfer.js"], "special": "transfer",
    "toc": [("calculator", "Calculator"), ("rates", "The rates"), ("who-pays", "Who pays"), ("exemption", "The exemption most sellers miss"),
            ("other", "Other exemptions"), ("faq", "Questions")],
    "body": """<h2 id="calculator">Calculate your transfer tax</h2>
<div class="calc-card" id="ttcalc">
  <div class="field"><label for="tt-price">Sale price</label><div class="input"><span>$</span><input id="tt-price" inputmode="numeric" value="350,000"></div></div>
  <div class="field"><span class="lbl">Has the home been your principal residence?</span><div class="chips">
    <label><input type="radio" name="tt-pre" value="yes" checked><span>Yes</span></label>
    <label><input type="radio" name="tt-pre" value="no"><span>No</span></label>
  </div></div>
  <div class="field"><span class="lbl">Is the SEV today at or below the SEV the year you bought it?</span><div class="chips">
    <label><input type="radio" name="tt-sev" value="no" checked><span>No, it's higher</span></label>
    <label><input type="radio" name="tt-sev" value="yes"><span>Yes, same or lower</span></label>
    <label><input type="radio" name="tt-sev" value="unsure"><span>Not sure</span></label>
  </div><span class="hint">SEV is on your tax bill and your city or township's online assessing records.</span></div>
  <div class="result" aria-live="polite">
    <div class="big"><span>Transfer tax at closing</span><b id="tt-total">—</b></div>
    <dl>
      <div><dt>State ($3.75 per $500)</dt><dd id="tt-state">—</dd></div>
      <div><dt>County ($0.55 per $500)</dt><dd id="tt-county">—</dd></div>
    </dl>
    <p id="tt-note"></p>
  </div>
</div>

<h2 id="rates">The rates</h2>
<p>Michigan has two transfer taxes on a sale, and both are charged per $500 of price, rounded up:</p>
<ul>
<li><b>State real estate transfer tax:</b> $3.75 per $500, or $7.50 per $1,000.</li>
<li><b>County transfer tax (revenue stamps):</b> $0.55 per $500, or $1.10 per $1,000.</li>
</ul>
<p>Together that's <b>$8.60 per $1,000</b>, or $3,010 on a $350,000 sale. Neither Ann Arbor nor Ypsilanti adds a city transfer tax of its own.</p>
[[tttable]]
<p class="small">[[legis]]</p>

<h2 id="who-pays">Who pays the transfer tax in Michigan?</h2>
<p>By custom, <b>the seller</b>. It comes out of the seller's proceeds at closing along with the owner's title policy and commissions. Like almost everything in a purchase agreement, it's negotiable, but a buyer offering to pay it is rare. See your full picture in the <a href="sell.html">seller net sheet</a>.</p>

<h2 id="exemption">The exemption most sellers miss</h2>
<p>You don't owe the <b>state</b> portion if all three of these are true:</p>
<ol>
<li>The home was your principal residence.</li>
<li>Its state equalized value (SEV) when you sell is the same as or lower than its SEV when you bought it.</li>
<li>It's an arm's-length sale at market value.</li>
</ol>
<p>That second test is why this matters mostly to people who bought near a market peak, or who are selling a home that hasn't gained value on paper. The county portion still applies. If the state tax was collected at closing anyway, you can apply for a refund with <b>Michigan Treasury Form 2796</b>.</p>
<div class="callout"><p><b>Ask before you list.</b> I check the SEV history on every listing I take. It takes five minutes and occasionally saves a seller a few thousand dollars.</p></div>

<h2 id="other">Other common exemptions</h2>
<p>The state also exempts several kinds of transfers, including sales under $100, transfers between spouses, and certain transfers to children or grandchildren. Land contracts, estates and divorces have their own rules. Your title company and attorney will confirm which, if any, apply to you.</p>""",
    "aside": lambda: lead_form("netsheet", "Get a net sheet for your house",
        "Tell me the address. I'll send a value range from recent sales and a net sheet with transfer tax, title costs and your payoff, so you know what you'd walk away with.",
        "Seller net sheet", "Seller net sheet request", ADDRESS_FIELD.format(u="netsheet"), "Send me my numbers", "Charlie will pull the comps and email your net sheet."),
    "faqs": [
        ("How much is the transfer tax in Michigan?",
         "$8.60 per $1,000 of sale price: $7.50 for the state and $1.10 for the county, charged per $500 and rounded up. On a $300,000 sale that's $2,580."),
        ("Who pays transfer tax in Michigan, the buyer or the seller?",
         "By custom the seller pays both the state and county transfer taxes at closing, though the purchase agreement can say otherwise."),
        ("Is there a transfer tax exemption for a principal residence in Michigan?",
         "Yes, for the state portion. If the home was your principal residence, its SEV at sale is at or below its SEV when you bought it, and it sells at market value, the state transfer tax doesn't apply. The county tax still does. If it was paid at closing, file Treasury Form 2796 for a refund."),
        ("Do Ann Arbor or Ypsilanti charge a city transfer tax?",
         "No. Sales in Ann Arbor and Ypsilanti pay the Michigan state transfer tax and the county transfer tax, and nothing more at the city level."),
        ("Is Michigan getting rid of the transfer tax?",
         "Bills to repeal the state transfer tax passed the Michigan House in May 2026 and were sent to a Senate committee in June. As of this update they hadn't become law."),
    ],
    "sources": [("Michigan Treasury, state transfer tax refunds", "https://www.michigan.gov/treasury/reference/taxpayer-notices/michigan-state-real-estate-transfer-tax-refunds-for-transfers-from-june-24-2011-to-present"),
                ("Michigan Legislature, State Real Estate Transfer Tax Act (MCL Act 330 of 1993)", "https://legislature.mi.gov/documents/mcl/pdf/MCL-ACT-330-OF-1993.pdf"),
                ("Michigan Legislature, county transfer tax (MCL Act 134 of 1966)", "https://zeus-milenia.legislature.mi.gov/documents/mcl/pdf/MCL-ACT-134-OF-1966.pdf"), LEGIS_SRC],
    "related": ["property-tax-calculator", "ypsilanti", "ann-arbor", "rental-inspections"],
    "cta_title": "Thinking about selling?", "cta_text": "I'll give you a real value range and a net sheet, and tell you which updates are worth doing first. No obligation to list.", "cta_topic": "Selling",
},

# ------------------------------------------------------------------------------------------------ First-time buyer
{
    "slug": "first-time-home-buyer-michigan", "name": "First-time buyer programs",
    "card": "MSHDA's MI Home Loan, the $10K and $25K down payment programs, and a Washtenaw County grant.",
    "title": "First-Time Home Buyer Programs: Michigan & Washtenaw (2026)",
    "description": "Michigan first-time home buyer programs for 2026: MSHDA MI Home Loan, MI 10K DPA, the First-Generation $25,000 program, a Washtenaw County $10,000 grant, FHA, VA and 3%-down loans.",
    "kicker": "Guide · Buying your first home", "h1": "First-time buyer programs in Michigan",
    "lede": "Down payment help is real, and in Washtenaw County it can stack up to more than you'd think. Here's what's available in 2026, who qualifies, and the catches nobody puts in the ad.",
    "scripts": [], "special": None,
    "toc": [("mshda", "MSHDA MI Home Loan"), ("10k", "MI 10K DPA"), ("firstgen", "First-Generation DPA"), ("wheeler", "Washtenaw County grant"),
            ("loans", "Low-down-payment loans"), ("costs", "What you'll still need"), ("faq", "Questions")],
    "body": """<p>I'm a licensed loan originator as well as a REALTOR, so I see these programs from both sides of the desk. The short version: Michigan's state housing agency (MSHDA) runs the biggest programs, a local lender offers a true grant in Washtenaw County, and the right regular loan sometimes beats all of them. Here's how each one works.</p>

<h2 id="mshda">MSHDA MI Home Loan</h2>
<p>The <b>MI Home Loan</b> is a 30-year mortgage through MSHDA-approved lenders, and it's the doorway to the state's down payment help.</p>
<ul>
<li><b>Minimum credit score:</b> 640.</li>
<li><b>Price limit:</b> $566,355 statewide, effective after June 1, 2026.</li>
<li><b>Income limits:</b> yes, and they vary by household size and county.</li>
<li><b>First-time buyer:</b> you can't have owned a home in the last three years, except in MSHDA's "targeted areas," where repeat buyers qualify too.</li>
</ul>

<h2 id="10k">MI 10K DPA: up to $10,000 at 0%</h2>
<p>Paired with the MI Home Loan, the <b>MI 10K DPA Loan</b> gives up to $10,000 for your down payment, closing costs and prepaid items. It's an interest-free loan with <b>no monthly payment</b>. You repay it when you sell, refinance, pay off the first mortgage or stop living in the home. A homebuyer education class is required, and plenty of them are online.</p>
<p>On a $250,000 home with 3% down and normal closing costs, $10,000 can cover most of your cash to close. <a href="buy.html">See your own numbers</a> with the MSHDA box checked.</p>

<h2 id="firstgen">MSHDA First-Generation DPA: up to $25,000</h2>
<p>MSHDA's pilot <b>First-Generation Down Payment Assistance</b> offers up to $25,000 to buyers whose parents or legal guardians don't own a home either. The rules:</p>
<ul>
<li>You haven't owned a home in the last three years, and your parents or guardians don't currently own one and haven't in the last three years. People who aged out of foster care can qualify.</li>
<li>Minimum credit score of 640 and an in-person homebuyer education class from a HUD-approved counseling agency.</li>
<li>Single-family or condo, as your primary residence.</li>
<li>It can't be combined with the MI 10K DPA.</li>
</ul>
<p>It's available in all 83 counties, including Washtenaw, and it's funded with a fixed pot of money. Ask early; when it runs out, it runs out.</p>

<h2 id="wheeler">The Washtenaw County grant: up to $10,000, no repayment</h2>
<p>University Lending Group's <b>Al Wheeler Neighborly Housing Grant</b> gives up to $10,000 in down payment and closing cost help that <b>doesn't have to be repaid</b>, for buyers in Washtenaw County with incomes under 80% of the area median. It runs through that lender's mortgages, so it means using them for your loan. It's worth comparing against the MSHDA options, and I'll help you do that honestly even though it isn't my loan.</p>

<h2 id="loans">Low-down-payment loans</h2>
<ul>
<li><b>Conventional 3% down</b> (Fannie Mae HomeReady, Freddie Mac Home Possible and standard 97% loans): often the cheapest monthly payment for buyers with good credit, and mortgage insurance comes off later.</li>
<li><b>FHA, 3.5% down:</b> more flexible on credit and debt, with mortgage insurance for the life of most loans.</li>
<li><b>VA, 0% down:</b> for eligible veterans and service members, with no monthly mortgage insurance.</li>
<li><b>USDA, 0% down:</b> for eligible rural areas and incomes. Parts of Washtenaw County outside the larger towns can qualify.</li>
</ul>

<h2 id="costs">What you'll still need</h2>
<ul>
<li><b>An inspection</b>, usually $400 to $600, paid before closing.</li>
<li><b>An appraisal</b>, often $500 to $700, usually paid upfront.</li>
<li><b>Earnest money</b>, typically 1% of the price, which goes toward your cash to close.</li>
<li><b>Budget for the tax reset.</b> Your property taxes will likely rise the year after you buy. The <a href="property-tax-calculator/">tax calculator</a> shows you by how much.</li>
</ul>
<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie's take</h3>
<p><b>Don't pick the program first.</b> Pick the monthly payment you're comfortable with, then let me run every program against it. Sometimes a plain 3%-down conventional loan with seller-paid closing costs beats an assistance loan that has to be repaid later.</p>
<p><b>Where these programs fit best:</b> Ypsilanti, Ypsilanti Township, Milan and condos in Ann Arbor, where prices sit comfortably under the limits. <a href="neighborhoods/">Compare the areas</a>.</p></div>""",
    "aside": lambda: lead_form("qualify", "What do I qualify for?",
        "Tell me a little about your situation and I'll run every program against it, no credit pull to start. I'm a licensed loan originator, NMLS #2580558.",
        "First-time buyer programs", "First-time buyer question",
        """<div class="fields">
      <div class="field"><label for="qualify-hh">Household size</label><div class="input"><select id="qualify-hh" name="household"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5+</option></select></div></div>
      <div class="field"><label for="qualify-credit">Credit, roughly</label><div class="input"><select id="qualify-credit" name="credit"><option>Not sure</option><option>Under 620</option><option>620–679</option><option selected>680–739</option><option>740+</option></select></div></div>
    </div>
    <div class="field"><label for="qualify-where">Where are you looking?</label><div class="input"><input id="qualify-where" name="area" placeholder="Ypsi, Ann Arbor, not sure yet"></div></div>""",
        "Check my options", "Charlie will look over your answers and reach out with the programs that fit."),
    "faqs": [
        ("How much down payment help can I get in Michigan?",
         "MSHDA's MI 10K DPA offers up to $10,000, and its First-Generation program offers up to $25,000 to eligible buyers (the two can't be combined). In Washtenaw County, University Lending Group's Al Wheeler grant offers up to $10,000 that doesn't have to be repaid, for buyers under 80% of area median income."),
        ("What credit score do I need for a MSHDA loan?",
         "640 is the minimum for the MI Home Loan and the First-Generation program."),
        ("Do I have to be a first-time buyer for MSHDA?",
         "Generally you can't have owned a home in the past three years. In MSHDA's targeted areas, repeat buyers can qualify too."),
        ("Do I have to pay back the MI 10K DPA?",
         "Yes, but not monthly. It's a 0% loan repaid when you sell, refinance, pay off your first mortgage or stop living in the home."),
        ("What is the MSHDA price limit in 2026?",
         "$566,355 statewide for the MI Home Loan, effective after June 1, 2026."),
    ],
    "sources": [("MSHDA, MI Home Loan", "https://www.michigan.gov/mshda/homeownership/mi-home-loan"),
                ("MSHDA, MI 10K DPA Loan", "https://www.michigan.gov/mshda/homeownership/mi-10k-dpa-loan"),
                ("MSHDA, First-Generation DPA FAQs", "https://michigan.gov/mshda/pathway-to-housing/firstgendpa-faqs"),
                ("University Lending Group, Al Wheeler Neighborly Housing Grant", "https://university-lending.com/neighborly-housing-grant/"),
                ("Concentrate Media, $10,000 grants for Washtenaw homebuyers (Aug 2026)", "https://concentratemedia.com/?p=38636")],
    "related": ["property-tax-calculator", "ypsilanti", "milan", "condos"],
    "cta_title": "Ready to see what you qualify for?", "cta_text": "One call covers the house and the mortgage. No credit pull needed to talk, and you'll know your real budget when you hang up.", "cta_topic": "Mortgage",
},

# ------------------------------------------------------------------------------------------------ Rental inspections
{
    "slug": "rental-inspections", "name": "Rental inspection rules",
    "card": "Registration, inspections and rental tax rates in Ypsilanti, Ypsi Township and Ann Arbor.",
    "title": "Rental Inspection Rules: Ypsilanti, Ypsi Township & Ann Arbor",
    "description": "Rental registration and inspection rules for the City of Ypsilanti, Ypsilanti Township and Ann Arbor: certificates of compliance, inspection cycles, fees, vacant-home rules and non-homestead taxes.",
    "kicker": "Guide · Investing and property management", "h1": "Rental inspection rules, side by side",
    "lede": "Every city and township here has its own rules for renting a house, and the rental tax rate is its own surprise. What you need before a tenant moves in, from an owner who's been through the inspections.",
    "scripts": [], "special": None,
    "toc": [("ypsi", "City of Ypsilanti"), ("ypsi-twp", "Ypsilanti Township"), ("a2", "Ann Arbor"), ("taxes", "Rental tax rates"),
            ("pass", "Passing the first time"), ("faq", "Questions")],
    "body": """<p>I own and manage rentals in Ypsilanti, so I've been on the owner's side of these inspections. The rules differ by city and township, but the theme is the same: register the property, pass an inspection, get a certificate, and keep it current. Here's what each one requires.</p>

<h2 id="ypsi">City of Ypsilanti</h2>
<ul>
<li><b>Register</b> every one- and two-unit rental, multi-unit building and vacant building with the Building Department.</li>
<li><b>Certificate of Compliance</b> required before you rent, lease or let anyone occupy a unit.</li>
<li><b>Inspections every two years</b>, using the 2018 International Property Maintenance Code with the city's local changes.</li>
<li>The city publishes its <a href="https://www.cityofypsilanti.com/DocumentCenter/View/4497/Rental-Inspection-Checklist-2024" target="_blank" rel="noopener">rental inspection checklist</a>. Walk your unit with it before the inspector does.</li>
</ul>

<h2 id="ypsi-twp">Ypsilanti Township</h2>
<ul>
<li><b>Register, inspect and certify</b> single-family homes, duplexes and multi-family units before they're leased.</li>
<li><b>Recertification every two years.</b> The township can suspend or revoke a certificate if serious violations come up through complaints or police calls.</li>
<li><b>Re-inspections cost $30 a trip</b>; a missed appointment costs the full inspection fee. Rescheduling is free with four business days' notice.</li>
<li><b>Vacant homes count too.</b> Structures empty for more than 30 days, including vacant homes listed for sale, must be registered, inspected and certified.</li>
<li>When you sell, notify the township; the certificate closes with the sale.</li>
</ul>

<h2 id="a2">City of Ann Arbor</h2>
<ul>
<li><b>Certificate of Compliance</b> required for any dwelling or rooming unit you rent. It's not transferable, so a new owner must register and apply after buying.</li>
<li><b>Local agent rule:</b> owners who don't live or have an office within 25 miles must name a local agent (who doesn't need to be a real estate licensee).</li>
<li><b>Clean first inspection bonus:</b> no violations on the first inspection extends that cycle's certificate by a year.</li>
<li><b>Re-inspections</b> must be scheduled within three weeks if the inspector hasn't set one. After two failed re-inspections the property is posted as non-compliant, with a $100 posting fee, and tenants can pay rent into escrow until it's fixed.</li>
</ul>

<h2 id="taxes">Rental tax rates: the other surprise</h2>
<p>A rental doesn't get Michigan's homestead exemption, so it pays up to 18 more school mills. On a $200,000 rental, the year after you buy:</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Where</th><th>Rental mills</th><th>Yearly tax</th><th>vs. homestead</th></tr></thead><tbody>
<tr><td>City of Ypsilanti</td><td>[[nmills:ypsi-city]]</td><td>[[ntax:ypsi-city:200000]]</td><td>+[[prem:ypsi-city:200000]]</td></tr>
<tr><td>Ypsilanti Township <small>Ypsilanti schools</small></td><td>[[nmills:ypsi-twp-ycs]]</td><td>[[ntax:ypsi-twp-ycs:200000]]</td><td>+[[prem:ypsi-twp-ycs:200000]]</td></tr>
<tr><td>City of Ann Arbor</td><td>[[nmills:a2-city]]</td><td>[[ntax:a2-city:200000]]</td><td>+[[prem:a2-city:200000]]</td></tr>
<tr><td>Pittsfield Township <small>Ann Arbor schools</small></td><td>[[nmills:pitt-aaps]]</td><td>[[ntax:pitt-aaps:200000]]</td><td>+[[prem:pitt-aaps:200000]]</td></tr>
</tbody></table></div>
<p class="tbl-note">Estimates use 2025 millage and a taxable value of about [[sev]]% of the price after the sale. Put the real rental tax into the <a href="invest.html">deal analyzer</a>; it's the line most pro formas get wrong.</p>

<h2 id="pass">Passing the first time</h2>
<p>The items I see flagged most often:</p>
<ul>
<li>Smoke detectors in every bedroom and on every level, and carbon monoxide detectors where there's fuel-burning equipment.</li>
<li>Egress windows in every room used as a bedroom, including basements.</li>
<li>Handrails on stairs with four or more risers, and guards on decks and porches.</li>
<li>GFCI outlets near water, covers on every box, and no open splices.</li>
<li>Working heat, hot water, and a furnace and water heater with proper venting.</li>
<li>Peeling paint on pre-1978 houses, which brings lead-safe work rules into play.</li>
</ul>
<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie's take</h3>
<p><b>Budget for the inspection before you buy, not after.</b> When I help investors buy, we walk the house with the city's checklist during the inspection period and price the fixes into the offer.</p>
<p><b>Buying a rental that's already certified?</b> In Ypsilanti Township the certificate closes when the property sells, and in Ann Arbor it isn't transferable. Plan on a new registration either way.</p></div>""",
    "aside": lambda: lead_form("investors", "Get on my investor list",
        "Rentals that work on paper with real taxes and real rents, sent when I find them. Tell me what you're looking for.",
        "Investor list", "Investor list signup",
        """<div class="fields">
      <div class="field"><label for="investors-budget">Budget up to</label><div class="input"><select id="investors-budget" name="budget"><option>$150,000</option><option selected>$250,000</option><option>$350,000</option><option>$500,000</option><option>$750,000+</option></select></div></div>
      <div class="field"><label for="investors-type">Looking for</label><div class="input"><select id="investors-type" name="strategy"><option>Single-family rental</option><option>Duplex to house hack</option><option>2–4 units</option><option>BRRRR / fixer</option></select></div></div>
    </div>""",
        "Add me to the list", "Charlie will add you to his investor list and reach out when something fits."),
    "faqs": [
        ("Do I need a rental license in Ypsilanti?",
         "Yes. The City of Ypsilanti requires rentals to be registered and to hold a Certificate of Compliance before anyone moves in, with inspections every two years."),
        ("How often are rental inspections in Ypsilanti Township?",
         "Rentals are certified every two years. Re-inspections cost $30 per trip."),
        ("Does a vacant house for sale need to be registered in Ypsilanti Township?",
         "Yes. Homes vacant for more than 30 days, including vacant homes listed for sale, must be registered, inspected and certified."),
        ("Do I need a local agent to rent in Ann Arbor?",
         "If you don't live or have an office within 25 miles of Ann Arbor, the city requires you to name a local agent for your rental. The agent doesn't need a real estate license."),
        ("Is a rental certificate transferable when I buy a rental?",
         "In Ann Arbor, no: the new owner must register and apply. In Ypsilanti Township the certificate closes when the property sells, so plan for a new one."),
    ],
    "sources": [("City of Ypsilanti, rental inspections", "https://www.cityofypsilanti.com/168/Rental-Inspections"),
                ("Ypsilanti Township, rentals and vacant buildings", "https://files.ypsitownship.org/departments/ordinance/rentals___vacant_buildings.php"),
                ("City of Ann Arbor, property registration and inspection", "https://www.a2gov.org/building-rental-and-inspection-services/rental-housing/property-registration-and-inspection-information/")],
    "related": ["homes-near-emu", "ypsilanti", "property-tax-calculator", "ypsilanti-township"],
    "cta_title": "Send me the address. I'll run it for real.", "cta_text": "I own and manage rentals here. I'll check the rent comps, the rental tax rate and what the inspector will flag before you make an offer.", "cta_topic": "Investing",
},

# ------------------------------------------------------------------------------------------------ Ypsi vs Ann Arbor
{
    "slug": "ypsilanti-vs-ann-arbor", "name": "Ypsilanti vs. Ann Arbor",
    "card": "Prices, taxes, commutes and housing side by side, plus the city vs. township question.",
    "title": "Ypsilanti vs. Ann Arbor: Prices, Taxes & Living Compared",
    "description": "Ypsilanti vs. Ann Arbor for homebuyers: median prices, property tax rates, monthly costs, housing, transit and commutes, plus the difference between Ypsilanti city and Ypsilanti Township.",
    "kicker": "Guide · Choosing where to live", "h1": "Ypsilanti vs. Ann Arbor",
    "lede": "Eight miles apart, very different price tags. Here's how the two cities, and the townships around them, actually compare once you count taxes and the monthly payment.",
    "scripts": [], "special": "vs",
    "toc": [("numbers", "The numbers"), ("monthly", "Monthly cost"), ("living", "Living there"), ("township", "City vs. township"), ("faq", "Questions")],
    "body": """<h2 id="numbers">The numbers</h2>
[[vstable]]
<p>Ann Arbor's median is nearly twice Ypsilanti's, but Ypsilanti's tax rate is about 10 mills higher, so the gap in monthly cost is smaller than the gap in price. Ypsilanti Township sits in between on price and well below both cities on taxes.</p>

<h2 id="monthly">What it costs each month</h2>
<p>Taxes are where the comparison gets interesting. Estimated yearly taxes the year after you buy, homestead:</p>
<ul>
<li>A $300,000 house in the <b>City of Ypsilanti</b>: about <b>[[tax:ypsi-city:300000]]</b> a year.</li>
<li>The same price in <b>Ypsilanti Township</b> with Ypsilanti schools: about <b>[[tax:ypsi-twp-ycs:300000]]</b>.</li>
<li>The same price in the <b>City of Ann Arbor</b>: about <b>[[tax:a2-city:300000]]</b>.</li>
<li>The same price in <b>Pittsfield Township</b> with Ann Arbor schools: about <b>[[tax:pitt-aaps:300000]]</b>.</li>
</ul>
<p>At the same price, a house in the City of Ypsilanti costs more in taxes than one in Ann Arbor. What Ypsi gives you is a lower price for the house itself, which matters more for most budgets.</p>

<h2 id="living">Living there</h2>
<h3>Ann Arbor</h3>
<p>The region's job center, with U-M and Michigan Medicine, a larger downtown, Kerrytown, the Arb and Amtrak. More condos and more new construction at the high end. Parking is tight and costs money near campus.</p>
<h3>Ypsilanti</h3>
<p>A smaller college town around EMU with two downtowns, Depot Town and Michigan Avenue, a big historic district and older housing. About 15 minutes from Ann Arbor by car or bus and 20 from the airport. See the <a href="ypsilanti/">Ypsilanti guide</a>.</p>
<h3>What they share</h3>
<p>The Huron River and the Border-to-Border Trail connect them, TheRide runs between them all day, and neither city levies an income tax.</p>

<h2 id="township">Ypsilanti city vs. Ypsilanti Township</h2>
<p>They share a name and a mailing address and nothing else on the tax bill. The <b>City of Ypsilanti</b> is the older core around EMU and the downtowns. <b>Ypsilanti Township</b> wraps around it to the south and east, with Ford Lake, post-war ranches and newer subdivisions, four school districts and a homestead rate of [[mills:ypsi-twp-ycs]] to [[mills:ypsi-twp-wr]] mills, against [[mills:ypsi-city]] in the city. The <a href="ypsilanti-township/">township guide</a> covers it in detail.</p>
<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie's take</h3>
<p><b>If you work in Ann Arbor and your budget is under $350,000,</b> Ypsilanti, Ypsilanti Township and an Ann Arbor condo are your three real options. I'll show you all three on the same day so you can compare them in person.</p></div>""",
    "aside": lambda: lead_form("vs-alerts", "Listings in both, by email",
        "I'll set up an MLS search for Ypsilanti and Ann Arbor at your price and send new listings the day they hit.",
        "Listing alerts", "Listing alert request",
        """<input type="hidden" name="area" value="Ypsilanti and Ann Arbor">
    <div class="field"><label for="vs-alerts-max">Price up to</label><div class="input"><select id="vs-alerts-max" name="max_price"><option>$250,000</option><option selected>$350,000</option><option>$450,000</option><option>$600,000</option><option>$800,000+</option></select></div></div>""",
        "Send me listings", "Charlie will set up your search and email you to confirm it."),
    "faqs": [
        ("Is Ypsilanti cheaper than Ann Arbor?",
         "To buy, yes: the City of Ypsilanti's median sale price ([[ypsimedian]]) is about half of Ann Arbor's ([[a2median]]). Ypsilanti's property tax rate is higher, so at the same price a Ypsi home pays more tax, but most buyers come out ahead on the lower price."),
        ("How far is Ypsilanti from Ann Arbor?",
         "About eight miles, or 15 minutes by car. TheRide buses connect the two all day."),
        ("Is Ypsilanti Township the same as Ypsilanti?",
         "No. They're separate governments with different tax rates and services, though both use Ypsilanti mailing addresses."),
        ("Which has higher property taxes, Ypsilanti or Ann Arbor?",
         "The City of Ypsilanti: [[mills:ypsi-city]] homestead mills in 2025, against [[mills:a2-city]] in the City of Ann Arbor."),
    ],
    "sources": [("Redfin, Ypsilanti housing market", "https://www.redfin.com/city/21108/MI/Ypsilanti/housing-market"),
                ("Zillow, Ann Arbor home values", "https://www.zillow.com/ann-arbor-mi/home-values/"),
                ("Transnation Title, 2025 Washtenaw County millage rates", "https://transnationtitle.com/wp-content/uploads/pdfs/millage_rates/2025/WASHTENAW-2025.PDF")],
    "related": ["ypsilanti", "ann-arbor", "ypsilanti-township", "pittsfield-township"],
    "cta_title": "Can't decide between them?", "cta_text": "Spend an afternoon with me in both. You'll see the houses, the streets and the real monthly numbers side by side.", "cta_topic": "Buying",
},

# ------------------------------------------------------------------------------------------------ Condos
{
    "slug": "condos", "name": "Buying a condo",
    "card": "HOA budgets, reserves, special assessments and loan approval, before you're committed.",
    "title": "Buying a Condo in Ann Arbor or Ypsilanti: The HOA Checklist",
    "description": "What to check before buying a condo in Ann Arbor, Ypsilanti or on Ford Lake: HOA budgets and reserves, special assessments, FHA and VA approval, insurance, rental caps and Michigan's condo documents.",
    "kicker": "Guide · Condos and townhomes", "h1": "Buying a condo: the checklist",
    "lede": "Condos are the most affordable way into Ann Arbor and onto the water at Ford Lake. They're also where a weak association can cost you. What I check before a buyer is committed.",
    "scripts": [], "special": None,
    "toc": [("why", "Why condos"), ("docs", "The documents"), ("money", "The association's money"), ("loans", "Getting a loan"), ("rules", "Rules that matter"), ("faq", "Questions")],
    "body": """<h2 id="why">Why condos make sense here</h2>
<p>With Ann Arbor's median above $500,000, a condo or townhome is how many first-time buyers get an Ann Arbor address. On Ford Lake, condos are how you get water views for well under the price of a lake house. And for buyers who don't want to mow or shovel, the association handles it. The trade is that you're buying into a shared building and a shared budget, so you check the association as carefully as the unit.</p>

<h2 id="docs">The documents to get</h2>
<ul>
<li><b>Master deed and bylaws:</b> the rules, what you own, and what the association owns.</li>
<li><b>Current budget and the latest financial statement.</b></li>
<li><b>Reserve study</b>, if there is one: the plan for roofs, siding, decks, paving and other big items.</li>
<li><b>The last 12 months of board minutes:</b> where problems show up first.</li>
<li><b>Any pending or planned special assessments</b>, and any lawsuits.</li>
<li><b>The insurance certificate</b>, so you know what the master policy covers and what your own condo policy (HO-6) needs to.</li>
</ul>

<h2 id="money">The association's money</h2>
<p>Low dues look great on a listing and can be the most expensive thing about a condo. Questions I ask:</p>
<ul>
<li>How much is in reserves, and is the association adding to them every year?</li>
<li>When were the roofs, siding, windows and paving last done, and when are they due?</li>
<li>Have dues gone up steadily, or been held flat while repairs wait?</li>
<li>How many owners are behind on dues?</li>
</ul>
<div class="callout warn"><p><b>Red flag:</b> a big project in the minutes with no money in reserves. That usually means a special assessment, and the buyer of record when it's levied pays it.</p></div>

<h2 id="loans">Getting a loan</h2>
<p>Since 2021, lenders have looked much harder at condo associations, especially older buildings with deferred maintenance or major repairs underway. Before you're committed:</p>
<ul>
<li><b>Check FHA and VA approval</b> if you're using those loans. FHA keeps a public list of approved condo projects; a complex that isn't on it may not work.</li>
<li><b>Expect a condo questionnaire</b> for conventional loans. Your lender sends it to the association, and the answers can make a building ineligible.</li>
<li><b>Ask about investor ratios and commercial space,</b> which can limit financing.</li>
</ul>
<p>As a loan originator, I can usually tell you early whether a complex is likely to finance, before you spend money on an inspection.</p>

<h2 id="rules">Rules that matter</h2>
<ul>
<li><b>Rental caps and minimum lease terms,</b> if you might rent it out later.</li>
<li><b>Pet rules,</b> including limits on size, number and breed.</li>
<li><b>Parking, storage and boat slips,</b> and whether they're assigned or extra.</li>
<li><b>What you're responsible for:</b> windows, doors, decks, plumbing inside the walls.</li>
</ul>
<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie's take</h3>
<p><b>I read the minutes on every condo my buyers write on.</b> It's the single best predictor of a surprise assessment. If something's coming, we either price it in or walk away inside the contingency period.</p></div>""",
    "aside": lambda: lead_form("condo-alerts", "Condo listings, by email",
        "Tell me where and your price. I'll send new condo and townhome listings the day they hit, and flag the associations worth a closer look.",
        "Listing alerts", "Listing alert request",
        """<input type="hidden" name="type" value="Condo/townhome">
    <div class="fields">
      <div class="field"><label for="condo-alerts-area">Where</label><div class="input"><select id="condo-alerts-area" name="area"><option>Ann Arbor</option><option>Ypsilanti</option><option>Ford Lake</option><option>Pittsfield / Saline</option><option>Anywhere nearby</option></select></div></div>
      <div class="field"><label for="condo-alerts-max">Up to</label><div class="input"><select id="condo-alerts-max" name="max_price"><option>$200,000</option><option selected>$300,000</option><option>$400,000</option><option>$500,000+</option></select></div></div>
    </div>""",
        "Send me condo listings", "Charlie will set up your condo search and email you to confirm it."),
    "faqs": [
        ("What should I check before buying a condo?",
         "The master deed and bylaws, the budget and reserves, a reserve study if there is one, the last year of board minutes, any special assessments, the master insurance policy, and whether the complex is approved for your loan type."),
        ("How do I know if a condo is FHA approved?",
         "FHA publishes a searchable list of approved condominium projects. If the complex isn't on it, an FHA loan may not be possible."),
        ("Who pays a special assessment when a condo sells?",
         "It depends on when it's levied and on the purchase agreement. Ask about pending assessments in writing before your offer is firm."),
        ("Are Ford Lake condos a good investment?",
         "Some are and some aren't, and the difference is usually the association's finances and rental rules, not the view. Check the reserves, the dues history and any rental caps first."),
    ],
    "sources": [("HUD, FHA approved condominium search", "https://entp.hud.gov/idapp/html/condlook.cfm"),
                ("Wikipedia, Ford Lake", "https://en.wikipedia.org/wiki/Ford_Lake_(Michigan)")],
    "related": ["ann-arbor", "ford-lake", "first-time-home-buyer-michigan", "ypsilanti"],
    "cta_title": "Looking at a condo?", "cta_text": "Send me the listing. I'll tell you what to ask the association and whether it's likely to finance before you spend a dollar on inspections.", "cta_topic": "Buying",
},
]

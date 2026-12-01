"""Neighborhood guides: the streets and spots people ask Charlie about most.
Same fair housing rules as content_areas.py: places, houses, rules and facts, never people or school ratings."""

HDC_FACTS = ("City of Ypsilanti, Historic District fact sheet", "https://cityofypsilanti.com/DocumentCenter/View/1508/Historic-District-Fact-Sheet-")
HDC_PAGE = ("City of Ypsilanti, Historic District", "https://cityofypsilanti.com/263/Historic-District")
WIKI_YHD = ("Wikipedia, Ypsilanti Historic District", "https://en.wikipedia.org/wiki/Ypsilanti_Historic_District")
SHPO = ("MEDC / SHPO, state historic tax credit", "https://www.miplace.org/historic-preservation/programs-and-services/historic-preservation-tax-credits/state-historic-tax-credit-program/")
FEMA = ("FEMA Flood Map Service Center", "https://msc.fema.gov/portal/home")

OLD_HOUSE_LIST = """<ul>
<li><b>Sewer scope.</b> Clay tile and cast iron lines with tree roots are common in houses this age. A $200 camera inspection can save a $10,000 surprise.</li>
<li><b>Electrical.</b> Look for knob-and-tube wiring, ungrounded outlets and small 60-amp services. Some insurers won't write a policy until it's updated, so check before your inspection period ends.</li>
<li><b>Lead paint.</b> Any house built before 1978 comes with a federal lead disclosure and a ten-day window for a lead inspection if you want one.</li>
<li><b>Foundation and basement.</b> Fieldstone and block foundations, past water, and what's been done about it.</li>
<li><b>Heat.</b> Boilers and radiators are great when maintained. Ask for service records, and look for old asbestos wrap on pipes.</li>
<li><b>Roof, chimney and gutters.</b> Old chimneys often need relining or tuckpointing.</li>
</ul>"""

SPOTS = [
# ------------------------------------------------------------------------------------------------ Depot Town
{
    "slug": "depot-town", "name": "Depot Town", "parent": "ypsilanti",
    "title": "Depot Town, Ypsilanti: Homes, History & What to Know Before You Buy",
    "description": "Living in Depot Town, Ypsilanti: the 1840s railroad district on the Huron River, the houses around it, historic district rules, flood zones, taxes and what homes near Depot Town cost.",
    "kicker": "Neighborhood guide · Ypsilanti", "h1": "Depot Town, Ypsilanti",
    "lede": "Cross Street's 1800s storefronts, the Freight House, Frog Island Park and the river, with old houses on every side. What it's like to live a block or two away.",
    "card": "The 1840s railroad district on the Huron River, with old houses, parks and the Freight House.",
    "facts": [("1840s", "when the depot district grew up along the railroad"), ("2 parks", "Frog Island and Riverside, on the river"),
              ("Historic", "inside Ypsilanti's National Register district"), ("[[mills:ypsi-city]]", "homestead mills, City of Ypsilanti")],
    "intro": """<p class="lead-in">Depot Town is the commercial district that grew up in the late 1840s around Ypsilanti's railroad depot, on Cross and River streets just northeast of downtown. Today it's restaurants, bars, the Ypsilanti Food Co-op, the Freight House event space, the Ypsilanti Automotive Heritage Museum and a Saturday farmers market in season, with Frog Island and Riverside parks along the Huron River below it.</p>
<p>The houses around it are some of the oldest in the city, and almost all of them sit inside the <a href="ypsilanti-historic-district/">Ypsilanti Historic District</a>.</p>""",
    "sections": [
        {"id": "living", "toc": "What it's like", "h2": "What it's like to live here",
         "html": """<p>The draw is walking: to dinner, to the market, across the river on the trail and boardwalk between Frog Island and Riverside parks, and to downtown and EMU, both under a mile away. The <b>Border-to-Border Trail</b> runs through the parks toward Ann Arbor.</p>
<p>The flip side of a busy district is that it's busy. Warm-weather car shows, festivals and events in Depot Town draw crowds, traffic and noise on some weekends, and parking near Cross Street fills up. The rail line through Depot Town is still in use, so listen for trains when you tour at night.</p>"""},
        {"id": "homes", "toc": "The houses", "h2": "The houses",
         "html": """<p>Most homes near Depot Town were built from the mid-1800s to the early 1900s: Greek Revival, Italianate and Queen Anne houses, workers' cottages and some large Victorians that were split into apartments long ago. Lots are small and many houses have been renovated inside while the outsides stay protected by the historic district. You'll also find a few lofts above storefronts and newer townhomes nearby.</p>
<h3>Before you offer</h3>""" + OLD_HOUSE_LIST + """<p><b>Flood zones.</b> Some parcels near the river are in a mapped flood zone, which can require flood insurance with a mortgage. Check the address on <a href="https://msc.fema.gov/portal/home" target="_blank" rel="noopener">FEMA's flood map</a> before you write an offer, and get an insurance quote early.</p>"""},
        {"id": "rules", "toc": "Historic district rules", "h2": "Historic district rules",
         "html": """<p>Exterior changes in the district, from windows and siding to porches, fences and paint, go through Ypsilanti's Historic District Commission. Plan projects around its schedule and get approval before you hire anyone. The <a href="ypsilanti-historic-district/">historic district guide</a> explains the process and the 25% state tax credit that can help pay for qualifying work.</p>"""},
    ],
    "tax_rows": ["ypsi-city"], "tax_price": 300000,
    "take_html": """<p><b>Price the house and the project.</b> Depot Town houses are often priced on charm. I'll pull the comps and help you price the repairs that come with a 120-year-old house before you commit.</p>
<p><b>Investors:</b> some of the area's best rental demand is here, near campus and the bars. Every unit needs a city Certificate of Compliance, and rental taxes run [[nmills:ypsi-city]] mills. Run the numbers in the <a href="invest.html">deal analyzer</a> with the real tax rate.</p>""",
    "faqs": [
        ("Where is Depot Town in Ypsilanti?",
         "Depot Town is centered on Cross Street and River Street just northeast of downtown Ypsilanti, along the Huron River and the railroad, a few blocks from EMU."),
        ("Is Depot Town in the historic district?",
         "Yes. Depot Town is part of the core of the Ypsilanti Historic District, listed on the National Register in 1978, and exterior changes there go through the city's Historic District Commission."),
        ("Are homes near Depot Town in a flood zone?",
         "Some are. Parcels close to the Huron River can fall in a FEMA flood zone, which can mean required flood insurance with a mortgage. Check the specific address on FEMA's flood map."),
        ("What are property taxes near Depot Town?",
         "Depot Town is in the City of Ypsilanti, with a 2025 homestead rate of [[mills:ypsi-city]] mills. On a $300,000 house that's about [[tax:ypsi-city:300000]] a year once the taxes reset after a sale."),
    ],
    "sources": [WIKI_YHD, ("Homes.com, Depot Town guide", "https://www.homes.com/local-guide/ypsilanti-mi/depot-town-neighborhood"), HDC_FACTS, FEMA],
    "nearby": ["ypsilanti-historic-district", "homes-near-emu", "ypsilanti", "ford-lake"],
},

# ------------------------------------------------------------------------------------------------ Historic District
{
    "slug": "ypsilanti-historic-district", "name": "Ypsilanti Historic District", "parent": "ypsilanti",
    "title": "Ypsilanti Historic District Homes: Rules, Map & Tax Credit",
    "description": "What owning a house in the Ypsilanti Historic District means: boundaries, what the Historic District Commission reviews, how long approvals take, Michigan's 25% historic tax credit and an old-house checklist.",
    "kicker": "Neighborhood guide · Ypsilanti", "h1": "Buying in Ypsilanti's Historic District",
    "lede": "Hundreds of 1800s and early-1900s houses, a local commission that reviews exterior changes and a state tax credit that can pay a quarter of qualifying work. What to know before you buy.",
    "card": "Hundreds of 1800s and early-1900s houses, with local rules for exterior changes.",
    "facts": [("1978", "listed on the National Register (additions in 1989)"), ("~775", "contributing buildings across the core and additions"),
              ("2× a month", "Historic District Commission meetings"), ("25%", "state tax credit on qualifying rehab work")],
    "alert_heading": "Historic home listings, by email", "alert_blurb": "I'll set up an MLS search for older homes in and around the historic district and send new ones the day they're listed.",
    "intro": """<p class="lead-in">The Ypsilanti Historic District is a large one. It was designated a State Historic Site in 1973, listed on the National Register in 1978 and expanded in 1989. It covers the downtown commercial core, Depot Town and blocks of houses on both sides of the Huron River, about 400 contributing buildings in the original district and roughly 375 more in its three additions.</p>
<p>The city also regulates it locally, which is the part buyers need to understand. Here's how it works.</p>""",
    "sections": [
        {"id": "boundaries", "toc": "Where it is", "h2": "Where it is",
         "html": """<p>The original district runs roughly from Grove Street on the east to Hamilton Street on the west, and from Forest Avenue on the north to Buffalo Street on the south. Three additions extend it: northeast along Forest, Oak and Maple to Prospect Street; south along South Adams between Ferris and Catherine; and west to Summit Street between Forest and Michigan Avenue.</p>
<p>Street descriptions only get you close. The city publishes the official map on its <a href="https://cityofypsilanti.com/263/Historic-District" target="_blank" rel="noopener">Historic District page</a>, and I check every address against it before a buyer writes an offer.</p>"""},
        {"id": "houses", "toc": "The houses", "h2": "The houses",
         "html": """<p>You'll find Greek Revival, Italianate, Italian Villa, Queen Anne, Tudor Revival and bungalow and Craftsman houses, from grand homes to small cottages. The commercial core is mostly two- and three-story brick from the 1850s, rebuilt after an 1851 fire. Some of the larger houses were split into apartments over the decades.</p>"""},
        {"id": "rules", "toc": "What needs approval", "h2": "What the Historic District Commission reviews",
         "html": """<p>The city's Historic District Commission, seven members appointed by the mayor with council approval, reviews building permit applications in the district for:</p>
<ul><li>Alterations, additions and repairs to the outside of a building</li><li>Demolition and moving buildings</li><li>Fences and signs</li><li>Painting, with colors expected to complement neighboring historic buildings</li></ul>
<p>Work that doesn't change the outside, like a kitchen or a bathroom, isn't the commission's business, though it still needs regular permits. Applications are due by 4 p.m. on the first and third Tuesdays of the month, and the commission meets at 7 p.m. on the second and fourth Tuesdays. You can bring a project as a free "study item" for feedback before you apply.</p>
<div class="callout"><p><b>In practice:</b> budget a few extra weeks for exterior projects, plan for repair-in-kind over replacement on original windows and siding, and get approval before you pay a deposit to any contractor.</p></div>"""},
        {"id": "credit", "toc": "25% tax credit", "h2": "Michigan's 25% historic tax credit",
         "html": """<p>Owner-occupied homes in National Register and local historic districts can qualify for Michigan's state historic preservation tax credit, worth up to 25% of eligible rehabilitation costs. The catch is timing: the State Historic Preservation Office reviews it in three parts, and it strongly recommends getting approval before work starts. Credits are reserved first-come, first-served each year, with applications opening in January. If you're buying a house that needs a new roof, windows or porch work, ask me about it before closing so your plans line up.</p>"""},
        {"id": "checklist", "toc": "Old-house checklist", "h2": "The old-house checklist",
         "html": """<p>Every house in the district is old. These are the items I make sure buyers look at during the inspection period:</p>""" + OLD_HOUSE_LIST},
    ],
    "tax_rows": ["ypsi-city"], "tax_price": 300000,
    "take_html": """<p><b>The rules are manageable.</b> I've never seen a buyer regret a historic district house because of the commission. I've seen buyers regret not knowing about it. Know what you want to change before you buy, and price it in.</p>
<p><b>Insurance first.</b> Get a quote during your inspection period. Older wiring and roofs are what move the premium.</p>""",
    "faqs": [
        ("Do I need permission to paint my house in the Ypsilanti Historic District?",
         "Painting is on the list of work the Historic District Commission reviews, and colors are expected to complement nearby historic buildings. Check with the city's building department before you start."),
        ("What changes need Historic District Commission approval in Ypsilanti?",
         "Exterior alterations, additions and repairs, demolition, moving buildings, fences, signs and painting. Interior work isn't reviewed by the commission but still needs regular permits."),
        ("How long does Historic District Commission approval take?",
         "The commission meets on the second and fourth Tuesdays, with applications due on the first and third Tuesdays. Simple projects can be approved in a few weeks; plan more time for larger ones."),
        ("Is there a tax credit for historic homes in Michigan?",
         "Yes. Owner-occupied homes in qualifying historic districts can apply for Michigan's state historic preservation tax credit, worth up to 25% of eligible rehabilitation costs. Apply and get approval before the work starts."),
        ("Where is the Ypsilanti Historic District map?",
         "The City of Ypsilanti posts the official map on its <a href=\"https://cityofypsilanti.com/263/Historic-District\" target=\"_blank\" rel=\"noopener\">Historic District page</a>."),
    ],
    "sources": [WIKI_YHD, HDC_FACTS, HDC_PAGE, SHPO],
    "nearby": ["depot-town", "homes-near-emu", "ypsilanti", "old-west-side"],
},

# ------------------------------------------------------------------------------------------------ Near EMU
{
    "slug": "homes-near-emu", "name": "Homes near EMU", "parent": "ypsilanti",
    "title": "Homes Near EMU: Normal Park, College Heights & Midtown, Ypsilanti",
    "description": "Buying a house near Eastern Michigan University: Normal Park, College Heights and Midtown, what the homes are like, rental rules near campus, house hacking and taxes.",
    "kicker": "Neighborhood guide · Ypsilanti", "h1": "Homes near EMU",
    "lede": "Normal Park's 1920s bungalows and Tudors, College Heights' post-war ranches and Midtown's older houses, all within a walk or bike ride of campus. Plus the rental math if you're buying near students.",
    "card": "Normal Park, College Heights and Midtown: 1830s to 1950s houses within walking distance of campus.",
    "facts": [("1920s–30s", "Normal Park's Tudors, bungalows and colonials"), ("Post-war", "College Heights' ranches and Tudors"),
              ("Rec Park", "and Rutherford Pool, in Normal Park"), ("[[mills:ypsi-city]]", "homestead mills, City of Ypsilanti")],
    "intro": """<p class="lead-in">Three neighborhoods wrap around Eastern Michigan University's campus, each with a different kind of house. All three are in the City of Ypsilanti, within walking or biking distance of campus, and within reach of Depot Town and downtown.</p>""",
    "sections": [
        {"id": "normal-park", "toc": "Normal Park", "h2": "Normal Park",
         "html": """<p>Southwest of campus, Normal Park is known for 1920s and '30s houses: Colonial Revivals, English Tudor Revivals, bungalows and Craftsman homes on tree-lined streets. Recreation Park and Rutherford Pool are on Congress Street in the middle of it. The neighborhood association is active, with yard sales and garden tours. These houses sell to buyers who want an older home with fewer of the 1800s headaches.</p>"""},
        {"id": "college-heights", "toc": "College Heights", "h2": "College Heights",
         "html": """<p>West of campus near Candy Cane Park, College Heights has post-war ranches and English Tudor Revivals. The houses are newer and generally simpler than Normal Park's, which can mean fewer surprises at inspection and lower prices per square foot.</p>"""},
        {"id": "midtown", "toc": "Midtown", "h2": "Midtown",
         "html": """<p>South of EMU and west of downtown, Midtown has many houses from the 1830s through the 1930s, including Victorians. It mixes owner-occupied homes with rentals, and it's walkable to campus and to Michigan Avenue.</p>"""},
        {"id": "rentals", "toc": "Buying near students", "h2": "Buying near students: the rental math",
         "html": """<p>Close to campus, a lot of houses are rentals. That's an opportunity if you want to invest or house hack, and something to know about if you don't.</p>
<ul>
<li><b>Every rental in the city needs a Certificate of Compliance</b> and an inspection every two years. Budget for smoke and CO detectors, handrails, egress windows in bedrooms and GFCI outlets.</li>
<li><b>Rental taxes are higher.</b> Rentals pay [[nmills:ypsi-city]] mills instead of [[mills:ypsi-city]]. On a $250,000 duplex that's about [[ntax:ypsi-city:250000]] a year if nobody claims the homestead exemption.</li>
<li><b>House hacking helps.</b> If you live in one unit of a duplex, Michigan lets you claim the homestead exemption on the part you live in, typically half. Your loan can be a low-down-payment owner-occupant loan, too.</li>
<li><b>Check zoning before you count bedrooms.</b> Ypsilanti's zoning caps how many unrelated people can share a unit in many districts, and a basement "bedroom" without an egress window won't pass inspection.</li>
</ul>"""},
    ],
    "tax_rows": ["ypsi-city"], "tax_price": 275000,
    "take_html": """<p><b>Walk it during the semester and during the summer.</b> Blocks near campus feel different in September than in July. I'll show you both if you have the time.</p>
<p><b>House hackers:</b> a duplex near EMU with you in one unit is one of the best first purchases in the area. I can run the loan and the rent in the same conversation, since I'm a licensed loan originator too.</p>""",
    "faqs": [
        ("What neighborhoods are near Eastern Michigan University?",
         "Normal Park to the southwest, College Heights to the west and Midtown to the south are the main residential neighborhoods next to campus. Depot Town and downtown Ypsilanti are also within walking distance."),
        ("Can I live in one unit of a duplex and rent the other near EMU?",
         "Yes. Owner-occupied duplexes qualify for low-down-payment owner-occupant loans, and Michigan's homestead exemption applies to the part you live in. The rented unit still needs a City of Ypsilanti Certificate of Compliance."),
        ("Do rentals near EMU need an inspection?",
         "Yes. The City of Ypsilanti requires rental properties to be registered and to hold a Certificate of Compliance, with inspections every two years."),
        ("What are property taxes near EMU?",
         "The neighborhoods around campus are in the City of Ypsilanti: [[mills:ypsi-city]] homestead mills or [[nmills:ypsi-city]] for rentals, based on 2025 rates."),
    ],
    "sources": [("City of Ypsilanti, rental inspections", "https://www.cityofypsilanti.com/168/Rental-Inspections"),
                ("Unitsstorage, Ypsilanti neighborhoods overview", "https://unitsstorage.com/southeast-michigan/neighborhoods-in-ypsilanti/")],
    "nearby": ["depot-town", "ypsilanti-historic-district", "ypsilanti", "ypsilanti-township"],
},

# ------------------------------------------------------------------------------------------------ Ford Lake
{
    "slug": "ford-lake", "name": "Ford Lake", "parent": "ypsilanti-township",
    "title": "Ford Lake Homes & Condos, Ypsilanti Township: What to Know",
    "description": "Buying on or near Ford Lake in Ypsilanti Township: lakefront condos and houses, Ford Lake Park and the boat launch, water quality advisories, condo association checks and taxes.",
    "kicker": "Neighborhood guide · Ypsilanti Township", "h1": "Ford Lake homes and condos",
    "lede": "A 975-acre lake on the Huron River, ten minutes from Depot Town, with lakefront condos priced well below most Michigan lake living. What to check before you buy on the water.",
    "card": "A 975-acre lake on the Huron with lakefront condos priced below most lake living.",
    "facts": [("975 acres", "of water, from the I-94 bridge to the dam"), ("Early 1930s", "when the dam created the lake"),
              ("4 parks", "on the shore, including Ford Lake Park's launch"), ("[[mills:ypsi-twp-ycs]]", "homestead mills, Ypsi Twp with Ypsi schools")],
    "alert_heading": "Ford Lake listings, by email", "alert_blurb": "I'll set up an MLS search for homes and condos on and near Ford Lake and send new ones the day they're listed.",
    "intro": """<p class="lead-in">Ford Lake is a 975-acre reservoir on the Huron River in Ypsilanti Township, created in the early 1930s when Ford Lake Dam was built, and named for Henry Ford. It runs from the I-94 bridge at the edge of the city to Ford Lake Dam, and it's up to about 30 feet deep near the east end.</p>
<p>I've listed lakefront condos on Ford Lake, so this guide comes from walking buyers through the same questions you'll have.</p>""",
    "sections": [
        {"id": "lake", "toc": "The lake", "h2": "Living on the lake",
         "html": """<p>The lake is used for boating, personal watercraft, kayaking and fishing. The only public launch for motorboats is at <b>Ford Lake Park</b>, which also has pavilions, courts, fields and trails. <b>Loonfeather Point Park</b>, <b>North Bay Park</b> and <b>Huron River Park</b> are also on the water, and parts of the Border-to-Border Trail along the lake are popular with cyclists. Eagle Crest Golf Club sits along the west end.</p>"""},
        {"id": "homes", "toc": "Homes and condos", "h2": "Homes and condos",
         "html": """<p>Lakefront living here is mostly condos: complexes along the north shore and on points that reach into the lake, with water views at prices well below most Michigan lake homes. Single-family neighborhoods like Gault Village and Nancy Park sit just north of the lake, and newer subdivisions are to the south. A few single-family homes sit right on the water.</p>"""},
        {"id": "water", "toc": "Water quality", "h2": "What to know about the water",
         "html": """<p>It's better to hear this from me than to find it on your own:</p>
<ul>
<li>Some late summers bring <b>algae blooms</b>, linked to phosphorus in the river, and occasionally health advisories for cyanobacteria.</li>
<li>The state currently recommends <b>not eating fish from Ford Lake</b> because of PFAS, on top of older PCB and mercury advisories.</li>
<li>In August 2022, a chromium release upstream triggered a temporary no-contact advisory that was lifted after testing.</li>
</ul>
<p>Plenty of people boat, paddle and enjoy the views every year. Check the current Michigan advisories before you buy, and decide how you plan to use the lake.</p>"""},
        {"id": "condo-check", "toc": "Condo checklist", "h2": "The lakefront condo checklist",
         "html": """<p>Lenders review condo associations closely, especially older buildings near water. Before your offer is firm, I get and read:</p>
<ul>
<li><b>The budget and reserves.</b> Is the association saving for roofs, decks, seawalls and parking lots, or will it charge a special assessment?</li>
<li><b>Board minutes from the last year.</b> They show what's broken and what's being argued about.</li>
<li><b>Loan approval.</b> Whether the complex is approved for FHA or VA, and whether a conventional lender will accept it.</li>
<li><b>Rental caps and pet rules,</b> which affect resale and investors.</li>
<li><b>Docks and boat slips.</b> Whether they're assigned, included or extra.</li>
<li><b>Flood zone and insurance,</b> for the building and for your unit.</li>
</ul>
<p>More on this in the <a href="condos/">condo buying guide</a>.</p>"""},
    ],
    "tax_rows": ["ypsi-twp-ycs", "ypsi-twp-lincoln"], "tax_price": 225000, "alert_price": 250000,
    "take_html": """<p><b>Ford Lake condos are one of the cheapest ways to wake up to water in Southeast Michigan.</b> The ones that sell well have healthy associations and good financing approval. The ones that sit usually have high dues or a big project coming. I'll tell you which is which.</p>
<p><b>Sellers:</b> lakefront condo buyers compare every listing on the lake. Price against the right complex, show the reserves up front, and time the listing for spring and summer when the water sells it.</p>""",
    "faqs": [
        ("How big is Ford Lake?",
         "Ford Lake is about 975 acres, running from the I-94 bridge in Ypsilanti to Ford Lake Dam in Ypsilanti Township, and up to about 30 feet deep near the east end."),
        ("Can you swim in Ford Lake?",
         "People boat, paddle and fish on Ford Lake, but late-summer algae blooms sometimes bring health advisories. Check current Michigan advisories before swimming."),
        ("Can you eat fish from Ford Lake?",
         "As of 2025 the state recommends not eating fish from Ford Lake because of PFAS contamination."),
        ("Where is the boat launch on Ford Lake?",
         "Ford Lake Park in Ypsilanti Township has the lake's only public launch for motorized boats."),
        ("What are property taxes on Ford Lake?",
         "Ford Lake is in Ypsilanti Township. With Ypsilanti schools the 2025 homestead rate is [[mills:ypsi-twp-ycs]] mills, and with Lincoln schools it's [[mills:ypsi-twp-lincoln]]."),
    ],
    "sources": [("Wikipedia, Ford Lake", "https://en.wikipedia.org/wiki/Ford_Lake_(Michigan)"),
                ("Ypsilanti Township, Ford Lake recreation", "https://files.ypsitownship.org/departments/ford_lake_hydro_station/recreation_opportunities.php"),
                ("Piper Partners, Ypsilanti Township overview", "https://www.piperpartners.com/areas/ypsilanti/neighborhoods/ypsilanti-township")],
    "nearby": ["ypsilanti-township", "depot-town", "belleville", "ypsilanti"],
},

# ------------------------------------------------------------------------------------------------ Old West Side
{
    "slug": "old-west-side", "name": "Old West Side", "parent": "ann-arbor",
    "title": "Old West Side, Ann Arbor: Historic Homes, Rules & What to Know",
    "description": "Buying on Ann Arbor's Old West Side: the 1860s to 1910s houses, historic district boundaries, what the Historic District Commission reviews, taxes and what to check before you offer.",
    "kicker": "Neighborhood guide · Ann Arbor", "h1": "The Old West Side, Ann Arbor",
    "lede": "About 250 acres of 1860s to 1910s houses west of Main Street, a short walk to downtown, protected by both the National Register and a local historic district.",
    "card": "1860s to 1910s houses west of Main Street, a short walk to downtown Ann Arbor.",
    "facts": [("1972", "listed on the National Register"), ("250 acres", "west of Main Street"),
              ("1860–1914", "when most of the houses went up"), ("[[mills:a2-city]]", "homestead mills, City of Ann Arbor")],
    "intro": """<p class="lead-in">The Old West Side covers about 250 acres west of downtown Ann Arbor, roughly bounded by Seventh Street, Main Street, the railroad tracks, Huron Street, Pauline Boulevard and Crest Avenue. William Maynard bought and subdivided the land in 1845, German immigrants were among the first to build here, and most of the houses went up between 1860 and World War I.</p>
<p>It was listed on the National Register in 1972 and is one of Ann Arbor's local historic districts, so exterior changes go through the city's Historic District Commission.</p>""",
    "sections": [
        {"id": "houses", "toc": "The houses", "h2": "The houses",
         "html": """<p>Expect Italianate villas, Queen Annes, Gothic cottages, Colonial and Georgian Revivals and Tudors, plus plenty of modest workers' houses that make up most of the blocks. Lots are small and close together, many garages are detached or missing, and many homes have been carefully updated inside. The Old West Side Association, formed in 1967, has worked on conservation in the neighborhood for decades.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>The big draw is walking to Main Street's restaurants and shops in a few minutes. West Park, with its bandshell, sits at the neighborhood's edge, and the farmers market and Kerrytown are a 15- to 20-minute walk away. Parking is mostly on the street.</p>"""},
        {"id": "rules", "toc": "Historic rules", "h2": "Historic district rules",
         "html": """<p>Ann Arbor's Historic District Commission reviews exterior work in its local districts, and the Old West Side is one of them. Plan window, porch, siding and addition projects with the city's design guidelines in mind and get approval before you hire contractors. Owner-occupants may qualify for Michigan's <a href="ypsilanti-historic-district/#credit">25% state historic tax credit</a> on qualifying rehab work.</p>
<h3>Before you offer</h3>""" + OLD_HOUSE_LIST},
    ],
    "tax_rows": ["a2-city"], "tax_price": 650000, "alert_price": 700000,
    "take_html": """<p><b>Old West Side houses sell on location and condition.</b> Two houses on the same block can be $150,000 apart because of what's been done inside. I'll help you separate the cosmetic from the structural so you're comparing them fairly.</p>""",
    "faqs": [
        ("What are the boundaries of Ann Arbor's Old West Side?",
         "Roughly Seventh Street, Main Street, the railroad tracks, Huron Street, Pauline Boulevard and Crest Avenue, about 250 acres. Check the city's historic district map for a specific address."),
        ("Is the Old West Side a historic district?",
         "Yes, twice over. It was listed on the National Register of Historic Places in 1972, and it's one of the City of Ann Arbor's local historic districts, where the Historic District Commission reviews exterior work."),
        ("How old are the houses on the Old West Side?",
         "Most were built between 1860 and World War I, in styles from Italianate and Queen Anne to Colonial Revival and Tudor."),
        ("What are property taxes on the Old West Side?",
         "It's in the City of Ann Arbor: [[mills:a2-city]] homestead mills in 2025. On a $650,000 house that's about [[tax:a2-city:650000]] a year after the taxes reset."),
    ],
    "sources": [("Wikipedia, Old West Side Historic District", "https://en.wikipedia.org/wiki/Old_West_Side_Historic_District"),
                ("City of Ann Arbor, Historic District Commission", "https://www.a2gov.org/planning/historic-preservation/historic-district-commission/"), SHPO],
    "nearby": ["ann-arbor", "burns-park", "ypsilanti-historic-district", "pittsfield-township"],
},

# ------------------------------------------------------------------------------------------------ Burns Park
{
    "slug": "burns-park", "name": "Burns Park", "parent": "ann-arbor",
    "title": "Burns Park, Ann Arbor: Homes, the Park, Schools & Game-Day Reality",
    "description": "Buying in Burns Park, Ann Arbor: 1890s to 1930s homes around a 15-acre park, Burns Park Elementary, Lower Burns Park, walking to campus and the stadium, and taxes.",
    "kicker": "Neighborhood guide · Ann Arbor", "h1": "Burns Park, Ann Arbor",
    "lede": "Queen Annes, Tudors and Dutch Colonials from the 1890s to the 1930s, around a 15-acre park southeast of Central Campus. What it's like, from the sledding hill to football Saturdays.",
    "card": "1890s to 1930s homes around a 15-acre park, near Central Campus and the stadium.",
    "facts": [("15 acres", "of park with courts, fields and a sledding hill"), ("1890s–1930s", "when most of the houses were built"),
              ("Walk", "to Central Campus and Michigan Stadium"), ("[[mills:a2-city]]", "homestead mills, City of Ann Arbor")],
    "intro": """<p class="lead-in">Burns Park is the neighborhood around the park of the same name, southeast of U-M's Central Campus and the South University area. The park itself, bounded by Wells Street, Baldwin Avenue, Granger Avenue and Olivia Avenue, has tennis and pickleball courts, a basketball court, ballfields, playgrounds, a sledding hill and a warming hut.</p>""",
    "sections": [
        {"id": "houses", "toc": "The houses", "h2": "The houses",
         "html": """<p>Most homes were built between the 1890s and the 1930s, in a wide mix of styles: Queen Anne, Georgian, Dutch Colonial Revival, Spanish Mission, Art Deco, bungalows, Tudors and cottages. Many still have plaster walls, coved ceilings and original hardwood. They're older houses, so the same old-house items apply: sewer lines, wiring, foundations and heat.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>Burns Park is within walking distance of Central Campus, downtown and Michigan Stadium. The neighborhood has long-running traditions: the Burns Park Run benefits the elementary school, the Burns Park Players put on an annual show, and there are summer concerts in the park.</p>
<p><b>Lower Burns Park</b>, south and west of Packard, has smaller houses, more rentals and more of a campus feel. And on football Saturdays the whole area fills with traffic, parking and tailgates, which is either a perk or a reason to plan errands around the schedule.</p>"""},
        {"id": "schools", "toc": "Schools", "h2": "Schools",
         "html": """<p>The neighborhood is in Ann Arbor Public Schools, with Burns Park Elementary in the neighborhood and Tappan Middle School nearby. High school assignment depends on the address. Confirm boundaries with the district for any specific house.</p>"""},
    ],
    "tax_rows": ["a2-city"], "tax_price": 800000, "alert_price": 900000,
    "take_html": """<p><b>Burns Park listings don't sit long.</b> If you're serious, get set up for listing alerts now so you see new ones the day they hit, and get pre-approved before you start touring. As a loan originator I can tell you exactly where your number lands.</p>""",
    "faqs": [
        ("Where is Burns Park in Ann Arbor?",
         "Southeast of U-M's Central Campus and the South University area. The park itself is bounded by Wells Street, Baldwin Avenue, Granger Avenue and Olivia Avenue."),
        ("What school is in Burns Park?",
         "Burns Park Elementary, part of Ann Arbor Public Schools, is in the neighborhood, and Tappan Middle School is nearby. Confirm assignment for any address with the district."),
        ("What is Lower Burns Park?",
         "The part of the neighborhood south and west of Packard Street, with smaller houses and more rentals."),
        ("What are property taxes in Burns Park?",
         "It's in the City of Ann Arbor: [[mills:a2-city]] homestead mills in 2025, about [[tax:a2-city:800000]] a year on an $800,000 house after the taxes reset."),
    ],
    "sources": [("BHHS Snyder, Burns Park community guide", "https://www.bhhssnyder.com/guide/burns-park-community-guide-ann-arbor-real-estate/"),
                ("Ann Arbor Observer, Burns Park", "https://annarborobserver.com/guide/burns-park-4/")],
    "nearby": ["ann-arbor", "old-west-side", "pittsfield-township", "ypsilanti"],
},
]

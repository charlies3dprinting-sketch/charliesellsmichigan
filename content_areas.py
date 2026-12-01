"""Town guides. Written by hand from public records and Charlie's own experience; see the sources on each page.

Fair housing: describe places, houses, taxes, rules and commutes. Never describe who lives somewhere, never call an
area safe, unsafe, good for families or exclusive, and never rate schools; point to official sources instead.
"""

REDFIN_YPSI = ("Redfin, Ypsilanti housing market", "https://www.redfin.com/city/21108/MI/Ypsilanti/housing-market")
MI_CITY_TAX = ("Michigan Treasury, cities that levy an income tax", "https://www.michigan.gov/taxes/citytax/what-cities-impose-an-income-tax")

AREAS = [
# ------------------------------------------------------------------------------------------------ Ypsilanti (city)
{
    "slug": "ypsilanti", "name": "Ypsilanti", "data_id": "ypsi",
    "title": "Living in Ypsilanti, MI: Neighborhoods, Home Prices & Taxes",
    "description": "A local agent's guide to buying in Ypsilanti: Depot Town to Normal Park, what homes cost, city vs. township taxes, schools, commutes and rental rules.",
    "kicker": "Town guide · City of Ypsilanti", "h1": "Living in Ypsilanti",
    "lede": "Old houses, two downtowns, the Huron River and EMU in the middle of it all. Here's what buying in Ypsi actually looks like, from an agent who lives here and owns rentals here.",
    "card": "Depot Town, EMU and historic houses. The lowest median in this guide, with the highest tax rate.",
    "tags": ["walkable", "historic", "trails", "transit", "water"], "match_why": "Walkable downtowns, old houses and the lowest prices near Ann Arbor",
    "commute": {"a2": 15, "emu": 5, "dtw": 20, "det": 35},
    "tax_rows": ["ypsi-city", "ypsi-twp-ycs"],
    "intro": """<p class="lead-in">Ypsilanti is a small city of about 20,000 people built around Eastern Michigan University, eight miles east of downtown Ann Arbor. It has two downtowns, Michigan Avenue and Depot Town on the Huron River, a National Register historic district with hundreds of 1800s and early-1900s buildings, and the lowest median sale price in this guide: <b>[[median]]</b>.</p>
<p>The catch is the tax rate. The City of Ypsilanti levies <b>[[mills:ypsi-city]] mills</b> on a homestead, the highest in Washtenaw County. On a median-priced house that's about <b>[[tax:ypsi-city:median]] a year</b> once the taxes reset after your purchase. I'll show you how that changes the math, and where a different line on the map changes it back.</p>""",
    "market_after": "market",
    "sections": [
        {"id": "city-or-township", "toc": "City or township?", "h2": "City or township? Check before you fall in love",
         "html": """<p>An "Ypsilanti, MI" mailing address can be in the <b>City of Ypsilanti</b>, <b>Ypsilanti Township</b> or <b>Superior Township</b>. They're separate governments with separate tax rates, services and rental rules. The difference shows up on every tax bill:</p>
<ul>
<li>City of Ypsilanti: <b>[[mills:ypsi-city]]</b> homestead mills.</li>
<li>Ypsilanti Township with Ypsilanti Community Schools: <b>[[mills:ypsi-twp-ycs]]</b> mills.</li>
<li>On a [[median]] house, that gap is about <b>[[taxdiff:ypsi-city:ypsi-twp-ycs:median]] a year</b>, or roughly a $150 a month swing in your payment.</li>
</ul>
<p>The listing's tax ID and the "municipality" line in the MLS tell you which one you're looking at. If a house is priced like the city but sits in the township, that's worth knowing. It works the other way too: city homes are often walkable to things township homes aren't. The <a href="ypsilanti-vs-ann-arbor/">Ypsi vs. Ann Arbor guide</a> lays the three side by side.</p>"""},
        {"id": "living-here", "toc": "What it's like", "h2": "What it's like to live here",
         "html": """<p><b>Depot Town</b> is the old railroad district on Cross and River streets, with restaurants, the Freight House, a Saturday farmers market in season and Frog Island and Riverside parks along the river. <b>Downtown</b> on Michigan Avenue has the library, the transit center and more shops and bars. EMU's campus sits between the two and the west side.</p>
<p>The <b>Border-to-Border Trail</b> follows the Huron River through town toward Ann Arbor. <b>TheRide</b> buses run from the Ypsilanti Transit Center and EMU to Ann Arbor all day, which matters if you work at U-M or Michigan Medicine and don't want to pay for parking. I-94 and US-23 are both a few minutes away.</p>
<p>Ypsi is a college town with a lot going on: festivals in Depot Town, Rec Park and Rutherford Pool on the west side, and a historic district that a lot of people move here for. It's also older and denser than the townships around it, with houses close together and alleys and street parking on many blocks.</p>"""},
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>Much of the city's housing is old, and that's the point for a lot of buyers:</p>
<ul>
<li><b>1800s and early 1900s</b> Greek Revival, Italianate and Queen Anne houses in and around the <a href="ypsilanti-historic-district/">historic district</a> and <a href="depot-town/">Depot Town</a>.</li>
<li><b>1920s and '30s</b> bungalows, Tudor Revivals and Colonial Revivals in <a href="homes-near-emu/">Normal Park</a>, southwest of campus.</li>
<li><b>Post-war ranches</b> and more Tudors in College Heights and across the west side.</li>
<li><b>Duplexes and converted houses</b> near campus, many of them rentals.</li>
<li>Lofts and condos downtown, plus a handful of newer townhomes.</li>
</ul>
<p>Old houses come with old-house items. Before you offer, plan on a sewer scope (clay tile lines and tree roots are common), a close look at the electrical for knob-and-tube or undersized service, and a check of the basement for water. None of these are deal-breakers. They're negotiating points if you know about them before the inspection deadline.</p>"""},
        {"id": "neighborhoods", "toc": "Neighborhoods", "h2": "Neighborhoods inside the city",
         "html": """<ul>
<li><b><a href="depot-town/">Depot Town</a></b>: the 1840s railroad district on the river, with houses, a few lofts and the parks around it.</li>
<li><b><a href="ypsilanti-historic-district/">Historic District</a></b>: a large National Register district from roughly Hamilton Street east to Grove, with local rules for exterior changes.</li>
<li><b><a href="homes-near-emu/">Normal Park</a></b>: 1920s and '30s homes around Recreation Park and Rutherford Pool, southwest of campus.</li>
<li><b><a href="homes-near-emu/">College Heights</a></b>: post-war ranches and Tudor Revivals west of campus near Candy Cane Park.</li>
<li><b><a href="homes-near-emu/">Midtown</a></b>: south of EMU and west of downtown, with houses from the 1830s through the 1930s.</li>
<li><b>Historic South Side</b>: from downtown toward I-94, with Victorian through New Deal-era houses, Parkridge Community Center and Waterworks Park on the river.</li>
<li><b>East side and Prospect Park</b>: blocks around Prospect Park, the city's oldest park, with courts and a skatepark.</li>
</ul>"""},
        {"id": "market", "toc": "The market now", "h2": "The market right now",
         "html": """<p>Ypsi cooled off a little in 2026. Redfin's numbers for the three months ending August show the median down 3.2% from a year earlier, homes taking about 42 days to sell (13 more than last year) and 31.6% selling over list price, down from more than half a year before. Sellers were still getting 99.7% of list on average.</p>
<p>In plain terms: updated, well-priced houses still go quickly, and everything else gives buyers room to negotiate on price, repairs or closing costs.</p>"""},
    ],
    "market_extra": "",
    "taxes_html": """<p>The city's rate stacks its general operating millage with separate levies for police and fire pensions, transit, sanitation and the Water Street debt. Two things soften it. Michigan caps the yearly increase on your taxable value at inflation (2.7% for 2026) for as long as you own the house. And the jump only happens once: your first full tax bill resets to the new value, then the cap kicks in. Budget on the post-sale number, not the seller's current bill, and you won't be surprised.</p>""",
    "schools_html": """<p>The city is served by <b>Ypsilanti Community Schools</b>, formed in 2013 when the Ypsilanti and Willow Run districts merged. Washtenaw County also runs application-based programs here, including Washtenaw International High School and Middle Academy, and Michigan's schools-of-choice rules let students apply to other districts with open seats.</p>""",
    "commute_html": """<p>Ypsi is the closest affordable town to Ann Arbor's job centers and the closest to the airport. TheRide's routes along Washtenaw Avenue connect downtown Ypsi, EMU and Ann Arbor, and Amtrak's Ann Arbor station is about ten miles away.</p>""",
    "take_html": """<p><b>Compare monthly cost, not price.</b> A $260,000 house in the city and a $280,000 house in the township cost about the same each month once the taxes reset, because the township's lower rate covers most of the bigger mortgage. I'll run both for you.</p>
<p><b>The historic district has rules.</b> Exterior work, fences and even paint go through the Historic District Commission. It's not a reason to avoid it, just a reason to know before you buy. <a href="ypsilanti-historic-district/">Here's how it works.</a></p>
<p><b>Investors:</b> every rental in the city needs a Certificate of Compliance and an inspection every two years, and rentals pay <b>[[nmills:ypsi-city]] mills</b>. On a $200,000 rental that's about [[ntax:ypsi-city:200000]] a year in taxes. I own rentals here and can tell you what passes inspection the first time. <a href="rental-inspections/">Rental rules, explained</a>.</p>""",
    "faqs": [
        ("Is Ypsilanti a good place to live?",
         "That depends on what you want, so here are the facts. Ypsi has two walkable downtowns, the Huron River and trail system, EMU, older houses with character and the lowest median price near Ann Arbor ([[median]]). It's about 15 minutes to Ann Arbor and 20 to the airport. The trade-offs are the highest property tax rate in the county and houses that are old enough to need upkeep. The best way to decide is to walk a few streets at different times of day. I'm happy to drive you around."),
        ("Is Ypsilanti safe?",
         "\"Safe\" means different things to different people, and fair housing rules keep agents from labeling neighborhoods. What I can do is point you to the data: the City of Ypsilanti publishes a <a href=\"https://www.cityofypsilanti.com/270/Area-Crime-Map\" target=\"_blank\" rel=\"noopener\">public crime map</a> you can filter by area and date. Look at the specific blocks you're considering, visit at night and talk to the neighbors."),
        ("What is the difference between Ypsilanti and Ypsilanti Township?",
         "They're separate governments. The City of Ypsilanti is the older, denser core around EMU and the downtowns, with a [[mills:ypsi-city]]-mill homestead tax rate. Ypsilanti Township wraps around it to the south and east, includes Ford Lake and most of the area's 1950s-to-2000s subdivisions, and runs about [[mills:ypsi-twp-ycs]] mills with Ypsilanti schools. Both use Ypsilanti mailing addresses."),
        ("How much are property taxes in Ypsilanti?",
         "The City of Ypsilanti's 2025 homestead rate is [[mills:ypsi-city]] mills; rentals and second homes pay [[nmills:ypsi-city]]. A buyer of a [[median]] home should budget about [[tax:ypsi-city:median]] a year after the taxes reset. Use the <a href=\"property-tax-calculator/\">property tax calculator</a> for any price."),
        ("Does Ypsilanti have a city income tax?",
         "No. Neither Ypsilanti nor Ann Arbor appears on the Michigan Treasury's list of cities that levy an income tax."),
        ("Is Ypsilanti part of Ann Arbor or metro Detroit?",
         "Ypsilanti is its own city in Washtenaw County, next door to Ann Arbor. Washtenaw County makes up the Ann Arbor metro area, and downtown Detroit is about 35 miles east."),
    ],
    "sources": [REDFIN_YPSI, ("Wikipedia, Ypsilanti Historic District", "https://en.wikipedia.org/wiki/Ypsilanti_Historic_District"),
                ("City of Ypsilanti, rental inspections", "https://www.cityofypsilanti.com/168/Rental-Inspections"),
                ("City of Ypsilanti, area crime map", "https://www.cityofypsilanti.com/270/Area-Crime-Map"), MI_CITY_TAX],
    "nearby": ["ypsilanti-township", "ann-arbor", "depot-town", "homes-near-emu", "belleville"],
},

# ------------------------------------------------------------------------------------------------ Ypsilanti Township
{
    "slug": "ypsilanti-township", "name": "Ypsilanti Township", "data_id": "ypsitwp",
    "title": "Ypsilanti Township Homes: Taxes, Schools, Ford Lake & More",
    "description": "Buying in Ypsilanti Township, MI: Ford Lake, brick ranches and newer subdivisions, four school districts, lower taxes than the city, and the township's rental and vacant-home rules.",
    "kicker": "Town guide · Ypsilanti Charter Township", "h1": "Living in Ypsilanti Township",
    "lede": "Ford Lake, post-war brick ranches, 2000s subdivisions and a tax rate well below the city next door. A practical guide to the township from an agent who sells here.",
    "card": "Ford Lake, brick ranches and newer subdivisions, with taxes well below the city.",
    "tags": ["water", "newer", "lowtax", "trails"], "match_why": "More house and yard for the money, Ford Lake and lower taxes than the city",
    "commute": {"a2": 20, "emu": 10, "dtw": 20, "det": 35},
    "tax_rows": ["ypsi-twp-ycs", "ypsi-twp-lincoln", "ypsi-twp-vb", "ypsi-twp-wr"],
    "intro": """<p class="lead-in">Ypsilanti Township wraps around the City of Ypsilanti on the south and east. It's where most of the area's single-family homes with yards are: brick ranches from the 1950s and '60s near I-94, subdivisions from the 1990s and 2000s south of Ford Lake, and condos along the water. The median in ZIP 48197, which covers most of the township and the city's west side, was <b>[[median]]</b> for the three months ending August 2026.</p>
<p>Homes here use Ypsilanti mailing addresses, but the township is its own government with its own tax rate, about <b>[[mills:ypsi-twp-ycs]] homestead mills</b> with Ypsilanti schools, compared with [[mills:ypsi-city]] in the city.</p>""",
    "market_after": "areas",
    "sections": [
        {"id": "areas", "toc": "Parts of the township", "h2": "The parts of the township",
         "html": """<p>The township is big, and the school district changes as you move around it. Roughly:</p>
<ul>
<li><b>East of the city, between I-94 and Michigan Avenue:</b> West Willow and nearby streets, with modest brick ranches built mostly from the 1940s to the '60s and some of the lowest prices in Washtenaw County. Much of this area is in <b>Van Buren Public Schools</b>.</li>
<li><b>Gault Village and Nancy Park:</b> south of I-94 and north of Ford Lake, mostly brick ranches, bungalows and split-levels from about 1950 to 1970, with Loonfeather Point Park on the water and condos on the lake.</li>
<li><b><a href="ford-lake/">Ford Lake</a>:</b> a 975-acre reservoir on the Huron River with Ford Lake Park, the public boat launch and lakefront condos.</li>
<li><b>South of Ford Lake:</b> newer subdivisions off Whittaker and Textile roads, the Whittaker Road shopping area, Rolling Hills County Park and Hewen's Creek Park. Most of this side is in <b>Lincoln Consolidated Schools</b>.</li>
</ul>"""},
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>The township gives you more yard and more garage than the city for the money. Expect three-bedroom brick ranches on slabs or crawl spaces near I-94, split-levels and raised ranches around Ford Lake, and two-story colonials with attached garages in the southern subdivisions, many with homeowners associations.</p>
<p>On the older ranches, ask about the sewer line, the age of the furnace and water heater, and whether a basement has ever taken water. In the newer subdivisions, read the HOA documents: dues, what they cover and any special assessments coming.</p>"""},
    ],
    "taxes_html": """<p>Four school districts serve the township, so the same street name can carry different tax rates. The Lincoln and former Willow Run areas carry extra school debt millage. Here's what each costs on a median-priced house:</p>""",
    "schools_html": """<p>Ypsilanti Township is split among <b>Ypsilanti Community Schools</b> (most of the north and center), <b>Lincoln Consolidated Schools</b> (most of the south), and <b>Van Buren Public Schools</b> (parts of the east side). Some parcels in the former Willow Run district still pay that district's debt millage.</p>""",
    "commute_html": """<p>I-94 runs through the township with exits at Huron Street, Michigan Avenue (US-12) and Rawsonville Road. From the south side, Ann Arbor is 20 to 25 minutes; from the north side it's closer to 15.</p>""",
    "take_html": """<p><b>Look here if you want a yard and a garage under $350K.</b> The township has some of the best-value single-family homes left in Washtenaw County.</p>
<p><b>Selling a vacant house?</b> The township requires vacant homes, including vacant homes listed for sale, to be registered and inspected. Get that started when you list, not when you get an offer.</p>
<p><b>Investors:</b> every rental needs to be registered and certified, with an inspection every two years. Re-inspections cost $30 a trip, so fix the small things before the inspector comes. Rentals pay about [[nmills:ypsi-twp-ycs]] mills with Ypsilanti schools. <a href="rental-inspections/">The rules, side by side</a>.</p>""",
    "faqs": [
        ("Is Ypsilanti Township part of Ypsilanti?",
         "No. Ypsilanti Township and the City of Ypsilanti are separate governments that share a name, a mailing address and a lot of history. The township has its own tax rate (about [[mills:ypsi-twp-ycs]] homestead mills with Ypsilanti schools, versus [[mills:ypsi-city]] in the city), its own building and rental departments and its own parks."),
        ("What school district is Ypsilanti Township in?",
         "It depends on the address. Most of the north and center is Ypsilanti Community Schools, most of the south is Lincoln Consolidated Schools, and parts of the east side are Van Buren Public Schools. Confirm any specific address with the district."),
        ("What are property taxes in Ypsilanti Township?",
         "2025 homestead rates run from [[mills:ypsi-twp-vb]] mills (Van Buren schools) to [[mills:ypsi-twp-wr]] mills (former Willow Run area). On a [[median]] home that's roughly [[tax:ypsi-twp-vb:median]] to [[tax:ypsi-twp-wr:median]] a year after the taxes reset."),
        ("Do I need a rental license in Ypsilanti Township?",
         "Yes. Single-family homes, duplexes and apartments must be registered, inspected and certified before they're leased, and certified again every two years."),
        ("Does a vacant house for sale have to be registered in Ypsilanti Township?",
         "Yes. The township's vacant-building rules cover homes that sit unoccupied for more than 30 days, including vacant homes offered for sale. Temporary absences like vacations don't count."),
    ],
    "sources": [("Redfin, ZIP 48197 housing market", "https://www.redfin.com/zipcode/48197/housing-market"),
                ("Ypsilanti Township, rentals and vacant buildings", "https://files.ypsitownship.org/departments/ordinance/rentals___vacant_buildings.php"),
                ("Wikipedia, Ford Lake", "https://en.wikipedia.org/wiki/Ford_Lake_(Michigan)"),
                ("Homes.com, Ypsilanti Township neighborhoods", "https://www.homes.com/local-guide/ypsilanti-township-washtenaw-county-mi/")],
    "nearby": ["ypsilanti", "ford-lake", "belleville", "milan", "pittsfield-township"],
},

# ------------------------------------------------------------------------------------------------ Ann Arbor
{
    "slug": "ann-arbor", "name": "Ann Arbor", "data_id": "a2",
    "title": "Living in Ann Arbor, MI: Neighborhoods, Home Prices & Taxes",
    "description": "What Ann Arbor homes cost, what the property taxes really are, how the neighborhoods differ, and where to look just outside the city for an Ann Arbor address and lower taxes.",
    "kicker": "Town guide · City of Ann Arbor", "h1": "Living in Ann Arbor",
    "lede": "U-M, Michigan Medicine, Kerrytown and the Huron River. What Ann Arbor homes cost, what you'll really pay in taxes, and the trick of buying an Ann Arbor address outside the city line.",
    "card": "U-M, Michigan Medicine and Kerrytown, with condos as the realistic way in.",
    "tags": ["walkable", "historic", "transit", "trails"], "match_why": "The jobs, the downtown and the walkable older neighborhoods",
    "commute": {"a2": 8, "emu": 15, "dtw": 28, "det": 45},
    "tax_rows": ["a2-city", "pitt-aaps", "a2-twp", "scio-aaps", "sup-aaps"],
    "intro": """<p class="lead-in">Ann Arbor is a city of about 124,000 and home to the University of Michigan and Michigan Medicine, the biggest employers in the region. It has a walkable downtown, Kerrytown and its farmers market, the Huron River and Nichols Arboretum, and the second-highest median in this guide after Dexter: the city's median sale price was <b>[[median]]</b> in June 2026.</p>
<p>Two things surprise people moving here. The city's property tax rate is high, <b>[[mills:a2-city]] homestead mills</b>. And an Ann Arbor mailing address doesn't mean you're in the city. Pittsfield, Scio, Ann Arbor and Superior townships all use Ann Arbor addresses, often with Ann Arbor schools and much lower taxes.</p>""",
    "market_after": "neighborhoods",
    "sections": [
        {"id": "neighborhoods", "toc": "Neighborhoods", "h2": "Neighborhoods at a glance",
         "html": """<ul>
<li><b><a href="old-west-side/">Old West Side</a></b>: a historic district of 1860s to 1910s houses west of Main Street, walkable to downtown.</li>
<li><b><a href="burns-park/">Burns Park</a></b>: 1890s to 1930s homes around a 15-acre park southeast of Central Campus, near Michigan Stadium.</li>
<li><b>Kerrytown, Water Hill and the Old Fourth Ward</b>: older houses on hilly streets north and east of downtown, near the farmers market.</li>
<li><b>Lower Town and the North Campus area</b>: across the river near the hospital, with condos, apartments and older homes.</li>
<li><b>East side</b>: neighborhoods like Ann Arbor Hills and the streets off Washtenaw Avenue and Huron Parkway, with larger lots and mid-century houses.</li>
<li><b>West side and Eberwhite</b>: 1920s to 1950s homes near Eberwhite Woods, plus newer subdivisions toward the city's western edge.</li>
<li><b>Condo communities</b> all over town, many from the 1970s and '80s, which are the most common entry point for first-time buyers.</li>
</ul>"""},
        {"id": "condos", "toc": "Condos", "h2": "Condos: the realistic way in",
         "html": """<p>With the city median above $500,000, a lot of first-time buyers start with a condo or townhome. That works well when the association is healthy. Before you offer, get the bylaws, the budget, the reserve study if there is one and the last year of board minutes, and ask whether the complex is approved for FHA or VA loans. Lenders look hard at condo associations with big deferred repairs, so a cheap unit in a complex with a roof or balcony problem can be hard to finance. <a href="condos/">The full condo checklist is here.</a></p>"""},
    ],
    "taxes_html": """<p>This is where buying just outside the city pays. With the same Ann Arbor Public Schools, a Pittsfield Township address runs about <b>[[taxdiff:a2-city:pitt-aaps:median]] a year less</b> than the city on a [[median]] house. The trade is city services: the townships handle trash, police and parks differently, and some township homes are on wells and septic.</p>""",
    "schools_html": """<p>The city is served by <b>Ann Arbor Public Schools</b>, which also covers parts of Pittsfield, Scio, Ann Arbor, Superior and several other townships. Some Ann Arbor mailing addresses in the townships are in Saline, Dexter or other districts instead.</p>""",
    "commute_html": """<p>TheRide buses cover the city and run to Ypsilanti, U-M runs its own free campus buses, and Amtrak's Wolverine stops at the Ann Arbor station on Depot Street. US-23, M-14 and I-94 ring the city. Parking near campus and downtown is tight and costs money, so commuting is a real factor in where people choose to buy.</p>""",
    "take_html": """<p><b>Look one line outside the city.</b> Pittsfield, Scio and Ann Arbor townships give you an Ann Arbor address, often Ann Arbor schools, and taxes 12 to 18 mills lower. On a $500,000 house that's $3,000 to $4,000 a year.</p>
<p><b>Condos are a strong first purchase here</b> if the association is in good shape. I read the budget and reserves before you're committed, not after.</p>
<p><b>Investors:</b> Ann Arbor requires a Certificate of Compliance before a unit can be rented, and owners who live more than 25 miles away must name a local agent. Rentals pay [[nmills:a2-city]] mills. <a href="rental-inspections/">Rental rules, explained</a>.</p>""",
    "faqs": [
        ("How much does a house cost in Ann Arbor?",
         "The City of Ann Arbor's median sale price was [[median]] in June 2026 (Zillow). Condos and townhomes regularly sell for much less, and prices just outside the city in Pittsfield and Ypsilanti are lower too."),
        ("What is the property tax rate in Ann Arbor?",
         "The City of Ann Arbor's 2025 rate is [[mills:a2-city]] mills for a homestead and [[nmills:a2-city]] for rentals and second homes. Expect about [[tax:a2-city:median]] a year on a [[median]] house once the taxes reset after your purchase."),
        ("Is Ann Arbor expensive to live in?",
         "Housing is the expensive part. Ann Arbor's median price is the highest of any city in this guide except Dexter, and its tax rate is high. Many people who work in Ann Arbor live in Ypsilanti, Pittsfield, Saline or Dexter to get more house for the money."),
        ("Is Ann Arbor part of metro Detroit?",
         "Ann Arbor is its own metro area: Washtenaw County is the Ann Arbor metropolitan statistical area. Downtown Detroit is about 45 minutes east, and many people commute between the two."),
        ("Does Ann Arbor have a city income tax?",
         "No. Ann Arbor isn't on the Michigan Treasury's list of cities that levy an income tax."),
        ("Where can I live near Ann Arbor for less?",
         "Ypsilanti and Ypsilanti Township are the closest lower-priced options, and Pittsfield Township gives you an Ann Arbor address with lower taxes. The <a href=\"neighborhoods/\">neighborhood comparison</a> puts them all side by side."),
    ],
    "sources": [("Zillow, Ann Arbor home values", "https://www.zillow.com/ann-arbor-mi/home-values/"),
                ("City of Ann Arbor, rental registration and inspection", "https://www.a2gov.org/building-rental-and-inspection-services/rental-housing/property-registration-and-inspection-information/"),
                MI_CITY_TAX],
    "nearby": ["pittsfield-township", "ypsilanti", "dexter", "old-west-side", "burns-park", "saline"],
},

# ------------------------------------------------------------------------------------------------ Pittsfield Township
{
    "slug": "pittsfield-township", "name": "Pittsfield Township", "data_id": "pittsfield",
    "title": "Pittsfield Township, MI: An Ann Arbor Address With Lower Taxes",
    "description": "Pittsfield Township homes: Ann Arbor mailing addresses, Ann Arbor, Saline or Milan schools, and property taxes about 12 mills below the City of Ann Arbor. Prices, parks and what to check.",
    "kicker": "Town guide · Pittsfield Charter Township", "h1": "Living in Pittsfield Township",
    "lede": "An Ann Arbor mailing address, Ann Arbor or Saline schools and a tax rate about 12 mills below the city. Here's the case for Pittsfield, and what to check first.",
    "card": "Ann Arbor addresses and schools with taxes about 12 mills below the city.",
    "tags": ["newer", "lowtax", "trails"], "match_why": "An Ann Arbor address and schools without the city tax rate",
    "commute": {"a2": 12, "emu": 12, "dtw": 25, "det": 45},
    "tax_rows": ["pitt-aaps", "pitt-saline", "pitt-milan"],
    "intro": """<p class="lead-in">Pittsfield Township sits directly south and southeast of Ann Arbor, between the city, Ypsilanti and Saline. Most homes have Ann Arbor mailing addresses, and much of the township is in Ann Arbor Public Schools. The median in ZIP 48108, which covers most of the township and the south side of Ann Arbor, was <b>[[median]]</b> for the three months ending August 2026, up 6.9% from a year earlier.</p>
<p>The reason people look here: with Ann Arbor schools, Pittsfield's homestead rate is <b>[[mills:pitt-aaps]] mills</b>, against [[mills:a2-city]] in the city. On a [[median]] home that's about <b>[[taxdiff:a2-city:pitt-aaps:median]] a year</b> you keep.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>Most of Pittsfield's housing is newer than the city's. You'll find ranches and colonials from the '60s and '70s near the city line, a lot of subdivisions and condo communities from the 1990s onward, and newer construction toward the south and east. Many neighborhoods have homeowners associations, so dues and rules are part of the comparison.</p>
<p>Commercial corridors along State Street, Carpenter Road and Michigan Avenue put groceries and shopping close to most of the township. For green space there's Lillie Park, Hickory Woods Park and the Pittsfield Preserve.</p>"""},
        {"id": "lines", "toc": "Watch the lines", "h2": "Watch the school and tax lines",
         "html": """<p>Pittsfield is split among three school districts, and each one carries a different tax rate. A house can have an Ann Arbor address and be in Saline schools, or a Saline address and be in Ann Arbor schools. If a specific district matters to you, confirm the address with the district before you write an offer. The table below shows how much the rate moves.</p>"""},
    ],
    "taxes_html": """<p>Most of the gap is the city's own levy. The City of Ann Arbor charges about 17.6 mills for city operations, trash, streets, parks, transit, sidewalks, affordable housing and climate programs. Township levies are much smaller.</p>""",
    "schools_html": """<p>Pittsfield Township is divided among <b>Ann Arbor Public Schools</b>, <b>Saline Area Schools</b> and <b>Milan Area Schools</b>. Saline High School itself sits in Pittsfield Township.</p>""",
    "commute_html": """<p>US-23 and I-94 meet at the township's northeast corner, and State Street runs straight into Ann Arbor and the stadium. TheRide serves parts of the township along the main roads.</p>""",
    "take_html": """<p><b>This is the first place I look for buyers who want Ann Arbor schools without the city tax rate.</b> The math is real money every year you own the house.</p>
<p><b>Compare HOA dues and what they cover.</b> Two similar homes a mile apart can have very different monthly costs once dues, trash and lawn care are in.</p>
<p><b>Selling here:</b> your buyers are often comparing you with the city. Put the tax difference in the listing. It's a selling point most agents leave out.</p>""",
    "faqs": [
        ("Is Pittsfield Township part of Ann Arbor?",
         "No. Pittsfield Charter Township is its own government south of Ann Arbor, but most of its homes use Ann Arbor mailing addresses and much of it is in Ann Arbor Public Schools."),
        ("What school districts are in Pittsfield Township?",
         "Ann Arbor Public Schools, Saline Area Schools and Milan Area Schools, depending on the address."),
        ("What are property taxes in Pittsfield Township?",
         "2025 homestead rates are [[mills:pitt-saline]] mills with Saline schools, [[mills:pitt-aaps]] with Ann Arbor schools and [[mills:pitt-milan]] with Milan schools. On a [[median]] home, that's about [[tax:pitt-saline:median]] to [[tax:pitt-milan:median]] a year after the sale."),
        ("How much lower are Pittsfield taxes than Ann Arbor's?",
         "With Ann Arbor schools in both places, Pittsfield runs about 12.6 mills lower. On a [[median]] home that's about [[taxdiff:a2-city:pitt-aaps:median]] a year."),
    ],
    "sources": [("Redfin, ZIP 48108 housing market", "https://www.redfin.com/zipcode/48108/housing-market"),
                ("Wikipedia, Saline, Michigan (school locations)", "https://en.wikipedia.org/wiki/Saline,_Michigan")],
    "nearby": ["ann-arbor", "saline", "ypsilanti-township", "milan", "ypsilanti"],
},

# ------------------------------------------------------------------------------------------------ Saline
{
    "slug": "saline", "name": "Saline", "data_id": "saline",
    "title": "Living in Saline, MI: Homes, Schools, Taxes & Commute",
    "description": "A guide to buying in Saline, MI: the small-town downtown, Saline Area Schools, what homes cost, city vs. township tax rates and the drive to Ann Arbor.",
    "kicker": "Town guide · City of Saline and Saline Area Schools", "h1": "Living in Saline",
    "lede": "A small-city Main Street on US-12, the Saline River and a school district that reaches into five townships. What homes cost, and how to pay less tax for the same schools.",
    "card": "Small-town Main Street 15 minutes south of Ann Arbor, with a big school district footprint.",
    "tags": ["smalltown", "newer", "lowtax"], "match_why": "A small-town downtown with newer subdivisions and Saline schools",
    "commute": {"a2": 18, "emu": 18, "dtw": 30, "det": 50},
    "tax_rows": ["saline-city", "pitt-saline", "saline-twp-saline", "lodi-saline", "york-saline"],
    "intro": """<p class="lead-in">Saline is a city of about 9,000 people about ten miles south of Ann Arbor, where US-12 (Michigan Avenue) crosses the Saline River. It has a compact downtown, a summer Celtic Festival and a lot of subdivisions built since the 1990s around the edges. The median sale price in ZIP 48176 was <b>[[median]]</b> for the three months ending August 2026, flat from a year earlier.</p>
<p>Saline Area Schools covers far more than the city. It reaches into Pittsfield, Saline, Lodi, York and other townships, and those addresses carry lower tax rates than the city's <b>[[mills:saline-city]] mills</b>.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>Near downtown you'll find older houses on smaller lots, including some 1800s homes like the 1875 Second Empire Davenport House. Most of the inventory, though, is newer: colonials, ranches and condos in subdivisions built from the 1990s on, many with homeowners associations. Out in the townships, lots get bigger and some homes have wells and septic systems.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>Downtown Saline is a few blocks of Michigan Avenue with shops and restaurants, and the city has a farmers market and its Celtic Festival each summer. US-12 and US-23 make Ann Arbor, Ypsilanti and Pittsfield's shopping easy to reach. It's a car-first town, without the all-day bus service to Ann Arbor that Ypsilanti has.</p>"""},
    ],
    "taxes_html": """<p>Same schools, different tax bill. A Saline Township address with Saline schools runs about <b>[[taxdiff:saline-city:saline-twp-saline:median]] a year less</b> than the city on a [[median]] home. The trade-off is usually city water and sewer versus well and septic, and how far you are from downtown.</p>""",
    "schools_html": """<p><b>Saline Area Schools</b> serves the city and large parts of the surrounding townships. Some homes with Saline mailing addresses are in Milan or Clinton schools instead, and some Ann Arbor addresses in Pittsfield are in Saline schools. Confirm the district for any address you're serious about.</p>""",
    "commute_html": """<p>US-12 runs east to Pittsfield and Ypsilanti, and Ann Arbor-Saline Road and State Street run north into Ann Arbor. US-23 is about five minutes east.</p>""",
    "take_html": """<p><b>Run the township addresses, too.</b> Many buyers want Saline schools and don't realize the same district comes with 10 to 15 fewer mills outside the city limits.</p>
<p><b>Well and septic homes need their own inspections.</b> Budget for a well flow and water quality test and a septic inspection. I'll make sure they're in the offer.</p>
<p><b>Selling:</b> newer Saline subdivisions compete with each other. Pricing to the right comps, by subdivision and school district, matters more here than staging.</p>""",
    "faqs": [
        ("How far is Saline from Ann Arbor?",
         "About ten miles. Most of the city is 15 to 20 minutes from downtown Ann Arbor outside rush hour."),
        ("What are property taxes in Saline?",
         "The City of Saline's 2025 homestead rate is [[mills:saline-city]] mills, about [[tax:saline-city:median]] a year on a [[median]] home after the sale. Saline Township with Saline schools is [[mills:saline-twp-saline]] mills."),
        ("What school district is Saline in?",
         "Saline Area Schools serves the city and parts of several townships, including Pittsfield, Saline, Lodi and York. Some Saline addresses are in other districts, so check the specific address."),
        ("How much do homes cost in Saline?",
         "The median sale price in ZIP 48176 was [[median]] for the three months ending August 2026."),
    ],
    "sources": [("Redfin, ZIP 48176 housing market", "https://www.redfin.com/zipcode/48176/housing-market"),
                ("Wikipedia, Saline, Michigan", "https://en.wikipedia.org/wiki/Saline,_Michigan")],
    "nearby": ["pittsfield-township", "ann-arbor", "milan", "dexter", "chelsea"],
},

# ------------------------------------------------------------------------------------------------ Dexter
{
    "slug": "dexter", "name": "Dexter", "data_id": "dexter",
    "title": "Living in Dexter, MI: Homes, Taxes, Schools & the Huron River",
    "description": "Buying in Dexter, MI: a river-town downtown, the Border-to-Border Trail, Dexter Community Schools, current prices and the tax gap between the city and the townships around it.",
    "kicker": "Town guide · City of Dexter and Dexter schools", "h1": "Living in Dexter",
    "lede": "A river-town downtown, Metroparks on two sides and a trail into Ann Arbor. Dexter is the priciest town in this guide, and the townships around it are where the tax savings are.",
    "card": "A river-town downtown with Metroparks and a trail into Ann Arbor. The highest median in this guide.",
    "tags": ["smalltown", "water", "trails", "newer"], "match_why": "A small river town with trails and Metroparks, close to Ann Arbor",
    "commute": {"a2": 18, "emu": 25, "dtw": 38, "det": 55},
    "tax_rows": ["dexter-city", "scio-dexter", "webster-dexter", "dexter-twp-dexter", "lima-dexter"],
    "intro": """<p class="lead-in">Dexter sits on the Huron River about nine miles northwest of Ann Arbor. It was a village from 1830 and became a city in 2014, and it's still small: about 4,500 people. Mill Creek runs through downtown, pieces of Hudson Mills and Dexter-Huron Metroparks reach into the city, and the Dexter Cider Mill has been pressing cider since 1886. The median sale price in ZIP 48130 was <b>[[median]]</b> for the three months ending June 2026, up 10.5% from a year earlier.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>The old village core has older houses on walkable streets near Main Street. Around it are subdivisions from the 1990s through today, and out in Scio, Webster, Lima and Dexter townships the lots get much bigger, with plenty of homes on acreage, wells and septic. New construction is a real option here in a way it mostly isn't in Ann Arbor or Ypsilanti.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>Downtown Dexter is a few blocks of restaurants and shops along Main Street and the creek. The <b>Border-to-Border Trail</b> runs through the city and along the river toward Ann Arbor, connecting the Metroparks, so you can ride or run a long way without crossing much traffic. Hudson Mills and Dexter-Huron Metroparks have river access, trails and, at Hudson Mills, a golf course.</p>"""},
    ],
    "taxes_html": """<p>Dexter schools come with very different tax bills depending on where the house sits. A Scio Township address with Dexter schools runs about <b>[[taxdiff:dexter-city:scio-dexter:median]] a year less</b> than the city on a [[median]] home.</p>""",
    "schools_html": """<p><b>Dexter Community Schools</b> serves the city and a wide rural area in Washtenaw and Livingston counties. Some Dexter mailing addresses fall in Chelsea, Pinckney or Ann Arbor schools instead.</p>""",
    "commute_html": """<p>Dexter-Ann Arbor Road and Jackson Avenue lead into Ann Arbor, and I-94 is a few minutes south of town. There's no regular bus service, so plan on driving or biking the trail.</p>""",
    "take_html": """<p><b>Look at the townships for the same schools and lower taxes.</b> Scio, Webster and Lima all have Dexter-school addresses at 34 to 36 mills.</p>
<p><b>Acreage homes need extra homework.</b> Well, septic, propane, outbuildings and sometimes a survey. I'll put the right contingencies in the offer so you're not guessing.</p>
<p><b>New construction:</b> builder contracts favor the builder. Bring your own agent to the first visit and I'll review the contract, the allowances and the warranty before you sign.</p>""",
    "faqs": [
        ("How much do homes cost in Dexter, MI?",
         "The median sale price in ZIP 48130 was [[median]] for the three months ending June 2026, the highest of the towns in this guide."),
        ("What are property taxes in Dexter?",
         "The City of Dexter's 2025 homestead rate is [[mills:dexter-city]] mills, about [[tax:dexter-city:median]] a year on a [[median]] home after the sale. Scio Township with Dexter schools is [[mills:scio-dexter]] mills."),
        ("When did Dexter become a city?",
         "Dexter was a village from 1830 and incorporated as a city in 2014."),
        ("Is there a trail from Dexter to Ann Arbor?",
         "Yes. Washtenaw County's Border-to-Border Trail runs through Dexter and along the Huron River toward Ann Arbor through the Metroparks."),
    ],
    "sources": [("Redfin, ZIP 48130 housing market", "https://www.redfin.com/zipcode/48130/housing-market"),
                ("Wikipedia, Dexter, Michigan", "https://en.wikipedia.org/wiki/Dexter,_Michigan")],
    "nearby": ["chelsea", "ann-arbor", "saline", "pittsfield-township"],
},

# ------------------------------------------------------------------------------------------------ Chelsea
{
    "slug": "chelsea", "name": "Chelsea", "data_id": "chelsea",
    "title": "Living in Chelsea, MI: Homes, Taxes, Schools & Commute",
    "description": "Buying in Chelsea, MI: downtown, the Purple Rose Theatre, Chelsea School District, current home prices, city vs. township taxes and the I-94 commute to Ann Arbor.",
    "kicker": "Town guide · City of Chelsea", "h1": "Living in Chelsea",
    "lede": "A small-city downtown on I-94, the Purple Rose Theatre, the Jiffy mix plant and state recreation land in every direction. What it costs and what to check.",
    "card": "A small-city downtown on I-94 with lakes and state land nearby, 25 minutes from Ann Arbor.",
    "tags": ["smalltown", "water", "trails"], "match_why": "A small city with lakes and state land nearby, on I-94",
    "commute": {"a2": 25, "emu": 30, "dtw": 40, "det": 60},
    "tax_rows": ["chelsea-city", "lima-chelsea", "sylvan-chelsea", "lyndon-chelsea", "dexter-twp-chelsea"],
    "intro": """<p class="lead-in">Chelsea is a city of about 5,500 people on I-94, about 15 miles west of Ann Arbor. It's home to Jeff Daniels' Purple Rose Theatre and the Chelsea Milling Company, maker of Jiffy mix, and it's surrounded by lakes and state recreation land. The median sale price was <b>[[median]]</b> for the three months ending July 2026, up 7.7% from a year earlier.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>Near downtown, older houses sit on walkable streets. Around them are subdivisions and condos from the last few decades, and out in Lima, Sylvan, Lyndon and Dexter townships you'll find homes on acreage and on the area's many small lakes. Lake homes, older farmhouses and new construction all show up in the same search.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>Chelsea's downtown has restaurants, shops and the Purple Rose. The Border-to-Border Trail runs through the city, and the Waterloo and Pinckney state recreation areas, with lakes, trails and campgrounds, are a short drive. Chelsea Hospital is in town, and I-94 makes Ann Arbor a straight 25-minute drive and Jackson about the same in the other direction.</p>"""},
    ],
    "taxes_html": """<p>The townships around Chelsea run 10 to 16 mills below the city with the same Chelsea schools. On a [[median]] home, a Lima Township address saves about <b>[[taxdiff:chelsea-city:lima-chelsea:median]] a year</b> over the city.</p>""",
    "schools_html": """<p><b>Chelsea School District</b> serves the city and the surrounding rural townships. Some nearby addresses are in Dexter, Stockbridge or Manchester schools instead.</p>""",
    "commute_html": """<p>Chelsea sits right on I-94. Ann Arbor is about 25 minutes east, and the drive to the airport is about 40. There's no regular commuter bus to Ann Arbor.</p>""",
    "take_html": """<p><b>Lake homes need lake questions.</b> Ask about the lake association, any special assessments for weed control or dams, the shoreline, the septic system and flood insurance. I'll get answers before your inspection period runs out.</p>
<p><b>Compare the commute honestly.</b> Twenty-five minutes on I-94 twice a day is the trade for more land and a lower price than Dexter.</p>""",
    "faqs": [
        ("How far is Chelsea from Ann Arbor?",
         "About 15 miles, or roughly 25 minutes on I-94 outside rush hour."),
        ("What are property taxes in Chelsea, MI?",
         "The City of Chelsea's 2025 homestead rate is [[mills:chelsea-city]] mills, about [[tax:chelsea-city:median]] a year on a [[median]] home after the sale. Townships nearby with Chelsea schools run about 31 to 37 mills."),
        ("How much do homes cost in Chelsea?",
         "The median sale price was [[median]] for the three months ending July 2026, according to Redfin."),
        ("When did Chelsea become a city?",
         "Chelsea became a village in 1889 and incorporated as a city in 2004."),
    ],
    "sources": [("Redfin, Chelsea housing market", "https://www.redfin.com/city/3884/MI/Chelsea/housing-market"),
                ("Wikipedia, Chelsea, Michigan", "https://en.wikipedia.org/wiki/Chelsea,_Michigan")],
    "nearby": ["dexter", "ann-arbor", "saline"],
},

# ------------------------------------------------------------------------------------------------ Milan
{
    "slug": "milan", "name": "Milan", "data_id": "milan",
    "title": "Living in Milan, MI: Homes, Taxes, Schools & Commute",
    "description": "Buying in Milan, MI: a historic Main Street on US-23, Milan Area Schools, current home prices, Washtenaw vs. Monroe County taxes and the drive to Ann Arbor.",
    "kicker": "Town guide · City of Milan", "h1": "Living in Milan",
    "lede": "A National Register Main Street on US-23, about 25 minutes south of Ann Arbor, with prices that still work for first-time buyers. What to know before you buy.",
    "card": "A historic Main Street on US-23 with prices that still work for first-time buyers.",
    "tags": ["smalltown", "lowtax", "historic"], "match_why": "A small town with lower prices, 25 minutes from Ann Arbor on US-23",
    "commute": {"a2": 25, "emu": 22, "dtw": 30, "det": 50},
    "tax_rows": ["milan-city", "york-milan", "augusta-milan", "saline-twp-milan", "pitt-milan"],
    "intro": """<p class="lead-in">Milan is a city of about 6,000 people on US-23, about 16 miles south of Ann Arbor. It straddles two counties: the older core is in Washtenaw County and the rest is in Monroe County. Its Main Street Historic District is on the National Register, and the median sale price was <b>[[median]]</b> for the three months ending August 2026, up 5.8% from a year earlier.</p>
<p>I helped a first-time buyer into their first home in Milan this year. It's one of the places where a starter house near Ann Arbor still makes sense.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>Older houses line the streets around downtown, along with mid-century ranches, newer subdivisions on the edges and rural homes on acreage in York, Augusta and London townships. Landmarks like the 1888 Hack House and the 1897 fire barn give downtown its character.</p>"""},
        {"id": "two-counties", "toc": "Two counties", "h2": "Two counties, two tax bills",
         "html": """<p>Because Milan crosses the Washtenaw-Monroe county line, the same city can carry different county taxes depending on which side a house is on. The rates below are for the Washtenaw side and the Washtenaw townships around it. If you're looking at a Monroe County address, ask me for that parcel's actual bill.</p>"""},
    ],
    "taxes_html": """<p>The townships around Milan with Milan schools run 35 to 41 mills, well below the city's <b>[[mills:milan-city]]</b>.</p>""",
    "schools_html": """<p><b>Milan Area Schools</b> serves the city and parts of the surrounding townships in both counties. All of its schools are within the city limits.</p>""",
    "commute_html": """<p>US-23 runs along the city's east edge, so Ann Arbor is a straight shot north and the Toledo area is south. The airport is about 30 minutes.</p>""",
    "take_html": """<p><b>First-time buyers: look at Milan with MSHDA in mind.</b> Prices here fit Michigan's MI Home Loan and down payment programs well. <a href="first-time-home-buyer-michigan/">See what's available</a>.</p>
<p><b>Check the county.</b> Washtenaw and Monroe County addresses have different rates and, for rural parcels, sometimes different rules. I'll pull the real tax bill for any house you like.</p>""",
    "faqs": [
        ("What county is Milan, MI in?",
         "Both. Milan lies in Washtenaw and Monroe counties, with most of the older town center on the Washtenaw side."),
        ("How far is Milan from Ann Arbor?",
         "About 16 miles south on US-23, or roughly 25 minutes."),
        ("What are property taxes in Milan?",
         "On the Washtenaw County side, the City of Milan's 2025 homestead rate is [[mills:milan-city]] mills, about [[tax:milan-city:median]] a year on a [[median]] home after the sale. Monroe County parcels differ; check the specific bill."),
        ("How much do homes cost in Milan?",
         "The median sale price was [[median]] for the three months ending August 2026, according to Redfin."),
    ],
    "sources": [("Redfin, Milan housing market", "https://www.redfin.com/city/13941/MI/Milan/housing-market"),
                ("Wikipedia, Milan, Michigan", "https://en.wikipedia.org/wiki/Milan,_Michigan")],
    "nearby": ["saline", "ypsilanti-township", "pittsfield-township", "belleville"],
},

# ------------------------------------------------------------------------------------------------ Belleville
{
    "slug": "belleville", "name": "Belleville", "data_id": "belleville",
    "title": "Living in Belleville, MI: Belleville Lake, Taxes, Schools & Commute",
    "description": "Buying in Belleville and Van Buren Township, MI: Belleville Lake, Van Buren schools, Wayne County tax rates, current prices and the short drive to Detroit Metro Airport.",
    "kicker": "Town guide · Belleville and Van Buren Township", "h1": "Living in Belleville",
    "lede": "Belleville Lake, Wayne County tax rates and the airport ten minutes away. A guide to Belleville and Van Buren Township for buyers coming from the Ann Arbor side.",
    "card": "Belleville Lake, lower Wayne County taxes and about ten minutes to Metro Airport.",
    "tags": ["water", "lowtax", "newer"], "match_why": "Lake living, lower taxes and the shortest drive to the airport",
    "commute": {"a2": 28, "emu": 18, "dtw": 12, "det": 30},
    "tax_rows": ["belleville-city", "vb-twp-vb", "vb-twp-lincoln"],
    "intro": """<p class="lead-in">Belleville is a small Wayne County city of about 4,000 people on Belleville Lake, the largest inland lake in Wayne County, formed by damming the Huron River. Van Buren Township surrounds it, with subdivisions, condos and lake homes. The median sale price in ZIP 48111 was <b>[[median]]</b> for the three months ending June 2026.</p>
<p>For buyers coming from the Ann Arbor side, Belleville has two big draws: it's about ten minutes from Detroit Metro Airport, and Wayne County tax rates here run well below Washtenaw's cities: <b>[[mills:belleville-city]] homestead mills</b> in the city.</p>""",
    "market_after": "homes",
    "sections": [
        {"id": "homes", "toc": "The houses", "h2": "The houses you'll find",
         "html": """<p>The city has older houses near Main Street and the lake. Van Buren Township adds subdivisions and condos from the last few decades, plus lakefront homes and condos on Belleville Lake. Lake homes come with their own checklist: the seawall, docks, flood zones and insurance.</p>"""},
        {"id": "living", "toc": "What it's like", "h2": "What it's like",
         "html": """<p>Belleville Lake is the center of it, for boating, fishing and the lakefront parks. Downtown Belleville has local restaurants and shops along Main Street. I-94 runs along the north side of the city, so the airport is close, Ypsilanti is about 15 to 20 minutes west, and downtown Detroit is about 30 minutes east.</p>"""},
    ],
    "taxes_html": """<p>Belleville and Van Buren Township are in Wayne County, so they don't share Washtenaw's county millages. That's a big part of why the rates are lower than nearby Washtenaw cities.</p>""",
    "schools_html": """<p><b>Van Buren Public Schools</b> serves Belleville and most of Van Buren Township. Parts of the township are in <b>Lincoln Consolidated Schools</b>, which carries a higher tax rate.</p>""",
    "commute_html": """<p>I-94 runs right past the city. Detroit Metro Airport is about 12 minutes away and I-275 is close, which makes Belleville a common pick for people who fly for work or commute toward Detroit's western suburbs.</p>""",
    "take_html": """<p><b>If you fly a lot or split time between Ann Arbor and Detroit, put Belleville on the list.</b> The airport drive alone changes the math for some buyers.</p>
<p><b>Lake homes:</b> ask for the flood zone determination and an insurance quote before your inspection period ends. Those two numbers can move your monthly cost more than the price does.</p>""",
    "faqs": [
        ("What county is Belleville, MI in?",
         "Wayne County. Belleville is about 29 miles southwest of downtown Detroit, and Van Buren Township around it borders Washtenaw County's Ypsilanti Township to the west."),
        ("How far is Belleville from Detroit Metro Airport?",
         "About 10 to 15 minutes by I-94."),
        ("What are property taxes in Belleville?",
         "The City of Belleville's 2025 homestead rate is [[mills:belleville-city]] mills, about [[tax:belleville-city:median]] a year on a [[median]] home after the sale. Van Buren Township with Van Buren schools is [[mills:vb-twp-vb]] mills."),
        ("What school district serves Belleville?",
         "Van Buren Public Schools serves the city and most of Van Buren Township. Some township addresses are in Lincoln Consolidated Schools."),
    ],
    "sources": [("Redfin, ZIP 48111 housing market", "https://www.redfin.com/zipcode/48111/housing-market"),
                ("Wikipedia, Belleville, Michigan", "https://en.wikipedia.org/wiki/Belleville,_Michigan")],
    "nearby": ["ypsilanti-township", "ypsilanti", "milan", "ford-lake"],
},
]

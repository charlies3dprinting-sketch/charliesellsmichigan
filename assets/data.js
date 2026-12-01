/* Site content and market data. Update numbers here; every page reads from this file. */
window.SITE = {
  name: "Charlie Cook",
  phone: "(734) 347-0870",
  phoneRaw: "7343470870",
  email: "youragentcharlie@gmail.com",
  brokerage: "Household Real Estate",
  brokerageAddress: "41800 Hayes Rd, Clinton Twp, MI 48038",
  mloNmls: "2580558",
  mloCompany: "Cranbrook Loans",
  mloCompanyNmls: "", /* add Cranbrook Loans' company NMLS ID here; the footer shows it once filled in */

  /* Booking: paste a Google Calendar appointment-schedule link here to add a "Pick an exact time" button. */
  bookingUrl: "",

  links: {
    search: "https://householdrealestate.com/a/charliecook/estatik-search/",
    rentals: "https://householdrealestate.com/a/charliecook/property-category/lease/",
    avm: "https://householdrealestate.com/a/charliecook/avm/",
    taxMap: "https://householdrealestate.com/a/charliecook/property-tax-and-school-district-map/",
    zillow: "https://www.zillow.com/profile/youragentcharlie",
    facebook: "https://www.facebook.com/CharlieCookHouseholdRealEstate",
    mshda: "https://www.michigan.gov/mshda/homeownership/mi-10k-dpa-loan"
  },

  /* Zillow agent profile, checked Nov 20, 2026 */
  stats: { sales: 72, salesLast12: 19, reviews: 37, rating: "5.0", since: 2017 },

  /* Freddie Mac PMMS, week of Nov 19, 2026 */
  rate: { thirty: 7.28, fifteen: 6.66, asOf: "Nov 19, 2026" },

  /* Property tax after it resets, as % of purchase price per year: homestead millage x taxable value of about 47% of price.
     Ann Arbor city 2025 PRE 52.67 mills; Ypsilanti Twp 2024 PRE 47.8-50.5 mills; non-PRE about 16-18 mills higher. */
  taxPresets: [
    { id: "a2", label: "Ann Arbor city", pct: 2.5 },
    { id: "ypt", label: "Ypsilanti Twp", pct: 2.2 }
  ],
  /* What a typical current bill looks like before it resets: Washtenaw County average effective rate (SmartAsset, 2026). */
  typicalTaxPct: 1.47,

  /* Median sale prices. Map positions are projected from real lat/long. */
  areas: [
    { id: "dexter", page: "dexter/", name: "Dexter", zip: "48130", median: 565000, yoy: 10.5, period: "3 mo. ending Jun 2026", source: "Redfin, ZIP 48130", x: 76, y: 36, short: "Dexter", lx: 88, ly: 33, la: "start",
      vibe: "Village downtown on the Huron, Mill Creek Park, and newer builds on the edges." },
    { id: "a2", page: "ann-arbor/", name: "Ann Arbor", zip: "City", median: 502500, yoy: null, period: "Jun 2026", source: "Zillow, city of Ann Arbor", x: 255, y: 132, short: "Ann Arbor", lx: 243, ly: 128, la: "end",
      vibe: "Tree Town. Walkable downtown, Kerrytown, the Huron River trails and U-M." },
    { id: "saline", page: "saline/", name: "Saline", zip: "48176", median: 500000, yoy: 0.0, period: "3 mo. ending Aug 2026", source: "Redfin, ZIP 48176", x: 207, y: 321, short: "Saline", lx: 219, ly: 318, la: "start",
      vibe: "Small-town Main Street and newer neighborhoods, about 15 minutes to Ann Arbor." },
    { id: "pittsfield", page: "pittsfield-township/", name: "Pittsfield & South A2", zip: "48108", median: 449000, yoy: 6.9, period: "3 mo. ending Aug 2026", source: "Redfin, ZIP 48108", x: 307, y: 216, short: "Pittsfield", lx: 295, ly: 224, la: "end",
      vibe: "Ann Arbor mailing address, big parks, and a short drive to everything." },
    { id: "ypsitwp", page: "ypsilanti-township/", name: "West Ypsi & Ypsi Twp", zip: "48197", median: 363000, yoy: 2.7, period: "3 mo. ending Aug 2026", source: "Redfin, ZIP 48197", x: 378, y: 262, short: "W. Ypsi", lx: 378, ly: 286, la: "middle",
      vibe: "Newer subdivisions, Ford Lake, and quick hops onto I-94." },
    { id: "belleville", page: "belleville/", name: "Belleville", zip: "48111", median: 355000, yoy: -1.4, period: "3 mo. ending Jun 2026", source: "Redfin, ZIP 48111", x: 575, y: 274, short: "Belleville", lx: 575, ly: 297, la: "middle",
      vibe: "Belleville Lake, more house for the money, and 10 minutes to Metro Airport." },
    { id: "ypsi", page: "ypsilanti/", name: "Ypsilanti", zip: "City", median: 270000, yoy: -3.2, period: "3 mo. ending Aug 2026", source: "Redfin, city of Ypsilanti", x: 414, y: 198, short: "Ypsilanti", lx: 426, ly: 192, la: "start",
      vibe: "Depot Town, Water Street, EMU and some of the best old houses in the county." },
    /* Not on the homepage map (they sit past its edges), but listed on the neighborhood pages */
    { id: "chelsea", page: "chelsea/", name: "Chelsea", zip: "City", median: 382309, yoy: 7.7, period: "3 mo. ending Jul 2026", source: "Redfin, city of Chelsea", map: false, short: "Chelsea",
      vibe: "Small-city downtown, the Purple Rose Theatre and quick access to state recreation land." },
    { id: "milan", page: "milan/", name: "Milan", zip: "City", median: 340000, yoy: 5.8, period: "3 mo. ending Aug 2026", source: "Redfin, city of Milan", map: false, short: "Milan",
      vibe: "A historic Main Street on US-23, about 25 minutes south of Ann Arbor." }
  ],

  testimonials: [
    { name: "Adam Woelber", role: "Buyer", date: "June 2023",
      quote: "He did a great job of leveraging every variable to get us an accepted offer, even though we weren't the highest bid." },
    { name: "Chris Ahern", role: "Seller and buyer", date: "May 2023",
      quote: "Charlie went above and beyond to make sure everything was a success, which it was!" },
    { name: "Meng Hao", role: "Condo buyer", date: "June 2023",
      quote: "If you are looking for someone to make this whole process look easy, Charlie is the man!" }
  ],

  /* Recent Zillow reviews (all 5 stars). Shown as facts only; the full text lives on Zillow. */
  recentReviews: [
    { name: "Talayah M.", what: "Bought a home in Livonia", note: "VA loan", date: "Oct 2026" },
    { name: "Michael L.", what: "First home, Milan", note: "first-time buyer", date: "Jul 2026" },
    { name: "Claus T.", what: "Sold a home in Ypsilanti", note: "seller", date: "Jun 2026" },
    { name: "Mark S.", what: "First home, Westland", note: "first-time buyer", date: "Jun 2026" },
    { name: "Emily G.", what: "First condo, Ann Arbor", note: "first-time buyer", date: "Mar 2026" },
    { name: "Carrie R.", what: "Sold a condo in Plymouth", note: "first-time seller", date: "Jan 2026" }
  ]
};

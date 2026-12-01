/* Property tax rates (mills), 2025 summer + winter totals. Every page that shows a tax figure reads from this file.
   Source: Transnation Title's 2025 millage compilation for Washtenaw and Wayne counties, checked against the City of
   Ann Arbor's 2025 levy sheet (52.6657 / 68.6263). PRE = principal residence (homestead); non-PRE adds about 18 school mills.
   A few parcels with school "transfer" rates and community-college splits are left out; their bills show the exact rate. */
window.TAXES = {
  year: 2025,
  sevPct: 47, /* taxable value the year after a sale, as % of the price: SEV is half of market value, set from older sales */
  cpi2026: 2.7, /* 2026 cap on taxable value increases for owners who don't sell (State Tax Commission inflation rate multiplier) */
  sources: [
    { label: "Transnation Title, 2025 Washtenaw County millage rates", url: "https://transnationtitle.com/wp-content/uploads/pdfs/millage_rates/2025/WASHTENAW-2025.PDF" },
    { label: "Transnation Title, 2025 Wayne County millage rates", url: "https://transnationtitle.com/wp-content/uploads/pdfs/millage_rates/2025/WAYNE-2025.PDF" },
    { label: "City of Ann Arbor, mills levied for 2025", url: "https://www.a2gov.org/media/vsdaodpz/principal-real-property-tax-rate-mills-levied-for-2025.pdf" },
    { label: "City of Ypsilanti, 2026 Board of Review FAQ (uncapping and the 2.7% cap)", url: "https://cityofypsilanti.com/DocumentCenter/View/5291/2026-FAQ-BOARD-OF-REVIEW-003pdf" }
  ],
  /* id: stable key used by the area pages. unit: what the tax bill calls the place. */
  rows: [
    { id: "a2-city", county: "Washtenaw", unit: "City of Ann Arbor", school: "Ann Arbor Public Schools", pre: 52.6657, non: 68.6263 },
    { id: "ypsi-city", county: "Washtenaw", unit: "City of Ypsilanti", school: "Ypsilanti Community Schools", pre: 63.2948, non: 81.2948 },
    { id: "saline-city", county: "Washtenaw", unit: "City of Saline", school: "Saline Area Schools", pre: 48.5525, non: 66.5525 },
    { id: "dexter-city", county: "Washtenaw", unit: "City of Dexter", school: "Dexter Community Schools", pre: 48.9002, non: 66.9002 },
    { id: "chelsea-city", county: "Washtenaw", unit: "City of Chelsea", school: "Chelsea School District", pre: 47.0139, non: 65.0139 },
    { id: "milan-city", county: "Washtenaw", unit: "City of Milan", school: "Milan Area Schools", pre: 51.9861, non: 69.9555 },
    { id: "manchester-city", county: "Washtenaw", unit: "City of Manchester", school: "Manchester Community Schools", pre: 46.2508, non: 64.2508 },
    { id: "barton-hills", county: "Washtenaw", unit: "Village of Barton Hills", school: "Ann Arbor Public Schools", pre: 49.5586, non: 65.5192 },

    { id: "ypsi-twp-ycs", county: "Washtenaw", unit: "Ypsilanti Township", school: "Ypsilanti Community Schools", pre: 47.4864, non: 65.4864 },
    { id: "ypsi-twp-wr", county: "Washtenaw", unit: "Ypsilanti Township", school: "Ypsilanti Community Schools (former Willow Run area)", pre: 50.1364, non: 68.1364 },
    { id: "ypsi-twp-lincoln", county: "Washtenaw", unit: "Ypsilanti Township", school: "Lincoln Consolidated Schools", pre: 49.9633, non: 67.9633 },
    { id: "ypsi-twp-vb", county: "Washtenaw", unit: "Ypsilanti Township", school: "Van Buren Public Schools", pre: 45.1543, non: 63.1543 },

    { id: "pitt-aaps", county: "Washtenaw", unit: "Pittsfield Township", school: "Ann Arbor Public Schools", pre: 40.0936, non: 56.0542 },
    { id: "pitt-saline", county: "Washtenaw", unit: "Pittsfield Township", school: "Saline Area Schools", pre: 39.2007, non: 57.2007 },
    { id: "pitt-milan", county: "Washtenaw", unit: "Pittsfield Township", school: "Milan Area Schools", pre: 40.9782, non: 58.9476 },

    { id: "sup-aaps", county: "Washtenaw", unit: "Superior Township", school: "Ann Arbor Public Schools", pre: 39.6744, non: 55.6350 },
    { id: "sup-ycs", county: "Washtenaw", unit: "Superior Township", school: "Ypsilanti Community Schools", pre: 38.6998, non: 56.6998 },
    { id: "sup-wr", county: "Washtenaw", unit: "Superior Township", school: "Ypsilanti Community Schools (former Willow Run area)", pre: 41.3498, non: 59.3498 },
    { id: "sup-pccs", county: "Washtenaw", unit: "Superior Township", school: "Plymouth-Canton (Schoolcraft College area)", pre: 34.5770, non: 52.5770 },
    { id: "sup-pccs-w", county: "Washtenaw", unit: "Superior Township", school: "Plymouth-Canton (Washtenaw CC area)", pre: 35.6499, non: 53.6499 },

    { id: "a2-twp", county: "Washtenaw", unit: "Ann Arbor Township", school: "Ann Arbor Public Schools", pre: 38.0586, non: 54.0192 },
    { id: "scio-aaps", county: "Washtenaw", unit: "Scio Township", school: "Ann Arbor Public Schools", pre: 35.1075, non: 51.0681 },
    { id: "scio-dexter", county: "Washtenaw", unit: "Scio Township", school: "Dexter Community Schools", pre: 34.3204, non: 52.3204 },
    { id: "lodi-aaps", county: "Washtenaw", unit: "Lodi Township", school: "Ann Arbor Public Schools", pre: 34.6100, non: 50.5706 },
    { id: "lodi-dexter", county: "Washtenaw", unit: "Lodi Township", school: "Dexter Community Schools", pre: 33.8229, non: 51.8229 },
    { id: "lodi-saline", county: "Washtenaw", unit: "Lodi Township", school: "Saline Area Schools", pre: 33.7171, non: 51.7171 },
    { id: "saline-twp-saline", county: "Washtenaw", unit: "Saline Township", school: "Saline Area Schools", pre: 33.6799, non: 51.6799 },
    { id: "saline-twp-milan", county: "Washtenaw", unit: "Saline Township", school: "Milan Area Schools", pre: 35.4574, non: 53.4268 },
    { id: "saline-twp-clinton", county: "Washtenaw", unit: "Saline Township", school: "Clinton Community Schools", pre: 31.7735, non: 49.7735 },
    { id: "york-lincoln", county: "Washtenaw", unit: "York Township", school: "Lincoln Consolidated Schools", pre: 33.9886, non: 51.9886 },
    { id: "york-milan", county: "Washtenaw", unit: "York Township", school: "Milan Area Schools", pre: 35.7974, non: 53.7668 },
    { id: "york-saline", county: "Washtenaw", unit: "York Township", school: "Saline Area Schools", pre: 36.5146, non: 54.5146 },
    { id: "augusta-lincoln", county: "Washtenaw", unit: "Augusta Township", school: "Lincoln Consolidated Schools", pre: 34.9528, non: 52.9528 },
    { id: "augusta-milan", county: "Washtenaw", unit: "Augusta Township", school: "Milan Area Schools", pre: 36.7616, non: 54.7310 },
    { id: "dexter-twp-dexter", county: "Washtenaw", unit: "Dexter Township", school: "Dexter Community Schools", pre: 36.8924, non: 54.8924 },
    { id: "dexter-twp-chelsea", county: "Washtenaw", unit: "Dexter Township", school: "Chelsea School District", pre: 36.4997, non: 54.4997 },
    { id: "dexter-twp-pinckney", county: "Washtenaw", unit: "Dexter Township", school: "Pinckney Community Schools", pre: 34.4401, non: 52.4401 },
    { id: "lima-chelsea", county: "Washtenaw", unit: "Lima Township", school: "Chelsea School District", pre: 36.6260, non: 52.6260 },
    { id: "lima-dexter", county: "Washtenaw", unit: "Lima Township", school: "Dexter Community Schools", pre: 35.0187, non: 53.0187 },
    { id: "sylvan-chelsea", county: "Washtenaw", unit: "Sylvan Township", school: "Chelsea School District", pre: 34.7913, non: 52.7913 },
    { id: "lyndon-chelsea", county: "Washtenaw", unit: "Lyndon Township", school: "Chelsea School District", pre: 37.4014, non: 55.4014 },
    { id: "lyndon-stockbridge", county: "Washtenaw", unit: "Lyndon Township", school: "Stockbridge Community Schools", pre: 34.1600, non: 52.1600 },
    { id: "freedom-chelsea", county: "Washtenaw", unit: "Freedom Township", school: "Chelsea School District", pre: 31.8760, non: 49.8786 },
    { id: "freedom-dexter", county: "Washtenaw", unit: "Freedom Township", school: "Dexter Community Schools", pre: 33.1537, non: 51.1537 },
    { id: "freedom-saline", county: "Washtenaw", unit: "Freedom Township", school: "Saline Area Schools", pre: 33.0479, non: 51.0479 },
    { id: "freedom-manchester", county: "Washtenaw", unit: "Freedom Township", school: "Manchester Community Schools", pre: 33.0801, non: 51.0801 },
    { id: "webster-dexter", county: "Washtenaw", unit: "Webster Township", school: "Dexter Community Schools", pre: 35.7973, non: 53.7973 },
    { id: "webster-aaps", county: "Washtenaw", unit: "Webster Township", school: "Ann Arbor Public Schools", pre: 36.5844, non: 52.5450 },
    { id: "webster-pinckney", county: "Washtenaw", unit: "Webster Township", school: "Pinckney Community Schools", pre: 31.4636, non: 49.4636 },
    { id: "webster-wl", county: "Washtenaw", unit: "Webster Township", school: "Whitmore Lake Public Schools", pre: 36.5146, non: 54.5146 },
    { id: "northfield-wl", county: "Washtenaw", unit: "Northfield Township", school: "Whitmore Lake Public Schools", pre: 42.9734, non: 60.9734 },
    { id: "northfield-aaps", county: "Washtenaw", unit: "Northfield Township", school: "Ann Arbor Public Schools", pre: 41.2259, non: 57.1865 },
    { id: "northfield-dexter", county: "Washtenaw", unit: "Northfield Township", school: "Dexter Community Schools", pre: 42.2561, non: 60.2561 },
    { id: "northfield-sl", county: "Washtenaw", unit: "Northfield Township", school: "South Lyon Community Schools", pre: 35.4789, non: 53.4789 },
    { id: "salem-aaps", county: "Washtenaw", unit: "Salem Township", school: "Ann Arbor Public Schools", pre: 32.6946, non: 48.6552 },
    { id: "salem-northville", county: "Washtenaw", unit: "Salem Township", school: "Northville Public Schools", pre: 26.9805, non: 44.9805 },
    { id: "salem-sl", county: "Washtenaw", unit: "Salem Township", school: "South Lyon (Washtenaw CC area)", pre: 28.4843, non: 46.4843 },
    { id: "bridgewater-saline", county: "Washtenaw", unit: "Bridgewater Township", school: "Saline Area Schools", pre: 33.0983, non: 51.0983 },
    { id: "bridgewater-clinton", county: "Washtenaw", unit: "Bridgewater Township", school: "Clinton Community Schools", pre: 32.1909, non: 50.1909 },
    { id: "manchester-twp", county: "Washtenaw", unit: "Manchester Township", school: "Manchester Community Schools", pre: 33.8571, non: 51.8571 },
    { id: "sharon-manchester", county: "Washtenaw", unit: "Sharon Township", school: "Manchester Community Schools", pre: 32.1523, non: 50.1523 },
    { id: "sharon-chelsea", county: "Washtenaw", unit: "Sharon Township", school: "Chelsea School District", pre: 30.9508, non: 48.9508 },

    { id: "belleville-city", county: "Wayne", unit: "City of Belleville", school: "Van Buren Public Schools", pre: 37.8841, non: 55.8841 },
    { id: "vb-twp-vb", county: "Wayne", unit: "Van Buren Township", school: "Van Buren Public Schools", pre: 36.6391, non: 54.6391 },
    { id: "vb-twp-lincoln", county: "Wayne", unit: "Van Buren Township", school: "Lincoln Consolidated Schools", pre: 41.4481, non: 59.4481 },
    { id: "canton-pccs", county: "Wayne", unit: "Canton Township", school: "Plymouth-Canton Community Schools", pre: 30.1246, non: 48.1246 },
    { id: "canton-ww", county: "Wayne", unit: "Canton Township", school: "Wayne-Westland Community Schools", pre: 32.5026, non: 50.5026 },
    { id: "canton-vb", county: "Wayne", unit: "Canton Township", school: "Van Buren Public Schools", pre: 31.7600, non: 49.7600 }
  ]
};

# Backlog (highest value first)

## Can do autonomously
- [ ] Vietnamese version of all pages (/vi/), with language switch
- [x] Visible FAQ + FAQPage structured data on home (6 Q) and every ward page (4 Q, numbers from data/calc) (2026-12-06)
- [x] Age 40-64 option in the calculator and compare page (long-term care insurance 1.62%) (2026-12-20)
- [ ] Bonus input and annual view
- [x] "Compare two wards" page (side-by-side) (2026-11-29)
- [x] Guides: "Year-2 resident tax shock", "Reading a Japanese payslip" (2026-12-13, /guide/, numbers from calc.js)
- [x] Guide: "Pension refund when leaving Japan" (2026-12-20). Re-check each month: cabinet-order dates for the re-entry restriction and the 8-year cap; national pension amounts change every April.
- [x] Structured data (FAQ / Dataset) for search (2026-11-29)
- [x] Open Graph share image (2026-11-29)
- [x] One credited Commons photo per ward (hero + first sight)
- [ ] Add 2nd and 3rd sight photos per ward (Commons, verify author and licence on file page)
- [ ] Fill missing author/licence names in data/photos.json
- [ ] Room-type rent per ward (e-Stat table 113-2) once data can be fetched

- [ ] Weekly food-photo task (ward_dishes / local_picks) not possible since 2026-11-29: shell proxy blocks commons.wikimedia.org, and WebFetch returns "url_not_found" for Commons pages found by search (2026-12-20), so width/author cannot be verified. Owner: run it once in a session with a browser, or allow commons.wikimedia.org and upload.wikimedia.org in the network settings. Lead: "File:Takagiya shinise shibamata 2009.JPG" (Katsushika).
- [ ] Crime: MPD already offers Jan-Nov 2026 cumulative counts (provisional); switch to full-year 2026 when published.
- Tip: official pages open with WebFetch when the URL was first found by WebSearch (allowed_domains).
- [x] Population correction of 2026-09-10 concerns Oshima-machi only; no ward data affected (2026-12-20)

- [x] 2027 withholding rules in calc.js; switches by date on Jan 1, 2027 JST (2026-12-20). First run in January: rebuild so worked examples in text and FAQ also use the 2027 tables.

## Needs the owner's decision (propose, do not do)
- Web analytics (privacy-friendly, free tier) to see traffic
- Google AdSense / affiliate programs (rental, SIM, money transfer)
- Custom domain (about ¥1,500–3,000/year)
- Google Search Console registration (submit sitemap)
- Named restaurants with ratings: needs Google Places API (billing account) or manual curation; awaiting owner decision.
- Check A8 report monthly: compare BX3J6 vs BWVTE clicks; move the better one to all above-average wards.
- Local picks missing for Ota, Setagaya, Itabashi, Katsushika, Edogawa: find a Commons photo (>=960px) of a named shop in the ward and add to data/local_picks.json.

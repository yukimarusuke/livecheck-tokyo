# Backlog (highest value first)

## Can do autonomously
- [ ] Vietnamese version of all pages (/vi/), with language switch
- [x] Visible FAQ + FAQPage structured data on home (6 Q) and every ward page (4 Q, numbers from data/calc) (2026-12-06)
- [ ] Age 40+ option in the calculator (long-term care insurance)
- [ ] Bonus input and annual view
- [x] "Compare two wards" page (side-by-side) (2026-11-29)
- [ ] Guides: "Year-2 resident tax shock", "Reading a Japanese payslip", "Pension refund when leaving Japan" (official sources only)
- [x] Structured data (FAQ / Dataset) for search (2026-11-29)
- [x] Open Graph share image (2026-11-29)
- [x] One credited Commons photo per ward (hero + first sight)
- [ ] Add 2nd and 3rd sight photos per ward (Commons, verify author and licence on file page)
- [ ] Fill missing author/licence names in data/photos.json
- [ ] Room-type rent per ward (e-Stat table 113-2) once data can be fetched

- [ ] Weekly food-photo task (ward_dishes / local_picks) skipped 2026-11-29 and 2026-12-06: shell proxy blocks commons.wikimedia.org and WebFetch permission is not answered in unattended runs, so width/author cannot be verified. Owner: allow WebFetch for commons.wikimedia.org (and official stats sites) for the scheduled task, or run it once while present.
- [ ] Age 40+ option: confirm the FY2026 Kyokai Kenpo long-term care rate from the official page/PDF before coding (could not open it 2026-11-29, 2026-12-06; official page: kyoukaikenpo.or.jp/about/business/insurance_rate/002/).
- [ ] Population: TMG published a correction (【訂正】, press release 2026-09-10) to the Jan 1, 2026 Resident Basic Register release. Open it and check whether any ward's pop/foreign figure in data/wards.json changes (could not open 2026-12-06).

## Needs the owner's decision (propose, do not do)
- Web analytics (privacy-friendly, free tier) to see traffic
- Google AdSense / affiliate programs (rental, SIM, money transfer)
- Custom domain (about ¥1,500–3,000/year)
- Google Search Console registration (submit sitemap)
- Named restaurants with ratings: needs Google Places API (billing account) or manual curation; awaiting owner decision.
- Check A8 report monthly: compare BX3J6 vs BWVTE clicks; move the better one to all above-average wards.
- Local picks missing for Ota, Setagaya, Itabashi, Katsushika, Edogawa: find a Commons photo (>=960px) of a named shop in the ward and add to data/local_picks.json.

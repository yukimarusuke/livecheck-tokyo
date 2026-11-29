- 2026-11-28: Launched 23-ward site (take-home calculator, rent, safety, foreign residents).
- 2026-11-28: Added photos and sights (Wikipedia/Commons), safety breakdown by crime type, food and video links on every ward page.
- 2026-11-28: Replaced browser-side Wikipedia loading (did not show) with fixed, credited Wikimedia Commons photos for every ward and the home page.

## 2026-11-28
- Every sight card now has its own credited Commons photo (e.g. Akihabara, Nippon Budokan); first sight now matches the hero photo in Koto, Ota, Setagaya, Kita, Toshima. Weak "station" sights replaced (Nakano Sun Mall, Yanaka Ginza, Kita-Senju) or dropped.
- Food section: swipeable photo cards per dish, each opening Google Maps for that ward.
- Affiliate (A8.net, クロスワンルーム): PR-labelled card on every ward page (¥0 deposit link on cheaper wards; two ¥38,000 links alternate on wards above the 23-ward average rent), 234x60 banner on home, 468x60 on About. Config in data/affiliates.json. Privacy note updated.

## 2026-11-29
- New "Compare two wards" page (compare.html): pick any two wards and a salary to see rent, money left after rent (year 1 / year 2+), crime per 1,000 by type, foreign residents. Linked from every ward page and the header.
- Search/share: 1200x630 Open Graph image (docs/assets/og.png, made by tools/og.js), twitter:card, JSON-LD (Dataset on home, BreadcrumbList on ward and compare pages); compare page added to sitemap.
- Data freshness checked: population Jan 1, 2026, crime 2025 and FY2026 rates are still the latest; next updates expected Jan 2027 (population) and Mar/Apr 2027 (rates).
- Food photos: none added this week (Commons not reachable from the scheduled run).

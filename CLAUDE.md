# LiveCheck Tokyo — operating rules for Claude

Owner: yukimarusuke. Site: https://yukimarusuke.github.io/livecheck-tokyo/ (GitHub Pages, branch `main`, folder `/docs`).

## How the site is built
- Data: `data/wards.json`. Every number must come from an official source (government, Tokyo Metropolitan Government, Metropolitan Police, Statistics Bureau / e-Stat, MHLW, Japan Health Insurance Association, National Tax Agency). Never use private blogs or commentary sites.
- Pay calculator: `docs/assets/calc.js` (rates and tax formulas for the fiscal year shown on the site).
- Build: `python3 tools/build.py` regenerates `docs/` from the data. Never hand-edit generated HTML; change the generator.
- Test before every push: load `docs/index.html` and one ward page in a headless browser, check there are no JS errors and that 250,000 yen gives the expected take-home.

## Hard rules
- Never commit secrets (API keys, tokens, passwords, personal data).
- Never add anything that costs money, needs the owner's account (ads, affiliate IDs, analytics, paid APIs, domains), or collects visitor data. Propose it in the report instead.
- Do not claim professional credentials on the site.
- Keep crime figures neutral: show rates with context; never call an area "dangerous".
- Commit author: `yukimarusuke <yukimarusuke@users.noreply.github.com>`.

## Weekly improvement loop
1. Check the live site works.
2. Check data freshness against official sources (new population release each month/Jan 1; crime stats yearly ~May; rates every April; housing survey every 5 years).
3. Pick 1–3 items from `BACKLOG.md` (or new issues you find), implement, test, push.
4. Update `BACKLOG.md` and append a dated line to `CHANGELOG.md`.

## Affiliate links (A8.net, クロスワンルーム)
- All links live in data/affiliates.json; `_rules` explains placement. Never hard-code ad HTML in templates.
- One PR card per ward page, right after the calculator. Area-specific links go in `by_ward` (only the ward the area belongs to). Keep only the small "PR" badge (owner does not want any "Sponsored link…" sentence; do not add one back) and rel="sponsored nofollow"; keep each A8 1x1 pixel.
- Only state what the A8 link text or the provider page says (prices, ¥0 fees); add "according to the provider".
- When the owner shares A8 click/conversion numbers, keep the better link in each group and disable the weaker one.

## Weekly task: grow ward-specific food photos (owner request 2026-11-28)
- Each run, add ward-specific dish photos for 2–3 more ward × dish pairs in data/ward_dishes.json (overrides the Tokyo-wide card in data/food_photos.json), and fill missing wards in data/local_picks.json (Ota, Setagaya, Itabashi, Katsushika, Edogawa first).
- Source: Wikimedia Commons only (WebSearch with allowed_domains commons.wikimedia.org). The photo must be taken at a named shop located in that ward; original width >= 960px. Record author; shopnote states only facts from the file page or category.
- Never copy ratings/reviews from Google, Tabelog etc. Log what was added in CHANGELOG.md.

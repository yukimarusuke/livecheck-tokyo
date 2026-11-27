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

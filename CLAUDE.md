# Working on SaaS Uncle

Rules for anyone, person or AI agent, who changes this repo. `README.md` explains how the repo is laid out and how publishing works.

## What the site is

SaaS Uncle is a directory of dated verdicts on software. The promise is "We keep up so you can decide." Each guide answers one question people have before they pay: which plan, which model, which tool. It gives one pick, the price, the catch and the way out, and it shows the day it was last checked.

Uncle is the brand's character. He is a cool, experienced uncle: accurate, and he tells you a little more than you asked, because he cares and wants you to avoid the mistakes he made.

## Voice

- Verdict first. The pick goes before the reasons.
- Date everything. A fact without a date is not finished.
- Give facts and never take a dig at a company or at the reader.
- Name the catch, and say what it costs to leave.
- Spare the reader's pride. A choice that has aged badly was "a fair call at the time".
- Calm, plain, short sentences. Sentence case. Numerals.
- Prices carry the currency sign, the number and the billing period: "$20 a month".
- No em dashes, no en dashes, no exclamation marks, no emoji, no hype words.
- No small label above a heading, no pill-shaped labels, no dots between words.

A guide keeps these parts: the short answer with Why, The catch and The way out; "One more thing from Uncle"; "You can ignore these"; "Questions people ask".

## Evidence

- Never state a current price, plan, limit, product name or date from memory. Fetch the vendor's own page first.
- The vendor's own pages decide the facts. News, forums and social posts are leads until the vendor confirms them.
- Reviews may also use what users report. Label it as a report, link the source, give its date, and keep it apart from confirmed facts. Say so if the source is paid by the companies it covers. Do not collect from Trustpilot, G2, Capterra or Reddit without their permission. A link to them is fine.
- We do not test tools ourselves. Never say or imply that we did.
- Every change names its source and the date it was checked.
- Prices are US web prices before tax unless the page says otherwise.

## How to change the site

- Never push to `main`. Work on a branch and open a pull request. A person merges it. The one exception is in "Dates and the record" below.
- One change per pull request. Title it "<Guide>: <what changed>".
- Fill in the pull request template: what changed, the effect on the verdict (Verdict changed, Verdict holds or Watching), the source and the confidence.
- A fact usually lives in more than one file. Use "Where things live" in `README.md`, and search the repo for the old value.
- When a fact on a live guide changes, log it in the same pull request with `python src/record.py log`. Use `--kind vendor` for a change out there and `--kind page` for an edit to our page.
- Change a pick only when the evidence changes the verdict, and say "Verdict changed" in the title.
- Run `python src/build.py` before you open the request. It must end with "Built N pages".
- The site is open to search engines (owner's decision, 21 December 2026). `src/seo.py` is the last build step and the only place that sets the robots tag, social tags and sitemap contents. The 404 page and any hub with no published guide stay `noindex` until they have one. Do not put `noindex` back on other pages unless the owner asks.
- `src/seo.py` stops the build when an indexable page has a title over 65 characters, a description outside 70 to 160, a wrong canonical, a duplicate title or description, or a broken internal link. Fix the page, do not loosen the check.
- Do not add tracking, add sponsored content or touch `src/static/CNAME` unless the owner asks.
- Do not edit the old files in the repo root outside `src/`.

## Dates and the record

Every date on the site comes from `src/data/record.json`. Never type a date into a page or a template.

- After a desk run that really checked its topics against the makers' own pages, record it: `python src/record.py check <desk> --n <findings logged> --found <guide>=detail|watching|verdict|failed --fixing <guide>=yes|no`.
- `--found` is only for live guides where the run found something. Leave a guide out when nothing was new. Use `failed` when the source would not load, so the guide's date does not move.
- `--fixing <guide>=yes` while a proposed or approved edit to that guide is still waiting. Set it to `no` in the pull request that makes the edit.
- This one file, `src/data/record.json`, may be pushed straight to `main` after a real check. It holds times and counts only. Anything a reader can read as a claim goes through a pull request.
- Never record a check that was not run, and never move a date to make a page look fresh.

## Internal links

The site uses reverse silo linking. Each guide links up once, early in the body, to its sub-hub, or to its hub until the sub-hub exists, with the target's keyword as the link text. Guides in the same cluster link to their neighbours. Hubs link down to sub-hubs only. Body text does not link across silos.

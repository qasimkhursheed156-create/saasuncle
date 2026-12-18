# SaaS Uncle

The source for [saasuncle.com](https://saasuncle.com), a directory of dated verdicts on software. We keep up so you can decide.

## How publishing works

- Everything the site shows is built from the files in `src/`.
- When a change lands on the `main` branch, GitHub builds the site and publishes it. That takes about a minute. Nobody uploads pages by hand.
- A change normally arrives as a pull request. Merging it approves and publishes it. Closing it rejects it.

## The daily routine

1. Open the Pull requests tab here, or the GitHub phone app.
2. Each request says what changed, what it does to the verdict, and gives the source. The Files tab shows the exact edit.
3. Open the source link and check it. Merge if the change is right. Close it if not, with a line saying why.
4. A green tick on a request means the site still builds with that change in it.

Research agents check each category twice a day and open these requests. They never merge. A person does.

## Editing by hand

Guides are Markdown files in `src/content/guides/`. Open one on GitHub, press the pencil, make the edit, then choose "Create a new branch for this commit and start a pull request". Everything else is listed below.

## Where things live

| What | Where |
| --- | --- |
| Guide text | `src/content/guides/*.md` |
| Each guide's title, description and card text | `POSTS` in `src/blog_export.py` |
| Each guide's pick, price, why, catch and way out | `ANSWERS` in `src/site2.py` |
| Homepage change log | `CHANGES` in `src/site2.py` |
| Skip list | `SKIPS` in `src/site2.py` |
| Charts, calculators and tick lists inside guides | `EXTRA` in `src/guide3.py`, with the calculator sums in `src/guide_extra.js` |
| Hub pages and their topic lists | `PAGES` in `src/hubs.py` |
| Homepage copy | `src/home3.py` |
| About, 404 and the Guides list | `src/site2.py` and `src/blog_export.py` |
| "Checked" dates | `ISO` and `CHECKED` in `src/home3.py` and `src/hubs.py`, `CHECKED` in `src/site2.py`, `DATE_ISO` in `src/blog_export.py` |
| Styles and scripts | the `.css` and `.js` files in `src/` |
| Fonts, favicon and the domain file | `src/static/` |

One fact, such as a price, can appear in several of these places. Search the repo for the old value before you change it.

## Build it yourself

```
pip install -r requirements.txt
python src/build.py
```

The site is written to `_site/`. The build stops on a broken internal link, and on an em dash, an en dash or an exclamation mark in page text.

## Giving someone access

Settings, then Collaborators, then Add people. A collaborator can review, merge and edit from anywhere. Remove them in the same place.

## House rules

- Every page carries `noindex` until the owner decides to remove it.
- Nothing sponsored goes on the site without a label.
- `CLAUDE.md` holds the voice and evidence rules. They apply to people and to AI agents alike.

## Old files

The HTML files and folders in the repo root, outside `src/`, are an earlier hand-uploaded copy of the site. They are no longer used.

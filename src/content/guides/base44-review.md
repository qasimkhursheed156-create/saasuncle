# Base44 review: quick to build, hard to move

## The short answer

Uncle would give Base44 a week if you need an internal tool or a first version to show customers. If your business will stand on this app, he would first settle what it would take to rebuild the database and the login somewhere else.

| If you want | Uncle’s verdict |
| --- | --- |
| A small internal tool | Good pick. Start on the free plan and count credits |
| A first version to show customers | Good pick. Expect a rebuild if the idea works |
| An app that takes payments and holds customer records for years | Not sure. Have a developer check it, and price the exit first |

**Why.** Base44 turns a written description into a working app with a database, logins and hosting included. People who published their builds describe a usable first version in about 10 minutes.

**The catch.** The first build is the easy part. Several of the same people then spent time and credits on repairs, and some features looked finished when they were not.

**The way out.** You can export the code on the Builder plan or higher, and your data as CSV files. The exported code still relies on Base44 for data, logins and integrations, and [Base44 does not support self-hosting](https://docs.base44.com/documentation/building-your-app/developer-tools).

Checked against [Base44’s pricing page](https://base44.com/pricing) and its help pages on [credits](https://docs.base44.com/Account-and-billing/Credits), [billing](https://docs.base44.com/Account-and-billing/Billing-and-plans) and [code export](https://docs.base44.com/documentation/building-your-app/developer-tools) on 22 December 2026. Uncle has not tested Base44 himself. This read rests on the maker’s pages and on what people who used it have published.

## If this is you

This page is part of Uncle’s answers on which [AI coding assistant](/ai-coding-tools/) to pay for.

- **Say you run a 6-person agency and track client requests in a spreadsheet.** A small internal tool is a fair fit. Uncle would build it on the free plan with made-up data first, because a new private app needs Starter or higher.
- **Say you want to show 10 customers a first version before you hire a developer.** Base44 suits that too. Treat it as a way to learn what they want.
- **Say you plan to take payments and store customer records for years.** Uncle would have a developer look at it before launch, and price the rebuild before the first paying customer.
- **Say you already write code.** A coding tool may suit you better. Uncle compares two in [Cursor vs Claude Code](/guides/cursor-vs-claude-code/).

## What each plan gives you

| Plan | Price a month, billed yearly | Message credits a month | Integration credits a month |
| --- | --- | --- | --- |
| Free | $0 | 25, up to 5 a day | 100 |
| Starter | $16 | 100 | 2,000 |
| Builder | $40 | 250 | 10,000 |
| Pro | $80 | 500 | 20,000 |
| Elite | From $160 | 1,200 | 50,000 |

- **Two kinds of credit.** Message credits pay for asking the AI to build or fix. Integration credits are used when your app does things such as sending email.
- **No set cost per message.** [Base44 says](https://docs.base44.com/Account-and-billing/Credits) it depends on how much work the AI has to do.
- **Unused credits expire.** They end at each reset. Moving from a monthly plan to a higher monthly plan carries them over once.
- **Live apps can pause.** When integration credits run out, backend functions stop until the reset or an upgrade.
- **Plans are non-refundable.** [Customer Care reviews exceptions](https://docs.base44.com/Account-and-billing/Billing-and-plans), such as a plan bought by mistake. The [terms](https://base44.com/about-us/legal/terms-of-service) also say credits spent on faulty output are not returned.

## Is Base44 safe?

In July 2025, security firm Wiz [found a flaw](https://www.wiz.io/blog/critical-vulnerability-base44) that let outsiders register for private apps. It was fixed within 24 hours, and Base44’s owner, Wix, said it found no evidence of abuse.

In May 2026, [WIRED reported](https://www.wired.com/story/thousands-of-vibe-coded-apps-expose-corporate-and-personal-data-on-the-open-web/) that researchers found more than 5,000 poorly protected apps across Base44, Lovable, Replit and Netlify. Wix said public apps reflect the user’s settings and not a platform flaw. WIRED could not confirm that the exposed data was real.

The practical point: who can open which page in your app is your job to check. Base44 has a security scan. Run it before you publish.

## What users report

These are individual accounts, not a survey. Uncle has linked each one and has not checked their results.

| Who and when | What they built | What went well | What went wrong |
| --- | --- | --- | --- |
| [Live in AI World](https://liveinaiworld.com/guides/booking-app-no-code-guide/), September 2026 | A booking app on the free plan | 22 bookings, no double booking, and each client saw only their own data | Any signed-up client could open the admin page. Reminders never ran. The deposit button took no money |
| [Lizzie Kardon](https://nauraissues.substack.com/p/the-exact-method-im-using-to-audit), August 2026 | A photo app with real customers, using Base44 and Claude | Around 1,000 profiles, for about $120 | Seven people paid and got nothing. In a ChatGPT audit of 48 hours, 42% of photo jobs had failed while the app reported them as fine |
| [Mac Automation Tips](https://macautomationtips.com/app-building-in-base44/), August 2026 | A notebook app | A base app in about 7 minutes, then more than 25 improvements for around 120 credits | No failures listed. The author says permissions, data handling and reliability still need checking |
| [Perpetio](https://perpet.io/blog/base44-vs-claude-code-we-built-the-same-app-and-hit-a-wall/), a development agency, June 2026 | An expense tracker | A working app from one prompt | A refresh button kept loading with no error until they reported it. Scheduled tasks needed the Builder plan |
| [All About Cookies](https://allaboutcookies.org/base44-review), tested January 2026. The site is paid by some companies it covers | A class booking app with 3 user roles | 90% to 95% ready after more than 40 prompts and 48.4 credits | Some bugs survived several attempts. No end-to-end testing, and a backend that is hard to move |

**What they agree on.** The start is fast. The finish takes your own testing.

**Where they differ.** The calmer accounts are personal or trial projects. The harshest one had paying customers.

**On leaving.** One founder [described a 4-week move](https://www.linkedin.com/posts/jamescpan_claude-anthropic-activity-7437655279892140032--G17) off Base44 in March 2026, working alone on nights and weekends. They wrote that there was no export at the time. Base44’s help pages now cover ZIP export and GitHub sync, though the backend still does not come with you.

For more opinions, read [Base44 on Trustpilot](https://www.trustpilot.com/review/base44.com).

## How to try it

Give it a week on the free plan, with one small job you already do by hand.

1. Write down the job in five lines before you open Base44.
2. Build the first version, and note the credits before and after.
3. Make one change a day. Mark each one “new” or “repair”.
4. Sign in as a second person and try to open pages they should not see.
5. Export your data and check that every column is filled.

At the end, count the repair credits. In the Live in AI World build, 8.10 of the 22.91 credits used went on repairs and dead ends, about a third. If yours is over half, Uncle would try the same job in another builder before paying.

## What it costs the business

| Plan, billed yearly | First year |
| --- | --- |
| Starter | $192 |
| Builder | $480 |
| Pro | $960 |

Builder is the one to price if leaving matters to you, because code export and GitHub sync start there. Then add the cost of the exit: a developer’s time to replace the database, the login and the integrations. Ask for that quote while the app is small.

## One more thing from Uncle

When the AI says a feature is done, use it once as a customer would. Pay the deposit. Wait for the reminder. Open the page you should not be able to open. In the accounts above, the costliest problems were the ones the app reported as fine.

## You can ignore these

- **“Nothing is locked to the platform.”** That line is on Base44’s pricing page. The code can leave, but the help pages say it still needs Base44 to run.
- **Build times.** A 10-minute first version says little about the month after it.
- **A single star rating.** It does not tell you what the person built or how long they used it.

## Questions people ask

### Is Base44 legit?

Yes. It is a real product owned by Wix, with published terms, help pages and a status page. The problems people describe above are bugs and features that did not work, so try it on a small job first.

### Does Base44 really work?

For small tools and first versions, the published accounts above say it does. Apps with payments, scheduled tasks or several user roles needed more repair and checking.

### What are the disadvantages of Base44?

Credit use is hard to predict, bugs can stay hidden, and the backend cannot move with you.

### How much does Base44 cost per month?

There is a free plan. Paid plans start at $16 a month for Starter and $40 a month for Builder, both billed yearly. Paying month to month costs more.

### Can I get a refund from Base44?

Plans are non-refundable, though Customer Care reviews special cases. If you paid through Apple or Google, the request goes to them.

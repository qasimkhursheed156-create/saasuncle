# Claude Team plan: what it costs and who it suits

## The short answer

Uncle would start a team of 3 or more on Team with Standard seats, billed monthly, and give it one month before paying for a year.

Say you run a 5-person team where everyone uses Claude most days. Five Standard seats cost $125 a month. Five separate Pro accounts cost $100 a month. The $25 gap buys one bill, one place to add and remove people, single sign-on and a little more usage per person. If nobody needs those four things yet, separate Pro accounts are a fair call, and you can move later.

| Seat | Price | Usage | Uncle’s verdict |
| --- | --- | --- | --- |
| Standard | $25 a seat a month, or $20 billed yearly | 1.25 times Pro in each session | Good pick. Where most teams of 3 or more should start |
| Premium | $125 a seat a month, or $100 billed yearly | 6.25 times Pro in each session | Not sure. Worth a trial for the one or two people who hit limits daily |
| Enterprise | $20 a seat a month, billed yearly, 20 seats minimum, usage billed on top | Billed at API rates | Skip it, unless you need audit logs or SCIM |

**Why Team.** The work is the same Claude your people already use. What changes is the running of it: one card, one admin screen, single sign-on, and your content is not used for training by default.

**The catch.** Team needs at least 2 seats and takes card payment only. It has no audit logs, no SCIM and no invoicing. Each seat belongs to one named person, so a seat cannot be shared. Fable, Anthropic’s top model, is not included on a Standard seat, where it [runs on usage credits](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan). A Premium seat includes it, up to half the weekly limit.

**The way out.** Easy on monthly billing. Remove seats or cancel and the plan runs to the end of the period you paid for. On yearly billing you have paid for the year up front, so start monthly.

Checked against [claude.com/pricing](https://claude.com/pricing) and Anthropic’s help center on 20 December 2026. Prices are US web prices before tax.

## If this is you

Three situations cover most teams that ask.

Still deciding which [AI assistant](/ai-assistants/) the team should pay for at all? Uncle keeps those answers on one page.

- **Two co-founders.** Two Pro accounts cost $40 a month. Two Standard seats cost $50. Uncle would stay on two Pro accounts until a third person joins or a client asks how your data is handled.
- **A team of 5 to 20 with no IT person.** This is who Team is built for. Uncle would start everyone on Standard seats, monthly, and watch the usage screen for a month.
- **A team with one or two heavy users.** You can mix seats. Uncle would keep most people on Standard and try one Premium seat for the person who runs long coding sessions.

## What the Team plan costs

| | Standard seat | Premium seat |
| --- | --- | --- |
| Billed monthly | $25 a seat a month | $125 a seat a month |
| Billed yearly | $20 a seat a month | $100 a seat a month |
| Usage in each session | 1.25 times Pro | 6.25 times Pro |
| API credits added to the shared pool | $20 a month | $100 a month |
| Fable | Usage credits only | Included, up to half the weekly limit |

A team is 2 to 150 seats. Seats can be added part way through a term. The API credits from every seat go into one pool, capped at $500 a month. Past 150 seats you move to Enterprise.

## What you get that separate Pro accounts do not have

- **One bill and one admin screen.** Add a person, remove a person and change a seat type in one place.
- **Single sign-on and domain verification.** People sign in with the company account, and access ends when they leave.
- **Admin control of connectors.** You decide which outside tools Claude can reach.
- **Usage analytics and spend controls.** You can see who is hitting limits before you buy a bigger seat.
- **Skills and instructions for the whole organisation.** Set them once for everyone.
- **More usage per person.** A Standard seat has 1.25 times the Pro allowance in each session.

## What Team does not include

Audit logs, SCIM, role-based access, custom data retention and a HIPAA-ready offering are Enterprise only. Team cannot be paid by invoice. If a client contract asks for any of these, Team will not pass that check.

## How to try it

Run one month on monthly billing before you commit to a year.

1. Count how many people would really use it every week. Buy that many Standard seats and no more.
2. Turn on single sign-on and set the connector rules on day one.
3. In week two, open the usage analytics and note who hit a limit and how often.
4. For anyone who hit limits more than twice a week, try a Premium seat or usage credits for the rest of the month.
5. At the end of the month, add up the bill and compare it with what separate Pro accounts would have cost.

If the admin screen saved you nothing and nobody asked about sign-in or data, separate Pro accounts were enough. If it did, switch to yearly billing and take the lower price.

## What it costs the business

For 5 people over 12 months:

| Setup | Cost for the year |
| --- | --- |
| 5 Pro accounts, billed yearly | $1,000 |
| 5 Pro accounts, billed monthly | $1,200 |
| 5 Standard seats, billed yearly | $1,200 |
| 5 Standard seats, billed monthly | $1,500 |

So on yearly billing, Team costs $200 a year more than five yearly Pro accounts for a 5-person team. That is the real price of the admin controls. The cost of leaving is low: chats and projects stay with the organisation, so plan who owns what before someone leaves.

## You can ignore these

- **Sharing one seat between two people.** Each seat is for one named person. It breaks the terms and it mixes two people’s work in one history.
- **Buying Premium seats for everyone.** Premium is for the people who hit limits. Find them first.
- **Enterprise for a team under 20.** It has a 20-seat minimum and bills usage on top.
- **Old guides that quote $30 a seat.** Anthropic lowered Team prices. Check the date on anything you read.

## Questions people ask

### How much is the Claude Team plan?

A Standard seat is $25 a month, or $20 a month billed yearly. A Premium seat is $125 a month, or $100 a month billed yearly. You need at least 2 seats.

### What is the difference between Claude Team and Claude Pro?

Pro is one person’s plan. Team adds central billing, an admin screen, single sign-on and connector controls, and each Standard seat has 1.25 times the Pro usage in each session.

### Does the Claude Team plan include Claude Code?

Yes. Claude Code is in the Team plan’s list of features on Anthropic’s pricing page.

### How many people can be on a Claude Team plan?

From 2 to 150. Above 150 seats, Anthropic moves you to Enterprise.

### Can I mix Standard and Premium seats?

Yes. You set how many of each you have, and you can move a person between them.

### Is my team’s data used to train Claude?

Not by default on the Team plan, according to Anthropic’s pricing page.

# Claude Code pricing: what it really costs to code with Claude

## The short answer

Uncle would start on Claude Pro at $20 a month. There is no separate Claude Code price: it comes with every paid Claude plan and draws on the same usage as your chats. Move up only when a normal working week proves you need to.

Say you are a solo founder who codes a few evenings a week: Pro is plenty. Say you code all day and Pro stops you more than twice a week: give Max one month at $100. Say you run a team of 3 or more: Team with Standard seats, and keep the Premium seats for the one or two people who live in it.

| How you pay | Price | Usage | Uncle's verdict |
| --- | --- | --- | --- |
| Free | $0 | No Claude Code | Skip it for coding. Claude Code is not on Free |
| Pro | $20 a month, or $200 a year | The baseline, with a 5-hour and a weekly limit | Good pick. Where almost everyone should start |
| Max | $100 a month | 5 times Pro, plus $100 of API credits a month | Not sure. Only once Pro stops you several times a week |
| Ultra | $200 a month | 10 times Pro each week, no 5-hour limit once verified, plus $200 of API credits | Skip it, unless Max still runs out |
| Team Standard seat | $25 a seat a month, or $20 yearly | More than Pro | Good pick. For 3 or more people who code |
| Team Premium seat | $125 a seat a month, or $100 yearly | 5 times a Standard seat | Not sure. Only for the heaviest users on the team |
| API key, pay per token | Opus 5.6 at $4 in and $20 out per million tokens, Sonnet 5.6 at $2 and $10 | No plan limit, no ceiling on the bill either | Not sure. Fine for CI and scripts, risky as your daily driver |

**Why start on Pro.** The models and the tools are the same from Pro upward. What you buy as you climb is room. Most people find out within a week whether $20 of room is enough.

**The catch.** Every subscription has a 5-hour limit and a weekly limit, and coding burns through them faster than chat, because Claude Code sends your whole session with every request. On the API there is no limit, which also means no ceiling.

**The way out.** Easy on monthly billing. Step down or cancel at the end of any month. Max and Ultra bill monthly only, so there is nothing to unwind. Pro and Team paid yearly are paid up front.

Checked against [claude.com/pricing](https://claude.com/pricing) and the Claude Code [cost docs](https://code.claude.com/docs/en/costs) on 22 December 2026. Prices are US web prices before tax.

## If this is you

Still choosing between coding tools? Uncle keeps every answer about [AI coding tools](/ai-coding-tools/) on one page.

- **You code on evenings and weekends.** Pro, monthly. Count how often the 5-hour limit stops you. Most weeks it won't.
- **Claude Code is your main job tool.** Start on Pro for one week anyway. If it stops you three times or more, try Max for a month. That's $80 more, and an afternoon of waiting costs more than that.
- **A team of 5 developers.** Team Standard seats at $20 each on yearly billing, after one monthly month to see who actually uses it. Put Premium seats only on the people the usage report says need them.
- **You want Claude Code in CI or a script.** An API key from the Claude Console, with a workspace spend limit set on day one.
- **You are weighing it against another tool.** See [Cursor vs Claude Code](/guides/cursor-vs-claude-code/), [Claude Code vs Codex](/guides/claude-code-vs-codex/) and [Cursor pricing](/guides/cursor-pricing/).

## The facts, dated

All from Anthropic's own pages, checked 22 December 2026.

- **Claude Code is included** in Pro, Max, Ultra, Team and Enterprise. It is not included in Free.
- **It runs** in the terminal, VS Code, JetBrains, the Claude desktop app, the browser and the Claude phone app. All of them draw on the same plan usage.
- **Usage credits.** On Pro, Max, Ultra and Team, when you hit a limit you can switch on usage credits and keep working at standard API rates. You can set a monthly spend limit for them.
- **Max and Ultra include API credits:** $100 a month on Max and $200 a month on Ultra.
- **Team** runs from 2 to 150 seats and adds up to $500 a month of pooled API credits.
- **Enterprise** is $20 a seat a month on yearly billing, 20 seats minimum, with usage billed at API rates on top.
- **Fable 5.2,** Anthropic's top model, is paid from usage credits on Pro, and included up to half of the weekly limit on Max and Ultra. On the API it is $8 in and $40 out per million tokens.

## What developers actually spend

Anthropic publishes one useful number. Across enterprise deployments, Anthropic says Claude Code averages about $13 per developer per active day and $150 to $250 per developer per month, and 90% of users stay under $30 per active day.

Read that the right way round. It is what the same work would cost on pay-per-token billing. On a subscription you pay the flat price and the limits do the rationing. That is why Pro at $20 looks generous next to $150 a month: you are trading a bill for an occasional wait.

## The concerns people actually have

**"Will Pro be enough?"** For part-time coding, usually yes. For a full working day in one large codebase, often not. The honest test is one ordinary week, not the first afternoon.

**"Why does my usage run out so fast?"** Claude Code sends the whole conversation with every request. A session left open all day costs more per question than a fresh one. The docs list the usual causes: long sessions, cache misses after a break, subagents and agent teams. Agent teams use roughly 7 times the tokens of a normal session in plan mode.

**"Is the API cheaper?"** Only if you use it lightly. At $13 an active day, a full-time developer passes the price of Max in about 8 working days.

**"Can I stop a surprise bill?"** Yes. Set a monthly spend limit on usage credits. On the API, set an organisation or workspace spend limit in the Console.

**"Do I need Max for Opus?"** No. Opus is in Pro's limits. Max buys more room, not a better model.

## How to try it

1. Start on Pro, billed monthly.
2. Work as you normally would for 5 working days. No heroics, no avoiding it.
3. Each day, run /usage in Claude Code and note the percentage of the weekly limit used.
4. Count how many times a limit stopped you mid-task.
5. Twice or less in the week: Pro is carrying you. Three or more: try Max for one month and run the same count.

## What it costs the business

| Setup | Cost for the year |
| --- | --- |
| 1 developer on Pro, yearly | $200 |
| 1 developer on Max | $1,200 |
| 5 developers on Team Standard, yearly | $1,200 |
| 5 developers, 4 Standard and 1 Premium, yearly | $2,160 |
| 1 developer on the API at Anthropic's $150 to $250 a month enterprise average | $1,800 to $3,000 |

The cost of leaving is low. Your code, your CLAUDE.md files and your git history stay yours. What you lose is the habits and the skills you built around it, so keep your project instructions in plain files any agent can read.

When the team grows, the number to watch is not seats but heavy users. Two people on Premium seats often cost less than everyone on Max.

## One more thing from Uncle

Clear the session between unrelated jobs. It's free, it takes one command, and it's the single habit that stretches a plan furthest. Uncle has watched plenty of people upgrade to Max when what they really needed was /clear.

## You can ignore these

- **"Claude Code costs $X a month" headlines.** It has no price of its own. It rides on your Claude plan.
- **Paying yearly before a trial month.** The saving on Pro is $40 a year and the exit goes with it.
- **Ultra on day one.** Fair if Max truly runs out. Most people never get there.

## Questions people ask

### Is Claude Code free?

No. The tool installs for free, but using it needs a paid Claude plan or an API key. Free plan accounts cannot use it.

### How much is Claude Code per month?

It comes with Claude Pro at $20 a month, Max at $100, Ultra at $200, or a Team seat from $25 a month. On the API you pay per token instead.

### Is Claude Code included in Claude Pro?

Yes. Pro includes Claude Code, and it shares Pro's 5-hour and weekly limits with your chats.

### Is it cheaper to use Claude Code with an API key?

For light use, possibly. Anthropic's own figure, an average across enterprise deployments, is about $13 per developer per active day, so a daily user usually pays less on a subscription.

### What happens when I hit the Claude Code limit?

You wait for the reset, switch on usage credits at API rates, or move to a bigger plan. Run /usage to see when your limit resets.

### Can I set a spending cap?

Yes. Usage credits take a monthly spend limit, and API organisations can set spend limits per workspace in the Console.

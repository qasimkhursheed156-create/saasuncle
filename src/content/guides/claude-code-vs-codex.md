# Claude Code vs Codex: which coding agent to try first

## The short answer

At the $20 entry point the two cost the same, so Uncle would decide on something else: which one you already pay for. If your team already lives in ChatGPT, start with Codex. If you already use Claude, start with Claude Code. Then give the other one the same week of real work before you commit to a bigger plan.

If you pay for neither, Uncle would lean, to the best of his knowledge, toward Claude Code for a small team that wants one tool to run deep in a codebase, and toward Codex for someone who also wants the cheapest possible start, because Codex has a light tier at $8 and even a little on Free.

| Option | Price | What you get | Uncle's verdict |
| --- | --- | --- | --- |
| Claude Code on Claude Pro | $20 a month, or $200 a year | Claude Code in terminal, IDE, desktop, browser and phone, inside Pro's limits | Good pick if you already use Claude |
| Codex on ChatGPT Plus | $20 a month | Codex on web, CLI, IDE extension, desktop and iOS, inside Plus's limits | Good pick if you already use ChatGPT |
| Codex on ChatGPT Go | $8 a month | Light coding tasks only | Not sure. A cheap look, not a daily tool |
| Claude Max or Ultra | $100 or $200 a month | 5 or 10 times Pro | Only after Pro stops you several times a week |
| ChatGPT Pro | $100, $200 or $500 a month | No 5-hour Codex limit at the moment | Only after Plus stops you several times a week |
| Team seats | Claude Team from $25 a seat a month, or $20 yearly. ChatGPT Business $25 a seat monthly, or $20 yearly, from 1 seat | Admin, shared billing | Good pick for 3 or more developers |

**Why decide by what you already pay for.** Both entry plans are $20 and both include chat. Paying twice to code is the mistake. The plan you already have is a free trial of its agent.

**The catch.** Both ration you with a 5-hour window and a weekly limit, and neither gives you a number in hours. Codex publishes ranges of local messages per 5 hours by model. Anthropic publishes multipliers. Your own week is the only real measure.

**The way out.** Easy for both. Monthly billing, cancel at the end of the month. Your code stays in git. Both read plain project instruction files, and Claude Code can read an AGENTS.md written for other agents, so switching is mostly a habit change.

Checked against [claude.com/pricing](https://claude.com/pricing), the Claude Code [docs](https://code.claude.com/docs/en/overview) and OpenAI's [Codex pricing page](https://learn.chatgpt.com/docs/pricing) on 22 December 2026. Prices are US web prices before tax.

## If this is you

Weighing more than these two? Uncle keeps every answer about [AI coding tools](/ai-coding-tools/) on one page.

- **A solo founder already paying for ChatGPT Plus.** Try Codex for a week first. It costs you nothing extra.
- **A 4-person team on Claude Team.** Claude Code is already in your seats. Have one developer try Codex on Plus for a week on the same tickets before anyone buys a second tool.
- **Someone who codes in bursts, a few hours a month.** ChatGPT Go at $8 or Claude Pro at $20 monthly. Don't buy a big plan for a small habit.
- **A developer who hits limits every afternoon.** Compare Claude Max at $100 with ChatGPT Pro at $100. Measure first, though: see [Claude Code pricing](/guides/claude-code-pricing/).
- **Coming from Cursor.** See [Cursor vs Claude Code](/guides/cursor-vs-claude-code/) and [Cursor pricing](/guides/cursor-pricing/).

## Side by side

|  | Claude Code | Codex |
| --- | --- | --- |
| Made by | Anthropic | OpenAI |
| Comes with | Claude Pro, Max, Ultra, Team, Enterprise | ChatGPT Free (quick tasks), Go, Plus, Pro, Business, Enterprise |
| Entry price for daily use | $20 a month | $20 a month |
| Cheapest way in | $20 a month. Not on Free | $0 for quick tasks, $8 on Go |
| Where it runs | Terminal, VS Code, JetBrains, desktop app, browser, phone app | Web, CLI, IDE extension, ChatGPT desktop app, iOS, Codex Cloud |
| Models | Claude models. API list: Opus 5.6 at $4 in and $20 out, Sonnet 5.6 at $2 and $10 per million tokens | OpenAI's GPT-6 family, from GPT-6 Luna for quick tasks to GPT-6.3 Astra |
| When you hit the limit | Wait, or usage credits at API rates, with a spend limit | Wait, or credits on Plus and Pro, or workspace credits on Business |
| Yearly billing | Pro and Team | Business only |
| Project instructions | CLAUDE.md, or an existing AGENTS.md | AGENTS.md |
| Automation | GitHub Actions, GitLab CI/CD, scheduled tasks, an Agent SDK | Cloud tasks, GitHub code review on ChatGPT plans |

## The concerns people actually have

**"Which one writes better code?"** Uncle hasn't tested them side by side, and he'd be wary of anyone who claims one answer for every codebase. Models on both sides change every few months. The one-week test below, on your own tickets, beats any benchmark.

**"Which gives more usage for $20?"** Neither says in hours. OpenAI lists ranges per 5 hours that vary up to tenfold by model and task. Anthropic says Pro is the baseline and Max is 5 times it. Count your own stops.

**"Will cloud tasks eat my allowance?"** On Codex, OpenAI says cloud tasks may use more of the allowance than local messages. On Claude Code, long sessions and subagents are what drain it. Both reward short, specific tasks.

**"Can I use an API key instead?"** Both allow it. On Codex an API key gives you no cloud features such as GitHub code review or Slack. On Claude Code, Anthropic's own figure, an average across enterprise deployments, is about $13 per developer per active day, which is more than a subscription for daily use.

**"What if prices change?"** They will. Both pages say so, and OpenAI already lists overage rates rising on some models from 1 March 2027. That is why this page carries a date.

## How to try it

1. Pick 5 real tickets from your backlog, a mix of small fixes and one bigger change.
2. Do the first 2 or 3 with the agent you already pay for. Do the rest with the other one, on its $20 plan for one month.
3. For each ticket, note how many times you had to correct the agent before the change was right.
4. Note how many times a limit stopped you.
5. Fewer corrections wins. If they tie, stay with the one you already pay for and cancel the other.

## What it costs the business

| Setup | Cost for the year |
| --- | --- |
| 1 developer on Claude Pro, yearly | $200 |
| 1 developer on ChatGPT Plus | $240 |
| 5 developers on Claude Team Standard, yearly | $1,200 |
| 5 developers on ChatGPT Business, yearly | $1,200 |
| 1 heavy user on Claude Max or ChatGPT Pro at $100 | $1,200 |

Paying for both, $20 each, is $480 a year for one person. That's fine for a month of comparing, and money left on the table after it.

The cost of leaving is low for both. Keep your project rules in AGENTS.md or a plain file both can read, and a switch costs you a week of getting used to it, not a rebuild.

## One more thing from Uncle

Write your project instructions once, in a file any agent can read. Uncle has seen teams lose a month rebuilding prompts and rules every time they changed tools. A good AGENTS.md outlives every agent you'll ever pay for.

## You can ignore these

- **Benchmark tables from launch week.** Both sides ship new models every few months. Your tickets are the benchmark that matters.
- **"Codex is free."** It is, for quick tasks on Free. Daily work needs a paid plan.
- **The $500 ChatGPT Pro tier on day one.** Fair for someone who has measured that they need it. Nobody needs it to start.

## Questions people ask

### Is Codex better than Claude Code?

There is no single answer. Both cost $20 a month to start. Try each on the same 5 tickets for a week and count how often you had to correct it.

### Is Codex free?

Codex is on ChatGPT Free for quick coding tasks, subject to rollout. Regular use needs Go at $8 a month or Plus at $20.

### Is Claude Code free?

No. It needs a paid Claude plan from Pro at $20 a month, or an API key.

### Can I use both?

Yes. They work on the same repository and both can read an AGENTS.md file. Paying for both long term is usually one plan too many.

### Which is cheaper for a team?

At list price, Claude Team Standard and ChatGPT Business both come to $20 a seat a month on yearly billing, or $25 monthly.

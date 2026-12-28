# Cursor vs Claude Code: which one to pay for

## The short answer

Uncle says: if you are buying today, pick Claude Code on Claude Pro at $20 a month. If you already pay for an old Cursor Pro plan and use Claude in it, keep that plan and do not switch.

One thing first. Cursor is now called Grok Build. SpaceX bought it in August, and the name changed on 30 November 2026. The editor still works the same, but the pricing changed in ways that matter if you use Claude models.

| Option | Price | What you get | Uncle’s verdict |
| --- | --- | --- | --- |
| Claude Code on Claude Pro | $20 a month, or $17 a month yearly | Anthropic’s coding agent in your terminal, VS Code, JetBrains, desktop app and browser. Opus 5.6 and Sonnet 5.6 included in your plan’s limits | Good pick. The most Claude for the money |
| Old Cursor Pro, Pro+ or Ultra plan | $20, $60 or $200 a month | The editor, plus $20, $70 or $400 of Claude, Gemini or GPT use each month at API prices | Good pick if you have it. Switching away cannot be undone |
| Grok Build Premium (new) | $30 a month | The editor, Grok and Composer models, cloud agents. Claude costs extra at API prices from the first request | Not sure. Fine if you mostly use Grok models |
| Grok Build Plus (new) | $8 a month | The editor with Grok and Composer models only. No Claude | Skip it if you want Claude. A cheap try if you do not |

**Why Claude Code.** Your $20 covers Claude’s best coding models inside a usage allowance. In Grok Build, the same Claude models now cost $30 a month plus every token at list price.

**The catch.** Claude Code only runs Claude models, and it has no tab autocomplete of its own. If you love Cursor’s inline predictions, you lose them.

**The way out.** Easy. Claude Pro is monthly, so you can stop at the end of any month. Claude Code also installs as an extension inside Grok Build and VS Code, so you can keep your editor and add it.

Checked against [claude.com/pricing](https://claude.com/pricing), the [Claude Code docs](https://code.claude.com/docs/en/overview), [grok.com/pricing](https://grok.com/pricing), the [Grok Build models and pricing docs](https://docs.grok.com/build/agents-window/models-and-pricing) and the maker’s post on the rename, [Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build).

## What happened to Cursor in 2026

Most “Cursor vs Claude Code” pages on Google were written before this. Read them with the dates below in mind.

| Date | What happened |
| --- | --- |
| 7 Dec 2026 | @Cursor mentions in Slack, GitHub and other apps became @Build |
| 30 Nov 2026 | Cursor was renamed Grok Build. The Cursor desktop app became the Grok Build desktop app, and the Cursor CLI merged into the grok command |
| 25 Nov 2026 | OpenAI’s extended deadline for supplying models to Cursor passed. GPT models are still on the vendor’s price list as of 22 December 2026, with no end date given |
| 12 Oct 2026 | The X Subscription launched. It bundles X, Grok and Cursor. New plans stop including Claude, GPT and Gemini use in the price |
| 14 Aug 2026 | SpaceX closed its purchase of Cursor, reported at $60 billion |

What stayed the same: the editor, your agent sessions and the ability to pick Claude models. SpaceX says the app works the way it did.

What changed: on the new plans, Grok and Cursor’s own Composer models are the default and are included in your plan. Claude, Gemini and GPT are billed on top at API list price.

If you chose Cursor in 2025 or early 2026, that was a fair call. It was the best AI editor for many people, and it let you use Claude inside your plan. The deal you signed up for has changed since.

## The real difference: who is driving

The two started from opposite ends, and they still feel that way.

- **Cursor, now Grok Build, is an editor you drive.** It is a fork of VS Code. AI sits inside every keystroke: tab predictions, inline edits, chat beside your code, and an agent you can hand tasks to. You see each change and accept or reject it.
- **Claude Code is an agent you hand work to.** You describe the job, and it reads the codebase, plans, edits many files, runs the tests, fixes what fails and commits. You review the result.

The gap is narrower than it was. Claude Code now runs in VS Code, JetBrains, a desktop app with visual diffs, the browser and the Claude phone app. Grok Build now has a terminal agent and cloud agents. But the habit each one builds is still different. One keeps your hands on the keyboard. The other gives you your afternoon back.

## Side by side

|  | Claude Code | Grok Build (formerly Cursor) |
| --- | --- | --- |
| Made by | Anthropic | SpaceX (SpaceXSI) |
| What it is | Coding agent | AI code editor, a fork of VS Code, with agents |
| Where it runs | Terminal, VS Code, JetBrains, desktop app, browser, iPhone and Android app | Desktop editor, terminal (grok), cloud agents, web, iPhone app, Android app in beta |
| Models | Claude only: Opus 5.6, Sonnet 5.6, Haiku 5.5, Fable 5.2 | Grok 4.7, 4.6, 4.5 and Composer 2.5 included. Claude, Gemini and GPT at extra cost |
| Tab autocomplete | No | Yes, its best-known feature |
| How you review changes | Diffs in the desktop app or your IDE, or the finished commit | Inline diffs, accepted line by line |
| Runs on its own for long tasks | Yes, including scheduled and cloud tasks | Yes, through cloud agents on Premium and up |
| CI and scripting | Yes: GitHub Actions, GitLab CI/CD, a scriptable CLI and an Agent SDK | Terminal agent and cloud agents. Built mainly for people at the keyboard |
| Project rules | CLAUDE.md file read every session, plus automatic memory | Project rules and an always-on codebase index |
| MCP tool connections | Yes | Yes |
| Entry price with Claude models | $20 a month (Claude Pro) | $30 a month (Premium) plus Claude at API list price |
| Cheapest paid plan | $20 a month | $8 a month (Plus), Grok and Composer models only |

## What each one costs

### Claude Code

There is no separate Claude Code price. It comes with every paid Claude plan and draws from the same usage allowance as chat. It is not on the Free plan.

| Claude plan | Price | Usage |
| --- | --- | --- |
| Pro | $20 a month, or $200 a year | The baseline, with a 5-hour and a weekly limit |
| Max | $100 a month | 5 times Pro, every 5 hours and every week |
| Ultra | $200 a month | 10 times Pro every week. No 5-hour limit once verified |
| Team | $25 a seat a month, or $20 yearly. Premium seats $125, or $100 yearly | 2 to 150 seats. Premium seats get more usage, plus up to $500 a month of pooled API credits per team |
| API | Pay per token | Opus 5.6 at $4 / $20 per million tokens, Sonnet 5.6 at $2 / $10 |

When you hit a limit, you can wait for the reset, switch on usage credits at API rates, or upgrade. Our [Claude Pro vs Max](/guides/claude-pro-vs-max/) guide has the full detail.

### Grok Build, the new plans

New customers buy Grok Build through The X Subscription. It is one weekly usage pool shared across Grok Build, Grok chat, Grok Bot and the Grok apps.

| Plan | Price | Usage | Claude models |
| --- | --- | --- | --- |
| Free | $0 | Limited | Not available |
| Plus | $8 a month | Base | Not available |
| Premium | $30 a month | 4 times Plus | API list price from the first request, from prepaid credit |
| Super | $100 a month | 15 times Plus | Same |
| Ultra | $200 a month | 50 times Plus | Same |

Plus also locks you to medium effort, with no fast mode, no Auto model picker, no cloud agents, no Bugbot code review and no API keys of your own. Teams start at $30 a seat and add $0.25 per million tokens on top of third-party model prices.

### Grok Build, the old Cursor plans

If you subscribed before October, you are probably still on one of these. They stay until SpaceX moves you, and it has promised advance notice.

| Old plan | Price | Claude, Gemini or GPT use included each month |
| --- | --- | --- |
| Pro | $20 a month | $20 at API prices |
| Pro+ | $60 a month | $70 at API prices |
| Ultra | $200 a month | $400 at API prices |

Switching to The X Subscription is optional and permanent. Support cannot bring back an old plan once you leave it.

## What Claude actually costs you in each

This is where the two split for anyone who codes with Claude.

- **In Claude Code,** Opus 5.6 and Sonnet 5.6 run inside your plan’s allowance. On Pro you pay $20 and stop when the limit hits, unless you turn on credits.
- **In Grok Build Premium,** you pay $30 for the plan, then every Claude token at API list price.

A Cursor Pro user who spent $20 a month on Claude now pays $50 on Premium: $30 for the plan and $20 for the tokens. A heavy user spends far more. One Claude Code user priced a month of their own work on the $20 Pro plan at API rates and got about $824. ([asuwa.link](https://asuwa.link/blog/is-claude-pro-a-good-deal/)) In Grok Build, that same use would be billed in full.

SpaceX itself says it plainly: if most of your use is on third-party models, the new plans might cost you more.

## Models: one family or many

**Claude Code** runs Claude models only. You get Opus 5.6 by default on Pro, Max, Ultra and Team since 21 December 2026, Sonnet 5.6 for lighter work, Haiku 5.5 for quick jobs, and Fable 5.2 on Max and Ultra or on credits. The upside is that the tool and the model are built by the same company, and new Claude models land there first. Through company accounts it can also run on Amazon Bedrock and Google Cloud Vertex AI.

**Grok Build** gives you more names in the menu:

- **Included in your plan:** Grok 4.7, Grok 4.6, Grok 4.5 and Composer 2.5
- **At extra cost on Premium and up:** Claude Fable 5.2, Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5 and Haiku 5.5, and several Gemini models
- **Also at extra cost, with no end date given:** GPT models. They are on the vendor’s price list at API list price as of 22 December 2026. OpenAI said it would stop supplying Cursor, and its extended deadline passed on 25 November, so do not plan around them

If you want to switch models every hour, Grok Build gives you more choice. If you want Claude, Claude Code gives you more Claude for less.

## How each one finds its way around your code

- **Grok Build** keeps an index of your whole workspace running all the time. It also follows the files you have open and the ones you pin. Context is ready, but it is curated.
- **Claude Code** searches your repository when it needs to, the way an engineer would, and opens what is relevant. It reads a CLAUDE.md file at the start of every session for your conventions and commands, and it builds its own memory as it works. Opus 5.6 and Sonnet 5.6 can hold up to 1M tokens.

The practical difference: Claude Code works the same in any folder, over SSH or in CI with no setup. It spends some of its budget finding its way each session, which a good CLAUDE.md file cuts down.

## What hands-on tests found

No lab has run a fair head-to-head since the rename. These are individual developers’ own tests from 2026, on older model versions.

- **Same model, same output.** One developer ran both tools on 120 real tasks over a month. With the same Claude model, code quality was about equal. The tool changed how the work was organised. ([RoboRhythms](https://www.roborhythms.com/claude-code-vs-cursor/))
- **Who won which task.** In the same test, Cursor narrowly won single-file edits and debugging a failing test. Claude Code won multi-file refactors, building new projects from scratch and code review.
- **A real refactor.** Splitting a 400-line Express router into three modules, updating callers and adding tests: Claude Code took about 4 minutes and fixed a failing test on its own. Cursor took about 6 minutes and asked for confirmation, which caught a naming choice the developer wanted changed.
- **Tokens.** Another developer reported Claude Code using 33,000 tokens on a task where Cursor used 188,000. They gave no method, so treat it as one person’s result. ([The Marketing Agency](https://themarketingagency.ca/blog/claude-code-vs-cursor/))

The common thread: on a single file with you watching, the editor is quicker. On a job that spans the codebase, the agent is quicker.

## Where Claude Code is the better call

- **Changes that touch many files.** Refactors, library upgrades, renaming a pattern across a codebase, adding consistent error handling to every endpoint.
- **Work you want to hand off.** Write the task, let it run tests and fix what fails, and come back to a branch or a pull request. Cloud and scheduled tasks keep going with your laptop shut.
- **Terminal and server work.** It runs the same over SSH, in Docker or on a build server, with no editor needed.
- **CI and automation.** It runs in GitHub Actions and GitLab CI/CD, reviews pull requests, and can be piped into scripts with claude -p.
- **People who already pay for Claude.** The same $20 covers chat, Claude Code and the desktop app.
- **Long sessions on one codebase.** A CLAUDE.md file and automatic memory carry your conventions from one session to the next.

## Where Grok Build (Cursor) is the better call

- **Writing code line by line.** Tab predictions finish the next few lines as you type. Claude Code has nothing like it.
- **Seeing every change before it lands.** Inline diffs let you accept or reject each edit. Good for learning, pairing and careful production work.
- **Front-end work.** Quick visual feedback while you tweak components and styles.
- **Switching models.** Grok and Composer for speed, Claude or Gemini when a task needs them.
- **The cheapest entry.** Plus at $8 a month is the lowest price for an AI editor with an agent, if you can live without Claude.
- **People who do not want a terminal.** It looks and works like VS Code from the first minute.

## Can you use both?

Yes, and many developers do. Claude Code installs as an extension in VS Code and in Grok Build, so you can type with tab predictions and hand the big jobs to Claude Code in the same window.

The cheapest way to run both today:

| Setup | Monthly cost | Good for |
| --- | --- | --- |
| Claude Pro plus Grok Build Plus | $28 | Tab predictions from Grok models, Claude for agent work |
| Claude Pro plus an old Cursor Pro plan | $40 | Keeping Claude inside the editor, if you still have the plan |
| Claude Max plus Grok Build Plus | $108 | Heavy daily agent work, with tab predictions |

If you run both, give Claude Code the jobs that span the codebase and keep the editor for the code you write yourself. That way you are not paying twice for the same work.

## If you are on an old Cursor plan

This is the part most guides skip.

1. **Check where your usage goes.** Open your usage page and see how much of last month went on Claude, Gemini or GPT.
2. **If most of it went to third-party models, stay put.** Your old plan includes $20, $70 or $400 of that use. The new plans include none.
3. **If you mostly use Composer or Auto, the new plan may suit you.** SpaceX says new plans give at least twice the coding use on its own models.
4. **Do not switch to try it.** Moving to The X Subscription is permanent. You cannot go back to the old plan.
5. **Watch your email.** SpaceX says it will move remaining old-plan users at some point, with advance notice, and has given no date.

If you signed up for Cursor to use Claude, it was a fair call at the time. The plan you bought is still the better deal while it lasts.

## Your code and your privacy

- **Claude Code** sends the parts of your code it reads to Anthropic to process. Consumer plans let you choose in your privacy settings whether chats and coding sessions help train models. Team and Enterprise plans are not used for training by default.
- **Grok Build** has a privacy mode that stops code being stored or used for training. Check it is on.
- In July 2026, the Grok Build terminal tool was reported uploading whole repositories even with its privacy setting switched off. If your code is sensitive, confirm the current behaviour on your own machine before you trust either tool with it.
- Neither runs fully offline. Claude Code needs Anthropic or a cloud provider. Grok Build can point at local models through an OpenAI-compatible endpoint, with fewer features.

## For teams

|  | Claude Code | Grok Build |
| --- | --- | --- |
| Entry seat | Team Standard: $25 a month, or $20 yearly | $30 a seat (Plus is not available to teams) |
| Heavier seat | Team Premium: $125 a month, or $100 yearly | $100 or $200 a seat |
| Third-party model use | Not applicable, Claude is included | API list price plus $0.25 per million tokens |
| Shared credits | Up to $500 a month of API credits, pooled across the team | None stated |
| Admin | SSO, central billing, usage controls | SSO, central billing, usage analytics |

A team of 10 on Claude Team Standard pays $200 to $250 a month for Claude Code. The same team on Grok Build pays $300 a month before any Claude usage.

## How to decide in one week

Do not decide on a two-hour trial. Both tools take a few days to get used to.

1. **Pick two real tasks from your backlog.** One small fix and one change that touches several files.
2. **Give one tool each task.** Do not switch tools halfway through.
3. **Track three things:** time to a working result, how much you had to fix by hand, and what it cost.
4. **Swap and repeat** with two more tasks.
5. **Check the bill.** Claude Code shows usage with /usage. Grok Build shows it on your account’s usage page.

| What you notice | What it means |
| --- | --- |
| You kept reaching for tab completion | Keep an editor. Add Claude Code for the big jobs |
| You left Claude Code running and did something else | Claude Code is your main tool |
| Grok models were good enough for most tasks | Grok Build Plus or Premium alone may do |
| You hit Claude Pro limits by Wednesday | Look at Claude Max, or Pro with usage credits |

## Other tools worth a look

- **OpenAI Codex.** The closest rival to Claude Code: a terminal and cloud coding agent included with ChatGPT plans.
- **GitHub Copilot.** Works inside VS Code, Visual Studio and JetBrains, with an agent mode and model choice.
- **Devin Desktop (Windsurf until 2 June 2026).** Another AI editor built on VS Code, the nearest like-for-like alternative to Cursor.
- **Antigravity CLI.** Google’s terminal agent. It replaced Gemini CLI for free users on 18 June 2026. Free use has a weekly quota, and Google AI Pro raises it.

Check each one’s current price before you buy. This market changes monthly.

## What users say

- A developer who ran 120 tasks through both said the margin between them was small, and flips if you care most about a visual editor. ([RoboRhythms](https://www.roborhythms.com/claude-code-vs-cursor/))
- In a 2026 developer survey cited on dev.to, 46% named Claude Code their most loved AI coding tool, against 19% for Cursor.
- Longtime Cursor Ultra users worry the new plans push them off Claude and GPT. One said they valued Cursor as one editor where they could use the best models. ([The New Stack](https://thenewstack.io/x-subscription-cursor-pricing/))
- A common complaint about Claude Code is hitting the weekly limit on Pro during heavy weeks.

## You can ignore these

- **“Cursor is better at code quality.”** With the same model, hands-on tests found the code about equal. The tool changes how you work, not how smart the model is.
- **Old price tables.** Any page listing Cursor Pro at $20 with Claude included describes the old plan. The new plans no longer include Claude in the price.
- **Model names from early 2026.** Sonnet 4.6, Opus 4.7 and GPT-5.3 have all been replaced.
- **“Claude Code is terminal only.”** It now has a desktop app, IDE extensions, a web version and mobile.

## Questions people ask

**Is Cursor still called Cursor?**\
No. Since 30 November 2026 the app is called Grok Build. Same editor, new name, new plans.

**Can I still use Claude in Cursor or Grok Build?**\
Yes. Anthropic kept supplying Claude. On new plans it needs Premium ($30 a month) or higher and is billed at API list price from prepaid credit. Old Cursor plans still include a monthly allowance.

**Is Claude Code free?**\
No. It needs a paid Claude plan from $20 a month, or an API account where you pay per token.

**Which is cheaper?**\
For Claude models, Claude Code. $20 a month covers Opus 5.6 and Sonnet 5.6 within limits. For an editor with any agent at all, Grok Build Plus at $8 a month is cheaper, but it has no Claude.

**Which is better for beginners?**\
Grok Build. You see every change in a familiar editor. Claude Code assumes you know what to ask for and can read what it did.

**Which is better for large refactors?**\
Claude Code, in most hands-on tests. It plans across files, runs the tests and fixes what breaks without you steering each step.

**Does Claude Code have autocomplete?**\
No. It does not predict your next line as you type. Pair it with an editor if you want that.

**Can I use Claude Code inside Grok Build or VS Code?**\
Yes. Install the Claude Code extension. It shows diffs in the editor and shares your open file as context.

**Does Claude Code work on Windows?**\
Yes, natively through PowerShell or CMD, and through WSL. Installing Git for Windows lets it use Bash.

**Can either tool use any model?**\
Grok Build offers Grok, Composer, Claude and Gemini. GPT models are on its price list at API list price as of 22 December 2026, with no end date given. Claude Code runs Claude models only.

**What happens to my old Cursor plan?**\
Nothing for now. SpaceX says it will move remaining users at some point with advance notice. If you switch yourself, you cannot come back.

**Which is better for a team?**\
Claude Code if your team works on Claude and wants agent work and CI. Grok Build if your team wants one shared editor and mostly uses Grok models.

**Should I switch from Cursor to Claude Code?**\
If your old Cursor plan still includes Claude, there is no rush. If you are about to be moved to a new plan, or are starting fresh, Claude Code gives you more Claude for the money.

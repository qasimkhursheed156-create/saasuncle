# Claude Sonnet vs Opus: when the bigger model is worth it

## The short answer

Uncle says: start with Opus 5.6 for anything hard or long, and use Sonnet 5.6 for clear, everyday tasks. On a paid plan you already have both, so you choose per task.

|  | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| Best for | Long agentic coding, messy problems, high-stakes work | Clear tasks, bug fixes, documents, slides, high volume |
| API price per million tokens | $4 in, $20 out | $2 in, $10 out |
| Speed | Moderate | Fast |
| Context window | 1M tokens | 1M tokens |
| Max output | 128K tokens | 128K tokens |
| On the Free plan | No | Yes |
| Uncle’s verdict | Good pick. The default for most work | Good pick. The right call when you know what “done” looks like |

**Why Opus.** It handles vague asks and long, multi-step jobs better, and it often finishes in fewer turns. Anthropic now recommends it as the starting model for most work.

**The catch.** Opus costs twice as much per token and fills your plan’s usage meter faster. On a tight plan or a big API bill, that adds up.

**The way out.** Free and instant. You can switch models in the menu next to the send button, or with /model in Claude Code, and the conversation carries on.

Checked against Anthropic’s [model overview](https://platform.claude.com/docs/en/models/overview), [pricing page](https://claude.com/pricing) and [launch post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6).

## The four Claude models, in one line each

Anthropic sells four current models. Sonnet and Opus sit in the middle.

| Model | What Anthropic built it for | API price per million tokens (in / out) |
| --- | --- | --- |
| Fable 5.2 | The hardest reasoning and the longest agent jobs | $8 / $40 |
| Opus 5.6 | Long-running agentic coding and knowledge work | $4 / $20 |
| Sonnet 5.6 | The best mix of speed and intelligence | $2 / $10 |
| Haiku 5.5 | High-volume, fast jobs such as sorting, extraction and routing | From $0.10 / $0.50 |

Doing AI research? Anthropic says that since Fable 5.2 it trains its public models not to move far beyond Opus 5.5 at pretraining methods, AI architectures and kernels. For that work, test Opus 5.5 before you pay for Fable.

## What changed this autumn

Most comparisons on page 1 still describe Opus 4.6, Opus 5 or Sonnet 4.6. The pair you get today is newer, and the price gap between them is smaller.

| Date | What changed |
| --- | --- |
| 21 Dec 2026 | Opus 5.6 and Sonnet 5.6 replaced the 5.5 models at the same prices. Opus 5.5 and Sonnet 5.5 are still available |
| 9 Nov 2026 | Fable 5.2 arrived above Opus at $8 / $40 |
| 7 Oct 2026 | Haiku 5.5 arrived for high-volume work |
| 28 Sep 2026 | Sonnet 5.5 arrived. Anthropic says it is over 30% faster than Sonnet 5 and costs up to 30% less per task, at the same $2 / $10 |
| 22 Sep 2026 | Opus 5.5 arrived. Anthropic says it matches Fable 5.1 on most work and costs about 40% less to run than Opus 5. Its token price fell 20% to $4 / $20 |

If you settled on Sonnet earlier this year because Opus was too dear, that was a fair call. Opus 5 cost $5 / $25. The sums have changed.

## How they compare, spec by spec

|  | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| API ID | claude-opus-5-6 | claude-sonnet-5-6 |
| Input price per million tokens | $4 | $2 |
| Output price per million tokens | $20 | $10 |
| Cache reads per million tokens | $0.20 | $0.10 |
| Batch price (50% off) | $2 / $10 | $1 / $5 |
| Fast mode | $8 / $40, up to 2.5 times faster output. Opus 5.6 has it on Google Cloud only as of 22 December 2026, and Anthropic says its own platform is coming soon. Opus 5.5 has it on the Claude API | Not offered |
| Speed | Moderate | Fast |
| Context window | 1M tokens | 1M tokens |
| Max output | 128K tokens | 128K tokens |
| Thinking | Adaptive, always on | Adaptive, always on |
| Default effort in the Claude apps and Claude Code | Medium | Medium |
| Default effort on the API | Medium | Medium |
| Reliable knowledge cutoff | October 2026 | October 2026 |
| Plans | Pro, Max, Ultra and Team. On Enterprise once an owner turns it on | Every plan, including Free. On Enterprise once an owner turns it on |

Both read text and images, use tools and work in many languages. The window and the output limit are the same, so long documents are no reason to pick one over the other.

## The benchmarks

These are Anthropic’s own published scores from 21 December 2026. Opus 5.6 leads on all of them.

| Benchmark | What it tests | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- | --- |
| Terminal-Bench 4.1 | Agent coding in a terminal | 73.0% | 67.9% |
| FrontierCode 2.0 | Code changes ready to merge | 57.6% | 52.1% |
| Terminal-Bench-Science 0.1 | Scientific research by an agent | 79.3% | 74.9% |
| Harvey LAB 2.0 | Legal work (Elo) | 2219 | 2109 |
| AutomationBench 1.5 | Business workflows | 63.0% | 50.0% |

One thing to know before you read too much into this. Each score is at the model’s highest effort where Anthropic reported it, and at xhigh for FrontierCode, so expect less at the default setting. Benchmarks are short, clean tasks. The gap shows up on long, messy ones.

An outside index points the same way. Anthropic lists version 5.1 of the Artificial Analysis Intelligence Index at 65 for Opus 5.6 and 59 for Sonnet 5.6. In September, Artificial Analysis also measured Sonnet 5.5 at max effort using more output tokens per task than any model it had tested.

## Where Opus 5.6 is worth it

Pay for Opus when one wrong step early would spoil everything after it.

- **Changes across a whole codebase.** Refactors that touch many files, or architecture decisions with no clear answer.
- **Hard debugging.** Bugs that only show up sometimes, or that cross several systems.
- **Long agent runs.** Jobs that run for hours with little supervision.
- **Vague asks.** “Figure out why sign-ups dropped” needs judgment before it needs typing.
- **High-stakes review.** Contracts, board reports, security-sensitive code, anything you would hate to get wrong.
- **Dense visuals and open research.** Reading busy charts, diagrams and screenshots, and pulling a view together from sources that disagree.

Some requests go to an older model. In biology, cybersecurity and cryptography, Opus 5.6 and Sonnet 5.6 pass some requests to an earlier model, such as Opus 5.5 or Sonnet 5.5. Opus 5.6 does the same for research on LLM pretraining. If that is your work, expect the older model’s answers.

## Where Sonnet 5.6 is the better call

Use Sonnet when you already know what the finished thing looks like.

- **Everyday coding.** A function, a test, an endpoint, a bug with a clear repro.
- **Documents, slides and spreadsheets.** Anthropic built Sonnet 5.6 for everyday coding and professional work.
- **High volume.** Support replies, data extraction, summaries, routine automation.
- **Anything interactive.** It answers faster, which matters when you are waiting.
- **Long documents on a budget.** It reads the same 1M tokens at half the price.

## Writing: which one sounds better?

Both 5.5 models write more clearly than the generation before, with the main point up front. One tester ran six office jobs twice on each 5.5 model, before the 5.6 models came out on 21 December 2026. Both got every job right. Sonnet kept closer to word limits: on a 100-word meeting summary Sonnet wrote 102 and 103 words, Opus wrote 118. A full set of jobs cost $0.19 on Sonnet and $0.40 on Opus. ([AI for Mortals](https://www.aiformortals.co/blog/claude-sonnet-vs-opus))

For drafting, rewriting and summaries, Sonnet is enough. For a nuanced synthesis or a hard edit of a long piece, Opus earns its price.

## The price trap: cheaper per token is not always cheaper per job

Opus costs twice as much per token. It often costs less per finished task, because it takes fewer turns and fewer tokens to get there. Anthropic’s own guide says this, and one public test shows it.

The same tester built five projects with no follow-up prompts, once on each model, at high effort, and priced every run at API rates. These are 5.5 results, from before 21 December 2026:

| Build | Sonnet 5.5 | Opus 5.5 |
| --- | --- | --- |
| Launch video | $12.41, 73 min | $29.68, 116 min |
| Horror game | $15.35, 114 min | $20.89, 91 min |
| Website rebuild | $57.64, 206 min | $33.67, 63 min |
| Code-only demo | $13.39, 50 min | $10.74, 47 min |
| Role-playing game | $19.54, 81 min | $12.69, 53 min |
| Total | $118.33, 524 min | $107.67, 370 min |

Opus was cheaper on three of five builds, cheaper overall and finished sooner on four. On the website rebuild, Sonnet read 215.5M input tokens against Opus’s 90.5M. In blind rankings, Opus won two of the three judged builds. ([AI for Mortals](https://www.aiformortals.co/blog/claude-sonnet-vs-opus))

One person’s five builds prove nothing on their own. They do show the rule: on long jobs, measure cost per finished task, not price per token. And keep Sonnet off max effort, where it gets wordy.

## What each one does to your plan’s limits

On Pro, Max and Ultra, both models draw from the same usage meter. Opus fills it faster per message, and Fable faster still.

- **Free** gives you Sonnet and Haiku. Opus needs a paid plan.
- **Pro, Max, Ultra and Team** start you on Opus 5.6 in Claude and in Claude Code.
- **If you keep hitting limits,** lower the effort setting first. Then move routine work to Sonnet. Anthropic suggests the same order.
- **Long chats cost more on either model,** because each reply rereads the conversation.

Our [Claude Pro vs Max](/guides/claude-pro-vs-max/) guide covers the limits in full.

## Effort matters as much as the model

Effort tells Claude how hard to work. Higher effort means longer thinking, more tool calls and more checking. Lower effort gives a quicker, more direct pass.

- Both models offer low, medium, high, xhigh and max.
- In the Claude apps and Claude Code, both start on medium.
- In September, Sonnet 5.5 at max effort wrote more tokens per task than any model Artificial Analysis had measured, so Sonnet at max can cost more than Opus at medium. Keep Sonnet on low, medium or high.
- Change one thing at a time. If an answer falls short, raise effort before you switch model, so you know which one helped.

## Switching models in Claude Code

Claude Code starts on Opus 5.6 on every paid plan. You can change it at any time, and the conversation keeps its history.

| What you want | How |
| --- | --- |
| Pick from a list | Type /model and choose. Enter saves it as your default, s uses it for this session only |
| Switch straight away | /model sonnet, /model opus, /model haiku or /model fable |
| Start a session on a model | claude --model sonnet |
| Set it for a shell | ANTHROPIC\_MODEL=sonnet |
| Set it for a project | Add “model”: “sonnet” to your settings file |
| Check what you are on | /status |
| Change effort | /effort |

**The best of both: opusplan.** Type /model opusplan. Claude Code uses Opus while it plans, then switches to Sonnet to write the code. You get Opus’s judgment on the plan and Sonnet’s price on the typing. For most coding days, this is the setting Uncle would leave on.

## A simple way to pick, every time

Ask four questions about the task. Each yes points toward Opus.

1. Is the goal vague, or does it need a decision before any work?
2. Will it touch more than a handful of files or systems?
3. Will it run for a long time without you checking in?
4. Would a mistake be expensive or embarrassing?

| Yes answers | Use |
| --- | --- |
| 0 | Sonnet 5.6 at low or medium effort |
| 1 | Sonnet 5.6 at high effort, or Opus 5.6 at medium |
| 2 or more | Opus 5.6 |
| Opus at xhigh still falls short | Fable 5.2 |

When Sonnet stalls on a task, hand it to Opus with the plan so far and the error. Do not start again from scratch.

## Test both on your own work

Anthropic suggests a short test, and it beats any benchmark.

1. Pick one short, clear task and one long, multi-step task you do often.
2. Run both on Opus and on Sonnet with the same prompt and files, at default effort.
3. Count how many turns each needed to reach something you would use.
4. Note the cost or how much of your limit each used.

Rerun it when a new model comes out. The answer changes more often than people think.

## Where Haiku and Fable fit

- **Haiku 5.5** is the fastest and cheapest, from $0.10 per million input tokens. Use it for short, high-volume jobs such as sorting tickets or pulling fields out of forms. Anthropic’s scores put it well behind Sonnet on hard work: 39.2% against 70.6% for Sonnet 5.5 on Terminal-Bench 4.0.
- **Fable 5.2** sits above Opus at twice the price. Anthropic suggests it only when Opus at higher effort still falls short. It is included on Max and Ultra up to half your weekly limit, and costs credits on Pro.

## What users say

Opinion is split, and both camps have a point. On Reddit’s r/claude, some users find Opus clearly more reliable on tricky work. Others say Sonnet does just as well when you give it a clear plan, and that Opus sometimes overcomplicates simple jobs. That split is the whole answer: Sonnet needs a plan, Opus can make one.

## You can ignore these

- **Comparisons of Opus 4.x and Sonnet 4.6.** Those models are legacy now, and their prices ($5 / $25 and $3 / $15) no longer apply to the current pair.
- **“Sonnet is one fifth the price of Opus.”** It was true for older models. Today Opus is exactly twice Sonnet’s token price.
- **Sonnet at max effort.** It burns tokens for little gain. Move to Opus instead.
- **Picking one model for everything.** You already pay for both.

## Questions people ask

### Is Claude Opus better than Sonnet?

For long, complex or vague work, yes. For clear, everyday tasks, Sonnet 5.6 is close enough and costs half as much per token. On the benchmarks Anthropic published on 21 December 2026, Opus 5.6 leads on all of them.

### Is Claude Opus slower than Sonnet?

Yes. Anthropic rates Sonnet 5.6 as fast and Opus 5.6 as moderate. Opus can still finish a long job sooner, because it often needs fewer turns. Opus also has a fast mode at twice the price, on the Claude API with Opus 5.5 and on Google Cloud with Opus 5.6.

### How much more expensive is Opus than Sonnet?

Exactly twice per token: $4 against $2 per million input tokens, and $20 against $10 per million output tokens. Per finished task the gap is often smaller, and sometimes Opus is cheaper.

### Is there anything better than Opus?

Yes. Fable 5.2 is Anthropic’s top model, at $8 / $40 per million tokens. Anthropic suggests it only when Opus at higher effort still falls short.

### Is Opus 4.5 the best coding model?

No. Opus 4.5 is a legacy model from 2025. Anthropic deprecated it on 23 November 2026 and plans to retire it from the Claude API on 22 January 2027. Anthropic says to move to Opus 5.6. That is the current Opus, and Fable 5.2 sits above it.

### Which Claude model is best for coding?

Opus 5.6 for long agent runs, big refactors and hard bugs. Sonnet 5.6 for everyday tickets, tests and fixes. In Claude Code, opusplan gives you Opus for planning and Sonnet for writing the code.

### Can I use Claude Opus for free?

No. The Free plan includes Sonnet and Haiku. Opus starts on Pro at $20 a month.

### Does Sonnet use fewer tokens than Opus?

Not always. On long jobs Sonnet can use more, because it takes more turns. In one public test Sonnet read 215.5M input tokens on a build where Opus read 90.5M.

### Can businesses use Opus and Sonnet together?

Yes, and most should. Route clear, high-volume work to Sonnet and send the hard or high-stakes cases to Opus. On Enterprise, both 5.6 models are [off until an owner turns them on](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) in Organization settings > Models. On the API, Sonnet can also consult Opus through the advisor tool, which is in beta.

On the API, Opus 5.6 requires data retention by default. If your organization has zero data retention and is not eligible to keep it with Opus 5.6, requests return an error until you turn retention on. Anthropic points those organizations to Opus 5.5.

### Do Opus and Sonnet have the same context window?

Yes. Both read up to 1M tokens and write up to 128K tokens in one reply.

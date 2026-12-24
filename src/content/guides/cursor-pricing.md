# Cursor pricing: what Grok Build costs now, and who should keep the old plan

## The short answer

If you already have an old Cursor Pro, Pro+ or Ultra plan, Uncle would keep it. Those plans still run for existing customers, and they include Claude, GPT and Gemini use in the price. The new plans don't.

If you are buying today, it depends on which models you want. Happy with Grok and Composer models: Plus at $8 a month is a cheap first try, and Premium at $30 is the plan most people will end up on. Want Claude in your editor: price it honestly, because on the new plans every Claude request is billed on top at API list price.

One thing first. Cursor is now called Grok Build. SpaceX bought it, and the name changed on 30 November 2026. People still search for Cursor pricing, so that is the name on this page.

| Plan | Price | Grok Build usage | Uncle's verdict |
| --- | --- | --- | --- |
| Old Cursor Pro, Pro+ or Ultra | Your existing price | Two monthly pools: included models and other models | Good pick if you have it. Keep it |
| Free | $0 | Limited agent requests. No cloud agents | Fine for a look around |
| Plus | $8 a month, or $80 a year | Agent included. Grok and Composer models only | Good pick to try it cheaply |
| Premium | $30 a month, or $300 a year | 4 times Plus, cloud agents, code hosting, AI code review | Good pick for daily use on Grok models |
| Super | $100 a month, or $1,000 a year | 15 times Plus | Not sure. Only once Premium runs out often |
| Ultra | $200 a month, or $2,000 a year | 50 times Plus | Skip it, unless Super still runs out |

**Why it splits this way.** The new plans bundle Grok Build with Grok chat and X in one shared weekly usage pool. Grok 4.7, 4.6, 4.5 and Composer 2.5 come out of that pool. Claude, Gemini, GPT and Muse models don't. On Premium and above they are paid at API list price from prepaid credit. On Free and Plus you cannot use them at all.

**The catch.** The pool is shared. A long Grok chat in the evening and a long agent session in the afternoon come out of the same weekly allowance.

**The way out.** Easy to cancel. Hard to come back: the help docs say the legacy plans continue for existing customers, and nothing on the page says a new customer can join one. Treat leaving an old plan as one-way.

Checked against [grok.com/pricing](https://grok.com/pricing) and the Grok Build [models and pricing docs](https://docs.grok.com/build/agents-window/models-and-pricing), last updated 23 November 2026, on 22 December 2026. Yearly prices are from the [subscription pricing docs](https://docs.grok.com/x-subscription/pricing), last updated 16 December 2026, on 24 December 2026. Teams seats are billed monthly only. Prices are US web prices before tax.

## If this is you

Still choosing between editors and agents? Uncle keeps every answer about [AI coding tools](/ai-coding-tools/) on one page.

- **You pay for an old Cursor plan and use Claude in it.** Keep it. You'd pay $30 plus every Claude token to get the same on a new plan.
- **You're new and mostly want fast autocomplete and edits.** Plus at $8 for a month. Grok and Composer models do that job, and you'll know within a week.
- **You use the agent every day on one codebase.** Premium at $30. Cloud agents and code review start here.
- **You want Claude to do the heavy lifting.** Price Premium plus Claude tokens against [Claude Code pricing](/guides/claude-code-pricing/), where Claude sits inside a $20 plan. [Cursor vs Claude Code](/guides/cursor-vs-claude-code/) covers the head to head.
- **A team.** Teams seats match a Premium, Super or Ultra tier, with one shared balance and one spend cap set by an admin. Plus is not offered for teams.

## The facts, dated

From Grok Build's own pages, checked 22 December 2026.

- **Included models:** Grok 4.7, Grok 4.6, Grok 4.5 and Composer 2.5, from the shared weekly pool.
- **Overage on included models,** per million tokens in and out: Grok 4.7, 4.6 and 4.5 at $2 and $6; Composer 2.5 at $0.50 and $2.50.
- **Third-party models:** Claude, Gemini, GPT and Muse are billed separately at API list price on Premium and above. Teams and Enterprise also pay a Grok Build token rate of $0.25 per million tokens on eligible models.
- **Spend controls:** prepaid credit, optional auto top-up, and a monthly cap on paid overage that holds whatever the balance.
- **Data residency:** opting in adds 10%.
- **Legacy plans:** Hobby, Start, Pro, Pro+, Ultra and the old Teams seats continue for existing customers, with two monthly pools and on-demand usage instead of top-ups.

## The concerns people actually have

**"Did my Cursor plan get more expensive?"** If you're on an old plan, no. The price stays, and your models stay inside it. If you cancel and come back, you land on the new plans.

**"Can I still use Claude in Cursor?"** Yes, on Premium and above, paid per token on top. On Plus you can't. Claude Code also installs as an extension inside the editor, which is how many people keep Claude without paying for it twice.

**"How big is the pool?"** The pricing page gives multipliers, not numbers: Premium is 4 times Plus, Super 15 times, Ultra 50 times. Nobody outside can tell you in hours. The one-week test below is the only honest answer.

**"Will GPT models stay?"** Grok Build bills GPT like Claude, as a third-party model. Treat anything outside Grok and Composer as an extra.

## How to try it

1. Start on Plus at $8, monthly.
2. Use only the included Grok and Composer models for 5 working days.
3. Note each day whether the output was good enough to keep without rewriting.
4. Note when the weekly pool runs low.
5. Good output and the pool lasts: stay. Good output, pool runs out: Premium. Output not good enough: the editor isn't your problem, the model is, and Claude Code or Codex is the next thing to try.

## What it costs the business

| Setup | Cost for the year |
| --- | --- |
| 1 developer on Plus | $96 paid monthly, or $80 paid yearly |
| 1 developer on Premium | $360 paid monthly, or $300 paid yearly |
| 1 developer on Super | $1,200 paid monthly, or $1,000 paid yearly |
| 1 developer on Premium plus about $50 a month of Claude tokens | $960 |

That last row is an illustration, not a quote. Claude tokens depend entirely on how you work, so set the monthly overage cap before the first invoice does the teaching.

The cost of leaving is low for the code and high for the deal. Your code is in git. What you can't get back is an old plan.

## One more thing from Uncle

Before you touch your billing page, take a screenshot of the plan you're on and what it includes. Plans that are no longer sold have a way of disappearing from the menus, and it's good to know exactly what you'd be giving up.

## You can ignore these

- **Cursor pricing pages written before December 2026.** They describe plans new customers can no longer buy.
- **Ultra on day one.** It's 50 times Plus. Very few people need that before they've measured Premium.
- **"Switch now, the new plans are better."** Better for Grok models. Worse if Claude was why you came.

## Questions people ask

### How much does Cursor cost now?

Cursor is now Grok Build. New plans are Free, Plus at $8 a month, Premium at $30, Super at $100 and Ultra at $200. Old Cursor plans continue for existing customers.

### Is Cursor still free?

There is a Free plan with limited agent requests. It does not include cloud agents, code hosting or third-party models such as Claude.

### Can I keep my old Cursor Pro plan?

Yes. Grok Build's docs say legacy plans continue for existing customers. Nothing says a new customer can join one, so think before you cancel.

### Does Cursor still include Claude?

On old plans, yes, inside the price. On new plans, Claude is billed separately at API list price, from Premium up.

### What is the cheapest way to use Claude in an editor?

Claude Code on Claude Pro at $20 a month, installed as an extension in VS Code or Grok Build. See [Claude Code pricing](/guides/claude-code-pricing/).

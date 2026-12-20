# How many tokens do you get with Claude Pro?

## The short answer

There is no fixed number. Anthropic does not publish a token allowance for Claude Pro. Uncle would stop looking for one and measure a normal week instead.

Pro is sold as usage. It refills every 5 hours and every week, and Anthropic says how fast you use it depends on the model, the length of your chats and the size of your files. What it does publish is the gap between plans.

| Plan | What Anthropic publishes | Uncle’s verdict |
| --- | --- | --- |
| Free | Limited usage every 5 hours and every week | Good pick. For light use |
| Pro | At least 5 times Free in each 5-hour session | Good pick. For daily work |
| Max | 5 times Pro, every 5 hours and every week | Not sure. Only if Pro stops you often |
| API | Billed per million tokens | Good pick. When you need an exact, countable number |

**Why there is no number.** A token count would mislead. The same 20 messages can cost very different amounts depending on the model and how long the chat has become.

**The catch.** You cannot plan a session by arithmetic. A long document or a long coding run may use far more than you expect.

**The way out.** If your work needs a known number of tokens, the API bills per token: $2 in and $10 out per million for Sonnet 5.5, and $4 in and $20 out for Opus 5.5. Pro does not work that way.

Checked against [claude.com/pricing](https://claude.com/pricing) and Anthropic’s help center on 20 December 2026. Prices are US web prices before tax.

## If this is you

This page is one part of Uncle’s guide to [Claude pricing](/guides/claude-pricing/), which covers every plan in one place.

- **You want to know if Pro is enough.** Count how often it stops you. See [Claude usage limits](/guides/claude-usage-limits/).
- **You work with very long documents.** Each message re-reads the whole chat, so long files drain a session quickly. Start a new chat per document.
- **You are building a product.** You want the API, where every token is counted and billed.
- **You are deciding whether to pay at all.** See [Is Claude Pro worth it](/guides/is-claude-pro-worth-it/).

## Tokens, usage and the context window

People mix up three things.

- **A token** is a piece of a word. Models read and write in tokens.
- **Your usage limit** is how much work your plan allows before you wait. This is what Pro sells.
- **The context window** is how much one conversation can hold at once. It is a property of the model, not of your plan.

## How to try it

1. Open Settings > Usage at the start of a working day and note the two meters.
2. Do a typical task, such as reviewing one long document.
3. Look again and note how far each meter moved.
4. Repeat for a coding task and a short chat.
5. You now know what your own work costs, which no published figure can tell you.

## You can ignore these

- **Exact token figures for Pro in blog posts.** They are one person’s estimate.
- **Dividing the API price into $20.** Pro is not priced that way, so the sum means nothing.
- **Message counts.** Anthropic does not publish those either.

## Questions people ask

### Does Claude Pro have a token limit?

Not a published one. It has a 5-hour limit and a weekly limit measured as usage.

### How much more do you get on Pro than Free?

At least 5 times the usage in each 5-hour session, according to Anthropic’s pricing page.

### Is the API cheaper than Claude Pro?

It depends on how much you use. The API bills per token, so light use can cost less than $20 a month and heavy use far more.

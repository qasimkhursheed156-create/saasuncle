# Best Claude skills: where to start, and what to skip

## The short answer

Uncle would start with the skills Claude already has, add one from a tool you have connected, then write one of your own for the task you repeat every week. The skill that pays back most is nearly always the one you write.

A skill is a folder of instructions, and sometimes scripts, that teaches Claude how to do one job the same way each time. Claude loads it only when a request calls for it.

| Skill | Who makes it | What it does | Uncle’s verdict |
| --- | --- | --- | --- |
| Excel, Word, PowerPoint and PDF | Anthropic | Creates and edits real files in those formats | Good pick. Already on. Nothing to install |
| A partner skill for a tool you have connected | Notion, Figma, Atlassian and others | Teaches Claude that tool’s own way of working | Good pick. Only for tools you have connected |
| One you write yourself | You | Your report format, your brand voice, your checklist | Good pick. The one that saves the most time |
| A skill provisioned for the whole team | Your Team or Enterprise owner | One standard for everyone | Good pick. Once a personal skill has proved itself |
| A large bundle from a public list | Unknown | Varies | Skip it, until you have read every file in it |

**Why start small.** Skills load when Claude judges them relevant. A few sharp ones get picked correctly. Dozens of vague ones compete with each other.

**The catch.** A skill can contain scripts that run. One from a stranger is code from a stranger. Anthropic’s own example skills are published for demonstration, with a note to test them before relying on them.

**The way out.** Easy. Switch a skill off or delete it. Your chats and files are not changed by it.

Checked against [Anthropic’s help page on skills](https://support.claude.com/en/articles/12512176-what-are-skills) and [Anthropic’s skills repository](https://github.com/anthropics/skills) on 20 December 2026. Uncle has not tested every skill in the directory. This read is based on Anthropic’s pages.

## If this is you

This page sits with Uncle’s answers on [MCP servers](/mcp-servers/), because skills and connectors are two halves of one setup. See [best MCP servers](/guides/best-mcp-servers/) for the connector half.

- **Say you send 30 client reports a month in the same layout.** That layout is a skill. Uncle would write it once, with one finished report as the example, and stop pasting instructions into every chat.
- **Say you have connected Notion or Atlassian.** Their partner skills teach Claude how that tool expects pages and tickets to be made. Uncle would switch on the one that matches your connector and no others.
- **Say you lead a team of 8 and everyone prompts differently.** On Team and Enterprise, an owner can provision a skill for everyone and set it on by default. Uncle would do that with the one skill that has already worked for you.
- **Say you only want better spreadsheets and decks.** You already have that. The document skills are on for every plan.

## The facts

- **Who gets skills.** Free, Pro, Max, Ultra, Team and Enterprise. Skills also work in Claude Code, and through the API in beta.
- **What has to be on.** Code execution must be enabled.
- **Where to find them.** In Claude, under Customize, then Skills. "Browse skills" opens the directory.
- **The format is open.** Anthropic introduced skills in October 2025 and published the format as an open standard, described at agentskills.io.
- **What is in Anthropic’s repository.** The four document skills, a set of example skills and a template. The document skills are under the Apache 2.0 licence.
- **Team controls.** Owners on Team and Enterprise can provision skills for all users. Enterprise can also scan uploaded skills for malicious content.

## Skill, project, connector or custom instruction

People mix these up, and choosing the wrong one is the usual reason a setup feels clumsy.

| Tool | What it holds | When Claude uses it |
| --- | --- | --- |
| Skill | How to do one task | Only when a request needs it, in any chat |
| Project | Background knowledge for one piece of work | Always, inside that project |
| Connector | Access to another tool’s data | When the request needs that tool |
| Custom instructions | How you like Claude to behave | In every chat |

A connector gives Claude access. A skill gives it the method. They are meant to be used together.

## How to try it

1. Pick the task you explained to Claude most often last month.
2. Write the instructions once, as you would brief a new hire, and attach one finished example.
3. Save it as a skill and use it for one week.
4. Count how many times you still had to correct the result.
5. If it was more than 2 times in 10, sharpen the instructions. If it was fewer, share it with the team.

## What it costs the business

Skills are included on every plan. The cost is the hour it takes to write a good one, and the upkeep when your process changes.

The saving is in corrections. A team of 8 that each fix the same formatting mistake twice a day is 80 corrections a week that one skill can remove.

## One more thing from Uncle

A vague description is why a good skill never runs. Claude decides whether to load a skill from its description. Write the description as the situation in which it applies: "use for monthly client reports", not "report helper".

## You can ignore these

- **"Top 100 skills" lists.** Nobody has tested 100 well. Most entries are untested.
- **A skill for something Claude already does well unprompted.** It adds a choice without adding quality.
- **Installing a skill you have not opened.** Read the files first. If there is a script, read that too.

## Questions people ask

### What are Claude skills?

Folders of instructions, scripts and resources that teach Claude a task. Claude loads one only when it is relevant.

### Are Claude skills free?

Yes. They are included on every plan, including Free. Code execution has to be switched on.

### What is the difference between a Claude skill and an MCP server?

An MCP server gives Claude access to another tool. A skill tells Claude how to do a task, which can include how to use that tool well.

### Are third-party skills safe?

Treat one like any code from a stranger. Read it before you install it, and prefer skills from Anthropic or from the maker of the tool.

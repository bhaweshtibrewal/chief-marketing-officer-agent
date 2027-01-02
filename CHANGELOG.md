# Changelog

All notable changes to Chief Marketing Officer are listed here. Versions follow semantic versioning.

## v0.5.3

Fixes in `scripts/week_plan.py`. Each one has a test that failed before:

- A log that cannot be read now ends with exit code 2 as the help text says. It ended with 1, which means that a channel should stop.
- A number with a decimal comma such as 1,50 was read as 150. The run now stops and names the row. The same goes for 1.234, which can mean two things.
- A number such as 2,000 without quotes moved the rest of its row one column on without a word. The run now stops and names the row.
- An empty cell for visits or sign-ups was counted as 0. The run now asks for the number.
- In a week of 1 hour the channel that works got no time and the test got all of it. What works now comes first.
- With one channel that works and nothing to test the plan left out the one open test. It is back.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Chief Marketing Officer: put your marketing hours where customers come from". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New `scripts/week_plan.py`: reads a log of hours, visits and sign-ups per channel, says keep, stop, wait or too slow with the reason and fills next week's hours. It never plans more hours than you have.
- New `references/channel-anchors.md`: what earns a 1, 2 or 3 on each question, twelve channels one person can run with hours, first sign and stop line. A table shows the number of visits after which "no sign-up" is a no.
- The default is one founder with a few hours. Owners, hand-offs and OKRs are for a team and sit in the references.
- The monthly AI answer check has a version one person can do.
- The worked example starts with one founder's third week. The firm of 25 follows. `examples/` holds the log. Tests run in CI.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-marketing-officer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Marketing Officer Agent: See which channel gets no more of your hours, from your own visits and sign-ups. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Marketing Officer: put your marketing hours where customers come from

AI CMO agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See which channel gets no more of your hours, from your own visits and sign-ups.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-marketing-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of week_plan.py on an invented log: one channel to keep, one to wait for, one too slow, one to stop and next week's five hours." width="100%"></picture></p>

</div>

**Chief Marketing Officer Agent** is a free, open-source AI agent skill. It reads your hours, visits and sign-ups for each channel, says keep, stop, wait or too slow and fills next week's hours. It also plans marketing, gives each task one owner, reviews work before it ships, frames spend decisions and reports weekly. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Channels scored before money moves</h3>

<img align="right" src="assets/row-1.svg" alt="Channels scored before money moves: quoted from the worked example" width="470">

You see which channel goes first, which waits and what the first test may cost.

<br clear="all">

<h3>A test that knows when to stop</h3>

<img align="right" src="assets/row-2.svg" alt="A test that knows when to stop: quoted from the worked example" width="470">

Every test gets a budget and a stop line, so a weak channel ends on a date and not on a hunch.

<br clear="all">

<h3>A monthly report with AI answers</h3>

<img align="right" src="assets/row-3.svg" alt="A monthly report with AI answers: quoted from the worked example" width="470">

The review shows sign-ups against the goal and how often AI assistants named you.

<br clear="all">

**What it won't do:** writing the pieces (use the [Content Writer Agent](https://github.com/bhaweshtibrewal/content-writer-agent)) or one claim list across every page (use the [Product Marketing Manager Agent](https://github.com/bhaweshtibrewal/product-marketing-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Which channel gets no more of your hours

Hours, visits and sign-ups per week go in. Part of a captured run of `week_plan.py` on the invented log in `examples/`:

```text
$ python3 week_plan.py log.csv --hours 5 --need 3
KEEP  Answers in two forums: 4.3% of visits sign up and you need 3.0%. 0.9 hours for one sign-up.
WAIT  Clinic software directory: 34 of the 100 visits a first answer needs. Weeks left at this pace: 2. 1.5 hours for one sign-up.
SLOW  LinkedIn posts: 8 visits a week. A first answer needs 100 visits, that is 11 more weeks. 4.5 hours for one sign-up.
STOP  Newsletter ad: 8 sign-ups were due from 250 visits and 2 came. Bad luck alone does that less than 1 time in 20. 0.8 hours for one sign-up.

NEXT WEEK, 5 hours
  0.5 h  write down this week's numbers
  3 h  Answers in two forums (keep)
  1.5 h  Clinic software directory (test)
```

With too few visits it says how many are missing instead of naming a winner.

- **Keep, stop or wait.** `scripts/week_plan.py` judges each channel on your own numbers and fills next week's hours, never more than you have.
- **Scores with anchors.** `references/channel-anchors.md` says what earns a 1, 2 or 3 and gives twelve channels one person can run, each with a stop line.
The Chief Marketing Officer agent plans, delegates, reviews and reports marketing work.

1. **State check.** Writes down what is true today before planning: what is public, what is live, what is still open.
2. **Outcomes and plan.** At most five outcomes, one owner per task, a checkable "done when" for each.
3. **Strategic review.** Seven checks in order, from "right work?" to "nothing leaks", ending in `SHIP`, `FIX` or `HOLD`.
4. **Decision memos.** Three options with cost, risk and a starred pick for anything the owner must decide.
5. **AI-answer loop.** Reads the AI visibility member's monthly table and gives every miss one owner and a fix path.
6. **Channel scoring.** Reach, cost per test, time to signal and fit, with a fixed budget and stop line per test.
7. **Reporting.** A one-screen weekly review and monthly OKRs with baselines.
8. **Distribution beside every build.** Each build item gets a distribution item. Channels inside tools buyers
   already open (marketplaces and registries) are scored before owned audience.

It writes plans, verdicts, memos and reviews as plain text or Markdown in your project.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-marketing-officer-agent
cd chief-marketing-officer-agent/examples
python3 ../skills/chief-marketing-officer-agent/scripts/week_plan.py log.csv --hours 5 --need 3 | head -11
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-marketing-officer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add chief-marketing-officer -- npx -y bhaweshtibrewal-crew --only chief-marketing-officer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks for your numbers per channel (three facts if you have tried nothing yet) and
answers with a week. It can save your answers in `.crew/chief-marketing-officer-agent.md`, next to `.crew/profile.md` (shared by every crew member), after
you agree. Say "reconfigure" later to change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/chief-marketing-officer-agent/SKILL.md` plus 4 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers or quotes.
- Truth beats speed. A claim the product cannot back today is cut or the piece waits.
- Move fast by running tasks side by side and reviewing the same day. Checks are never what you cut to save time.
- Decisions on money, legal wording, public statements under a person's name and messages to real people belong to the owner. You prepare them. You do not make them.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Plan our marketing for this quarter" or "what should marketing do this week?"
- "We launch next month. Build the launch run sheet."
- "Should we try paid search or sponsor a newsletter?"
- "Review this campaign, landing page or article before it ships."
- "Write the weekly marketing review" or "set our marketing OKRs."
- "AI assistants describe us wrongly or never mention us. Fix that."

## Example prompts

```text
Plan our marketing for next quarter. Start with a state check, then outcomes, owners and a channel scoring table.
```

```text
Review this landing page before it ships. Give me SHIP, FIX or HOLD.
```

```text
Should we test a newsletter sponsorship or paid search first? Score both and set a budget and stop line.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Chief Marketing Officer Agent is one folder in the open Agent Skills format (`skills/chief-marketing-officer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-marketing-officer-agent@bhaweshtibrewal` or copy `skills/chief-marketing-officer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/chief-marketing-officer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/chief-marketing-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-marketing-officer-agent/skills/chief-marketing-officer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Marketing Officer Agent?

Chief Marketing Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It reads your hours, visits and sign-ups for each channel, says keep, stop, wait or too slow and fills next week's hours. It also plans marketing, gives each task one owner, reviews work before it ships, frames spend decisions and reports weekly.

### Is Chief Marketing Officer Agent a Claude skill?

Yes. Chief Marketing Officer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Chief Marketing Officer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Chief Marketing Officer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/chief-marketing-officer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Chief Marketing Officer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Chief Marketing Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-marketing-officer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Marketing Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-marketing-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-marketing-officer-agent
/plugin install chief-marketing-officer-agent@chief-marketing-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-marketing-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-marketing-officer-agent
cp -R chief-marketing-officer-agent/skills/chief-marketing-officer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/chief-marketing-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-marketing-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-marketing-officer-agent/references/       playbooks, templates and checklists the workflow loads
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/chief-marketing-officer-agent/scripts/week_plan.py   keep, stop or wait plus next week's hours
examples/                         an invented log
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/chief-marketing-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-marketing-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Marketing%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-marketing-officer-agent/edit/main/skills/chief-marketing-officer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Chief Marketing Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Core Product Manager Agent: Find what breaks your feature before your customers do, in the spec and after. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Core Product Manager: find the gaps in a feature before customers do

AI product manager: an AI agent skill for any AI assistant or agent.

<h3>Find what breaks your feature before your customers do, in the spec and after.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/core-product-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of hard_rows.py on an invented export: a client called Null is gone, zeros in front are lost and a long note is cut." width="100%"></picture></p>

</div>

**Core Product Manager Agent** is a free, open-source AI agent skill. It writes a one-page spec with the edge cases in it, puts hard data through what was built and triages defects. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Edge cases with the answer ready</h3>

<img align="right" src="assets/row-1.svg" alt="Edge cases with the answer ready: quoted from the worked example" width="470">

Each question on what breaks comes with a default for the spec and a short test.

<br clear="all">

<h3>One page says when it is done</h3>

<img align="right" src="assets/row-2.svg" alt="One page says when it is done: quoted from the worked example" width="470">

The spec holds tests you can click yourself, not a wish.

<br clear="all">

<h3>A way back is written down first</h3>

<img align="right" src="assets/row-3.svg" alt="A way back is written down first: quoted from the worked example" width="470">

How to undo the change is in the spec before anybody builds it.

<br clear="all">

<h3>Provisional choices are labelled</h3>

<img align="right" src="assets/row-4.svg" alt="Provisional choices are labelled: quoted from the worked example" width="470">

A number nobody has decided is marked provisional with an owner, so it is never mistaken for a decision.

<br clear="all">

**What it won't do:** ranking the whole road map or judging release switches (use the [Chief Product Officer Agent](https://github.com/bhaweshtibrewal/chief-product-officer-agent)) or the screens themselves (use the [Product Designer Agent](https://github.com/bhaweshtibrewal/product-designer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**Your developer says the import is done. Is it?** The agent writes 20 rows that break imports: a client called Null, a phone number
with zeros in front, 5,000 characters in a note. You put them in, export and it says what your product did to them:

```text
$ python3 scripts/hard_rows.py sample
  06 MISSING  a real family name that code reads as empty: did not come back. Did the import say so?
  07 CHANGED  zeros in front: the zeros in front are gone: the field is stored as a number
  17 CHANGED  5,003 characters: cut at 255 characters. Was the person told?
```

Shortened, from an invented export. Use a test account. It does not see the screen, mails or whether another account can see the
rows. Before the build, `what-breaks.md` has 32 such questions by type of feature, each with a default answer. Run it inside
`skills/core-product-manager-agent/`.

The Core Product Manager agent owns what the core product does and proves it works.

1. **One-page spec.** Three tests you can click, what is left out, a time box and an undo.
2. **What breaks.** 32 questions on import, invite, delete, payment, messages, lists and files, with sources.
3. **Hard rows.** A script that writes 20 test rows and compares the export with what went in.
4. **Actor walk-through.** What each kind of user and agent sees, may do and cannot do.
5. **Acceptance.** One verdict per test, on the live product only.
6. **Defects and feedback.** Critical, Major or Minor, a card with the test that must pass and feedback counted by account.
7. **Rollout.** Switched off, proven, then on in steps.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/core-product-manager-agent
cd core-product-manager-agent/skills/core-product-manager-agent
python3 scripts/hard_rows.py sample | grep -E "MISSING|CHANGED"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/core-product-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only core-product-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from one sentence, before any question. Then the skill reads `.crew/profile.md` (shared by every crew
member) and `.crew/core-product-manager-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are where specs go, what must never break and whether there is a test account. Skip any question, or say
"reconfigure" later. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/core-product-manager-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- One page. Longer means the piece is too big: cut it in two and name the half that ships first.
- Three tests at most, each one a person can click. The third is what they see when it goes wrong.
- Only the live product marks an item done. Passing tests alone never do.
- Money, permissions, legal words, data migrations and switches need the owner's yes. You prepare them.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write a spec for this feature."
- "Write acceptance criteria and a success test for this ticket."
- "Users report this is broken in production. Triage it."
- "Engineering says it is done. Accept it or send it back."
- "Walk this feature through from the admin's seat and the guest's seat."
- "Rank the core backlog for next week."
- "How should we roll this out behind a flag?"
- "Sort this user feedback into the backlog."

## Example prompts

```text
Write a spec for letting users invite a guest to a project. Read src/projects/ first and fill the actor table for owner, guest and API client.

Engineering says ticket CORE-214 is done. Here is the proof run output. Accept it or send it back with a defect card.

We are adding usage limits. Plan the rollout behind a switch: off, then shadow, then enforce, with what we watch at each step.

Here are 40 support tickets from last month. Tag each to a backlog item, count repeats by account and flag defects.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Core Product Manager Agent is one folder in the open Agent Skills format (`skills/core-product-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/core-product-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install core-product-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/core-product-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only core-product-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/core-product-manager-agent
mkdir -p ~/.agents/skills && cp -R core-product-manager-agent/skills/core-product-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Core Product Manager Agent?

Core Product Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It writes a one-page spec with the edge cases in it, puts hard data through what was built and triages defects.

### Does Core Product Manager Agent work with my AI assistant?

Yes. Core Product Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Core Product Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Core Product Manager Agent installed?

Run `npx skills add bhaweshtibrewal/core-product-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Core Product Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install core-product-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/core-product-manager-agent
/plugin install core-product-manager-agent@core-product-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/core-product-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/core-product-manager-agent
cp -R core-product-manager-agent/skills/core-product-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/core-product-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/core-product-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/core-product-manager-agent/references/       playbooks, templates and checklists the workflow loads
AGENTS.md                         the same workflow for other agents
skills/core-product-manager-agent/scripts/   the script the skill runs, with sample data beside it
tests/                            plain-assert tests (python3 tests/run_all.py)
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
pip install skills-ref && agentskills validate skills/core-product-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/core-product-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Core%20Product%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/core-product-manager-agent/edit/main/skills/core-product-manager-agent/SKILL.md), change it and press the green button. GitHub makes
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

Core Product Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

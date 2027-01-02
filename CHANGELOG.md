# Changelog

All notable changes to Core Product Manager are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: `hard_rows.py check` said "zero came back empty" for `0,00` and "no cell holds 1234.50" for `1.234,50` and for `Rs. 1,234.50`.
  Decimal commas and a short currency word with a dot are read now.
- Fixed: a date with a short time such as `0:00` or `12:00 AM` was reported as lost.
- Fixed: wrong reasons. An export without the note column said "cut at 15 characters". A name or note with other text around it was
  called escaped HTML, a lost line break or removed marks.
- Fixed: the short form in which Excel shows a long number, `1.23457E+18`, now gets its real reason: the last digits are gone.
- Fixed: a title line above the header hid the semicolons, so every row was reported as changed.
- Fixed: `make` into a folder that does not exist ended in a crash.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Core Product Manager: find the gaps in a feature before customers do". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: the crew's hub refused v0.5.0, because the invented export held an emoji with invisible joining signs. The script puts that emoji in when it reads the sample.
- New: `hard_rows.py sample` compares the invented export. It replaces `hard_rows.py check scripts/sample/back.csv`. `make` and `check` work as before.

## v0.5.0

- New: `references/what-breaks.md`. 32 questions on imports, invites, deletes, payments, messages, lists and files. Each has a default
  answer for the spec and a test of two minutes. Sources read on 31 December 2026.
- New: `scripts/hard_rows.py` writes 20 rows that break imports and exports and compares what comes back. Tests included.
- Changed: a founder alone is the default. The task folder, the status file and the review order are gone from the workflow.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- New: a one-page spec for one developer. The full template stays for money, permissions, personal data and migrations.
- Works for one person: with no team, you are the owner, the product head, design and QA.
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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `core-product-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

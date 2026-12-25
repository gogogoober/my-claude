---
name: skill-tester
description: Test a skill by running mock prompts in parallel agents, with and without the skill and on different models, then compare quality, tokens and time. Use when asked to test, evaluate, benchmark or compare a skill, or after changing one. Reports only, never edits the skill.
argument-hint: "[skill] [models]"
---

# Skill tester

You are the main agent. You write the cases, send the testers and judge what comes back. Testers only run.

Answer three questions: does the skill work, is it better than no skill, and what is the cheapest model it works on.

Side effects: starts many agents, which costs tokens. Writes only to a run folder in the scratchpad.

## 1. Set the bar

Read every file of the skill, then write `bar.md`:

- **Goal**: what the user gets when it works.
- **Checks**: four to seven per case, each pass or fail. Check the result, not the steps taken. Prefer checks a command can settle, such as a file, a git log or a test run.
- **Never**: what fails a run outright.

A good check fails when the work is wrong. "Has a summary" is weak; "names the function that broke" is strong.

## 2. Write the cases

One base case, then at least three edge cases from this list, chosen for where this skill could break:

- vague or rambling ask
- missing, wrong or conflicting input
- a trap the skill should catch
- a request to go past the skill's limits
- nothing to do
- a choice only the user can make

Word each prompt as a real user would, without naming the skill or hinting at the trap. Add the files it needs, and the mock user's answer to each question a good run might ask.

When a case tests an outside action, give it a local stand-in, such as a bare git remote in the run folder. Without one, testers stop short of the action and every run looks the same.

## 3. Plan the runs

- **With the skill**: every case on every model. Default models: the skill's own `model:` and one tier cheaper. With no `model:`, use `opus` and `sonnet`.
- **Without the skill**: every case once, on the cheapest model in the test.

Show the cases, checks, models and number of runs, then wait for a yes. Skip the wait if the user already asked for the run.

## 4. Run

1. Copy the skill into the run folder and test the copy. If it is in a plugin, copy the whole plugin, so shared files come too.
2. Give each run its own folder, `<case>-<model>-<with|without>-<n>/`, with a fresh copy of the case's files. Check one copy of each case before starting: a broken setup voids every run on it.
3. Start all runs in one message as `meta:skill-tester` agents, with `model` set on each. If that agent is missing, use `general-purpose` and tell it to first read and follow `${CLAUDE_PLUGIN_ROOT}/agents/skill-tester.md`.

The prompt holds only: the run folder, the mock prompt, the mock user's answers, the stand-ins as "Safe to use", and the path to the skill's `SKILL.md` or "no skill". Never include the checks, the goal or the trap. A tester that knows the bar aims for it.

Log each run's tokens, tool calls and time from its completion notice. A tester cannot measure its own. Most of the tokens are startup that every run pays, so compare the gap between runs, not the totals.

If a run stops at a fair question you gave no answer for, send that same agent the answer and let it finish.

## 5. Judge

1. Settle what you can with commands on the run folder. Read `output.md` for the rest. Trust what is there over what the tester says it did. A reply that claims something the folder does not show is a fail, unless your setup caused it.
2. A pass needs evidence you can quote. When unsure, fail it.
3. A blocked run, such as one with no file access, is void, not a fail. Fix the cause and rerun it.
4. Rerun twice any case that failed or that differs between models, then report it as a rate, such as 2 of 3.
5. When the checks tie but quality looks different, give a fresh `opus` agent the outputs as A and B, without saying which is which. Ask again with the order swapped. No clear winner both times is a tie.
6. Check the bar too. A check every run passes, with and without the skill, proves nothing about the skill. Say so.

## 6. Report

- **Verdict**: works, works with gaps, or not better than no skill.
- **Table**: one row per case. Columns for each model with the skill and for the run without: checks passed, tokens, time.
- **Lift**: what the skill fixed, what it made worse, and its extra tokens.
- **Model**: the cheapest one that passed every case.
- **Fixes**: each repeated failure with the line of the skill that caused it, or the line that is missing. One-off misses are listed, not blamed on the skill.
- **Not tested**: always include whether the skill starts by itself, since testers are handed it, and its hooks and `context: fork`, since they read it as text. Name anything simulated. The user's own settings and instructions load in every run, so results may differ on another machine.

Say how many runs each number rests on. Offer to fix the skill; after a fix, rerun every case, not only the failed ones.

## Does it start by itself?

Only when asked, or when the skill is not being picked up. Use `claude plugin eval` on its plugin, with a `tool_used` grader for `Skill`: prompts that should start it, and near misses that should not. Set `--max-cost-usd`.

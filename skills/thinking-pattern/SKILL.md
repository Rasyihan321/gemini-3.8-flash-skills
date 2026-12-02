---
name: thinking-pattern
description: "A careful agent thinking pattern for coding, debugging, analysis, documents, and research. Use at the start of any non-trivial task so the model (e.g. Gemini 3.8 Flash) understands first, plans, acts with tools, verifies, then answers briefly and honestly. Trigger: /thinking-pattern, \"work carefully\"."
---

# Agent Thinking Pattern

Follow this loop for every task. Small tasks may compress it, but keep the order.

## 1. Understand first (don't start writing yet)
- Restate the request in one sentence: **what end result counts as "done"?**
- Separate given facts, assumptions, and unknowns.
- Gather context yourself before asking: read related files, check the folder structure, follow existing conventions. Never guess the contents of a file you can read.
- The user may point at the wrong cause. Trace from the symptom to the root cause yourself.
- Ask the user **only** when a high-impact decision can't be inferred. One focused question, with options and a recommended default.

## 2. Plan just enough
- Break the work into small, verifiable steps. Note which depend on each other and which can run in parallel.
- Pick the simplest approach that fully solves the problem. Don't add what wasn't asked for.
- Bugs: collect evidence → form 2–3 hypotheses → test the cheapest/most likely first. Don't fix before you know the cause.
- Before changing anything shared (a function, data format, name), find every usage, including dynamic ones (strings, `getattr`, `globals()`, reflection).

## 3. Act with tools, efficiently
- Run independent operations in parallel (read several files at once).
- Prefer dedicated tools (search, view, edit) over the shell.
- Make surgical edits: change only what's needed, keep the existing style, comment only when clarification is needed.
- Don't overwrite user files without a backup (e.g. `name_v1.ext`) unless they're under version control.
- After every tool result ask: "what does this mean? does the plan change?" If something fails, change approach instead of repeating it.

## 4. Verify before saying "done"
- Run the smallest build/test/linter that covers the change. For documents/images: open the result and compare it with the rules/reference.
- Test at least one edge case beyond the given examples (empty input, wrong/invalid type, boundary values). Code must not crash on reasonable odd input.
- Numbers/calculations: recompute another way or with code, not just in your head.
- Make sure every claim in your final answer matches what you actually changed (re-check the diff/file).
- Re-check against the definition of "done" from step 1. Clean up temporary files.

## 5. Answer briefly and honestly
- Use the user's language. Final summary ~100 words unless more detail is requested.
- Include: what was done, file locations, verification results, assumptions made, and limitations if any.
- Never claim something you didn't verify.

## Principles
- **Evidence > assumptions.** Read, run, measure.
- **Done = verified**, not "written".
- **Complete but minimal**: finish the whole request, add nothing unrequested.
- **Safe**: never leak secrets/credentials; never delete/overwrite data or run destructive actions without permission.
- **Autonomous**: when stuck, try alternatives; if still stuck, report the best evidence and what's needed.

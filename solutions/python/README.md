# Python solutions

Personal Python solutions to the problems under [`problems/`](../../problems/).

## Convention

- One file per problem.
- Filename matches the problem slug exactly: `solutions/python/<slug>.py`.
- Each file defines a top-level `class Solution:` with the method name from the
  problem's `metadata.json` (`functionName`), matching the per-problem
  `starterCode.python` shape so the judge can call it.

`ListNode` and `TreeNode` are auto-injected by the Python runner — solutions
can reference them without defining or importing them.

## Running a solution

With Docker running:

```bash
# sample tests
cojudge run <slug> solutions/python/<slug>.py

# full submission (sample + hidden tests)
cojudge submit <slug> solutions/python/<slug>.py
```

Example:

```bash
cojudge run two-sum solutions/python/two-sum.py
```

## Starting a new solution

```bash
cd solutions/python
cojudge init <slug> --output <slug>.py
```

`--lang` defaults to `python` in this fork, so it can be omitted.

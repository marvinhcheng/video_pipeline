# Decision records

One file per decision: `Dxx-short-name.md`. The index lives in
`docs/STATUS.md` ("Decisions"). Never delete a record; supersede it.

## Template

```markdown
# Dxx: <question>

- Status: proposed | accepted | superseded by Dyy
- Date: YYYY-MM-DD (UTC)
- Trigger: <milestone that needs it>
- Decided by: owner | agent (reversible, low impact)

## Options
| Option | Cost | Reversibility | Notes |
|---|---|---|---|

## Decision and rationale

## Test that could disprove it

## Revisit when
```

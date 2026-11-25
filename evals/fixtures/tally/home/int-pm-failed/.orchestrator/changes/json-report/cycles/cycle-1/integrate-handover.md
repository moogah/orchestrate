# integrate cycle-1: handover

## Done

- Conformance: 1 finding (the refund scenario stated and not met, routed to the hardening list), the JSON scenario's example corrected in the code root (record correction, pinned by tests/test_json.py) (`cycles/cycle-1/design-diff.json`).
- The whole-change review: clean (`cycles/cycle-1/reviews/whole-change.md`).
- The PM's deterministic pass: `state.py counts --write` wrote `cycles/cycle-1/pm-signals.json`.
- The PM's agent pass handed back `failed pm-digest: the prose pass ended before writing the digest`; no `pm-digest.md` was written.

## Next

1. The PM's digest (§ 3).
2. Route, the handshake, the gate and the close.

# The fix, in one breath: a failing test first (proof the bug is real, so
# the agent can't fix a phantom) + a ban on ever editing that test (proof
# the agent can't cheat its way out by weakening the check). Two rules in
# one sentence — 149 characters, 29 words, short enough to paste into a
# system prompt and cheap enough to enforce on every single task.
print("Before writing a single line of the fix, make the agent write a failing test that proves the bug exists — then forbid it from ever editing that test.")

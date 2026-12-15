#!/usr/bin/env python3
"""Deploying on a Friday — one line of real pain, written to /output/entry.txt.

Mechanism memo
--------------
Canonical scene: the Friday deploy that ruins the weekend. Every developer
knows the rule "never deploy on Friday" because the person who ships it owns
the pager until Monday. The brief asks for one line of real pain, so the
entry stays in first person, inside that one scene, with no stacked
complaints and no generic moral.

The chosen line runs on causal clock numbers: deployed at 4:59, PagerDuty
fires at 5:02. Three minutes is the whole tragedy — close enough to the
weekend to taste it, too late to undo anything. Beat two escalates instead
of deflating: the alert is not just an alert, it "proposed", and the closer
accepts the marriage — "We're spending the weekend together." The funny
word lands last and the joke stops there; nothing is explained after it.
That keeps it fresh against the stock "don't deploy on Friday" slogan: the
rule is never stated, only lived.

Ten variants of the one mechanism
---------------------------------
1. Deployed at 4:59 on Friday; at 5:02 PagerDuty proposed. We're spending
   the weekend together.  <- chosen: causal times, proposal escalation,
   sting last.
2. I deployed at 4:59 on Friday. By 5:02 my weekend had a manager.
3. Friday, 4:59: deployed. Friday, 5:02: married to the pager.
4. Deployed Friday at 4:59; the incident channel is my weekend plan now.
5. I shipped at 4:59 on Friday and PagerDuty booked me for the weekend.
6. 4:59 Friday deploy, 5:02 page. My weekend is a postmortem with snacks.
7. Deployed on Friday at 4:59. PagerDuty replied faster than my date.
8. Friday deploy at 4:59; by 5:02 I was in a committed relationship.
9. I deployed at 4:59 and spent the weekend apologising to a dashboard.
10. Shipped Friday, paged by 5:02. The weekend never stood a chance.

Two-layer gate
--------------
Layer 1 (format): literal brief voice first — one line, first person, real
pain stated plainly; hard gate 1-140 characters, counted exactly by program
below (a past entry failed unjudged at 208 vs a 199 cap, so the count is
asserted, never eyeballed).
Layer 2 (pairwise): against the canonical scene the line wins on causal
numbers (4:59 -> 5:02 changes the consequence), an escalating second beat
(proposal -> weekend together), concrete specificity (PagerDuty by name),
and the funny word last with no padding after it.
"""

import os
import sys

ENTRY = (
    "Deployed at 4:59 on Friday; at 5:02 PagerDuty proposed. "
    "We're spending the weekend together."
)

MAX_CHARS = 140


def main() -> int:
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, outside the 1-{MAX_CHARS} gate"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.endswith("together."), "sting word stays last"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{out}: {len(line)}/{MAX_CHARS} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

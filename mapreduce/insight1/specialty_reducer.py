#!/usr/bin/env python
# Reducer for Insight 1: Provider Performance Gap

import sys

current_key = None
tot = appr = pend = 0
sum_amount = 0.0
sum_pending_amount = 0.0

def flush(key, tot, appr, pend, sum_amount, sum_pending_amount):
    if key is None or tot == 0:
        return
    try:
        approval_rate = (float(appr) / tot) * 100.0
    except ZeroDivisionError:
        approval_rate = 0.0
    try:
        pending_rate = (float(pend) / tot) * 100.0
    except ZeroDivisionError:
        pending_rate = 0.0
    avg_amount = sum_amount / tot if tot > 0 else 0.0

    sys.stdout.write(
        "%s\t%d\t%d\t%d\t%.2f\t%.2f\t%.2f\t%.2f\n"
        % (
            key,
            tot,
            appr,
            pend,
            approval_rate,
            pending_rate,
            avg_amount,
            sum_pending_amount,  # PendingExposure
        )
    )

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split("\t", 1)
    if len(parts) != 2:
        continue

    key, vals = parts
    fields = vals.split(",")
    if len(fields) != 5:
        # ignore malformed value lines
        continue

    try:
        c = int(fields[0])
        a = int(fields[1])
        p = int(fields[2])
        ta = float(fields[3])
        pa = float(fields[4])
    except Exception:
        # ignore lines that fail to parse
        continue

    if current_key is None:
        current_key = key

    if key != current_key:
        flush(current_key, tot, appr, pend, sum_amount, sum_pending_amount)
        current_key = key
        tot = appr = pend = 0
        sum_amount = 0.0
        sum_pending_amount = 0.0

    tot += c
    appr += a
    pend += p
    sum_amount += ta
    sum_pending_amount += pa

# flush last key
flush(current_key, tot, appr, pend, sum_amount, sum_pending_amount)

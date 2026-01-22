#!/usr/bin/env python
# Mapper for Insight 1: Provider Performance Gap
# Key = ProviderSpecialty
# Value = total_count, approved_count, pending_count, total_amount, pending_amount

import sys
import csv

reader = csv.reader(sys.stdin)
header_seen = False

for row in reader:
    if not row:
        continue

    # Detect and skip header row once
    if not header_seen:
        header_seen = True
        if "ProviderSpecialty" in row and "ClaimStatus" in row:
            # This is the header row, skip it
            continue
        # else: first row was data, continue processing it

    try:
        # Columns (0-based):
        # 0: ClaimID
        # 1: PatientID
        # 2: ProviderID
        # 3: ClaimAmount
        # 4: ClaimDate
        # 5: DiagnosisCode
        # 6: ProcedureCode
        # 7: PatientAge
        # 8: PatientGender
        # 9: ProviderSpecialty
        # 10: ClaimStatus
        specialty = row[9].strip()
        status = row[10].strip()
        amount = float(row[3])
    except Exception:
        # If anything is wrong with the row, skip it
        continue

    total = 1
    approved = 1 if status == "Approved" else 0
    pending = 1 if status == "Pending" else 0
    total_amount = amount
    pending_amount = amount if status == "Pending" else 0.0

    # Output: specialty \t total,approved,pending,total_amount,pending_amount
    sys.stdout.write(
        "%s\t%d,%d,%d,%.2f,%.2f\n"
        % (specialty, total, approved, pending, total_amount, pending_amount)
    )

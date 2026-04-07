#!/bin/bash

echo "⏰ Running scheduled debt collection..."

hermes run "
Fetch debtors from Airtable.
Check if today is valid (not weekend/holiday, between 9-6).
Call all eligible debtors.

If call fails → mark for retry.
Log all results.

Only handle debt-related tasks.
"
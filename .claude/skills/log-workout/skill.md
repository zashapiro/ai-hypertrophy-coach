---
name: log-workout
description: Parse handwritten workout log photos, write data to Google Sheet, and trigger weekly review. Use when the user uploads workout photos, runs /log-workout, or asks to log their training data.
---

# Log Workout

Weekly workflow: parse handwritten workout photos → present for review → write to Google Sheet → run weekly review.

## Before You Start

Load these files into context:
1. `Workout Logs/parsing-rules.md` — learned rules for reading this user's handwriting
2. `docs/current-program.md` — exercise reference, rep ranges, session structure
3. `config.json` — spreadsheet ID and Google email

## Step 1: Find New Photos

1. Glob `Workout Logs/*.{jpeg,jpg,png,heic,webp}`
2. Read the Log sheet (last few rows) to find the most recent date
3. Only process photos with filename dates newer than the last logged date
   - Filename format: `MM-DD-YY - N.jpeg` (N = photo number within that upload)
   - If no prior data in sheet, process all photos
   - If multiple unlogged dates exist, process all of them (group by date prefix)
4. If no new photos found, tell the user and stop

## Step 2: Parse Photos

For each photo:
1. Read the image
2. Apply parsing rules from `parsing-rules.md`:
   - Map exercise abbreviations to canonical names
   - Apply handwriting rules (break time notation, star markers, weight×reps format)
   - Cross-reference with `current-program.md` for plausibility (but don't override what's written)
   - Watch for common misreads (see rules file)
3. Organize by session in the order defined in current-program.md
   - Star (★) marks = session boundaries
   - Sessions appear in the order defined in current-program.md

**Parsing priorities:**
- Present your BEST GUESS for every value. Do not ask about individual uncertain entries.
- If an exercise doesn't match the program, note it as a substitution
- If an exercise from the program is missing, mark it as skipped
- For weight-finding sets (weight×reps notation), use the final working weight as the primary weight

## Step 3: Present Table

Show one table per session:

```
**Session N (name from current-program.md):**
| Exercise | Weight | Set 1 | Set 2 | Set 3 | Set 4 | Notes |
|----------|--------|-------|-------|-------|-------|-------|
```

Include:
- Substitution notes
- Skipped exercises from the program
- Weight-finding notes
- Any flagged concerns

Do NOT:
- Ask about individual values before showing the full table
- Guess at reps for exercises the user skipped
- Add exercises the user didn't do

## Step 4: User Corrects

Wait for the user to review and provide corrections.

Apply all corrections to the parsed data.

## Step 5: Update Parsing Rules

After applying corrections, check if any correction reveals a NEW pattern not already in `parsing-rules.md`:

- New exercise abbreviation? → Add to Exercise Name Mappings
- Misread a number in a recurring way? → Add to Common Misreads
- New formatting quirk? → Add to Handwriting Rules
- New substitution pattern? → Add to Session Structure Rules

Only add rules that will help FUTURE parses. Don't add one-off corrections.

Update `Workout Logs/parsing-rules.md` with any new rules.

## Step 6: Write to Sheet

1. Read `config.json` for `spreadsheet_id` and `google_email`
2. Find the next empty row in the Log sheet
3. Write each exercise as a row:
   - **Date:** Upload date from photo filename, converted to YYYY-MM-DD
   - **Block Day:** Sequential session number within the week
   - **Exercise:** Canonical exercise name
   - **Weight:** Working weight in lbs
   - **Set 1-4:** Rep counts (leave blank if not done)
   - **Notes:** Substitutions, weight-finding info, relevant context
4. Skipped exercises are NOT written to the sheet
5. Confirm successful write with exercise and row count

## Step 7: Weekly Review

After confirming the write, tell the user you're starting the weekly review and invoke the hypertrophy-coach skill protocol:

1. **Ask bodyweight** (required)
2. **Volume check** — Count actual sets per muscle group, compare against floors
3. **Progression calls** — Flag exercises where ALL sets hit top of rep range
4. **Stall detection** — Flag exercises at same weight/reps for 2+ weeks
5. **Fatigue/deload check** — Flag if reps declining on 3+ exercises over 2 weeks
6. **Nutrition flag** — If multiple stalls or volume tolerance dropping, ask about nutrition tracking
7. **Next week adjustments** — Minor tweaks for the coming week
8. **Block status** — What week of the block, still progressing or time to wrap up?

## Important

- This skill handles DATA ENTRY and REVIEW only
- It does NOT modify the training program — that's a separate conversation
- It does NOT prescribe nutrition
- Exercise counting rules are defined in `docs/coach-reference.md` (e.g., which exercises count for which muscle groups)
- If Google Sheets MCP is not configured, present the parsed data in a table and let the user copy it manually
- The user's Google email and spreadsheet ID are in `config.json`
- Use the Google Sheets MCP tools (read_sheet_values, modify_sheet_values) configured for your account

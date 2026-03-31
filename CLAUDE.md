# Hypertrophy Coach

AI-powered hypertrophy coaching system built with Claude Code skills.

## First Time Setup

Run `/setup` to create your coaching profile. This must be done before using any other features.

## Sources of Truth

- `docs/coach-reference.md` — Your profile, volume targets, exercise library, form cues. Read this before making any training recommendations.
- `docs/current-program.md` — Current block program with exercises, weights, rep ranges, and validation tables.
- `config.json` — Google Sheet ID and email for tracking (created by `/setup` if using Sheets).

## Skills

- `/setup` — Interactive onboarding. Creates your profile and first program.
- `/log-workout` — Parse workout photos, write to Google Sheet, trigger weekly review.
- The hypertrophy-coach skill activates automatically when designing, reviewing, or modifying training.

## Weekly Cycle

1. Train (follow sessions from current-program.md)
2. Log (photograph notebook pages)
3. Run `/log-workout` (parses photos, writes to Sheet)
4. Coach reviews performance and delivers next week's weights

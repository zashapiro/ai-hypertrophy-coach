# AI Hypertrophy Coach

An AI hypertrophy coach that lives in your terminal.

## Why I Built This

I was using MacroFactor's workout tracker but it didn't work for my situation — inconsistent schedule, split between home and gym, no fixed training days. Most workout apps assume you train the same days every week with the same equipment. I needed a coach that could handle flexibility.

So I built one as a set of Claude Code skills — an AI system that designs my program, tracks my progress, and adjusts my training weekly like a real coach would.

## What It Does

- **Designs a personalized hypertrophy program** based on your body, goals, equipment, and schedule
- **Tracks workouts** from handwritten notebook photos
- **Reviews your week** with a Coach's Log written like a real coach, not a spreadsheet summary
- **Progresses weights automatically** based on your performance data
- **Teaches you WHY** behind every decision so you learn to coach yourself

## Quick Start

**Prerequisites:**
- [Claude Code](https://claude.ai/claude-code) (CLI, desktop app, or web app)
- Optional: [Google Sheets MCP](https://github.com/anthropics/claude-code) for automated tracking

```bash
git clone https://github.com/zashapiro/ai-hypertrophy-coach.git
cd ai-hypertrophy-coach
```

Then open the project in Claude Code and run:

```
/setup
```

Answer the onboarding questions (~10 minutes). The coach will build your profile, design your program, and set up tracking. Start training.

## The Weekly Cycle

```
Train → Write in notebook → Photograph pages → /log-workout → Coach reviews → Next week delivered
```

1. **Train** — follow your sessions from `current-program.md`
2. **Log** — photograph your notebook pages
3. **Run `/log-workout`** — the coach parses your handwriting, writes to Google Sheet
4. **Coach reviews** — flags stalls, applies progressions, delivers next week's sessions with updated weights

## How It's Built

Three Claude Code skills working together:

| Skill | Purpose |
|-------|---------|
| `/setup` | Interactive onboarding — creates your profile and first program |
| `/log-workout` | Parses workout photos, writes to Sheet, triggers weekly review |
| `hypertrophy-coach` | Core coaching brain — activates automatically for training decisions |

**Data layer:** `docs/coach-reference.md` holds your profile, volume targets, exercise library, and form cues. `docs/current-program.md` holds your active program with weights and validation tables. Both are plain markdown — readable, editable, version-controlled.

**Persistence:** Google Sheets (optional) stores weekly session tabs, raw workout logs, and the Coach's Log. If you don't use Sheets, the coach works with the markdown files alone.

**Automation:** A PreToolUse hook auto-refreshes the Google OAuth token before any Sheet operation.

## Evidence Base

The coaching principles are drawn from natural, research-focused sources:

- **Geoffrey Verity Schofield (GVS)** — natural, research-focused, practical
- **Greg Nuckols / Stronger By Science** — research reviews, data-driven
- **Jeff Nippard** — natural, science-based programming
- **House of Hypertrophy** — deep dives on specific mechanisms

Volume recommendations use Mike Israetel / Renaissance Periodization data, applied conservatively for natural trainees.

This is not a specific coach's program — it's a system built on shared evidence-based principles.

## Example Files

See `docs/coach-reference.example.md` for what a filled-in coaching profile looks like. This shows the level of detail the `/setup` wizard generates.

## Credits

- Built with [Claude Code](https://claude.ai/claude-code) by Anthropic
- Evidence sources: GVS, Stronger By Science, Jeff Nippard, House of Hypertrophy, Renaissance Periodization
- Created by [Zach Shapiro](https://github.com/zashapiro)

## License

MIT

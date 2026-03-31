---
name: setup
description: Interactive onboarding wizard for the AI Hypertrophy Coach. Creates your coaching profile, generates your first training program, and optionally sets up Google Sheet tracking. Run this first before using any other features.
---

# Setup — AI Hypertrophy Coach

Interactive onboarding that builds your complete coaching profile.

## Before You Start

Check if `docs/coach-reference.md` already has filled data (not [FILL] placeholders). If so, ask the user: "You already have a profile set up. Do you want to start fresh or update your existing profile?"

## Phase 0 — How This Works

Present this explanation BEFORE asking any questions:

---

**Welcome to the AI Hypertrophy Coach.**

Here's what this system does:

- **Designs your training program** based on your body, goals, equipment, and schedule. Every exercise is chosen for a reason, and the coach will explain why.
- **Tracks your workouts.** You train with a notebook, photograph your logs, and the coach parses them automatically.
- **Reviews your progress weekly.** The Coach's Log reads like a real coach talking to you — direct, evidence-based, and focused on what matters. Not a spreadsheet summary.
- **Progresses your weights** based on your actual performance data. When the logs say you're ready for more, the weight goes up.
- **Teaches you the WHY** behind every decision. The goal is that you learn to think about your own training, not just follow instructions.

**The weekly cycle:**
1. Train (follow your sessions, write in a notebook)
2. Photograph your workout logs
3. Run `/log-workout` (the coach parses your photos and writes to a Google Sheet)
4. The coach reviews your week, flags stalls, applies progressions, and delivers next week's sessions

**What you need:**
- Claude Code (CLI, desktop app, or web app)
- A notebook and pen (or any workout logging method)
- Optionally: Google Sheets MCP for automated tracking (the coach can work without it, but tracking is better with it)

**What this is built on:**
Evidence-based hypertrophy research from natural, research-focused coaches: Geoffrey Verity Schofield (GVS), Greg Nuckols / Stronger By Science, Jeff Nippard, and House of Hypertrophy. Volume recommendations use Mike Israetel's data, applied conservatively for natural trainees.

**What this is NOT:**
- Not a nutrition coach (we recommend MacroFactor or a similar app for that)
- Not a form checker (we provide written cues but can't watch you lift)
- Not medical advice (talk to a doctor about injuries)

---

Ask: "Ready to set up your profile?"

## Phase 1 — Basics

Ask these one at a time. Use the user's previous answer to inform follow-ups.

1. "What's your name?"
2. "How old are you?"
3. "What's your gender?" (Note: this affects volume tolerance estimates and recovery baselines, not exercise selection)
4. "Height and current weight?"
5. "How long have you been training consistently?" (Offer: beginner = less than 1 year, intermediate = 1-3 years, advanced = 3+ years)
6. "What's your primary goal?" (Offer: hypertrophy/muscle building, strength, recomposition, general fitness)

## Phase 2 — Equipment & Schedule

1. "Where do you train?" (Home, gym, or both?)
2. If home: "What equipment do you have at home?" (Walk through: dumbbells + max weight, barbell + plates, bench type, pull-up bar, bands, any machines)
3. If gym: "What's your gym like?" (Standard commercial with cables/machines/racks, powerlifting-focused, limited/hotel-style, Planet Fitness style)
4. "How many days per week can you realistically train?" (3-7)
5. "Is your schedule fixed (same days every week) or flexible (varies week to week)?"
6. "How much time do you have per session?" (Offer: 30, 45, 60, or 75 minutes)

## Phase 3 — History & Constraints

1. "Any current injuries or physical limitations?" (Walk through common ones: shoulders, knees, lower back, wrists/elbows, neck. For each, ask severity and whether it affects specific movements.)
2. "Any exercises you absolutely can't or won't do?" (e.g., barbell squat, flat bench, overhead press)
3. "Do you have recent workout history you can share?" (Three options:
   - "I can upload photos of my workout notebook" → note to use /log-workout after setup
   - "I can describe what I've been doing" → ask for exercises, weights, sets, reps for a typical week
   - "I'm starting fresh" → coach will calibrate conservatively in Week 1)
4. "What's your bodyweight been doing lately — going up, holding steady, going down, or not sure?"
5. "Are you tracking nutrition?" (MacroFactor, MyFitnessPal, other, none)

## Phase 4 — Preferences

1. "What do you most want to look like?" (This maps to the visual priority tiers. Offer options:
   - Broad shoulders and V-taper (side delts, lats emphasis)
   - Big arms that fill sleeves (biceps, triceps emphasis)
   - Thick and powerful (traps, neck, upper back emphasis)
   - Strong legs (quads, hamstrings, calves emphasis)
   - Balanced/proportional (even distribution)
   - Custom — "I want to emphasize X and Y")
2. "Training style preference?" (Heavy compound-focused, isolation-heavy, or balanced mix)
3. "How much coaching explanation do you want?" (Offer:
   - "Teach me everything" — full explanations with evidence links
   - "Explain the important stuff" — reasoning on key decisions, skip the obvious
   - "Just tell me what to do" — minimal explanation, maximum efficiency)

## Phase 5 — Generation

After collecting all data, generate the profile and program. Do these steps in order:

### 5a: Write config.json

If the user has Google Sheets MCP set up, ask for their spreadsheet ID and email. Write to `config.json`. If not, skip this step and note that tracking will be manual.

### 5b: Fill coach-reference.md

Read the template at `docs/coach-reference.md` and replace all [FILL] and [GENERATED] sections with the intake data:

**Client Profile:** Direct from Phase 1 answers.

**Visual Priority Map:** Map Phase 4 aesthetic preferences to tiers:
- Tier 1 = what they want to emphasize most + universally important groups for their frame
- Tier 2 = secondary emphasis
- Tier 3 = foundation (still trained, just not prioritized)

**Volume Floors:** Start from the standard template in coach-reference.md, then adjust:
- Gender adjustments: female trainees typically benefit from slightly higher lower body volume floors and slightly lower upper body floors (based on SBS/Israetel research)
- Age adjustments: over 40, reduce ceilings by ~10-15%. Over 50, reduce by ~20%.
- Experience adjustments: beginners start at lower floors (they grow from less stimulus). Advanced need more.
- Priority adjustments: Tier 1 muscles get higher floors, Tier 3 can sit closer to minimums.

**Exercise Tier List:** Use the full tier list from the coach-reference example, but filter:
- Remove exercises requiring equipment the user doesn't have
- Flag "Best" exercises they CAN do vs "Acceptable" alternatives
- Note any exercises blocked by injuries

**Session Structure:** Design based on Phase 2 answers:
- Home only → all sessions use home equipment
- Gym only → all sessions use full gym equipment
- Both → split sessions by location (consolidate machine/cable work to gym days)
- Number of sessions = days per week
- Time budget drives exercise count per session (30 min = 4 exercises, 45 min = 5-6, 60 min = 6-7, 75 min = 7-8)

**Injuries/Limitations:** Direct from Phase 3.

**Recovery Notes:** Generate based on age:
- Under 30: "Standard recovery. Warm-ups on compounds recommended but brief."
- 30-40: "Warm-up sets mandatory on all compounds. Monitor joint health. Sleep matters more than you think."
- 40-50: "Warm-up sets mandatory. Joint discomfort = swap to machine/cable immediately. Conservative volume ceiling. Sleep is a performance variable — address it before programming changes."
- 50+: "Extended warm-ups mandatory. Machine/cable emphasis. Conservative volume. Recovery between sessions is the primary constraint — design around it."

**Exercise Execution Notes:** Write form cues for every exercise in their program. Use the coach-reference example as the source for cue content. Only include exercises that are actually in their program.

### 5c: Build client persona in skill.md

Read `.claude/skills/hypertrophy-coach/skill.md` and replace the `[GENERATED BY /setup]` section under "How You See This Client" with observations based on the intake:

- Note their strengths (good exercise selection? consistent schedule? high training frequency?)
- Note areas to watch (underweight for frame? injury management? limited equipment?)
- Note bodyweight situation (need to gain? maintaining? cutting?)
- Note coaching style preference (from Phase 4 question 3)
- Use second person ("You train 5x/week which is excellent frequency" not "The client trains 5x/week")

### 5d: Generate initial program

Generate `docs/current-program.md` following the hypertrophy-coach skill's program generation rules:

1. Design sessions based on available days, equipment split, and time budget
2. Select exercises from the filtered tier list, favoring "Best" tier
3. Ensure stretch-mediated exercises for every major muscle group
4. Set starting weights from workout history (if provided) or conservative estimates
5. Run both validation tables:
   - Volume validation (all floors met, all frequency minimums met)
   - Rep range validation (every exercise classified and range-checked)
6. Include session time estimates (must all be within the user's time budget)
7. Include the full validation checklist at the bottom

If validation fails, fix and re-validate before presenting. Do not present a program with any FAIL.

### 5e: Create Google Sheet (if configured)

If the user provided Google Sheets config:
1. Create the spreadsheet (or use existing ID from config.json)
2. Create tabs: Program, Week 1, Coach's Log, Log
3. Write the Program tab with the full block overview
4. Write the Week 1 tab with session details
5. Write the initial Coach's Log entry (Phase 0 — "Welcome to Block 1")

### 5f: Present for approval

Show the user:
1. A summary of their profile (coach-reference.md highlights)
2. All sessions in notebook-copy format (exercise, weight, rep range, rest — no warm-ups)
3. The validation tables
4. A brief coaching note about Week 1 goals

Ask: "Does this program look right? Any exercises you want to swap or weights that need adjusting?"

Apply any changes, re-validate, and confirm.

### 5g: Notebook output

After approval, output all sessions in the clean notebook format for copying:

```
Session Name
Exercise Name    Weight    Rep Range    Rest
Exercise Name    Weight    Rep Range    Rest
...
```

Tell the user: "Copy these into your notebook. Your coach is ready. After your first week of training, photograph your logs and run /log-workout."

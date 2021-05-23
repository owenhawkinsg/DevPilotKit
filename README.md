# SideQuest Forge

SideQuest Forge is a solo, hobbyist tool that keeps the process of dreaming up new personal projects feeling playful. It mirrors a developer who cycles through web2 and web3 themes, tool and bot ideas, and even AI or educational directions, by generating a curated list of weekend-sized challenges and logging the chores needed to turn them into shipped commits.

## Why this exists
I wanted a companion that can generate idea snapshots, sketch rough dependencies, and keep a light log of the next steps as if I were working on them during spare hours. The goal is to treat each project as a short burst of creative work with a narrative than can be committed in stages.

## What it does
- Produces random project stories spanning tools, trading, AI, science, and more, weighted toward the kinds of solo work I would actually do.
- Lets me tag ongoing ideas with focus areas and longer-term commitment levels (e.g., web2-heavy, educational, automation).
- Gives a sketch of tasks, deliverables, and checkpoints so it feels like a genuine project log.
- Includes a CLI to view the current idea, shuffle it, and export the thought process into a log entry.

## Structure
- `sideflow/` implements the idea generator, timeline planner, and CLI helpers.
- `docs/` stores reflections and usage notes.
- `scripts/` includes quick helpers to see sample output and mock log entries.

## Getting started
1. Install the helpers via `pip install -r requirements.txt` (almost empty to keep the dependency list short).
2. Run `python -m sideflow.cli shuffle` to generate a fresh idea and `python -m sideflow.cli log` to save the current sketch.
3. Use `scripts/preview.py` as a quick reference for how an updated log entry might look which you can copy into a journal or commit message.

## Notes
Every commit to this repo represents a small nudge toward a published solo project—just like the generator is meant to help me do.

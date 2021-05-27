"""Simple CLI for SideQuest Forge."""
import argparse
import json
from pathlib import Path
from typing import Dict

from .generator import ProjectIdea, generate_idea
from .timeline import plan_timeline

IDEA_STORE = Path("sideflow.current.json")
LOG_PATH = Path("sideflow.log")


def _idea_to_dict(idea: ProjectIdea) -> Dict[str, object]:
    return {
        "title": idea.title,
        "style": idea.style,
        "focus": idea.focus,
        "story": idea.story,
        "tasks": idea.tasks,
        "duration_days": idea.duration_days,
    }


def _save_current(idea: ProjectIdea) -> None:
    IDEA_STORE.write_text(json.dumps(_idea_to_dict(idea), indent=2))


def _load_current() -> ProjectIdea:
    if not IDEA_STORE.exists():
        return generate_idea()
    raw = json.loads(IDEA_STORE.read_text())
    return ProjectIdea(**raw)


def action_shuffle(args: argparse.Namespace) -> ProjectIdea:
    idea = generate_idea(args.focus)
    _save_current(idea)
    print(f"Generated idea: {idea.title} ({idea.style})")
    print(idea.story)
    return idea


def action_log(args: argparse.Namespace) -> None:
    idea = _load_current()
    entry = {
        "title": idea.title,
        "story": idea.story,
        "tasks": idea.tasks,
        "planned": plan_timeline(idea.tasks),
    }
    LOG_PATH.write_text(json.dumps(entry, indent=2, ensure_ascii=False))
    print(f"Logged idea -> {LOG_PATH}")


def action_plan(args: argparse.Namespace) -> None:
    idea = _load_current()
    timeline = plan_timeline(idea.tasks)
    print("Planned steps:")
    for line in timeline:
        print(f"- {line}")


def main() -> None:
    parser = argparse.ArgumentParser(description="SideQuest Forge helper CLI")
    parser.add_argument("command", choices=["shuffle", "log", "plan"], help="Which helper to run")
    parser.add_argument("--focus", choices=["balanced", "web2", "web3"], default="balanced", help="Which focus lens to force")
    args = parser.parse_args()

    if args.command == "shuffle":
        action_shuffle(args)
    elif args.command == "log":
        action_log(args)
    elif args.command == "plan":
        action_plan(args)


if __name__ == "__main__":
    main()

"""Generate curated solo project stories inspired by SideQuest Forge."""
from dataclasses import dataclass, field
import random
from typing import List

PROJECT_STYLES = [
    "tooling", "trading", "AI tutor", "bot", "science log", "web experience", "script", "automation"
]
ACTIONS = [
    "automates a tired routine", "teaches a new trick", "tests a bold hypothesis", "keeps a trade signal diary",
    "packages a tidy API", "holds a journal of experiments", "curates a learning path", "reimagines a bot-driven habit"
]
FOCUS_AREAS = [
    "web2 utilities", "web3 experiments", "machine learning", "data visualization", "device automation", "educational content"
]
TASK_FRAGMENTS = [
    "outline the story arc", "sketch the data model", "wireframe the CLI", "provision the little API",
    "record the first log entry", "build the sample prompt", "tune the reminder cadence", "lock in the naming and tagline"
]

@dataclass
class ProjectIdea:
    title: str
    style: str
    focus: str
    story: str
    tasks: List[str] = field(default_factory=list)
    duration_days: int = 0


def _pick_unique(items: List[str], count: int) -> List[str]:
    if count >= len(items):
        return items[:]
    return random.sample(items, count)


def _compose_title(style: str, focus: str) -> str:
    return f"{focus.title()} {style.title()} Lab"


def generate_idea(split_focus: str = "balanced") -> ProjectIdea:
    """Build a sensing snapshot for a solo project in SideQuest Forge."""
    style = random.choice(PROJECT_STYLES)
    focus = random.choice(FOCUS_AREAS)
    story = f"A {style} that {random.choice(ACTIONS)} with a {focus} lens."
    tasks = _pick_unique(TASK_FRAGMENTS, 4)
    duration = random.randint(3, 14)
    if split_focus == "web2":
        focus = "web2 utilities"
    elif split_focus == "web3":
        focus = "web3 experiments"
    return ProjectIdea(
        title=_compose_title(style, focus),
        style=style,
        focus=focus,
        story=story,
        tasks=tasks,
        duration_days=duration,
    )

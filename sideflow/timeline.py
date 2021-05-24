"""Build hobbyist timelines for SideQuest Forge ideas."""
from datetime import datetime, timedelta
import random
from typing import List, Optional


def plan_timeline(task_names: List[str], start: Optional[datetime] = None) -> List[str]:
    """Return human-friendly schedule entries for each task."""
    start = start or datetime.utcnow()
    schedule = []
    for index, task in enumerate(task_names):
        offset_hours = random.randint(12, 72)
        window_start = start + timedelta(hours=offset_hours * index)
        window_end = window_start + timedelta(hours=random.randint(6, 18))
        schedule.append(
            f"{window_start.strftime('%Y-%m-%d')} - {window_end.strftime('%Y-%m-%d')}: {task}"
        )
    return schedule

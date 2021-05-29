"""Quick preview of a SideQuest Forge idea."""
from sideflow.generator import generate_idea
from sideflow.timeline import plan_timeline


if __name__ == "__main__":
    idea = generate_idea()
    print(f"{idea.title} ({idea.focus})")
    print(idea.story)
    print("Tasks:")
    for task in idea.tasks:
        print(f"  - {task}")
    print("Timeline:")
    for line in plan_timeline(idea.tasks):
        print(f"  * {line}")

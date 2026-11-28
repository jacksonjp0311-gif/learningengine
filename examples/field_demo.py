"""Field demo. Not evidence. Shows composition written back and bound held."""

from learningengine.field import Field
from learningengine.engine import Task

def main() -> None:
    f = Field(capacity=64)
    tasks = [
        Task(1, "Lily found a needle", "what did Lily find", "needle"),
        Task(2, "a needle can sew", "what can a needle do", "sew"),
        Task(3, "compose Lily and needle", "Lily needle", "Lily"),
    ]
    for t in tasks:
        ok = f.run_task(t)
        print(f"task {t.idx} correct={ok}")
    # force composition of the first two stored codes if present
    if len(f.store.active) >= 2:
        composed = f.compose(f.store.active[0], f.store.active[1], task=99)
        print(f"composed {composed.name}")
    print(f.status())
    assert f.store.examined <= 64

if __name__ == "__main__":
    main()

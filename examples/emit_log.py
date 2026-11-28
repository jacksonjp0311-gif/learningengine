"""Emit a minimal cost log. Not a registered run. Not evidence of A.

Exercises the consolidating store and writes a CSV the pinned instrument
can read. Confirms the format contract only.
"""

from pathlib import Path

from learningengine.engine import Engine, Task


def main() -> None:
    tasks = [
        Task(1, "Lily found a needle", "what did Lily find", "needle"),
        Task(2, "a needle can sew", "what can a needle do", "sew"),
        Task(3, "Lily can sew with a needle", "what can Lily do with a needle", "sew"),
    ]
    # add filler so consolidation can trigger
    for i in range(4, 80):
        tasks.append(Task(i, f"unrelated fact {i}", f"query {i}", f"fact{i}"))

    eng = Engine(capacity=64)
    log = eng.run(tasks, seed=1)
    path = Path("artifacts/minimal_costlog.csv")
    log.write(path)
    print(f"wrote {len(log)} rows to {path}")
    print(f"examined={eng.store.examined} total_clusters={len(eng.store.clusters)}")


if __name__ == "__main__":
    main()

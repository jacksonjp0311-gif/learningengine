"""Paired emission. Format confirmation only. Not a registered run. Not A."""

from pathlib import Path

from learningengine.field import Field
from learningengine.reference import EmptyStart
from learningengine.engine import Task
from learningengine.costlog import CostLog


def main() -> None:
    tasks = [Task(i, f"fact {i} about topic {i % 5}", f"query {i}", f"t{i}") for i in range(1, 21)]
    seed = 999  # format check only

    field = Field(capacity=64)
    field.seed = seed
    field.arm = "continual"
    for t in tasks:
        field.run_task(t)

    empty = EmptyStart(capacity=64)
    empty.run(tasks, seed=seed)

    combined = CostLog()
    combined.rows.extend(field.log.rows)
    combined.rows.extend(empty.log.rows)
    path = Path("artifacts/paired_format.csv")
    combined.write(path)
    print(f"wrote {len(combined)} rows (continual={len(field.log)} empty={len(empty.log)})")
    print(f"field examined={field.store.examined}")


if __name__ == "__main__":
    main()

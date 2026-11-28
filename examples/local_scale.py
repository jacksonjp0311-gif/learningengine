"""Local scaling sketch. Not evidence. Dev only.

Demonstrates that query examines only the active set.
Does not emit a cost log. Does not measure amortization.
"""

from learningengine import code_from_text, BoundedStore

def main() -> None:
    store = BoundedStore(capacity=64)
    for i in range(200):
        store.add(code_from_text(f"fact {i} about topic {i % 7}", name=f"f{i}"))
    q = code_from_text("fact 42 about topic 0")
    hits = store.query(q, k=3)
    print(f"total={store.total} examined={store.examined} top={[(h[0].name, round(h[1], 2)) for h in hits]}")
    assert store.examined == 64
    assert store.total == 200

if __name__ == "__main__":
    main()

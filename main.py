"""Leave a Note That Works for an AI With No Memory.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """Company: Porchlight Plants — plant-sitting for travelling neighbours, $18 a week.
Job: Write the return-home care card for a 9-day trip, listing what was watered, what was skipped, and what to check first.
Half: "Welcome home. Your monstera got a deep drink on Tuesday and Friday, the basil was pinched back so it would not bolt, and the fern by the sink was dusted and left exactly as found. The spider plant made three babies, all still attached. The orchid in the hall..."
Note: "The fern is silk — she knows, her sister does not, so never say you watered it. Fee is $12, not $18, since the basil died last trip. Orchid roots were silver, so I skipped it on purpose: one soak Sunday, no ice cubes. Cat Milo hides in the monstera pot; check before watering."
What it changes: Without the note, the finisher waters a silk fern, bills the old price, and ices an orchid. With it, the card protects a family secret, the $12 promise, the plant, and a dry Milo."""


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 1000:
        print("warning: entry length unexpected:", len(entry))
    for label in ("Company:", "Job:", "Half:", "Note:", "What it changes:"):
        if label not in entry:
            print("warning: missing section", label)
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()

"""Prepare two opposite-order reading packs and reveal independent decisions offline.

The tool hides file names and order only. Redact inputs yourself. Keep packs,
votes and the key outside the repository. No scoring or model calls.
"""
import argparse
import json
import secrets
from pathlib import Path


def rows(path, *fields, ids=None):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError(f"{path}: expected a nonempty list")
    index = {}
    for item in data:
        if not isinstance(item, dict) or any(
            not isinstance(item.get(field), str) or not item[field].strip()
            for field in ("id", *fields)
        ):
            raise ValueError(f"{path}: missing or empty id / {fields}")
        name = item["id"]
        if name in index or name != name.strip():
            raise ValueError(f"{path}: duplicate or padded id {name!r}")
        index[name] = item
    if ids is not None and index.keys() != ids.keys():
        raise ValueError(f"{path}: case IDs differ")
    return index


def pack(briefs, baseline, candidate, out):
    cases = rows(briefs, "ask")
    old = rows(baseline, "text", ids=cases)
    new = rows(candidate, "text", ids=cases)
    rng = secrets.SystemRandom()
    sides = ["left", "right"] * (len(cases) // 2)
    if len(cases) % 2:
        sides.append(rng.choice(["left", "right"]))
    rng.shuffle(sides)
    a, b, key = [], [], []
    for (name, case), side in zip(cases.items(), sides):
        left, right = old[name]["text"], new[name]["text"]
        if side == "left":
            left, right = right, left
        a.append(dict(id=name, ask=case["ask"], left=left, right=right))
        b.append(dict(id=name, ask=case["ask"], left=right, right=left))
        key.append(dict(id=name, candidate_in_a=side))
    folder = Path(out)
    folder.mkdir(mode=0o700, exist_ok=False)
    for filename, data in (("a.json", a), ("b.json", b), ("private_key.json", key)):
        (folder / filename).write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )


def reveal(key, a_votes, b_votes):
    mapping = rows(key, "candidate_in_a")
    if Path(a_votes).samefile(b_votes):
        raise ValueError("provide two independent vote files")
    votes = [rows(path, "pick", "reason", ids=mapping) for path in (a_votes, b_votes)]
    result = []
    for name, item in mapping.items():
        side = item["candidate_in_a"]
        if side not in ("left", "right"):
            raise ValueError(f"{name}: invalid key")
        record = {"id": name}
        for label, ballot in zip(("a", "b"), votes):
            pick = ballot[name]["pick"]
            if pick in ("left", "right"):
                pick = "candidate" if pick == side else "baseline"
            elif pick not in ("tie", "neither"):
                raise ValueError(f"{name}: choose left, right, tie or neither")
            record[label] = dict(pick=pick, reason=ballot[name]["reason"])
            side = "right" if side == "left" else "left"
        result.append(record)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare = commands.add_parser("pack", help="create a new private directory")
    for name in ("briefs", "baseline", "candidate", "out"):
        prepare.add_argument(name)
    report = commands.add_parser("reveal", help="retain both decisions per brief")
    for name in ("key", "a_votes", "b_votes"):
        report.add_argument(name)
    args = parser.parse_args()
    try:
        if args.command == "pack":
            pack(args.briefs, args.baseline, args.candidate, args.out)
        else:
            result = reveal(args.key, args.a_votes, args.b_votes)
            print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

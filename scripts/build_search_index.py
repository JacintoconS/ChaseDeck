#!/usr/bin/env python3
"""Build ChaseDeck's card search index: prices/_search.json

One small file with every English card's id, name, number and rarity (plus its set's name and release date),
so the app's "Find a card" search works across all sets without downloading every set.
Cards ChaseDeck records daily prices for are flagged so they can rank first.
Runs with the daily price job; only rewrites the file when something changed.
Row format: [id, name, number, rarity, tracked (0/1, optional), image (optional: 1 = images.scrydex.com/pokemon/<id>/small,
or a full URL; omitted = images.pokemontcg.io/<set>/<number>.png)].
Usage: python scripts/build_search_index.py
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pricelib import load_catalog, get, CATALOG, OUT, SAFE_ID, log


def main():
    sets = load_catalog()
    if not sets:
        log("Card catalog unreachable; keeping the old search index"); return 1
    tracked = set()
    for f in OUT.glob("*.json"):
        if f.stem.startswith("_"):
            continue
        try:
            tracked |= set(json.loads(f.read_text()).get("cards", {}))
        except Exception:
            pass
    ids = sorted(sets, key=lambda s: sets[s].get("releaseDate", ""), reverse=True)
    with ThreadPoolExecutor(8) as ex:
        lists = dict(zip(ids, ex.map(lambda sid: get(CATALOG + f"cards/en/{sid}.json", pause=0) or [], ids)))
    out_sets, cards = {}, []
    for sid in ids:
        s = sets[sid]
        out_sets[sid] = [s.get("name", sid), s.get("series", ""), s.get("releaseDate", "")]
        for c in lists[sid]:
            cid, num = str(c.get("id", "")), str(c.get("number", ""))
            if not SAFE_ID.match(cid) or not c.get("name"):
                continue
            img = (c.get("images") or {}).get("small") or ""
            row = [cid, c["name"], num, c.get("rarity") or ""]
            flags = 1 if cid in tracked else 0
            default = f"https://images.pokemontcg.io/{sid}/{num}.png"
            if img == f"https://images.scrydex.com/pokemon/{cid}/small":
                row += [flags, 1]          # 1 = scrydex image at its usual address
            elif img and img != default:
                row += [flags, img]
            elif flags:
                row.append(flags)
            cards.append(row)
    path = OUT / "_search.json"
    body = {"v": 1, "sets": out_sets, "cards": cards}
    old = None
    try:
        old = json.loads(path.read_text())
    except Exception:
        pass
    if old and old.get("sets") == body["sets"] and old.get("cards") == body["cards"]:
        log(f"Search index unchanged ({len(cards)} cards)"); return 0
    path.write_text(json.dumps(body, ensure_ascii=False, separators=(",", ":")))
    log(f"Search index: {len(cards)} cards in {len(out_sets)} sets, {sum(1 for c in cards if len(c) > 4 and c[4])} tracked")
    return 0


if __name__ == "__main__":
    sys.exit(main())

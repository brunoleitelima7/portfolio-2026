"""Helper for translating i18n/pt-BR/<page>.json by index.

    python3 tools/i18n_fill.py list <page>            # numbered English strings still empty
    python3 tools/i18n_fill.py fill <page> <file>     # <file>: JSON {"<n>": "<pt>"} from that list
"""
import json, os, sys
I18N = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "i18n", "pt-BR")
cmd, page = sys.argv[1], sys.argv[2]
path = os.path.join(I18N, page + ".json")
data = json.load(open(path, encoding="utf-8"))
keys = list(data)
if cmd == "list":
    for i, k in enumerate(keys):
        if not data[k]:
            print("%d\t%s" % (i, k))
else:
    tr = json.load(open(sys.argv[3], encoding="utf-8"))
    for n, v in tr.items():
        data[keys[int(n)]] = v
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%s: %d filled, %d still empty" % (page, len(tr), sum(1 for v in data.values() if not v)))

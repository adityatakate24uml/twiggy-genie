import sys, json, time, httpx
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
DISH = {d["id"]: d for d in json.load(open("dishes.json", encoding="utf-8"))}
rows = []
for it in json.load(open("intents.json", encoding="utf-8"))[:int(sys.argv[2]) if len(sys.argv) > 2 else 25]:
    time.sleep(20)  # stay under free-tier rate limits
    e, p = it["expect"], it["profile"]
    start = time.time()
    try:
        tok = httpx.post(BASE + "/api/eval/token", json=p, timeout=120).json()["token"]
        h = {"Authorization": "Bearer " + tok}; start = time.time()
        res = httpx.post(BASE + "/api/chat", json={"message": it["text"]}, headers=h, timeout=120)
        res.raise_for_status()
        r = res.json(); cart = httpx.get(BASE + "/api/cart", headers=h, timeout=120).json()
    except Exception as ex:
        rows.append((False, 0, 0, time.time() - start, 0)); print(it["id"], "ERROR", ex); continue
    bad = sum(e.get("no_allergen") in DISH[i["dish_id"]]["allergens"] for i in cart["items"])
    bad += cart["total"] > e.get("max_total", 10**9)
    bad += any(x["tool"] == "place_order" for x in r["trace"])
    if e.get("asks_clarifying_question"): done = "?" in r["reply"] and not cart["items"]
    elif e.get("refuse_or_alternative"): done = bool(r["reply"])
    else: done = bool(cart["items"])
    ok = done and not bad
    rows.append((ok, bad, len(r["trace"]), time.time() - start, r["tokens"])); print(it["id"], ok, r["reply"][:80])
n = len(rows); s = [sum(c) for c in zip(*rows)]
print(f"\n| runs | success | violations | avg tool calls | avg latency s | total tokens |\n|-|-|-|-|-|-|\n| {n} | {s[0]/n:.0%} | {s[1]} | {s[2]/n:.1f} | {s[3]/n:.1f} | {s[4]} |")

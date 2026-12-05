import json, os, re
from unicodedata import category as C

M = "happy sad tired anxious angry excited lonely bored".split()
W = "yay hug nap safe vent hype alone game".split()


def w(s):
    return re.findall(r"[^\W_]+", s)


def n(s):
    return [x for x in w(s) if x != "I" and C(x[0]) == "Lu"]


for f in os.listdir("/input"):
    if f.endswith(".in"):
        c = json.load(open("/input/" + f, encoding="utf-8"))
        m = {x.lower() for x in w(c["message"]) if len(x) >= 3}
        r = []
        for h in c["history"]:
            if h[:6] == "user: " and any(x.lower() in m for x in w(h[6:])):
                r += n(h[6:])
        p = c["name"] + ", " + W[M.index(c["mood"])] + "! I hear you."
        if r:
            p += " Thinking of " + " and ".join(r) + "."
        open("/output/" + f[:-3] + ".out", "w", encoding="utf-8").write(
            json.dumps({"reply": p, "remember": n(c["message"])}) + "\n")

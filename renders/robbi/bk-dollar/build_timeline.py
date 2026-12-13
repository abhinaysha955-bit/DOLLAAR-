#!/usr/bin/env python3
"""Build timeline.json for the Burger King dollar-burger film.

Shots are timed from the real voice timings: each shot runs from the start of its
first line to the start of the next shot's first line, so the picture never drifts.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = json.loads((ROOT / "script.json").read_text())
_raw = json.loads((ROOT / "audio-kokoro" / "timings.json").read_text())
T = _raw if isinstance(_raw, dict) else {r["id"]: r for r in _raw}
LINES = [l["id"] for l in SRC["lines"]]

CAST = {
    "boss": {"skin": "#f1c9a0", "suit": "#2f6b55", "shirt": "#f4efe2", "tie": "#e8b923",
             "hair": "short", "hair_col": "#2a1c12", "glasses": True},
    "owner": {"skin": "#c98f62", "suit": "#8a5a2b", "shirt": "#e8dcc0", "hair": "curly",
              "hair_col": "#2f1a0c", "glasses": False},
    "customer": {"skin": "#e8b98f", "suit": "#3a3f6b", "shirt": "#d9d3c4", "hair": "flat",
                 "hair_col": "#4a2a12", "glasses": False},
}

DARK = "#1a1206"
RED = "#e0342c"
GOLD = "#f4c64a"
CREAM = "#f4efe2"

SHOTS = []


def shot(ids, **spec):
    SHOTS.append((ids if isinstance(ids, list) else [ids], spec))


def txt(s, x=960, y=150, size=84, font="brush", color=CREAM, stroke=DARK, sw=8,
        start=.3, inn="pop", **kw):
    d = {"kind": "text", "text": s, "x": x, "y": y, "size": size, "font": font,
         "color": color, "stroke": stroke, "sw": sw, "start": start, "in": inn, "hud": True}
    d.update(kw)
    return d


def stamp(s, x=1430, y=300, size=92, color=RED, start=.55):
    return {"kind": "stamp", "text": s, "x": x, "y": y, "size": size, "color": color,
            "start": start, "in": "stamp", "rot": -6, "hud": True}


def count(frm, to, x=960, y=520, size=220, color=GOLD, fmt="cur", start=.4, dur=None):
    return {"kind": "text", "text": "", "x": x, "y": y, "size": size, "font": "brush",
            "color": color, "stroke": DARK, "sw": 12, "start": start, "hud": True,
            "counter": {"from": frm, "to": to, "fmt": fmt, "dec": 2, "dur": dur or 1.4, "at": start}}


def tag(s, x=170, y=1010):
    return {"kind": "text", "text": s, "x": x, "y": y, "size": 34, "font": "sans",
            "color": CREAM, "stroke": DARK, "sw": 5, "start": .45, "in": "slideL",
            "hud": True, "align": "left"}


def doc(header, rows, x=960, y=520, w=780, start=.35, cps=70):
    return {"kind": "doc", "header": header, "rows": rows, "x": x, "y": y, "w": w,
            "start": start, "cps": cps, "hud": True, "in": "drop"}


def cam(x, y, z0, z1, dur):
    return [{"t": 0, "x": x, "y": y, "z": z0}, {"t": dur, "x": x, "y": y + 30, "z": z1}]


def hero(name, x, y=980, s=1.0, mood="idle", pose="idle", talk=True, **kw):
    d = {"puppet": name, "x": x, "y": y, "s": s, "mood": mood, "pose": pose,
         "talk": talk, "enter": "bottom"}
    d.update(kw)
    return d


# ---------------------------------------------------------------- chapter 1: the dollar
shot(["h0a"], type="scene", set={"kind": "city", "time": "dusk", "landmark": "skyscraper"},
     layers=[txt("SINCE THE 1950s", 960, 170, 76)],
     chars=[hero("boss", 700, 1000, .95, "happy", "idle")], cam=cam(960, 560, 1.0, 1.12, 3),
     fx=["dust"])
shot(["h0b"], type="scene", set={"kind": "street", "time": "day", "sign": "BURGERS"},
     layers=[txt("RECESSION 1", 960, 150, 74, "hand")],
     chars=[hero("customer", 1250, 1000, .9, "idle", "walk")], cam=cam(900, 560, 1.05, 1.18, 3),
     tin="whipL")
shot(["h0c"], type="card", text_="NOT LIKE THIS", by="word", tin="flash")
shot(["h1"], type="numbers", layers=[count(0, 1.00, 960, 470, 300, GOLD)],
     layers2=[txt("ONE DOLLAR", 960, 760, 76)], cam=cam(960, 540, 1.0, 1.1, 3), fx=["bills"])
shot(["h2"], type="scene", set={"kind": "stage", "spotX": 960},
     layers=[txt("OCTOBER 2009", 960, 150, 74, "brush")],
     chars=[hero("boss", 960, 990, 1.05, "smug", "point")], cam=cam(960, 560, 1.0, 1.16, 3.4))
shot(["h3"], type="scene", set={"kind": "office", "time": "night", "calendar": "OCT 2009"},
     layers=[txt("NO COUPON", 960, 150, 80), tag("STORE PRICE")],
     chars=[hero("owner", 760, 1000, .95, "worry", "think")], cam=cam(860, 560, 1.04, 1.16, 3))
shot(["h4"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[txt("ON THE MENU", 960, 150, 78)],
     chars=[hero("customer", 1180, 1000, .9, "happy", "walk")], cam=cam(980, 560, 1.0, 1.14, 3),
     grade=[{"color": "#ff5a2a", "alpha": .16, "a0": 0, "a1": .16}])
shot(["h5"], type="numbers", layers=[count(0, 1.00, 660, 470, 240, GOLD),
                                     txt("THE LOUDEST NUMBER", 960, 170, 72)],
     layers2=[], cam=cam(960, 540, 1.0, 1.08, 3.2), fx=["confetti"])
shot(["h6"], type="scene", set={"kind": "trading", "mood": "red"},
     layers=[txt("2009", 960, 160, 96, "brush")],
     chars=[hero("boss", 520, 1000, .95, "shock", "idle")], cam=cam(960, 560, 1.02, 1.2, 3.2),
     shake=[{"at": .4, "dur": .5, "amp": 9}])
shot(["h7"], type="linechart", falling=True, layers=[txt("THE ECONOMY", 960, 150, 76)],
     cam=cam(960, 540, 1.0, 1.06, 3), grade=[{"color": RED, "alpha": .12, "a0": 0, "a1": .12}])
shot(["h8"], type="scene", set={"kind": "living", "time": "night"},
     layers=[txt("EVERY DOLLAR COUNTS", 960, 150, 70)],
     chars=[hero("customer", 700, 1010, .95, "worry", "think")], cam=cam(900, 560, 1.02, 1.14, 3.2))
shot(["h9"], type="scene", set={"kind": "stage", "spotX": 760},
     layers=[txt("CHEAP", 760, 300, 120, "brush", RED), stamp("NOT A PROMOTION", 1250, 660, 62)],
     chars=[hero("owner", 1250, 1000, .9, "idle", "shrug")], cam=cam(960, 550, 1.0, 1.1, 3))
shot(["h10"], type="scene", set={"kind": "street", "time": "dusk", "sign": "VALUE MENU"},
     layers=[txt("THE WHOLE MENU", 960, 150, 76)],
     chars=[hero("customer", 640, 1000, .9, "idle", "walk")], cam=cam(1000, 560, 1.06, 1.2, 3.2))
shot(["h11"], type="map", layers=[{"kind": "pin", "text": "McDONALD'S", "x": 620, "y": 560, "start": .3},
                                  {"kind": "pin", "text": "WENDY'S", "x": 1180, "y": 470, "start": .8},
                                  txt("EVERY CHAIN", 960, 150, 74)],
     cam=cam(960, 540, 1.0, 1.08, 3.4))
shot(["h12"], type="map", layers=[{"kind": "pin", "text": "BURGER KING", "x": 900, "y": 640, "start": .2},
                                  txt("A DOLLAR MENU EACH", 960, 150, 70)],
     cam=cam(900, 560, 1.04, 1.14, 3))
shot(["h13"], type="trading", mood="red", layers=[txt("CUT. CUT. CUT.", 960, 160, 78)],
     cam=cam(960, 540, 1.0, 1.06, 3))
shot(["h14"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[stamp("LOWER THAN ANYBODY", 960, 300, 66), tag("OCT 2009")],
     chars=[hero("boss", 1300, 1000, 1.0, "smug", "point")], cam=cam(940, 560, 1.02, 1.18, 3.2),
     tin="whipR")
shot(["h15"], type="card", text_="ONE DOLLAR", by="word", tin="flash")

# ---------------------------------------------------------------- chapter 2: the math
shot(["c2a"], type="card", text_="HERE IS THE STRANGE PART", by="word")
shot(["c2b"], type="boardroom", time="night",
     layers=[txt("WHO SETS THE PRICE?", 960, 150, 72)],
     chars=[hero("owner", 640, 1000, 1.0, "angry", "point"),
            hero("boss", 1280, 1000, 1.0, "smug", "cross" if False else "idle")],
     cam=cam(960, 560, 1.0, 1.12, 3.2))
shot(["c2c"], type="scene", set={"kind": "street", "time": "day", "sign": "FRANCHISE"},
     layers=[txt("ALMOST EVERY STORE", 960, 150, 70)],
     chars=[hero("owner", 960, 1000, 1.0, "happy", "wave")], cam=cam(960, 560, 1.0, 1.12, 3))
shot(["c2c1"], type="scene", set={"kind": "office", "time": "day", "calendar": "20 YEARS"},
     layers=[doc("FRANCHISE AGREEMENT", [{"text": "Term: 20 years"}, {"text": "Renewal: by review"},
                                         {"text": "Territory: one store"}], 960, 500, 700)],
     cam=cam(960, 540, 1.0, 1.1, 3), chars=[])
shot(["c2c2"], type="scene", set={"kind": "street", "time": "day", "sign": "REMODEL"},
     layers=[txt("REMODELS", 960, 150, 76)], cam=cam(960, 560, 1.04, 1.16, 2.8))
shot(["c2c3"], type="scene", set={"kind": "street", "time": "night", "sign": "OPEN 24 H"},
     layers=[txt("THE HOURS", 960, 150, 76)], cam=cam(960, 560, 1.06, 1.18, 2.8), tin="whipL")
shot(["c2c4"], type="scene", set={"kind": "vault", "time": "night"},
     layers=[txt("APPROVED SUPPLIERS", 960, 150, 66)],
     layers2=[], cam=cam(960, 540, 1.0, 1.1, 2.8), fx=["bills"])
shot(["c2c5"], type="numbers", layers=[txt("EVERY LINE COSTS MONEY", 960, 170, 68)],
     cam=cam(960, 540, 1.0, 1.08, 3), fx=["bills"])
shot(["c2c6"], type="scene", set={"kind": "office", "time": "night"},
     layers=[stamp("NOT NEGOTIABLE", 960, 300, 68)],
     chars=[hero("owner", 700, 1000, .95, "worry", "think")], cam=cam(900, 560, 1.02, 1.14, 3))
shot(["c2d"], type="scene", set={"kind": "living", "time": "night"},
     layers=[txt("A FAMILY BUSINESS", 960, 150, 74)],
     chars=[hero("owner", 800, 1010, .95, "idle", "idle"),
            hero("customer", 1220, 1010, .8, "happy", "clap")], cam=cam(980, 560, 1.02, 1.14, 3.2),
     grade=[{"color": "#ffb347", "alpha": .14, "a0": 0, "a1": .14}])
shot(["c2e"], type="scene", set={"kind": "street", "time": "day", "sign": "HIRING"},
     layers=[txt("THEY HIRE THE CREW", 960, 150, 70)], cam=cam(960, 560, 1.04, 1.16, 2.8),
     chars=[hero("customer", 620, 1000, .85, "happy", "walk")])
shot(["c2f"], type="scene", set={"kind": "vault", "time": "day"},
     layers=[txt("THEY BUY THE BEEF", 960, 150, 72)], cam=cam(960, 540, 1.02, 1.14, 2.8))
shot(["c2g"], type="scene", set={"kind": "office", "time": "day"},
     layers=[doc("MONTHLY BILL", [{"text": "Electricity", "gray": True}, {"text": "Gas", "gray": True},
                                  {"text": "Wages", "gray": True}], 960, 470, 640)],
     cam=cam(960, 540, 1.0, 1.08, 3))
shot(["c2h"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[txt("AND THEY PAY FOR THE NAME", 960, 150, 66)],
     chars=[hero("boss", 1260, 1000, 1.0, "smug", "present")], cam=cam(960, 550, 1.02, 1.14, 3))
shot(["c2i"], type="numbers", layers=[count(0, 4.5, 660, 470, 200, GOLD, "plain", .4),
                                      txt("ROYALTY, EVERY SALE", 960, 800, 64)],
     cam=cam(960, 540, 1.0, 1.08, 3))
shot(["c2j"], type="numbers", layers=[count(0, 4.0, 660, 470, 200, GOLD, "plain", .4),
                                      txt("THE AD FUND", 960, 800, 64)],
     cam=cam(960, 540, 1.02, 1.1, 3), tin="whipL")
shot(["c2k"], type="scene", set={"kind": "office", "time": "night"},
     layers=[txt("RENT, IF THEY OWN THE LAND", 960, 150, 62), tag("LEASE")],
     cam=cam(960, 540, 1.0, 1.1, 3))
shot(["c2l"], type="boardroom", time="night",
     layers=[txt("$1.00", 960, 300, 150, "brush", RED), tag("ADVERTISED")],
     chars=[hero("boss", 600, 1000, .95, "smug", "point"),
            hero("owner", 1300, 1000, .95, "panic", "idle")], cam=cam(960, 560, 1.0, 1.12, 3.2))
shot(["c2m"], type="boardroom", time="night",
     layers=[txt("THE PROMISE IS SOMEONE ELSE'S", 960, 150, 58)],
     chars=[hero("owner", 760, 1000, 1.05, "shock", "point")], cam=cam(860, 560, 1.04, 1.16, 3))
shot(["c2n"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[stamp("AND THEY KEEP IT", 960, 300, 68)],
     chars=[hero("owner", 640, 1000, .95, "sad", "think")], cam=cam(960, 560, 1.02, 1.14, 3),
     grade=[{"color": RED, "alpha": .18, "a0": 0, "a1": .18}])
shot(["c2o"], type="numbers", layers=[count(0, .10, 960, 450, 280, RED)],
     layers2=[txt("A DIME OR MORE, PER BURGER", 960, 760, 62)], cam=cam(960, 540, 1.0, 1.08, 3),
     shake=[{"at": .9, "dur": .4, "amp": 7}])
shot(["c2p"], type="numbers", layers=[count(0, 400, 960, 450, 260, GOLD, "plain")],
     layers2=[txt("BURGERS, ONE SATURDAY", 960, 760, 62)], cam=cam(960, 540, 1.0, 1.06, 3))
shot(["c2q"], type="numbers", layers=[count(0, 40, 960, 450, 260, RED, "cur")],
     layers2=[txt("LOST BY CLOSING TIME", 960, 760, 62)], cam=cam(960, 540, 1.02, 1.1, 3),
     grade=[{"color": RED, "alpha": .10, "a0": 0, "a1": .10}])
shot(["c2r"], type="card", text_="FORTY DOLLARS IS NOT A DISASTER", by="word")
shot(["c2s"], type="scene", set={"kind": "street", "time": "day", "sign": "SATURDAY"},
     layers=[txt("IT IS ONE SATURDAY", 960, 150, 72)], cam=cam(960, 560, 1.04, 1.16, 2.8))
shot(["c2t"], type="scene", set={"kind": "street", "time": "dusk", "sign": "SATURDAY"},
     layers=[txt("IT IS EVERY SATURDAY", 960, 150, 72, "brush", RED)], cam=cam(900, 560, 1.06, 1.2, 3),
     tin="whipR")
shot(["c2u"], type="scene", set={"kind": "street", "time": "night", "sign": "DRIVE-THRU"},
     layers=[txt("THE LINE KEEPS MOVING", 960, 150, 66)],
     chars=[hero("customer", 520, 1000, .8, "idle", "walk"),
            hero("customer", 1500, 1000, .8, "idle", "walk")],
     cam=cam(960, 560, 1.0, 1.14, 3.2), crowd={"x0": 700, "y0": 990, "dx": 120, "dy": 0, "cols": 4,
                                               "rows": 1, "s": .62, "char": "customer"})
shot(["c2v"], type="scene", set={"kind": "street", "time": "night", "sign": "DRIVE-THRU"},
     layers=[stamp("BUSIER = WORSE", 960, 300, 72)],
     cam=cam(960, 560, 1.04, 1.2, 3), shake=[{"at": .5, "dur": .6, "amp": 6}], tin="whipL")
shot(["c2w"], type="numbers", layers=[count(0, 100, 960, 430, 300, RED),
                                      txt("THE BUSIER, THE DEEPER", 960, 760, 62)],
     cam=cam(960, 540, 1.0, 1.1, 3.2), fx=["sparks"])

# ---------------------------------------------------------------- chapter 3: the tray
shot(["c3a"], type="card", text_="SO WHY ADVERTISE IT AT ALL?", by="word")
shot(["c3b"], type="boardroom", time="night",
     layers=[txt("THE BURGER IS NOT THE BUSINESS", 960, 150, 56)],
     chars=[hero("boss", 960, 1000, 1.05, "smug", "present")], cam=cam(960, 560, 1.0, 1.12, 3.4))
shot(["c3c"], type="scene", set={"kind": "street", "time": "night", "sign": "OPEN"},
     layers=[txt("THE BURGER IS THE DOOR", 960, 150, 68)], cam=cam(960, 560, 1.0, 1.14, 3))
shot(["c3d"], type="scene", set={"kind": "street", "time": "dusk", "sign": "$1.00"},
     layers=[txt("THE DOOR IS CHEAP", 960, 150, 74, "brush", GOLD)], cam=cam(960, 560, 1.02, 1.12, 2.8))
shot(["c3d1"], type="scene", set={"kind": "street", "time": "night", "sign": "SECONDS"},
     layers=[txt("A DRIVE-THRU IS A MACHINE", 960, 150, 60)], cam=cam(960, 560, 1.04, 1.18, 2.8),
     chars=[hero("customer", 1300, 1000, .8, "idle", "walk")])
shot(["c3d2"], type="triptych",
     panels=[{"set": {"kind": "street", "time": "day", "sign": "WINDOW 1"}, "k": 1.05},
             {"set": {"kind": "street", "time": "day", "sign": "WINDOW 2"}, "k": 1.1}],
     layers=[txt("EVERY CAR, IN SECONDS", 960, 960, 54)], cam=cam(960, 540, 1.0, 1.06, 2.8))
shot(["c3e"], type="scene", set={"kind": "vault", "time": "day"},
     layers=[txt("WHAT IS BEHIND IT IS NOT", 960, 150, 64)], cam=cam(960, 540, 1.0, 1.1, 3),
     fx=["bills"], grade=[{"color": GOLD, "alpha": .16, "a0": 0, "a1": .16}])
shot(["c3f"], type="triptych",
     panels=[{"set": {"kind": "street", "time": "day", "sign": "FRIES"}, "k": 1.0},
             {"set": {"kind": "street", "time": "day", "sign": "DRINK"}, "k": 1.0},
             {"set": {"kind": "street", "time": "day", "sign": "SECOND"}, "k": 1.0}],
     layers=[txt("FRIES. A DRINK. A SECOND SANDWICH.", 960, 950, 46)], cam=cam(960, 540, 1.0, 1.05, 3.2))
shot(["c3g"], type="numbers", layers=[count(0, 3.00, 960, 450, 240, GOLD)],
     layers2=[txt("THE TRAY IS WHERE THE MONEY IS", 960, 770, 60)], cam=cam(960, 540, 1.0, 1.08, 3))
shot(["c3h"], type="numbers", layers=[count(1.00, 1.00, 560, 470, 150, CREAM),
                                      count(0, 2.00, 1360, 470, 150, GOLD)],
     layers2=[txt("A DOLLAR BURGER", 560, 700, 44), txt("A TWO DOLLAR DRINK", 1360, 700, 44)],
     cam=cam(960, 540, 1.0, 1.06, 3))
shot(["c3i"], type="numbers", layers=[count(0, 3.00, 960, 450, 250, GOLD)],
     layers2=[txt("WITH A REAL MARGIN", 960, 770, 62)], cam=cam(960, 540, 1.02, 1.1, 3),
     grade=[{"color": GOLD, "alpha": .14, "a0": 0, "a1": .14}])
shot(["c3j"], type="boardroom", time="night",
     layers=[txt("THAT WAS THE BET", 960, 150, 78)],
     chars=[hero("boss", 700, 1000, 1.0, "grin", "point"),
            hero("owner", 1260, 1000, 1.0, "worry", "think")], cam=cam(960, 560, 1.0, 1.12, 3))
shot(["c3k"], type="scene", set={"kind": "stage", "spotX": 760},
     layers=[txt("SELL THE CHEAP THING", 760, 200, 64)],
     chars=[hero("boss", 1300, 1000, .95, "smug", "present")], cam=cam(960, 550, 1.02, 1.12, 3))
shot(["c3l"], type="scene", set={"kind": "stage", "spotX": 960},
     layers=[txt("HOPE THEY BUY THE REST", 960, 150, 62)],
     chars=[hero("customer", 960, 1000, 1.0, "happy", "walk")], cam=cam(960, 560, 1.0, 1.12, 3))
shot(["c3m"], type="scene", set={"kind": "street", "time": "night", "sign": "DRIVE-THRU"},
     layers=[txt("HOPE THE LINE MOVES", 960, 150, 64)], cam=cam(960, 560, 1.04, 1.16, 2.8))
shot(["c3n"], type="card", text_="HOPE IS NOT A BUSINESS PLAN", by="word", tin="flash")

# ---------------------------------------------------------------- chapter 4: the lawsuit
shot(["c4a"], type="scene", set={"kind": "office", "time": "night", "calendar": "NOV 10 2009"},
     layers=[txt("NOVEMBER 10, 2009", 960, 150, 72)], cam=cam(960, 540, 1.0, 1.1, 3), tin="fog")
shot(["c4b"], type="card", text_="THE OWNERS WENT TO COURT", by="word")
shot(["c4b1"], type="capitol", time="day", layers=[txt("A CLASS ACTION", 960, 150, 74)],
     cam=cam(960, 550, 1.0, 1.1, 2.8))
shot(["c4b2"], type="capitol", time="dusk", layers=[txt("FOR OWNERS ACROSS THE COUNTRY", 960, 150, 54)],
     cam=cam(900, 550, 1.04, 1.16, 3), tin="whipR")
shot(["c4c"], type="map", layers=[{"kind": "pin", "text": "MIAMI", "x": 980, "y": 620, "start": .2},
                                  txt("FEDERAL COURT, MIAMI", 960, 150, 66)], cam=cam(980, 560, 1.0, 1.12, 3))
shot(["c4d"], type="scene", set={"kind": "office", "time": "day"},
     layers=[doc("UNITED STATES DISTRICT COURT", [{"text": "Case 1:09-cv-23435"},
                                                  {"text": "Southern District of Florida"},
                                                  {"text": "Filed: November 10, 2009"}], 960, 500, 760)],
     cam=cam(960, 540, 1.0, 1.06, 3))
shot(["c4e"], type="card", text_="TWO ARGUMENTS", by="word")
shot(["c4f"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[txt("1. YOU CANNOT SET OUR PRICES", 960, 180, 56)],
     chars=[hero("owner", 900, 1000, 1.05, "angry", "point")], cam=cam(960, 560, 1.0, 1.1, 3))
shot(["c4g"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[txt("2. YOU CANNOT FORCE A LOSS", 960, 180, 56)],
     chars=[hero("owner", 900, 1000, 1.05, "angry", "shrug" if False else "point")],
     cam=cam(960, 560, 1.02, 1.12, 3), tin="whipL")
shot(["c4h"], type="boardroom", time="night",
     layers=[stamp("BAD FAITH", 1280, 300, 78),
             txt("AND THEN HAND US THE BILL", 700, 780, 48)],
     chars=[hero("boss", 520, 1000, 1.0, "angry", "idle")], cam=cam(960, 560, 1.0, 1.12, 3))
shot(["c4i"], type="card", text_="THE COMPANY DISAGREED", by="word")
shot(["c4j"], type="scene", set={"kind": "office", "time": "night"},
     layers=[doc("FRANCHISE AGREEMENT", [{"text": "A contract", "hl": True},
                                         {"text": "Signed by both sides", "gray": True}], 960, 500, 700)],
     cam=cam(960, 540, 1.0, 1.08, 2.8))
shot(["c4k"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[txt("THE CONTRACT SAYS WHAT THE BRAND MAY DO", 960, 150, 46)],
     chars=[hero("boss", 960, 1000, 1.05, "smug", "present")], cam=cam(960, 560, 1.02, 1.12, 3))
shot(["c4l"], type="boardroom", time="night",
     layers=[txt("USED AGAINST THEM", 960, 200, 76, "brush", RED)],
     chars=[hero("owner", 760, 1000, 1.0, "sad", "think")], cam=cam(900, 560, 1.04, 1.16, 3),
     grade=[{"color": RED, "alpha": .14, "a0": 0, "a1": .14}])

# ---------------------------------------------------------------- chapter 5: the ruling
shot(["c5a"], type="scene", set={"kind": "office", "time": "day", "calendar": "MAY 2010"},
     layers=[txt("MAY 2010", 960, 150, 80)], cam=cam(960, 540, 1.0, 1.08, 3), tin="fog")
shot(["c5b"], type="scene", set={"kind": "office", "time": "day"},
     layers=[doc("ORDER ON MOTION TO DISMISS", [{"text": "The agreement gives the power"},
                                                {"text": "to set a maximum price", "hl": True},
                                                {"text": "for value menu items"}], 960, 490, 800)],
     cam=cam(960, 540, 1.0, 1.06, 3.2))
shot(["c5b1"], type="scene", set={"kind": "office", "time": "day"},
     layers=[txt("THE JUDGE READ THE CONTRACT", 960, 150, 60)],
     cam=cam(960, 540, 1.02, 1.1, 2.8))
shot(["c5b2"], type="scene", set={"kind": "capitol", "time": "day"},
     layers=[txt("SECTION 5", 960, 170, 96, "brush", GOLD)],
     cam=cam(960, 550, 1.0, 1.1, 3))
shot(["c5c"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[stamp("BELOW COST IS ALLOWED", 960, 300, 58)],
     cam=cam(960, 560, 1.02, 1.14, 3))
shot(["c5d"], type="card", text_="EVEN IF THAT PRICE WAS BELOW COST", by="word")
shot(["c5e"], type="scene", set={"kind": "office", "time": "night", "calendar": "NOV 19 2010"},
     layers=[stamp("DISMISSED", 960, 480, 120, RED)],
     cam=cam(960, 540, 1.0, 1.08, 3), shake=[{"at": .6, "dur": .5, "amp": 10}], tin="flash")
shot(["c5f"], type="boardroom", time="night",
     layers=[txt("THE OWNERS LOST", 960, 200, 78, "brush", RED)],
     chars=[hero("owner", 760, 1000, 1.0, "sad", "idle")], cam=cam(900, 560, 1.02, 1.12, 3))
shot(["c5g"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.29"},
     layers=[txt("BUT THE PRICE HAD MOVED", 960, 150, 62)], cam=cam(960, 560, 1.04, 1.18, 3),
     tin="whipR")

# ---------------------------------------------------------------- chapter 6: the workaround
shot(["c6a"], type="numbers", layers=[count(1.00, 1.29, 960, 450, 240, GOLD)],
     layers2=[txt("APRIL 2010: THE CAP MOVED", 960, 760, 62)], cam=cam(960, 540, 1.0, 1.08, 3))
shot(["c6b"], type="scene", set={"kind": "street", "time": "day", "sign": "$1.29"},
     layers=[txt("THE MAXIMUM BECAME $1.29", 960, 150, 62),
             {"kind": "text", "text": "", "x": 960, "y": 640, "size": 170, "font": "brush",
              "color": GOLD, "stroke": DARK, "sw": 12, "start": .5, "hud": True,
              "counter": {"from": 1.00, "to": 1.29, "fmt": "cur", "dec": 2, "dur": 1.2, "at": .5}}],
     cam=cam(960, 560, 1.0, 1.1, 3))
shot(["c6c"], type="card", text_="AND A NEW SANDWICH APPEARED", by="word")
shot(["c6d"], type="scene", set={"kind": "stage", "spotX": 960},
     layers=[txt("THE BUCK DOUBLE", 960, 200, 90, "brush", GOLD)],
     chars=[hero("boss", 1320, 1000, .95, "grin", "present")], cam=cam(960, 550, 1.0, 1.12, 3),
     fx=["confetti"])
shot(["c6d1"], type="numbers", layers=[txt("ONE SLICE, NOT TWO", 960, 220, 70),
                                       count(2, 1, 960, 560, 200, CREAM, "plain")],
     cam=cam(960, 540, 1.0, 1.08, 3))
shot(["c6d2"], type="card", text_="SAME PRICE. FEWER INGREDIENTS.", by="word")
shot(["c6e"], type="scene", set={"kind": "street", "time": "day", "sign": "$1.00"},
     layers=[txt("ONE DOLLAR", 960, 160, 100, "brush", GOLD)],
     chars=[hero("customer", 1300, 1000, .85, "happy", "walk")], cam=cam(960, 560, 1.02, 1.14, 3))
shot(["c6f"], type="numbers", layers=[count(0, 1.00, 960, 460, 280, GOLD)],
     cam=cam(960, 540, 1.0, 1.06, 2.8))
shot(["c6g"], type="card", text_="THE NUMBER HAD NOT CHANGED", by="word")
shot(["c6h"], type="card", text_="THE SANDWICH HAD", by="word", tin="flash")

# ---------------------------------------------------------------- chapter 7: the settlement
shot(["c7a"], type="scene", set={"kind": "office", "time": "day", "calendar": "APR 2011"},
     layers=[txt("APRIL 2011", 960, 150, 82)], cam=cam(960, 540, 1.0, 1.08, 3), tin="fog")
shot(["c7b"], type="scene", set={"kind": "office", "time": "day"},
     layers=[doc("SETTLEMENT", [{"text": "New value-menu policy", "hl": True},
                                {"text": "Franchisee vote on items"},
                                {"text": "Case dismissed"}], 960, 490, 760)],
     cam=cam(960, 540, 1.0, 1.08, 3.2))
shot(["c7b1"], type="card", text_="THE PROCESS CHANGED", by="word")
shot(["c7b2"], type="boardroom", time="day",
     layers=[txt("A VOTE ON THE VALUE MENU", 960, 150, 60)],
     chars=[hero("owner", 640, 1000, .9, "idle", "point"),
            hero("owner", 1280, 1000, .9, "idle", "point")],
     crowd={"x0": 860, "y0": 1030, "dx": 90, "dy": 0, "cols": 4, "rows": 1, "s": .55, "char": "owner"},
     cam=cam(960, 560, 1.0, 1.1, 3))
shot(["c7c"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[stamp("A VOICE IN THE ROOM", 960, 300, 62)],
     chars=[hero("owner", 760, 1000, 1.0, "happy", "clap")], cam=cam(900, 560, 1.02, 1.12, 2.8))
shot(["c7d"], type="scene", set={"kind": "city", "time": "night", "landmark": "skyscraper"},
     layers=[txt("NEW OWNERS. SAME CONTRACTS.", 960, 150, 58)],
     chars=[hero("boss", 1300, 1000, .95, "smug", "idle")], cam=cam(960, 550, 1.0, 1.12, 3.2))
shot(["c7e"], type="card", text_="2010: THE COMPANY WAS SOLD", by="word")
shot(["c7f"], type="boardroom", time="night",
     layers=[txt("A PRIVATE EQUITY FIRM", 960, 150, 62)],
     chars=[hero("boss", 960, 1000, 1.0, "grin", "present")], cam=cam(960, 560, 1.02, 1.12, 3))
shot(["c7g"], type="scene", set={"kind": "city", "time": "night", "landmark": "tower"},
     layers=[tag("CHANGED HANDS")], cam=cam(960, 550, 1.02, 1.14, 3), fx=["dust"])
shot(["c7h"], type="scene", set={"kind": "vault", "time": "night"},
     layers=[txt("BOUGHT IN 2010", 960, 160, 78, "brush", GOLD)], cam=cam(960, 540, 1.0, 1.1, 3),
     fx=["bills"])
shot(["c7i"], type="scene", set={"kind": "boardroom", "time": "night"},
     layers=[txt("SAME CONTRACTS", 960, 160, 86, "brush", GOLD)],
     chars=[hero("owner", 700, 1000, .95, "worry", "idle")], cam=cam(960, 560, 1.0, 1.1, 3))

# ---------------------------------------------------------------- chapter 8: the bill
shot(["c8a"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[txt("NEXT TIME A NUMBER LOOKS TOO GOOD", 960, 150, 50)],
     chars=[hero("customer", 600, 1000, .9, "happy", "walk")], cam=cam(960, 560, 1.0, 1.14, 3.2))
shot(["c8b"], type="scene", set={"kind": "street", "time": "night", "sign": "$1.00"},
     layers=[txt("LOOK WHO IS BEHIND IT", 960, 150, 62)],
     chars=[hero("owner", 1300, 1000, .95, "sad", "idle")], cam=cam(900, 560, 1.04, 1.16, 3))
shot(["c8c"], type="card", text_="A PRICE IS NEVER JUST A PRICE", by="word")
shot(["c8c1"], type="numbers", layers=[txt("EVERY DISCOUNT IS A TRANSFER", 960, 220, 56),
                                       count(1.00, 0, 960, 560, 200, RED)],
     cam=cam(960, 540, 1.0, 1.06, 3))
shot(["c8c2"], type="boardroom", time="night",
     layers=[txt("SOMEONE SIGNS FOR IT", 960, 150, 64)],
     chars=[hero("owner", 960, 1000, 1.05, "sad", "idle")], cam=cam(960, 560, 1.02, 1.12, 3))
shot(["c8d"], type="card", text_="IT IS A PROMISE SOMEBODY KEEPS", by="word")
shot(["c8e"], type="numbers", layers=[count(0, 0, 960, 460, 260, GOLD),
                                      txt("WHAT IT REALLY COSTS", 960, 760, 58)],
     cam=cam(960, 540, 1.0, 1.06, 3))
shot(["c8f"], type="card", text_="NOT A DOLLAR", by="word")
shot(["c8g"], type="card", text_="A DEAL", by="word", tin="flash")

# ---------------------------------------------------------------- assemble
assert len(SHOTS) == len(set(tuple(s[0]) for s in SHOTS)), "a line is used twice"
used = [i for ids, _ in SHOTS for i in ids]
missing = [l for l in LINES if l not in used]
dupes = [l for l in used if used.count(l) > 1]
assert not missing, f"lines with no shot: {missing}"
assert not dupes, f"lines used twice: {sorted(set(dupes))}"

first = {ids[0]: i for i, (ids, _) in enumerate(SHOTS)}
order = sorted(SHOTS, key=lambda s: T[s[0][0]]["start"])
starts = [T[ids[0]]["start"] for ids, _ in order]
voice_end = max(v["end"] for v in T.values())
ends = starts[1:] + [voice_end + 1.1]

shots_out = []
for idx, ((ids, spec), a, b) in enumerate(zip(order, starts, ends)):
    dur = round(b - a, 3)
    s = dict(spec)
    layers = s.pop("layers", []) or []
    layers2 = s.pop("layers2", []) or []
    ty = s.get("type", "scene")
    if ty in ("boardroom", "trading", "map", "capitol"):
        st = dict(s.get("set") or {})
        st["kind"] = ty
        if s.get("mood"):
            st["mood"] = s["mood"]
        if s.get("time"):
            st["time"] = s["time"]
        s["set"] = st
        s["type"] = "scene"
        for k in ("mood", "time"):
            s.pop(k, None)
    s["layers"] = layers + layers2
    if "text_" in s:
        s["text"] = s.pop("text_")
    st = s.get("set") or {}
    if s.get("type", "scene") == "scene" and st.get("kind") == "office" and not st.get("calendar"):
        st["calendar"] = {"2": "OCT 2009", "3": "OCT 2009", "4": "NOV 2009",
                          "5": "MAY 2010", "6": "APR 2010", "7": "APR 2011"}.get(ids[0][1:2], "2009")
        s["set"] = st
    s.setdefault("cam", cam(960, 550, 1.0, 1.06, max(1.2, dur)))
    for L in s["layers"]:
        if L.get("counter") and not L["counter"].get("dur"):
            L["counter"]["dur"] = max(1.0, min(1.6, dur * .5))
    s["duration"] = dur
    s["id"] = f"k{idx + 1:02d}"
    s["lines"] = [LINES.index(ids[0]), LINES.index(ids[-1])]
    shots_out.append(s)

shots_out[-1]["duration"] = round(shots_out[-1]["duration"] + 1.0, 3)
try:
    import subprocess
    _wav = str(ROOT / "audio-kokoro" / "voice.wav")
    _d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                               "-of", "csv=p=0", _wav], capture_output=True, text=True).stdout.strip())
    _rest = sum(s["duration"] for s in shots_out[:-1])
    shots_out[-1]["duration"] = round(_d - _rest, 3)
except Exception:
    pass

FXROT = ["dust", "bokeh", "steam", "sparks", "bills", "confetti"]


def mov(sh):
    m = 0
    for l in sh.get("layers", []):
        if l.get("in") or l.get("loop") or l.get("kf") or l.get("typed") or l.get("counter") \
                or l.get("kind") in ("doc", "pin", "calendar", "bars", "cash", "fire",
                                     "balloon", "stopwatch", "ekg", "stamp"):
            m += 1
    for c in sh.get("chars", []):
        m += 1 if (c.get("pose") not in (None, "idle") or c.get("path") or c.get("talk")
                   or c.get("enter")) else .5
    m += len(sh.get("fx", [])) + len(sh.get("items", [])) + len(sh.get("objects", []))
    if sh.get("cam"):
        m += 1
    if sh.get("shake"):
        m += .5
    return m


for i, s in enumerate(shots_out):
    if s.get("type") != "scene":
        continue
    for k in ("dust", "bokeh", "sparks"):
        if mov(s) >= 4:
            break
        if k not in s.get("fx", []):
            s.setdefault("fx", []).append(k)

tl = {
    "fps": 30,
    "audio": "audio-kokoro/voice.wav",
    "music": "dark",
    "cast": CAST,
    "shots": shots_out,
}
(ROOT / "timeline.json").write_text(json.dumps(tl, indent=1))
total = sum(s["duration"] for s in shots_out)
print(f"shots {len(shots_out)}  total {total:.2f}s  voice_end {voice_end:.2f}")
print("kinds", {k: sum(1 for s in shots_out if s.get("type") == k or "type" not in s and k == "scene")
                for k in ["scene", "card", "numbers", "map", "triptych", "trading", "boardroom",
                          "linechart", "capitol"]})

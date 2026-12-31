#!/usr/bin/env python3
"""Moana Hotel (72000417). Evidence: Original four-story wood center structure (1901, O.G. Traphagen), colonial clapboard, elaborate lobby opening to lanais, Banyan Court and sea; five-story concrete additions (1918) changed rectangle to H-shaped plan enclosing Banyan Court on three sides. Photos viewed: aerial from sea showing H plan/pitched roofs/Banyan Court, beach elevation with arched balconies, Kalakaua Ave elevation with porte-cochere and arched balcony bays (B/W).
Match: Score 90 point-in-footprint, candidate named Moana Hotel, area 5591.6 m2, height 20.6 m. Outline is H-plan complex (original center + 1918 wings); modelled as Kalakaua-side bar (u 18..33), NW ocean wing (v 36..61), SE ocean wing (v -51..-35) and lobby connector, approximating diagonal Banyan Court edges with orthogonal bars.
Local frame u at 47 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "72000417"; NAME = "Moana Hotel"
GERS = "5930b20d-cf76-48f0-93a0-2761e642074c"
FOOTPRINTS=[
 {'gersId': '5930b20d-cf76-48f0-93a0-2761e642074c', 'version': 3, 'outline': [[-157.8270825, 21.2770771], [-157.8275914, 21.2765738], [-157.8275636, 21.2765603], [-157.8274792, 21.2764843], [-157.8273679, 21.2764496], [-157.8273717, 21.2764726], [-157.8273251, 21.2765153], [-157.8271298, 21.2765266], [-157.8270614, 21.2765898], [-157.8269977, 21.2765299], [-157.8269275, 21.2765947], [-157.8268656, 21.2765933], [-157.8268379, 21.2766185], [-157.8266048, 21.276401], [-157.8266202, 21.2763699], [-157.8266095, 21.2763424], [-157.826779, 21.2761794], [-157.8267482, 21.2761515], [-157.826758, 21.2761422], [-157.8266569, 21.2760508], [-157.8264132, 21.276285], [-157.8263584, 21.2763376], [-157.8263347, 21.2763604], [-157.8262803, 21.2764127], [-157.8262207, 21.2764698], [-157.8263139, 21.2765541], [-157.8263959, 21.2764753], [-157.8265375, 21.2766271], [-157.8265038, 21.2766595], [-157.8264696, 21.2766924], [-157.8265452, 21.2767585], [-157.8265763, 21.2767301], [-157.8266167, 21.2766933], [-157.8267346, 21.2767871], [-157.8266619, 21.276857], [-157.8267425, 21.2769296], [-157.8268369, 21.2768387], [-157.8269179, 21.2769116], [-157.82685, 21.276977], [-157.8270237, 21.2771334], [-157.8270825, 21.2770771]]},
]
ANG = 47; EAVE = 16.0; TOTAL = 18.5
WALL = [0.94, 0.92, 0.87, 1]; ROOF = [0.52, 0.54, 0.5, 1]
ACCENT = [0.18, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.82679278999998, 21.276567829999998)
WKB = "010300000001000000290000000113b87577ba63c074f85a86ee4635406daef5a07bba63c032ee618acd46354085aba8667bba63c038dfe3a7cc463540d9c3a8b57aba63c0825bd2acc746354054083fcc79ba63c006fea666c5463540592437d479ba63c0773d87e8c64635401ef57c7279ba63c0f857eab4c94635408111ead877ba63c05d797f72ca4635401619784977ba63c03d68d196ce463540c06be1c376ba63c0bcdddca9ca4635403815a93076ba63c037bf06e9ce463540ffc5d8ae75ba63c0efca89d1ce463540fc72c17475ba63c0f5f75278d0463540efd6e88b73ba63c0ea944737c2463540d1a634ac73ba63c04a19822dc04635400322c49573ba63c0877f2260be463540a0c03bf974ba63c033d472b1b3463540dc20a4b874ba63c0c93d5dddb14635409b7631cd74ba63c0a50b5641b146354068d02bf973ba63c0de08e643ab463540725f18fa71ba63c018601f9dba463540ccd82b8771ba63c0b7a79a0fbe4635409901785571ba63c0d4e81f8ebf463540883a62e370ba63c0f6b292fbc2463540e7b8646670ba63c0e8548db9c64635405e17d92971ba63c02013df3fcc4635408d81d0d571ba63c0dca6d315c74635405d6dc5fe72ba63c0f4af9b08d1463540a2e018b872ba63c0b2a03028d34635406ce45f7072ba63c0400d2950d54635404e55eb0e73ba63c0d86322a5d9463540c204245073ba63c09e51a9c8d74635407a9adda473ba63c0b785425fd546354018af1e9c74ba63c06674f684db4635402d2ba80374ba63c02eabb019e0463540d3f6afac74ba63c05b4bb7dbe44635400894a87275ba63c064c4aae6de463540441f871c76ba63c00ee2b9ade34635405396218e75ba63c083bef4f6e74635408b1068fa76ba63c019a1e936f24635400113b87577ba63c074f85a86ee463540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def balcony(s, face, c, h):
    # Projecting stacked balcony (Kalakaua/beach/court photos): slab,
    # solid parapet + side cheeks + top rail, arched opening behind.
    # face E/W: c is v on wall u; face S/N: c is u on wall v.
    if face in "EW":
        u = 33.0 if face == "E" else c[1]; v = c[0] if isinstance(c, tuple) else c
        sgn = 1 if face == "E" else -1
        a, b = sorted((u, u + sgn * 1.55))
        s.box(a, b, v - 1.65, v + 1.65, h - 0.22, h, "trim")
        fa, fb = sorted((u + sgn * 1.37, u + sgn * 1.55))
        s.box(fa, fb, v - 1.65, v + 1.65, h, h + 1.02, "wall")
        s.box(fa - 0.05, fb + 0.05, v - 1.72, v + 1.72, h + 1.02, h + 1.14, "trim")
        for vv in (v - 1.65, v + 1.5):
            s.box(a, b, vv, vv + 0.15, h, h + 1.02, "wall")
        s.win(((u, v - 1.65), (u, v + 1.65)), 0.5, 1.7, h + 0.05, h + 2.55, "arch")
    else:
        v = c[1]; u = c[0]; sgn = -1 if face == "S" else 1
        a, b = sorted((v, v + sgn * 1.55))
        s.box(u - 1.65, u + 1.65, a, b, h - 0.22, h, "trim")
        fa, fb = sorted((v + sgn * 1.37, v + sgn * 1.55))
        s.box(u - 1.65, u + 1.65, fa, fb, h, h + 1.02, "wall")
        s.box(u - 1.72, u + 1.72, fa - 0.05, fb + 0.05, h + 1.02, h + 1.14, "trim")
        for uu in (u - 1.65, u + 1.5):
            s.box(uu, uu + 0.15, a, b, h, h + 1.02, "wall")
        s.win(((u - 1.65, v), (u + 1.65, v)), 0.5, 1.7, h + 0.05, h + 2.55, "arch")

def massing(s):
    # Stage 5: differentiate original 4-story wood centre (street bar
    # between the wings, v -35..36, eave 13.0) from 1918 5-story
    # concrete wings/ends (eave 16.0). Diagonal court edges remain
    # orthogonalised (footprint unchanged, flagged in README).
    s.walls(18, 33, 36, 60, 0, EAVE)                   # NW street end
    s.roof_gable(18, 33, 36, 60, EAVE, TOTAL, axis="v", over=0.5)
    s.walls(18, 33, -51, -35, 0, EAVE)                 # SE street end
    s.roof_gable(18, 33, -51, -35, EAVE, TOTAL, axis="v", over=0.5)
    s.walls(18, 33, -35, 36, 0, 13.0)                  # original centre
    s.roof_hip(18, 33, -35, 36, 13.0, 15.4, 7.0, over=0.55)
    s.walls(-56, 18, 36, 61, 0, EAVE)                  # NW ocean wing
    s.roof_gable(-56, 18, 36, 61, EAVE, TOTAL, axis="u", over=0.5)
    s.walls(-32, 18, -51, -35, 0, EAVE)                # SE ocean wing
    s.roof_gable(-32, 18, -51, -35, EAVE, TOTAL, axis="u", over=0.5)
    s.walls(-2, 18, -27, 7, 0, 8.0)                    # lobby/lanai block
    s.roof_gable(-2, 18, -27, 7, 8.0, 10.0, axis="u", over=0.45)
    s.box(19, 33.4, -5, 13, 0, 13.8, "wall")           # central Kalakaua bay
    s.roof_hip(19, 33.4, -5, 13, 13.8, 16.1, 4.5, over=0.45)

def openings(s):
    # Regular bay rhythm (~5.5 m street, ~6 m court); balcony stacks
    # replace the window at their bay/floors (arched opening in balcony()).
    street_stacks = {-42.0, -25.0, -14.0, 20.0, 31.0, 42.0}
    for i in range(20):
        v = -47.5 + i * 5.5
        centre = -35 <= v <= 36
        top = 3 if centre else 4
        for f in range(top + 1):
            if v in street_stacks and 1 <= f <= 3:
                continue
            if -5 <= v <= 13 and f == 0:
                continue  # porte-cochere / entrance bay
            s.win(((33, v - 2), (33, v + 2)), 0.5, 1.3,
                  1.1 + f * 3.0, 3.4 + f * 3.0,
                  "arch" if f == top else "rect")
    for v in sorted(street_stacks):
        for f in (1, 2, 3):
            balcony(s, "E", v, 0.85 + f * 3.0)
    # Beach ends: central balcony stack, regular windows either side.
    for u, vs, stack in ((-56, (40.5, 56.5), 48.5), (-32, (-47.5, -38.5), -43.0)):
        for v in vs:
            for f in range(5):
                s.win(((u, v - 2), (u, v + 2)), 0.5, 1.3,
                      1.1 + f * 3.0, 3.4 + f * 3.0,
                      "arch" if f == 4 else "rect")
        for f in (1, 2, 3):
            balcony(s, "W", (stack, u), 0.85 + f * 3.0)
        s.win(((u, stack - 2), (u, stack + 2)), 0.5, 1.3, 1.1, 3.4, "arch")
        s.win(((u, stack - 2), (u, stack + 2)), 0.5, 1.3, 13.1, 15.4, "arch")
    # Court faces: NW wing south (v=36) and SE wing north (v=-35).
    for face, v, us, stacks in (("S", 36, range(-50, 13, 6), {-44, -32, -20, -8}),
                                ("N", -35, range(-26, 15, 6), {-20, -8, 4})):
        for u in us:
            for f in range(5):
                if u in stacks and 1 <= f <= 3:
                    continue
                s.win(((u - 2, v), (u + 2, v)), 0.5, 1.3,
                      1.1 + f * 3.0, 3.4 + f * 3.0,
                      "arch" if f == 4 else "rect")
        for u in sorted(stacks):
            for f in (1, 2, 3):
                balcony(s, face, (u, v), 0.85 + f * 3.0)
    # Outer long faces (NW north, SE south), regular 5-floor grid.
    for v, us in ((61, range(-50, 13, 6)), (-51, range(-26, 15, 6))):
        for u in us:
            for f in range(5):
                s.win(((u - 2, v), (u + 2, v)), 0.5, 1.3,
                      1.1 + f * 3.0, 3.4 + f * 3.0,
                      "arch" if f == 4 else "rect")
    # Lobby lanai to Banyan Court: five ground arches, upper arches,
    # centre upper windows behind/above the low lobby roof.
    for v in (-22, -15.5, -9, -2.5, 4):
        s.win(((-2, v - 2.4), (-2, v + 2.4)), 0.5, 3.4, 0.2, 4.1, "arch")
        s.win(((-2, v - 2.4), (-2, v + 2.4)), 0.5, 2.2, 5.0, 7.4, "arch")
    for v in (-22, -15.5, -9, -2.5, 4):
        for f in (3,):
            s.win(((18, v - 2), (18, v + 2)), 0.5, 1.3,
                  1.1 + f * 3.0, 3.4 + f * 3.0, "rect")
    s.win(((33.4, 2), (33.4, 6)), 0.5, 4.2, 0, 4.4, "door")  # entrance

def materials(s):
    # Cornices at the differentiated eaves (no 5-floor banding on centre).
    s.band(18, 33, -35, 36, 12.45, 13.0, mat="trim", off=0.14)
    s.band(-56, 18, 36, 61, 15.4, 16.0, mat="trim", off=0.12)
    s.band(-32, 18, -51, -35, 15.4, 16.0, mat="trim", off=0.12)
    s.band(18, 33, 36, 60, 15.4, 16.0, mat="trim", off=0.12)
    s.band(18, 33, -51, -35, 15.4, 16.0, mat="trim", off=0.12)
    # Lanai awning + columns + court rail (Banyan Court photos).
    s.box(-5.6, -2.0, -26, 6, 4.35, 4.58, "roof")
    for v in (-24, -17.6, -11.2, -4.8, 1.6, 5.2):
        s.column(-5.25, v, 0, 4.35, 0.16, "trim")
    s.box(-5.65, -5.45, -26, 6, 0.85, 1.0, "trim")
    for v in range(-25, 6, 3):
        s.box(-5.62, -5.48, v, v + 0.14, 0, 0.9, "trim")
    # Porte-cochere canopy + columns, entrance steps.
    s.box(33.4, 38.6, -3, 11, 4.4, 4.95, "trim")
    for v in (-2, 4, 10):
        s.column(38.1, v, 0, 4.4, 0.18, "trim")
    s.steps(((33.4, -1), (33.4, 9)), 0.5, w=5.0, top=0.6, n=3)
    # Roof dormers on the wing/centre slopes (aerial photo); the former
    # free-standing roof pavilions are removed as unevidenced/floating.
    for u in (-42, -24, -6):
        s.dormer(u, 40.0, "S", 16.35, w=2.0, h=1.5, depth=1.6)
    for u in (-20, -4):
        s.dormer(u, -39.0, "N", 16.35, w=2.0, h=1.5, depth=1.6)
    for v in (-22, 22):
        s.dormer(29.6, v, "E", 13.75, w=2.0, h=1.4, depth=1.6)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 16.0 m / total 18.5 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))

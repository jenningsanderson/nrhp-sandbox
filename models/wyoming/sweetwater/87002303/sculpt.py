#!/usr/bin/env python3
"""Reliance School and Gymnasium, 1321 Main St., Reliance (87002303).
Evidence: Section 7 + continuation read; Photos viewed (gym SW front/side, gym rear/school,
school south+west facades). School 1927, Collegiate Gothic, one storey + high basement, flat
roof, 56 ft frontage x 108 ft depth, battlement entries/roofline, south facade to Main St,
concrete basement with double-hung windows in sets of two and six, eight steps to west-end
entry with fanlights/Tudor-arch door/sidelights, battlement + piers projecting at entry,
small window above door, string course, coloured brick upper walls, grey granite cast-stone
trim, parapet crenellations + string course except east, west diaper-pattern brick both
storeys with flank windows in bands of three/six/three, north mirrors south (eleven steps,
diaper over entry, tall exterior brick chimney mid-north, east stone utility-shed addition),
east windows in two pairs of six, steel fire-escape stair east. Gym 1931, two storeys front/
one rear on slope, 68x82 ft, red rough brick white mortar, white precast copings/ornaments,
gable roof tan interlocking asphalt shingles, steel sash semi-obscure wire glass, south lean-to.
Match REASSIGNED (flagged): NRHP point/polygon sits ~1.14 km south of the 1321 Main St
geocode, hence zero match-file candidates. At the geocode, school footprint e95b9918 is
16.6x33.2 m = 54x109 ft against nomination 56x108 ft, height 8.46 m; adjacent north gym
c52caa37 (30.2x22.8 m in u/v, h 7.47) is larger than 68x82 ft (20.7x25.0 m):
footprintProblem=merged-gym-annex (east annex + south lean-to absorbed; principal gym modelled
u -5.9..15.5, annex lower). Address+dimension+adjacency convergence; both buildings modelled.
u=ENE along school facade, v=NNW depth; school facade at v=-16.6, gym v=30..53.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: 1 massing, 2 openings/features, 3 materials/refinement, 4 judge gate (HELD 3.1),
5 fix round (candidate = stage 5, pending re-judge). Stage 5 gives the school diaper-
pattern relief, projecting battlement entries with Tudor-arch doors/fanlights/sidelights,
dark flat roof, east pairs-of-six and eleven north steps; and the gym pilasters with
precast caps, white coping/ornaments, enclosed entries, steel-sash subdivision, stepped
annex/lean-to masses and a rising-ground plinth (two storeys front, one rear)."""
FOOTPRINTS=[
 {'gersId': 'e95b9918-322c-49a7-add9-ea93e942c6d0', 'version': 2, 'outline': [[-109.1927337, 41.6707794], [-109.1929214, 41.6707302], [-109.1927887, 41.6704477], [-109.192601, 41.6704968], [-109.1927337, 41.6707794]]},
 {'gersId': 'c52caa37-5b4e-4a1d-ad63-e55908bc8f28', 'version': 2, 'outline': [[-109.1926927, 41.6711388], [-109.1930354, 41.67105], [-109.192945, 41.6708556], [-109.1926386, 41.670935], [-109.1926649, 41.6709916], [-109.1926287, 41.671001], [-109.1926927, 41.6711388]]},
]
import math, sys
from pathlib import Path
REF = '87002303'; NAME = 'Reliance School and Gymnasium'
GERS = 'e95b9918-322c-49a7-add9-ea93e942c6d0'
ANG = 19; EAVE = 8.2; TOTAL = 10.2
WALL = [0.56, 0.28, 0.20, 1]  # coloured/red brick (single wall material: see README gap)
ROOF = [0.24, 0.23, 0.22, 1]  # school dark flat asphalt; gym shingles use trim (tan)
ACCENT = [0.18, 0.2, 0.24, 1]; TEXTURE = 'brick'
ANCHOR = (-109.1927612, 41.670613525)
WKB = '010300000001000000050000009395babf554c5bc04eea7019dcd54440b5ecffd2584c5bc043b8b87cdad5444074626aa6564c5bc0d696f03ad1d54440520b2593534c5bc04d09d2d6d2d544409395babf554c5bc04eea7019dcd54440'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(0, 0)
    s.walls(-8.3, 8.3, -16.6, 16.6, 0, EAVE)  # school: high basement + main floor
    s.band(-8.3, 8.3, -16.6, 16.6, 0, 2.9, mat="trim", off=0.08)  # cast-concrete high basement
    s.roof_shed_v(-8.3, 8.3, -16.6, 16.6, 8.02, 8.32, over=0.04)  # dark flat asphalt roof behind parapet
    # Projecting battlement entry blocks, south (8 steps) and north (11 steps).
    for (v0, v1, sgn) in [(-17.75, -16.6, -1), (16.6, 17.75, 1)]:
        s.walls(-7.75, -4.35, min(v0, v1), max(v0, v1), 0, 8.55)
        s.band(-7.75, -4.35, min(v0, v1), max(v0, v1), 0, 2.9, mat="trim", off=0.08)
        vf = v0  # outer face
        seg = ((-7.75, vf), (-4.35, vf)) if sgn < 0 else ((-4.35, vf), (-7.75, vf))
        s.win(seg, 0.5, 1.65, 2.9, 5.75, "arch")  # Tudor-arch door with fanlight read
        for du in (-1.28, 1.28):  # sidelights
            s.win(seg, 0.5 + du / 3.4, 0.52, 3.15, 5.35)
        s.win(seg, 0.5, 0.82, 6.35, 7.35)  # small window above door
        s.steps(seg, 0.5, w=2.7, top=2.9, n=8 if sgn < 0 else 11)
        for u in (-7.75, -4.35):  # entry piers with cast-stone caps
            s.box(u - 0.42, u + 0.42, vf - 0.42, vf + 0.42, 2.9, 8.55, "wall")
            s.box(u - 0.54, u + 0.54, vf - 0.54, vf + 0.54, 8.30, 8.62, "trim")
        for i in range(5):  # entry battlement crenellations
            u = -7.35 + i * 0.68
            s.box(u - 0.24, u + 0.24, vf - 0.30, vf + 0.30, 8.55, 9.18, "wall")
            s.box(u - 0.30, u + 0.30, vf - 0.36, vf + 0.36, 9.18, 9.32, "trim")
    F = ((-8.3, -16.6), (8.3, -16.6)); N = ((8.3, 16.6), (-8.3, 16.6))
    W = ((-8.3, 16.6), (-8.3, -16.6)); E = ((8.3, -16.6), (8.3, 16.6))
    for seg in (F, N):  # sets of two and six, both storeys (entry at west end)
        for t in (0.44, 0.535):
            s.win(seg, t, 1.08, 1.05, 2.62); s.win(seg, t, 1.08, 4.35, 7.25)
        for i in range(6):
            t = 0.635 + i * 0.056
            s.win(seg, t, 0.72, 1.05, 2.62); s.win(seg, t, 0.72, 4.35, 7.25)
    # West flank bands three/six/three, both storeys, north of the diaper panel
    # that sits at the SW corner (photo).
    for v in (-4.6, -3.1, -1.6, 0.6, 2.1, 3.6, 5.1, 6.6, 8.1, 10.3, 11.8, 13.3):
        t = (16.6 - v) / 33.2
        s.win(W, t, 0.88, 1.05, 2.62); s.win(W, t, 0.88, 4.35, 7.25)
    for base in (0.26, 0.60):  # east elevation: two pairs/groups of six, both storeys
        for i in range(6):
            t = base + i * 0.043
            s.win(E, t, 0.88, 1.05, 2.62); s.win(E, t, 0.88, 4.35, 7.25)
    s.band(-8.3, 8.3, -16.6, 16.6, 7.52, 7.88, mat="trim", off=0.20)  # cast-stone string course
    s.band(-8.3, 8.3, -16.6, 16.6, 2.9, 3.22, mat="trim", off=0.15)
    # Diaper-pattern brick relief: framed panels of regular diamond-check blocks
    # on the west elevation (both storeys) and over the north entry.
    def diaper_west(v0, v1, h0, h1):
        s.box(-8.52, -8.34, v0, v1, h0, h0 + 0.18, "trim")
        s.box(-8.52, -8.34, v0, v1, h1 - 0.18, h1, "trim")
        s.box(-8.52, -8.34, v0, v0 + 0.18, h0, h1, "trim")
        s.box(-8.52, -8.34, v1 - 0.18, v1, h0, h1, "trim")
        rows = max(2, int((h1 - h0) / 0.72))
        for r in range(rows):
            h = h0 + (r + 0.5) * (h1 - h0) / rows
            cols = max(2, int((v1 - v0) / 1.15))
            for c in range(cols):
                v = v0 + (c + 0.5 + (0.5 if r % 2 else 0.0)) * (v1 - v0) / (cols + 0.5)
                if v > v1 - 0.35: continue
                s.box(-8.50, -8.36, v - 0.20, v + 0.20, h - 0.20, h + 0.20, "trim")
    diaper_west(-14.6, -7.4, 3.55, 7.35)  # west upper diaper panel at SW corner (photo)
    diaper_west(-14.6, -7.4, 0.45, 2.70)  # west lower diaper panel
    for r in range(3):  # diaper over north entry
        for c in range(4):
            u = -7.15 + c * 0.78 + (0.39 if r % 2 else 0.0)
            if u > -4.7: continue
            s.box(u - 0.24, u + 0.24, 17.75, 17.92, 5.95 + r * 0.62, 6.43 + r * 0.62, "trim")
    for seg in [F, W, N]:  # parapet crenellations with coping, except east
        a, b = seg; length = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(length / 1.55)
        for i in range(n):
            t = (i + 0.5) / n; u = a[0] + (b[0] - a[0]) * t; v = a[1] + (b[1] - a[1]) * t
            if abs(v) > 16.0 and u < -3.9: continue  # entry blocks carry their own battlements
            s.box(u - 0.36, u + 0.36, v - 0.36, v + 0.36, EAVE, EAVE + 0.72, "wall")
            s.box(u - 0.44, u + 0.44, v - 0.44, v + 0.44, EAVE + 0.72, EAVE + 0.86, "trim")
    s.box(-0.55, 0.55, 16.6, 17.5, 0, 10.6, "wall")  # tall exterior chimney, mid-north
    s.box(-0.68, 0.68, 16.52, 17.58, 10.38, 10.62, "trim")
    s.walls(8.3, 10.6, 8.0, 14.0, 0, 3.2)  # east stone utility-shed addition
    s.roof_shed_u(8.3, 10.6, 8.0, 14.0, 3.55, 3.2, over=0.15)
    # East steel fire escape: platform, rails, stepped stair flight.
    s.box(8.3, 9.75, -6.0, -2.0, 3.62, 3.80, "accent")
    s.rail(((9.75, -6.0), (9.75, -2.0)), 3.80, 4.68, n=6)
    for i in range(8):
        s.box(8.45, 9.65, -1.85 + i * 0.42, -1.48 + i * 0.42, 3.30 - i * 0.42, 3.46 - i * 0.42, "accent")
    # --- Gymnasium (adjacent north): principal block + lower annex/lean-to ---
    s.B.c = s.T(9, 41)
    s.walls(-5.9, 15.5, 30.1, 52.9, 0, 6.8)  # principal gym (68 x 82 ft read)
    s.roof_gable(-5.9, 15.5, 30.1, 52.9, 6.8, 10.2, axis="u", over=0.38, mat="trim", gable="wall")  # tan shingle gable
    s.walls(15.5, 24.3, 30.1, 44.3, 0, 4.35)  # merged east annex, stepped lower
    s.roof_shed_u(15.5, 24.3, 30.1, 44.3, 5.15, 4.35, over=0.2, mat="trim")
    s.walls(-3.0, 13.0, 27.55, 30.1, 0, 2.65, sides="SEW")  # south lean-to additions
    s.roof_shed_v(-3.0, 13.0, 27.55, 30.1, 2.65, 3.55, over=0.2, mat="trim")
    # Rising ground to the rear (east/north): stepped plinth so the rear reads
    # one storey exposed against two at the west/south front.
    for i, (u0, u1, h) in enumerate([(15.5, 19.5, 1.15), (19.5, 24.3, 1.95)]):
        s.box(u0, u1, 29.85, 30.12, 0, h, "trim")
    s.box(24.05, 24.55, 30.1, 44.3, 0, 2.35, "trim")
    s.box(-5.9, 15.5, 52.65, 53.15, 0, 1.55, "trim")
    GF = ((-5.9, 52.9), (-5.9, 30.1)); GS = ((-5.9, 30.1), (15.5, 30.1)); GN = ((15.5, 52.9), (-5.9, 52.9))
    # Enclosed west entry with shed roof, door and steps.
    s.walls(-7.55, -5.9, 39.85, 43.15, 0, 3.15, sides="NWS")
    s.roof_shed_u(-7.55, -5.9, 39.85, 43.15, 3.15, 3.85, over=0.18, mat="trim")
    s.win(((-7.55, 43.15), (-7.55, 39.85)), 0.5, 1.55, 0.35, 2.85, "door")
    s.steps(((-7.55, 43.15), (-7.55, 39.85)), 0.5, w=2.6, top=1.05, n=5)
    for t in (0.20, 0.80):  # west gable-front windows
        s.win(GF, t, 1.35, 4.15, 6.05)
    s.win(GF, 0.5, 0.95, 7.55, 8.65)  # gable window
    for i in range(6):  # high steel-sash windows, regular, with extra subdivision bars
        for seg, vv in [(GS, 30.1), (GN, 52.9)]:
            t = 0.10 + i * 0.16
            s.win(seg, t, 1.7, 4.30, 6.20)
            u = seg[0][0] + (seg[1][0] - seg[0][0]) * t
            for h in (4.93, 5.57):
                s.box(u - 0.85, u + 0.85, vv - 0.10, vv + 0.10, h, h + 0.07, "trim")
    s.win(GS, 0.88, 1.15, 0.30, 2.70, "door")  # south entry (enclosed read via lean-to)
    for t in (0.30, 0.62):  # annex windows/door
        s.win(((15.5, 30.1), (24.3, 30.1)), t, 1.05, 1.55, 3.15)
    # Pilasters with precast caps: three divide the south facade into four
    # segments; matching pilasters on west front and north side.
    for u in (-0.55, 4.80, 10.15):
        s.box(u - 0.46, u + 0.46, 29.62, 30.14, 0, 6.8, "wall")
        s.box(u - 0.60, u + 0.60, 29.52, 30.14, 6.28, 6.66, "trim")  # precast cap
        s.box(u - 0.58, u + 0.58, 29.54, 30.14, 0, 0.55, "trim")
        s.box(u - 0.46, u + 0.46, 52.86, 53.38, 0, 6.8, "wall")
        s.box(u - 0.60, u + 0.60, 52.86, 53.48, 6.28, 6.66, "trim")
    for v in (36.8, 46.2):
        s.box(-6.38, -5.86, v - 0.46, v + 0.46, 0, 6.8, "wall")
        s.box(-6.48, -5.86, v - 0.60, v + 0.60, 6.28, 6.66, "trim")
    s.band(-5.9, 15.5, 30.1, 52.9, 6.42, 6.82, mat="trim", off=0.18)  # white precast coping band
    s.band(15.5, 24.3, 30.1, 44.3, 4.05, 4.38, mat="trim", off=0.14)  # annex coping
    # Precast gable ornaments/finials at both peaks + diamond ornaments.
    for u in (-5.9, 15.5):
        s.box(u - 0.34, u + 0.34, 41.15, 41.85, 9.85, 10.62, "trim")
        s.cyl(u, 41.5, 0.16, 10.62, 11.05, mat="trim")
    for v in (35.5, 41.5, 47.5):
        s.box(-6.22, -6.02, v - 0.30, v + 0.30, 6.95, 7.55, "trim")
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'School: high basement + one storey, parapet 8.2 m, crenellations to 9.0 m. Gym: gable eave 6.8 m, ridge 10.2 m. From nomination dimensions and photos.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, extras={"held": True, "heldReason": "stage3-held-pending-rejudge", "stage3Mean": 3.1}))

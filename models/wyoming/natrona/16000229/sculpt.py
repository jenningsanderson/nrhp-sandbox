#!/usr/bin/env python3
"""Dean Morgan Junior High School, 1440 South Elm St, Casper (16000229).
Evidence: nomination Section 7 read; colour photos embedded in Text PDF
(SE entry corner, south, west 1955, NW 1955/1994, north, east) and the
2014 satellite image in the nomination viewed; Photos PDF is a 1,965-byte
placeholder. International Style, wire-cut blond brick, flat membrane
roofs with concrete coping, recessed window bands per floor divided by
cast-concrete piers, insulating panels above squarish aluminium windows,
standard two-leaf doors with sidelights/transoms under flat aluminium
awnings. Three stages in ONE Overture polygon: original 1951-53 two-storey
classroom L along S. Elm (east leg) and W. 15th (south leg) with exposed
basement on the slope and a one-storey entry/office projection wrapping
the SE corner (aluminium DEAN MORGAN sign, sandstone planter/walls);
1955 west addition (cafeteria/kitchen south, band room west, gym +
locker rooms north, gym higher with shallow gable); 1994 auxiliary gym
north of the 1955 addition (smoother/darker blond brick, shallow gable,
aluminium edge, blank walls with recessed brick panels, garage door
north). Match: point-in 6409a05a (7,136.7 m2, 140 x 91 m bbox, Overture
height 5.96 m) accepted after complex/merged scrutiny: the huge outline
is exactly this multi-stage school (satellite in nomination matches the
polygon step for step; interior of the L is the parking court, NOT filled
by the footprint), not a merge with another building, so
footprintProblem none; section splits/heights inside the single outline
are from Section 7 + satellite + photos. Anchor is the footprint ring
vertex-mean, which lands on the south leg's north edge at the parking
court: unverified. u=east, v=north, metres about the anchor.
No arguments; writes candidate.gltf beside itself. No generator, no
photo textures."""
FOOTPRINTS=[
 {'gersId': '6409a05a-ff9d-45fa-8bbb-00d7535adf04', 'version': 2, 'outline': [[-106.3305146, 42.8363006], [-106.3309423, 42.8362971], [-106.3309395, 42.8361126], [-106.3311607, 42.8361108], [-106.3311578, 42.8359142], [-106.3312404, 42.8359135], [-106.3312363, 42.8356365], [-106.3309242, 42.835639], [-106.3309236, 42.8356016], [-106.3305387, 42.8356046], [-106.3305399, 42.8356859], [-106.3298551, 42.8356912], [-106.3298547, 42.8356633], [-106.3295216, 42.8356659], [-106.3295237, 42.8358092], [-106.329557, 42.835809], [-106.3295662, 42.8364229], [-106.329851, 42.8364205], [-106.3298433, 42.8359066], [-106.3305085, 42.8359012], [-106.3305146, 42.8363006]]},
]
import math, sys
from pathlib import Path

REF = "16000229"; NAME = "Dean Morgan Junior High School"
GERS = "6409a05a-ff9d-45fa-8bbb-00d7535adf04"
ANG = 0; EAVE = 9.6; TOTAL = 9.6
WALL = [0.72, 0.58, 0.42, 1]; ROOF = [0.46, 0.46, 0.44, 1]
ACCENT = [0.27, 0.32, 0.35, 1]; TEXTURE = "brick"
ANCHOR = (-106.33040995500001, 42.83590531)
WKB = "010300000001000000150000006f76b52627955ac00650e7e50b6b45403cd79c282e955ac0ad1e8bc80b6b4540185dde1c2e955ac00363d8bc056b45401c0ea6bc31955ac08ceabead056b45402e347cb031955ac089a18b3cff6a45404b47ef0a33955ac07764ac36ff6a4540e0efbcf932955ac0056c0723f66a45401e1db2dc2d955ac08e210038f66a454060de2dda2d955ac01d3e44fef46a4540fea3ca8b27955ac08fb16e17f56a45407b21d39027955ac03a1d6dc1f76a4540ceba90581c955ac00ac7e2edf76a4540a43be3561c955ac0d5fbd703f76a4540d7d4c3e116955ac0f370a719f76a454071b092ea16955ac014d9bdcbfb6a4540be4a3e7617955ac0ea5910cafb6a45407db7d49c17955ac01090d4e70f6b454063635e471c955ac01c9ab2d30f6b4540809312271c955ac05ac1cafcfe6a454033a31f0d27955ac0f5577ecffe6a45406f76b52627955ac00650e7e50b6b4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def flat(s, u0, u1, v0, v1, h):
    s.box(u0, u1, v0, v1, h - 0.12, h, "roof")

def band_windows(s, seg, n, h0, h1, w=1.7):
    # Recessed band: regular squarish windows, insulating panel above.
    for i in range(n):
        t = (i + 0.5) / n
        s.win(seg, t, w, h0, h1, mat="accent")
        s.win(seg, t, w, h1 + 0.08, h1 + 1.25, mat="trim")

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    # --- Stage 1: footprint lock + massing -------------------------------
    # Sections decomposed on the single Overture outline (local m):
    # original east leg + south leg (L, parking court NW of the corner),
    # SE entry projection, 1955 west addition, 1994 auxiliary gym.
    s.B.c = (55.0, 15.0)
    s.walls(45.8, 68.9, -23.8, 57.0, 0, EAVE)           # original east leg
    flat(s, 45.8, 68.9, -23.8, 57.0, EAVE)
    s.B.c = (15.0, -12.0)
    s.walls(-10.5, 45.8, -23.8, 0.0, 0, EAVE)           # original south leg
    flat(s, -10.5, 45.8, -23.8, 0.0, EAVE)
    # One-storey entry/office projection wrapping the SE corner.
    s.walls(68.9, 72.4, -26.4, -10.6, 0, 4.4)           # east strip
    flat(s, 68.9, 72.4, -26.4, -10.6, 4.4)
    s.walls(45.8, 72.4, -26.4, -23.8, 0, 4.4)           # south strip
    flat(s, 45.8, 72.4, -26.4, -23.8, 4.4)
    # 1955 west addition: cafeteria strip projecting south, main south
    # block (kitchen/locker/classrooms), band room west + gym north.
    s.B.c = (-38.0, -15.0)
    s.walls(-42.0, -10.5, -33.4, -29.6, 0, 5.2)         # cafeteria south strip
    flat(s, -42.0, -10.5, -33.4, -29.6, 5.2)
    s.walls(-67.5, -10.5, -29.6, -6.0, 0, 6.4)          # 1955 south block
    flat(s, -67.5, -10.5, -29.6, -6.0, 6.4)
    s.walls(-61.2, -43.0, -6.0, 22.8, 0, 6.2)           # band room (lower, west)
    flat(s, -61.2, -43.0, -6.0, 22.8, 6.2)
    s.walls(-43.0, -8.2, -6.0, 22.8, 0, 7.9)            # 1955 gym + locker rooms
    s.roof_gable(-43.0, -8.2, -6.0, 22.8, 7.9, 9.3, axis="v", over=0.15)
    s.walls(-67.5, -61.2, -6.0, 0.9, 0, 6.4)            # west link strip
    flat(s, -67.5, -61.2, -6.0, 0.9, 6.4)
    # 1994 auxiliary gym, north of the 1955 addition, shallow gable.
    s.B.c = (-26.0, 33.0)
    s.walls(-43.4, -8.4, 22.8, 43.5, 0, 8.0)
    s.roof_gable(-43.4, -8.4, 22.8, 43.5, 8.0, 9.4, axis="u", over=0.15)
    # --- Stage 2: openings / identity features ---------------------------
    # Original south elevation: basement rectangles, two window bands,
    # 15th Street entrance at the west end, stair panel strip east of it.
    s.B.c = (15.0, -12.0)
    S = ((-10.5, -23.8), (45.8, -23.8))
    band_windows(s, S, 14, 3.1, 4.5)
    band_windows(s, S, 14, 6.6, 8.0)
    for i in range(6):                                   # exposed basement
        s.win(S, 0.18 + i * 0.13, 1.5, 0.55, 1.55, mat="accent")
    s.win(S, 0.045, 2.0, 0.15, 2.65, kind="door")        # 15th St entrance
    s.box(-10.6, -6.2, -24.75, -23.75, 2.95, 3.12, "trim")  # its awning
    s.seg((-4.6, -23.8), (-1.6, -23.8), 0.4, 8.9, "trim", off=0.06)  # stair strip
    # Original east elevation (Elm St): two bands + exposed basement north.
    s.B.c = (55.0, 15.0)
    E = ((68.9, -10.6), (68.9, 57.0))
    band_windows(s, E, 17, 3.1, 4.5)
    band_windows(s, E, 17, 6.6, 8.0)
    for i in range(8):
        s.win(E, 0.35 + i * 0.08, 1.7, 0.55, 1.55, mat="accent")
    # Entry projection: six-light window sets east (4) and south (6 in
    # text; footprint south strip holds 4), main doors at the north end
    # of the east face, awnings, sign band, sandstone planter.
    EP = ((72.4, -26.4), (72.4, -10.6))
    for t in (0.16, 0.36, 0.56, 0.74):
        s.win(EP, t, 2.1, 1.15, 2.95, mat="accent")
    s.win(EP, 0.92, 2.1, 0.15, 2.75, kind="door")        # main entrance
    SP = ((45.8, -26.4), (72.4, -26.4))
    s.B.c = (58.0, -20.0)
    for t in (0.14, 0.34, 0.54, 0.74):
        s.win(SP, t, 2.1, 1.15, 2.95, mat="accent")
    s.box(71.4, 73.15, -26.5, -10.5, 3.25, 3.42, "trim")  # east awning
    s.box(45.7, 72.5, -27.35, -26.35, 3.25, 3.42, "trim") # south awning
    s.seg((72.4, -26.4), (72.4, -10.6), 3.65, 4.25, "trim", off=0.07)  # sign band
    s.box(45.8, 72.4, -27.15, -26.45, 0, 0.75, "accent")  # sandstone planter S
    s.box(72.45, 73.1, -26.4, -16.0, 0, 0.75, "accent")   # sandstone wall E
    # Rear elevations of the original L: north end door + awning +
    # windbreaks, west face of east leg (stair strip north, door south),
    # north face of south leg bands facing the parking court.
    N = ((68.9, 57.0), (45.8, 57.0))
    band_windows(s, N, 6, 3.1, 4.5); band_windows(s, N, 6, 6.6, 8.0)
    s.win(N, 0.5, 2.0, 0.15, 2.65, kind="door")
    s.box(54.6, 60.1, 56.95, 57.95, 2.95, 3.12, "trim")
    s.box(54.4, 54.85, 57.0, 58.3, 0, 2.9, "wall")        # windbreaks
    s.box(59.85, 60.3, 57.0, 58.3, 0, 2.9, "wall")
    WE = ((45.8, 57.0), (45.8, 0.0))
    band_windows(s, WE, 14, 3.1, 4.5); band_windows(s, WE, 14, 6.6, 8.0)
    s.seg((45.8, 50.0), (45.8, 54.5), 0.4, 8.9, "trim", off=0.06)  # stair strip
    NS = ((-8.2, 0.0), (45.8, 0.0))
    s.B.c = (15.0, -12.0)
    band_windows(s, NS, 13, 3.1, 4.5); band_windows(s, NS, 13, 6.6, 8.0)
    # 1955 south: cafeteria band (western two-thirds), kitchen band +
    # loading dock east; west kitchen door, awning, windbreaks, bell.
    s.B.c = (-38.0, -15.0)
    CA = ((-42.0, -33.4), (-10.5, -33.4))
    band_windows(s, CA, 6, 2.2, 3.7, w=2.2)
    s.box(-19.5, -14.5, -34.3, -33.35, 0, 1.0, "trim")   # loading dock
    s.win(CA, 0.88, 2.6, 1.0, 3.4, mat="accent")         # dock opening
    KW = ((-67.5, -29.6), (-67.5, -6.0))
    band_windows(s, KW, 5, 2.6, 4.0, w=1.9)
    s.win(KW, 0.82, 1.9, 0.15, 2.65, kind="door")        # kitchen west door
    s.box(-68.45, -67.45, -11.5, -7.0, 2.95, 3.12, "trim")
    s.box(-68.6, -67.5, -11.7, -11.25, 0, 2.9, "wall")   # windbreaks
    s.box(-68.6, -67.5, -7.2, -6.75, 0, 2.9, "wall")
    s.box(-67.95, -67.55, -6.4, -6.0, 2.7, 3.25, "accent")  # school bell
    # Band room west: three recessed rectangles + single door; north
    # doors (double east, single middle) on a raised deck.
    BW = ((-61.2, -6.0), (-61.2, 22.8))
    s.B.c = (-52.0, 8.0)
    for t in (0.22, 0.5, 0.78):
        s.win(BW, t, 2.4, 1.3, 2.7, mat="accent")
        s.win(BW, t, 2.4, 3.6, 5.0, mat="accent")
    s.win(BW, 0.06, 1.1, 0.15, 2.5, kind="door")
    BN = ((-43.0, 22.8), (-61.2, 22.8))
    s.win(BN, 0.25, 1.9, 0.9, 3.2, kind="door")
    s.win(BN, 0.62, 1.1, 0.9, 3.2, kind="door")
    s.box(-61.2, -43.0, 22.8, 24.0, 0, 0.85, "trim")     # raised deck
    # 1955 gym north single door (barely visible outside).
    GN = ((-8.2, 22.8), (-43.0, 22.8))
    s.B.c = (-26.0, 8.0)
    s.win(GN, 0.5, 1.1, 0.15, 2.5, kind="door")
    # 1994 auxiliary gym: blank walls, recessed brick panels, west doors
    # at either end, oversized garage door north, paired door east.
    s.B.c = (-26.0, 33.0)
    AW = ((-43.4, 22.8), (-43.4, 43.5))
    for t in (0.28, 0.5, 0.72):
        s.seg((-43.4, 22.8 + 20.7 * (t - 0.09)), (-43.4, 22.8 + 20.7 * (t + 0.09)),
              1.2, 6.8, "trim", off=0.035)
    s.win(AW, 0.08, 1.15, 0.15, 2.55, kind="door")
    s.win(AW, 0.92, 1.15, 0.15, 2.55, kind="door")
    AN = ((-8.4, 43.5), (-43.4, 43.5))
    s.win(AN, 0.5, 4.2, 0.05, 3.6, mat="accent")         # garage door
    AE = ((-8.4, 43.5), (-8.4, 22.8))
    s.win(AE, 0.5, 1.9, 0.15, 2.6, kind="door")
    # --- Stage 3: materials / refinement ---------------------------------
    # Concrete coping bands on flat roofs (not on the 1994 gym, which has
    # a thin aluminium edge), sill bands under window bands, cast-concrete
    # piers between bays on the primary south/east elevations.
    s.B.c = (55.0, 15.0)
    s.band(45.8, 68.9, -23.8, 57.0, EAVE - 0.38, EAVE, mat="trim", off=0.07)
    s.B.c = (15.0, -12.0)
    s.band(-10.5, 45.8, -23.8, 0.0, EAVE - 0.38, EAVE, mat="trim", off=0.07)
    s.B.c = (-38.0, -15.0)
    s.band(-67.5, -10.5, -29.6, -6.0, 6.02, 6.4, mat="trim", off=0.07)
    s.band(-61.2, -43.0, -6.0, 22.8, 5.82, 6.2, mat="trim", off=0.07)
    s.B.c = (-26.0, 33.0)
    s.band(-43.4, -8.4, 22.8, 43.5, 7.82, 8.0, mat="trim", off=0.05)
    s.B.c = (15.0, -12.0)
    for h in (2.95, 6.45):
        s.seg((-10.5, -23.8), (45.8, -23.8), h, h + 0.16, "trim", off=0.08)
    s.B.c = (55.0, 15.0)
    for h in (2.95, 6.45):
        s.seg((68.9, -10.6), (68.9, 57.0), h, h + 0.16, "trim", off=0.08)
    for i in range(15):                                  # south piers
        x = -10.5 + i * (56.3 / 14)
        s.box(x - 0.24, x + 0.24, -23.98, -23.72, 2.9, 9.25, "trim")
    for i in range(18):                                  # east piers
        v = -10.6 + i * (67.6 / 17)
        s.box(68.72, 68.98, v - 0.24, v + 0.24, 2.9, 9.25, "trim")
    # Exposed-basement foundation bands south/east; entry steps + ramp.
    s.B.c = (15.0, -12.0)
    s.seg((-10.5, -23.8), (45.8, -23.8), 0, 0.5, "trim", off=0.06)
    s.B.c = (55.0, 15.0)
    s.seg((68.9, -10.6), (68.9, 57.0), 0, 0.5, "trim", off=0.06)
    s.box(72.4, 74.3, -13.6, -10.9, 0, 0.55, "trim")     # entry steps east
    s.box(58.0, 72.4, -28.15, -27.2, 0, 0.4, "trim")     # ramp south
    # Small rooftop vent/chimney visible in photos.
    s.chimney(-30.0, -16.0, 6.4, 8.1, w=0.85, mat="wall")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Original L eave 9.6 m (2 storeys + exposed basement, photo proportion; Overture height 5.96 m is a complex mean); entry projection 4.4 m, cafeteria 5.2 m, 1955 gym ridge 9.3 m, 1994 aux gym ridge 9.4 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "stage 3 candidate pending independent judge; single merged-complex outline is exactly the multi-stage school, footprintProblem none, anchor ring-mean on parking-court edge unverified", "footprintProblem": "none"}))

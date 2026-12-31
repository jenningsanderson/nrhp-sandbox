#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos 1-11 viewed. Complex: 1878
three-storey block (78x92 ft, flat roof after 1928 Gothic-Tudor remodel,
full-height plaster panels flanking brick, perpendicular window panels),
1928 L-shaped addition (imitated battlements, crenellated parapets,
simulated high towers, main entrance recessed under four-centred Tudor
arch with ogee stone panels, flanking towers with engaged buttresses,
auditorium/gymnasium, tower room 4th floor), 1939 south/west additions.
Brick with stone trim/coping, built-up flat roofs, courtyard between wings.
Match: footprint 72f53bb4 'Laramie Plains Civic Center' (the school's
rehabilitated use), 5,538 m2 merged complex with courtyard hole, 6.3 m
from NRHP point, polygon overlap 0.98 - accepted as the whole complex;
wings approximated inside the outline, courtyard kept open.
u east, v north. Anchor = outer-ring vertex-mean. No arguments; writes
candidate.gltf beside itself (= rounds/stage-5.gltf). No generator, no
photo textures. Stage 5: HELD stage-3 judge fixes (mean 3.00) - main
entrance composition explicit (recessed doors under stepped four-centred
Tudor arch, ogee stone panel series, stone cornice, large perpendicular
window panel above, flanking buttressed towers with sloping copings),
perpendicular window panels regularised bay by bay outer + courtyard,
1878 full-height plaster panels differentiated from 1928 brick-surround
panels, wing heights/parapets varied incl. auditorium massing.
Pending re-judge."""
FOOTPRINTS=[
 {'gersId': '72f53bb4-65e4-47ef-8c30-35fd5bfc267d', 'version': 3, 'outline': [[-105.5873975, 41.3095843], [-105.5882458, 41.3096339], [-105.5882625, 41.3094687], [-105.5883527, 41.3094722], [-105.5884114, 41.3089356], [-105.5880372, 41.3089144], [-105.5880359, 41.3089245], [-105.5875705, 41.3089008], [-105.5874307, 41.308889], [-105.5873811, 41.3093881], [-105.587417, 41.3093896], [-105.5873975, 41.3095843]]},
]
import math, shutil, sys
from pathlib import Path

REF = "81000610"; NAME = "East Side School"
GERS = "72f53bb4-65e4-47ef-8c30-35fd5bfc267d"
ANG = -4.4; EAVE = 12.5; TOTAL = 15.2
WALL = [0.52, 0.31, 0.25, 1]; ROOF = [0.30, 0.28, 0.27, 1]
ACCENT = [0.20, 0.26, 0.31, 1]; TEXTURE = "brick"
ANCHOR = (-105.58786748, 41.30922737)
WKB = "0103000000020000000c0000002310afeb97655ac072ed5575a0a744409940b6d1a5655ac0d11d6915a2a74440a5bdc117a6655ac05cd19cab9ca74440da401592a7655ac0b602f9c89ca74440fde54988a8655ac0fa48a5338ba7444036b5c766a2655ac0b9a1ce818aa74440eed75361a2655ac0723788d68aa744400a664cc19a655ac0a8dab80f8aa74440a64aef7698655ac00d8cbcac89a7444077b2e5a697655ac0c3a27d079aa744405307793d98655ac07cdc12149aa744402310afeb97655ac072ed5575a0a7444015000000bae1d28ca0655ac0a318c51792a74440ef4d1df5a1655ac0e507533992a74440e3fe23d3a1655ac01f2e39ee94a744409533cae9a1655ac007ec6af294a74440b3637ec9a1655ac018377f5d97a744401871a6aea1655ac059f8fa5a97a74440c5443987a1655ac0ab60af0b9aa74440797f1711a0655ac0dbb639df99a7444031a2a30ba0655ac03a1b97169aa74440c795c4a39e655ac0106ed7f099a7444085d448a69e655ac0b70e69af99a74440390f27309d655ac0e15f048d99a744402d1c52569d655ac06578a2da96a74440eb2cc4349d655ac07dba70d696a74440cdfc0f559d655ac04f289f7994a7444021297d7c9d655ac00d67237c94a74440a9de75919d655ac0743804d891a74440afdd2c149f655ac0bb2c81ef91a74440a3bc45169f655ac08042e2c391a74440e360808ea0655ac02c7299e491a74440bae1d28ca0655ac0a318c51792a74440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,3.0]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)  # courtyard hole ring; centre reset below
T, _th = uv_transform(ANG)
# wings (u0,u1,v0,v1,height): north 1928, east 1878/1939, south 1939, west 1939
# stage 5: heights varied per photos - 1878 east tallest classroom block,
# 1939 south/west lower (was near-uniform 9.5-12.5)
WINGS = [(-34, 40, 24, 42, 12.5), (26, 40, -36, 24, 12.9),
         (-42, 26, -38, -24, 10.4), (-42, -28, -24, 24, 8.8)]

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=3.0)
    # STAGE 1 massing: four wings round an open courtyard, flat roofs
    # behind parapets, north entrance tower + flanking turrets (1928)
    for u0, u1, v0, v1, h in WINGS:
        s.B.c = T((u0 + u1) / 2, (v0 + v1) / 2)
        s.walls(u0, u1, v0, v1, 0, h)
        s.box(u0 + 0.4, u1 - 0.4, v0 + 0.4, v1 - 0.4, h - 0.2, h, "roof")
        s.band(u0, u1, v0, v1, h - 0.55, h + 0.35, "wall", 0.08)
    s.B.c = T(22, 40)
    s.box(18, 26, 38, 44, 0, 14.6, "wall")                  # entrance tower
    s.box(17.6, 26.4, 37.6, 44.4, 14.6, TOTAL, "wall")
    for u in (16.8, 27.2):                                  # flanking turrets
        s.box(u - 1.1, u + 1.1, 39.5, 43.5, 0, 13.8, "wall")
        s.box(u - 1.3, u + 1.3, 39.3, 43.7, 13.8, 14.3, "trim")
    s.box(-34, -27, 24, 42, 12.5, 13.6, "wall")             # NW tower block
    # STAGE 2 openings: perpendicular tall window panels bay by bay;
    # auditorium arched windows north; Tudor-arch entrances N/E/S
    def panels(seg, centres, length, h0=1.6, h1=10.6, w=2.3, kind="rect"):
        for c in centres:
            s.win(seg, c / length, w, h0, h1, kind)
    s.B.c = T(3, 33)                                        # north wing
    north = ((40, 42), (-34, 42))
    panels(north, [12, 18, 24, 30, 36, 42, 48], 74, 3.2, 10.4, 3.0, "gothic")
    s.win(north, 62 / 74, 2.6, 1.6, 9.5)                    # east of tower
    s.win(north, 68 / 74, 2.6, 1.6, 9.5)
    tower = ((26, 44), (18, 44))
    s.win(tower, 0.5, 3.4, 0, 4.6, "gothic")                # main entrance
    s.win(tower, 0.5, 1.6, 6.2, 11.5, "gothic")             # tower window
    s.B.c = T(33, -6)                                       # east wing
    east = ((40, -36), (40, 24))
    panels(east, [6, 13, 20, 27, 34, 41, 48, 55], 60)
    s.win(east, 30.5 / 60, 2.2, 0, 3.6, "door")
    s.B.c = T(-8, -31)                                      # south wing
    south = ((-42, -38), (26, -38))
    panels(south, [6, 13, 20, 27, 41, 48, 55, 62], 68, 1.6, 9.8)
    s.win(south, 34 / 68, 3.6, 0, 5.2, "gothic")            # south entrance
    s.B.c = T(-35, 0)                                       # west wing (lower)
    west = ((-42, 24), (-42, -24))
    panels(west, [6, 13, 20, 27, 34, 41], 48, 1.6, 8.2, 2.0)
    # courtyard faces: plainer classroom windows (Photos 6-7)
    s.B.c = T(33, -6); panels(((26, 24), (26, -36)), [8, 18, 28, 38, 48], 60, 2.0, 9.5, 1.9)
    s.B.c = T(-35, 0); panels(((-28, -24), (-28, 24)), [8, 18, 28, 38], 48, 2.0, 8.0, 1.9)
    s.B.c = T(3, 33); panels(((-28, 24), (26, 24)), [8, 18, 28, 38, 48], 54, 2.0, 10.0, 1.9)
    s.B.c = T(-8, -31); panels(((26, -24), (-28, -24)), [8, 18, 28, 38, 48], 54, 2.0, 9.5, 1.9)
    # STAGE 3 materials/refinement: stone coping + crenellated parapets,
    # plaster spandrel bands between floors, stone entrance surround with
    # ogee panel, buttresses, plinth
    for u0, u1, v0, v1, h in WINGS:
        s.B.c = T((u0 + u1) / 2, (v0 + v1) / 2)
        s.band(u0, u1, v0, v1, h + 0.35, h + 0.55, "trim", 0.12)
        s.band(u0, u1, v0, v1, 0, 0.8, "trim", 0.07)
        for hh in (4.4, 7.6):
            if hh < h - 1:
                s.band(u0, u1, v0, v1, hh, hh + 0.28, "trim", 0.045)
        n = int((u1 - u0) / 3.2)
        for i in range(n + 1):                              # crenellation N/S
            u = u0 + i * 3.2
            if u <= u1:
                s.box(u - 0.55, u + 0.55, v1 - 0.25, v1 + 0.15, h + 0.55, h + 1.05, "wall")
                s.box(u - 0.55, u + 0.55, v0 - 0.15, v0 + 0.25, h + 0.55, h + 1.05, "wall")
    s.B.c = T(22, 40)
    s.box(19.8, 24.2, 43.9, 44.25, 4.7, 6.1, "trim")        # ogee stone panel
    for d in (-1.2, 0, 1.2):
        s.box(22 + d - 0.3, 22 + d + 0.3, 44.2, 44.4, 5.0, 5.8, "accent")
    s.box(19.6, 24.4, 43.9, 44.2, 6.1, 6.45, "trim")        # stone cornice
    for u in (16.8, 27.2):                                  # engaged buttresses
        s.box(u - 0.55, u + 0.55, 43.5, 44.3, 0, 5.5, "wall")
        s.box(u - 0.55, u + 0.55, 43.5, 44.05, 5.5, 9.5, "wall")
    s.steps(((18, 44), (26, 44)), 0.5, w=4.2, top=0.5, n=3)
    # STAGE 5 judge fixes.
    # (a) Auditorium massing: raised block over the west part of the 1928
    # north wing (auditorium/gym volume) with its own parapet/crenellation,
    # so the north elevation is not one uniform slab.
    s.B.c = T(-22, 33)
    s.box(-34, -9, 24.4, 41.6, 12.5, 13.9, "wall")
    s.box(-34.3, -8.7, 24.1, 41.9, 13.9, 14.25, "trim")
    for i in range(8):
        u = -32.5 + i * 3.2
        s.box(u - 0.55, u + 0.55, 41.55, 41.95, 14.25, 14.75, "wall")
    for v in (-30, -18, -6, 6, 18):                    # E/W crenellation
        s.box(39.75, 40.15, v - 0.55, v + 0.55, 13.45, 13.95, "wall")
    for v in (-18, -6, 6, 18):
        s.box(-42.15, -41.75, v - 0.55, v + 0.55, 9.35, 9.85, "wall")
    # (b) Perpendicular window panels regularised bay by bay: boxed stone
    # frame + two vertical mullions (three vertical lights) + floor
    # transoms on every outer panel; plainer mullions on courtyard faces.
    def panel_fb(u, vplane, sgn, w, h0, h1):
        v0, v1 = (vplane - 0.02, vplane + 0.29) if sgn > 0 else (vplane - 0.29, vplane + 0.02)
        if sgn > 0:  # solid glass panel behind mullions (no fan shards)
            s.box(u - w / 2, u + w / 2, vplane, vplane + 0.24, h0, h1, "accent")
        else:
            s.box(u - w / 2, u + w / 2, vplane - 0.24, vplane, h0, h1, "accent")
        for du in (-w / 2 - 0.06, w / 2 + 0.06):
            s.box(u + du - 0.09, u + du + 0.09, v0, v1, h0 - 0.1, h1 + 0.1, "trim")
        s.box(u - w / 2 - 0.15, u + w / 2 + 0.15, v0, v1, h1, h1 + 0.18, "trim")
        s.box(u - w / 2 - 0.15, u + w / 2 + 0.15, v0, v1, h0 - 0.18, h0, "trim")
        for du in (-w / 6, w / 6):
            s.box(u + du - 0.045, u + du + 0.045, v0, v1, h0, h1, "trim")
        for hh in (h0 + (h1 - h0) / 3, h0 + 2 * (h1 - h0) / 3):
            s.box(u - w / 2, u + w / 2, v0, v1, hh - 0.06, hh + 0.06, "trim")
    def panel_sd(v, uplane, sgn, w, h0, h1):
        u0, u1 = (uplane - 0.02, uplane + 0.29) if sgn > 0 else (uplane - 0.29, uplane + 0.02)
        if sgn > 0:
            s.box(uplane, uplane + 0.24, v - w / 2, v + w / 2, h0, h1, "accent")
        else:
            s.box(uplane - 0.24, uplane, v - w / 2, v + w / 2, h0, h1, "accent")
        for dv in (-w / 2 - 0.06, w / 2 + 0.06):
            s.box(u0, u1, v + dv - 0.09, v + dv + 0.09, h0 - 0.1, h1 + 0.1, "trim")
        s.box(u0, u1, v - w / 2 - 0.15, v + w / 2 + 0.15, h1, h1 + 0.18, "trim")
        s.box(u0, u1, v - w / 2 - 0.15, v + w / 2 + 0.15, h0 - 0.18, h0, "trim")
        for dv in (-w / 6, w / 6):
            s.box(u0, u1, v + dv - 0.045, v + dv + 0.045, h0, h1, "trim")
        for hh in (h0 + (h1 - h0) / 3, h0 + 2 * (h1 - h0) / 3):
            s.box(u0, u1, v - w / 2, v + w / 2, hh - 0.06, hh + 0.06, "trim")
    s.B.c = T(3, 33)                                    # north outer (1928)
    for u in (16, 10, 4, -2, -8, -22, -28):
        panel_fb(u, 42, 1, 3.0, 3.2, 10.4)
        # 1928 treatment: brick piers + plaster spandrel under each panel
        s.box(u - 1.5, u + 1.5, 41.98, 42.14, 1.5, 3.05, "trim")
    s.B.c = T(-8, -31)                                  # south outer
    for u in (-36, -29, -22, -15, -1, 6, 13, 20):
        panel_fb(u, -38, -1, 2.3, 1.6, 9.8)
    s.B.c = T(-35, 0)                                   # west outer
    for v in (18, 11, 4, -3, -10, -17):
        panel_sd(v, -42, -1, 2.0, 1.6, 8.2)
    # courtyard faces: same rhythm, mullions only
    s.B.c = T(33, -6)
    for v in (16, 6, -4, -14, -24):
        panel_sd(v, 26, -1, 1.9, 2.0, 9.5)
    s.B.c = T(-35, 0)
    for v in (-16, -6, 4, 14):
        panel_sd(v, -28, 1, 1.9, 2.0, 8.0)
    s.B.c = T(3, 33)
    for u in (-20, -10, 0, 10, 20):
        panel_fb(u, 24, -1, 1.9, 2.0, 10.0)
    s.B.c = T(-8, -31)
    for u in (18, 8, -2, -12, -22):
        panel_fb(u, -24, 1, 1.9, 2.0, 9.5)
    # (c) 1878 east block differentiated: FULL-HEIGHT plaster panels
    # (trim) flanking brick, single plaster panel around each window -
    # the brick/plaster reversal vs the 1928 brick-surround work above.
    s.B.c = T(33, -6)
    for v in (-30, -23, -16, -9, -2, 5, 12, 19):
        s.box(39.96, 40.16, v - 1.85, v + 1.85, 0.8, 12.1, "trim")
        s.box(40.1, 40.24, v - 1.15, v + 1.15, 1.6, 10.6, "accent")
        panel_sd(v, 40.22, 1, 2.3, 1.6, 10.6)
    for v in (-33.5, -26.5, -19.5, -12.5, -5.5, 1.5, 8.5, 15.5, 22.5):
        s.box(39.96, 40.12, v - 0.5, v + 0.5, 0.8, 12.1, "wall")  # brick pier
    # (d) Main entrance composition (north, u=22): recessed double doors
    # under a stepped four-centred Tudor arch in stone, ogee panel series
    # above, deep stone cornice, large perpendicular window panel above
    # that under its own arch, flanking buttressed towers with sloping
    # (stepped) copings, quoins and crenellated caps.
    s.B.c = T(22, 40)
    s.box(20.1, 23.9, 43.9, 44.12, 0, 4.35, "accent")   # recessed doors
    s.box(21.93, 22.07, 44.05, 44.2, 0, 4.35, "trim")
    for du in (-0.95, 0.95):
        s.box(22 + du - 0.55, 22 + du + 0.55, 44.08, 44.18, 2.5, 4.0, "trim")
    for du in (-2.15, 2.15):                            # arch jambs
        s.box(22 + du - 0.28, 22 + du + 0.28, 43.85, 44.4, 0, 4.1, "trim")
    for i, (hw, hh) in enumerate(((2.15, 4.1), (1.85, 4.55), (1.45, 4.9),
                                  (0.95, 5.15), (0.45, 5.3))):  # Tudor arch
        s.box(22 - hw - 0.28, 22 - hw + 0.28, 43.85, 44.4, hh, hh + 0.42, "trim")
        s.box(22 + hw - 0.28, 22 + hw + 0.28, 43.85, 44.4, hh, hh + 0.42, "trim")
    s.box(21.55, 22.45, 43.85, 44.4, 5.3, 5.62, "trim")  # arch crown
    s.box(18.7, 25.3, 43.85, 44.25, 5.75, 7.15, "trim")  # ogee panel band
    for i in range(5):                                  # ogee arches in stone
        u = 19.55 + i * 1.25
        s.box(u - 0.42, u + 0.42, 44.2, 44.36, 5.95, 6.75, "accent")
        s.box(u - 0.2, u + 0.2, 44.2, 44.36, 6.75, 7.02, "accent")
        s.box(u - 0.07, u + 0.07, 44.2, 44.38, 7.02, 7.14, "accent")
    s.box(18.4, 25.6, 43.8, 44.45, 7.15, 7.55, "trim")   # stone cornice
    s.box(19.6, 24.4, 43.92, 44.14, 7.8, 11.9, "accent")  # window panel above
    panel_fb(22, 44.12, 1, 4.8, 7.8, 11.9)
    for i, (hw, hh) in enumerate(((2.7, 11.9), (2.2, 12.3), (1.5, 12.6))):
        s.box(22 - hw - 0.25, 22 - hw + 0.25, 43.85, 44.35, hh, hh + 0.38, "trim")
        s.box(22 + hw - 0.25, 22 + hw + 0.25, 43.85, 44.35, hh, hh + 0.38, "trim")
    s.box(21.6, 22.4, 43.85, 44.35, 12.75, 13.05, "trim")
    for u in (16.8, 27.2):                              # buttressed towers
        for j, (dep, h1) in enumerate(((44.75, 3.2), (44.5, 6.2), (44.3, 9.2))):
            s.box(u - 0.62, u + 0.62, 43.4, dep, 0 if j == 0 else (3.2, 6.2)[j - 1],
                  h1, "wall")
            s.box(u - 0.72, u + 0.72, 43.4, dep + 0.08, h1, h1 + 0.3,
                  "trim")                               # sloping coping step
        for hh in (1.2, 3.4, 5.6, 7.8, 10.0, 12.2):     # stone quoins
            s.box(u - 1.18, u - 0.82, 43.35, 43.62, hh, hh + 0.55, "trim")
            s.box(u + 0.82, u + 1.18, 43.35, 43.62, hh, hh + 0.55, "trim")
        for du in (-0.8, 0, 0.8):                       # tower crenellation
            s.box(u + du - 0.3, u + du + 0.3, 43.25, 43.65, 14.3, 14.85, "wall")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Three-storey brick complex, wings 9.5-12.5 m to parapet, north entrance tower 15.2 m, flat built-up roofs, courtyard open (Photos 1-11; Overture height 7.37 m rejected as wing-average).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "reviewStatus": "pending-rejudge",
                              "footprintProblem": "merged outline, wings approximated inside it, courtyard kept open; wing heights vary, Overture 7.37 m is an average",
                              "heldReason": "HELD stage-3 judge mean 3.00; stage-5 fixes: Tudor-arch entrance with ogee panels/cornice/buttressed towers explicit, perpendicular panels regularised outer+courtyard, 1878 plaster vs 1928 brick reversal, wing heights varied + auditorium massing; merged complex footprint with courtyard hole accepted as whole 1878/1928/1939 school; anchor unverified; pending re-judge"}))
    (HERE / "rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE / "candidate.gltf", HERE / "rounds" / "stage-5.gltf")

#!/usr/bin/env python3
"""US Post Office--Evanston Main / Evanston Courthouse and Post Office
(87000790), 221 Tenth St, Evanston. Evidence: nomination Section 7
(continuation sheets) + Photos (front view to northeast, corner view)
viewed. 1908, James Knox Taylor, Beaux-Arts: monumental three-story
dressed sandstone on raised granite base, five-bayed symmetrical SW
front, massive square piers delineating three-bay centre + single-bay
end wings, semicircular-arched first-floor bays (centred double entry,
fanlight, granite steps/buttresses with lamps), large windows extending
through second+third stories over centre bays (flat arches, triple
keystones, triglyphs, recessed panels), end wings with pedimented
second-story and paired flat-arched third-story windows, plain frieze,
projecting bracketed cornice, solid parapet, built-up tar roof; side
facades similar with single central bay (NW/Tenth St side has entry),
rear five bays with enclosed buff-brick loading platform.
Match: top candidate 85403614 point-in + name 'Evanston Main Post
Office', score 90, 814 m2, 27.7x29.5 m grid rectangle (main block +
rear platform merged). Local u NE (front -u SW, rear +u), v NW
(Tenth St side +v). Origin = footprint ring vertex-mean."""
FOOTPRINTS=[
 {'gersId': '85403614-cfb3-4685-97a7-05dbfcf8a6e2', 'version': 2, 'outline': [[-110.9660253, 41.2670505], [-110.9662886, 41.2672262], [-110.9665064, 41.2670411], [-110.9662432, 41.2668654], [-110.9660253, 41.2670505]]},
]
import math, sys
from pathlib import Path
REF="87000790"; NAME="US Post Office--Evanston Main"
GERS="85403614-cfb3-4685-97a7-05dbfcf8a6e2"
ANG=48.0; EAVE=13.2; TOTAL=13.9
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-110.96621775999999,41.26704674)
WKB="01030000000100000005000000f3a6c75bd3bd5bc0b3f0f5b52ea24440d9df23acd7bd5bc033d1d67734a24440fbd7a83ddbbd5bc00c981b672ea24440dffeb7edd6bd5bc08cb73aa528a24440f3a6c75bd3bd5bc0b3f0f5b52ea24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-4.8, 2.95)

    # Massing: main block u -16.6..7.0, v -11.8..17.7 on raised granite
    # base; solid parapet + flat tar roof; enclosed rear loading
    # platform u 7.0..11.1, v -4.0..11.0.
    # Stage 5 (judge fix): granite base in dark-grey "roof" material so it
    # reads materially distinct from sandstone, with a projecting plinth;
    # roof panelised into tiles (single quad painter-sorted over facade).
    s.walls(-16.6, 7.0, -11.8, 17.7, 0, 1.2, mat="roof")
    s.band(-16.6, 7.0, -11.8, 17.7, 0, 1.2, mat="roof", off=0.20)
    s.walls(-16.6, 7.0, -11.8, 17.7, 1.2, 13.2)
    s.band(-16.6, 7.0, -11.8, 17.7, 13.2, 13.55, mat="wall", off=0.42)  # parapet perimeter
    for i in range(6):
        for j in range(7):
            s.box(-15.6+i*3.6, -12.0+i*3.6, -10.8+j*3.93, -6.87+j*3.93,
                  12.95, 13.18, "roof")                        # flat tar roof tiles
    # Rear enclosed loading platform: visibly lower, buff-brick ("trim")
    # against sandstone, own parapet, metal marquee on posts over the
    # three loading bays. Split u=7.0 inside merged footprint is estimated.
    s.walls(7.0, 11.1, -4.0, 11.0, 0, 5.2, mat="trim")
    s.band(7.0, 11.1, -4.0, 11.0, 4.85, 5.2, mat="trim", off=0.16)
    s.box(6.9, 11.2, -4.1, 11.1, 5.2, 5.42, "roof")
    s.box(11.1, 12.7, -2.2, 9.6, 3.95, 4.18, "roof")          # metal marquee
    for v in (-1.9, 3.7, 9.3):
        s.cyl(12.45, v, 0.09, 0, 3.95, mat="accent", seg=8)

    # Openings: five-bay front (arched ground floor, tall 2nd/3rd centre
    # windows, pedimented/paired end-wing windows), side bays, rear.
    VC = 2.95
    for v in (VC-11.0, VC-5.5, VC+5.5, VC+11.0):
        s.win(((-16.6, v-1.15), (-16.6, v+1.15)), 0.5, 1.9, 2.0, 5.6, "arch")
    s.win(((-16.6, VC-1.25), (-16.6, VC+1.25)), 0.5, 2.1, 1.2, 5.6, "arch")
    for v in (VC-5.5, VC, VC+5.5):
        s.win(((-16.6, v-1.25), (-16.6, v+1.25)), 0.5, 2.1, 6.6, 12.1)
    # End wings: paired narrow windows both upper floors (stage 5; was
    # single wide), pedimented second storey (lintel + raised centre).
    for v in (VC-11.0, VC+11.0):
        for dv in (-0.52, 0.52):
            s.win(((-16.6, v+dv-0.42), (-16.6, v+dv+0.42)), 0.5, 0.78, 6.8, 9.6)
            s.win(((-16.6, v+dv-0.42), (-16.6, v+dv+0.42)), 0.5, 0.78, 10.4, 12.1)
        s.box(-17.0, -16.45, v-1.35, v+1.35, 9.6, 9.92, "trim")
        s.box(-16.95, -16.5, v-0.85, v+0.85, 9.92, 10.22, "trim")
    # Centre tall windows: nine-light subdivision bars (3x3) proud of glass.
    for v in (VC-5.5, VC, VC+5.5):
        for dv in (-0.36, 0.36):
            s.box(-16.92, -16.72, v+dv-0.045, v+dv+0.045, 6.6, 12.1, "trim")
        for h in (8.43, 10.27):
            s.box(-16.92, -16.72, v-1.05, v+1.05, h-0.045, h+0.045, "trim")
    # Entry sidelights + transom bar under the fanlight arch.
    for dv in (-1.62, 1.62):
        s.win(((-16.6, VC+dv-0.3), (-16.6, VC+dv+0.3)), 0.5, 0.52, 1.2, 4.3)
    s.box(-16.95, -16.7, VC-1.05, VC+1.05, 4.55, 4.72, "trim")
    for v, entry in ((17.7, True), (-11.8, False)):
        for u in (-12.5, -4.8, 3.0):
            if entry and u == -4.8:
                s.win(((u+1.15, v), (u-1.15, v)), 0.5, 1.9, 1.2, 5.6, "arch")
            else:
                s.win(((u+1.15, v), (u-1.15, v)), 0.5, 1.9, 2.0, 5.6, "arch")
            # side facades: narrow vertical paired windows (stage 5)
            for du in (-0.52, 0.52):
                s.win(((u+du+0.42, v), (u+du-0.42, v)), 0.5, 0.78, 6.8, 9.6)
                s.win(((u+du+0.42, v), (u+du-0.42, v)), 0.5, 0.78, 10.4, 12.1)
    for v in (VC-11.0, VC-5.5, VC, VC+5.5, VC+11.0):
        s.win(((7.0, v-1.0), (7.0, v+1.0)), 0.5, 1.7, 6.8, 9.6)
        s.win(((7.0, v-1.0), (7.0, v+1.0)), 0.5, 1.7, 10.4, 12.1)
    for v in (-1.0, 3.5, 8.0):
        s.win(((11.1, v-1.3), (11.1, v+1.3)), 0.5, 2.3, 0.4, 3.6, "door")
    s.steps(((-16.6, VC-1.4), (-16.6, VC+1.4)), 0.5, w=3.2, top=1.2, n=6)

    # Materials/refinement: massive piers, frieze/cornice/belt bands,
    # bracketed cornice, pediment hints over end-wing windows,
    # granite buttresses flanking entry steps.
    # Stage 5: massive piers 1.7 m wide, 0.75 m proud of the wall face
    # (was 1.1 wide / 0.45 proud), base + cap blocks, so the three-bay
    # centre vs single-bay end wings read in silhouette.
    for v in (VC-13.6, VC-8.25, VC+8.25, VC+13.6):
        s.box(-17.35, -16.35, v-0.85, v+0.85, 1.2, 12.55, "wall")
        s.box(-17.45, -16.3, v-0.95, v+0.95, 1.2, 1.75, "wall")
        s.box(-17.45, -16.3, v-0.95, v+0.95, 12.0, 12.55, "trim")
    for u in (-15.6, -8.6, -1.0, 6.0):
        s.box(u-0.85, u+0.85, 17.35, 18.35, 1.2, 12.55, "wall")
        s.box(u-0.85, u+0.85, -12.45, -11.45, 1.2, 12.55, "wall")
    # Projecting frieze/cornice (off 0.45, was 0.22) + legible brackets
    # on front and both sides + triglyph blocks over the piers.
    s.band(-16.6, 7.0, -11.8, 17.7, 12.55, 13.2, mat="trim", off=0.45)
    s.band(-16.6, 7.0, -11.8, 17.7, 5.85, 6.25, mat="trim", off=0.18)
    s.band(-16.6, 7.0, -11.8, 17.7, 1.2, 1.6, mat="trim", off=0.22)
    for i in range(18):
        v = -10.2 + i*1.55
        s.box(-17.3, -16.75, v-0.16, v+0.16, 12.02, 12.55, "trim")
    for i in range(14):
        u = -15.0 + i*1.62
        s.box(u-0.16, u+0.16, 17.85, 18.4, 12.02, 12.55, "trim")
        s.box(u-0.16, u+0.16, -12.5, -11.95, 12.02, 12.55, "trim")
    for v in (VC-13.6, VC-8.25, VC+8.25, VC+13.6):
        for dv in (-0.4, 0.0, 0.4):
            s.box(-17.42, -17.2, v+dv-0.09, v+dv+0.09, 12.6, 13.15, "wall")
    # Enlarged granite buttresses (dark "roof" granite) + taller lamps.
    for v in (VC-2.45, VC+2.45):
        s.box(-18.35, -16.65, v-0.58, v+0.58, 0, 2.0, "roof")
        s.box(-18.45, -16.6, v-0.68, v+0.68, 1.78, 2.02, "roof")
        s.cyl(-17.5, v, 0.13, 2.02, 3.15, mat="accent", seg=8)
        s.box(-17.72, -17.28, v-0.22, v+0.22, 3.15, 3.62, "accent")  # lamp head

    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Raised granite base 1.2 m, three-story sandstone block to parapet 13.2 m, cornice/parapet cap 13.9 m; rear loading platform 5.2 m (photo proportions).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                 "heldReason":"stage-5 judge fixes applied; pending independent re-judge; anchor/platform split unverified (see README)"}))

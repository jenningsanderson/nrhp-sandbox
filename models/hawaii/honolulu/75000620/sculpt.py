#!/usr/bin/env python3
"""U.S. Post Office, Customhouse, and Courthouse (75000620). Evidence: Spanish Colonial Revival federal building (King David Kalakaua Building): stucco walls, red tile hip roofs, arched courtyard arcade on Corinthian columns (mauka/east courtyard looking makai), tall arched grilled windows, 3-story massing in photos. Text PDF OCR is garbled (digitized scan, text layer unreadable); description taken from Photos PDF captions/images viewed (courtyard arcade, arched windows, details). Label: text-OCR-unreadable, photos digitized.
Local frame u at 38 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "75000620"; NAME = 'U.S. Post Office, Customhouse, and Courthouse'
GERS = "6d818590-bbc2-417c-b7c1-8edf5915e6b2"
FOOTPRINTS=[
 {'gersId': '6d818590-bbc2-417c-b7c1-8edf5915e6b2', 'version': 1, 'outline': [[-157.8611351, 21.3074395], [-157.8612898, 21.3073216], [-157.8611558, 21.3072213], [-157.8610204, 21.3073505], [-157.8608565, 21.3074621], [-157.8609557, 21.3075761], [-157.8611351, 21.3074395]]},
]
ANG = 38; EAVE = 11.0; TOTAL = 14.2
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.55, 0.32, 0.22, 1]
ACCENT = [0.2, 0.24, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-157.86106888333333, 21.30739518333333)
WKB = "01030000000100000007000000027e326b8ebb63c0a4ffe55ab44e35401c6ca0af8fbb63c0ba5adda0ac4e354058b89b968ebb63c075221c0ea64e35400b66a77a8dbb63c0c4e8b985ae4e35409241ee228cbb63c06d4210d6b54e3540c1d9f7f28cbb63c0fe87aa4ebd4e3540027e326b8ebb63c0a4ffe55ab44e3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    # Stage 5 fix: model the chosen split part as courtyard wings around a
    # real open courtyard void, arcade facing inward with depth, instead of
    # a solid bar with applique columns. Whole-building extent still larger
    # than this footprint (flagged, not silently rematched).
    wings=[(-21,20,3,8),(-21,20,-8,-3),(-21,-16,-3,3),(15,20,-3,3)]
    for u0,u1,v0,v1 in wings:
        s.walls(u0,u1,v0,v1,0,11.0); s.roof_hip(u0,u1,v0,v1,11.0,14.2,4,over=0.55)
    s.walls(-14,13,-4,4,11.0,12.0,"wall")  # raised central roof mass (behind courtyard roofs)
    front=((-21,8),(20,8)); back=((20,-8),(-21,-8)); ends=[((-21,8),(-21,-8)),((20,-8),(20,8))]
    for t in [i/12 for i in range(1,12)]:
        s.win(front,t,1.9,0.6,4.6,"arch"); s.win(back,t,1.9,0.6,4.6,"arch")
    for t in [i/10 for i in range(1,10)]:
        s.win(front,t,1.4,5.6,8.2,"arch"); s.win(front,t,1.2,8.8,10.6)
        s.win(back,t,1.4,5.6,8.2,"arch"); s.win(back,t,1.2,8.8,10.6)
    for seg in ends:
        for t in (0.3,0.7):
            s.win(seg,t,1.8,0.6,4.6,"arch"); s.win(seg,t,1.3,5.6,8.2,"arch")
    s.win(front,0.5,3.2,0,5.2,"door")
    # courtyard arcade: Corinthian columns (capital blocks) + beam, arches
    # and tall grilled windows on the inner faces
    inner=[((-16,3),(15,3)),((15,-3),(-16,-3)),((-16,-3),(-16,3)),((15,3),(15,-3))]
    for seg in inner:
        n=11 if abs(seg[1][0]-seg[0][0])>10 else 3
        for i in range(n):
            t=(i+0.5)/n
            s.win(seg,t,1.7,0.5,5.0,"arch")          # arcade opening
            s.win(seg,t,1.35,5.7,9.6,"arch")         # tall grilled window
            u=seg[0][0]+(seg[1][0]-seg[0][0])*i/n; v=seg[0][1]+(seg[1][1]-seg[0][1])*i/n
            du=0.55 if seg[0][1]==seg[1][1] else 0; dv=0 if du else 0.55
            s.column(u,v+ (0.75 if seg[0][1]==3 else -0.75 if seg[0][1]==-3 else 0),0,5.3,0.24,"trim")
            s.box(u-0.34,u+0.34,v-0.34+(0.75 if seg[0][1]==3 else -0.75 if seg[0][1]==-3 else 0),
                  v+0.34+(0.75 if seg[0][1]==3 else -0.75 if seg[0][1]==-3 else 0),5.3,5.75,"trim")  # capital
    s.box(-16,15,3.55,4.15,5.75,6.2,"trim"); s.box(-16,15,-4.15,-3.55,5.75,6.2,"trim")
    # entrance gate + lanterns on front
    for u in (-2.6,2.6):
        s.box(u-0.3,u+0.3,8.2,8.8,0,4.6,"trim"); s.box(u-0.42,u+0.42,8.1,8.9,4.6,5.3,"accent")
        s.column(u,9.3,0,3.4,0.10,"accent"); s.box(u-0.28,u+0.28,9.02,9.58,3.4,4.05,"trim")
    s.box(-2.6,2.6,8.35,8.65,4.9,5.35,"accent")
    for u0,u1,v0,v1 in wings:
        s.band(u0,u1,v0,v1,5.15,5.55,"trim",0.10); s.band(u0,u1,v0,v1,8.45,8.8,"trim",0.09)
        s.band(u0,u1,v0,v1,10.55,11.0,"trim",0.13); s.band(u0,u1,v0,v1,0,0.9,"accent",0.08)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 11.0 m / total 13.8 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))

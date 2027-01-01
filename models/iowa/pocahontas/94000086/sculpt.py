#!/usr/bin/env python3
"""Saints Peter and Paul Catholic Church, Pocahontas (94000086). Evidence:
nomination Section 7 + Photos viewed. 1883, moved 1894, enlarged 1895;
1.5-storey wood-frame 32x90 ft, narrow clapboards, concrete foundation,
light-green asphalt shingle roof, three-storey projecting belfry-entrance
tower (vestibule 10'2x10'), paired Italianate brackets, elliptical fanlight
over double entry (blue/rose+orange/gold glass), circular coloured tower
window, six 2'10x7'1 round-hooded side windows each side (mottled cream
glass), sheet-metal tower top with high-style lantern + cross, concrete steps
with capped side walls, rear chimney. Match: top candidate 8d0a9f12
point-in but 627.7 m2 / 23 m wide = merged double-width outline; church
(9.75 m wide) modelled in west half. u E, v N, front south.
Anchor = ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '8d0a9f12-4abd-4d1b-8bd5-7826ae1b7b9a', 'version': 4, 'outline': [[-94.671121, 42.734568], [-94.671115, 42.734818], [-94.671391, 42.734822], [-94.671397, 42.734572], [-94.671121, 42.734568]]},
]
import math, sys
from pathlib import Path

REF = "94000086"; NAME = 'Saints Peter and Paul Catholic Church'
GERS = "8d0a9f12-4abd-4d1b-8bd5-7826ae1b7b9a"
ANG = 0; EAVE = 6.8; TOTAL = 17.5
WALL = [0.93, 0.92, 0.89, 1]; ROOF = [0.42, 0.5, 0.44, 1]
ACCENT = [0.55, 0.42, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.67125600, 42.73469500)
WKB = "010300000001000000050000002aaa7ea5f3aa57c015580053065e4540b936548cf3aa57c08d4127840e5e45400af5f411f8aa57c0cf30b5a50e5e45407b681f2bf8aa57c056478e74065e45402aaa7ea5f3aa57c015580053065e4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-5.6, 0)
    return s

CX=-5.6  # church centreline in merged outline (west half)
def massing(s):
    s.walls(CX-4.88,CX+4.88,-11.0,13.7,0,EAVE)              # 32ft nave, 90ft overall with tower
    s.roof_gable(CX-4.88,CX+4.88,-11.0,13.7,EAVE,10.3,axis="v",over=0.35)
    s.walls(CX-1.7,CX+1.7,-13.7,-10.3,0,12.6)               # three-storey belfry-entrance tower
    s.box(CX-2.05,CX+2.05,-14.05,-9.95,12.6,13.05,"trim")   # bracketed tower cornice
    s.cyl(CX,-12.0,1.55,13.05,15.3,mat="wall",seg=8)        # octagonal lantern
    s.cone(CX,-12.0,1.85,15.3,16.7,mat="roof",seg=8)        # sheet-metal dome
def openings(s):
    F=((CX-1.7,-13.7),(CX+1.7,-13.7))
    s.win(F,0.5,1.7,0.55,3.1,"door")                        # double entry
    s.win(F,0.5,1.8,3.25,4.15,"disc")                       # elliptical fanlight (coloured glass)
    s.win(F,0.5,1.15,5.6,6.75,"disc")                       # circular tower window
    s.win(F,0.5,1.5,8.6,11.9,"arch")                        # belfry louvre arch
    s.steps(F,0.5,w=2.4,top=0.55,n=4)
    for side in (-1,1):
        seg=((CX+side*4.88,-11.0),(CX+side*4.88,13.7)) if side>0 else ((CX+side*4.88,13.7),(CX+side*4.88,-11.0))
        for i in range(6):                                  # six round-hooded windows/side
            s.win(seg,0.13+i*0.155,0.95,2.0,4.2,"arch")
    Bk=((CX+4.88,13.7),(CX-4.88,13.7))
    s.win(Bk,0.5,1.2,3.2,5.6,"arch")
def refinement(s):
    s.band(CX-4.88,CX+4.88,-11.0,13.7,0,0.85,mat="trim",off=0.08)  # concrete foundation
    for u in (CX-4.88,CX+4.88):                             # stylised corner pilasters
        s.box(u-0.22,u+0.22,-11.22,-10.78,0,EAVE,"trim")
        s.box(u-0.22,u+0.22,13.48,13.92,0,EAVE,"trim")
    for h in (4.45,8.25): s.band(CX-1.7,CX+1.7,-13.7,-10.3,h,h+0.3,off=0.12)  # tower stage bands
    s.brackets(((CX-1.7,-13.7),(CX+1.7,-13.7)),12.6,n=10)   # paired Italianate brackets
    s.brackets(((CX-1.7,-13.7),(CX-1.7,-10.3)),12.6,n=8); s.brackets(((CX+1.7,-13.7),(CX+1.7,-10.3)),12.6,n=8)
    for du in (-0.45,0.0,0.45): s.box(CX+du-0.05,CX+du+0.05,-13.82,-13.72,3.3,4.1,"trim")  # fanlight tracery mullions
    s.box(CX-0.85,CX+0.85,-13.82,-13.72,3.65,3.75,"trim")   # fanlight transom bar
    s.box(CX-0.07,CX+0.07,-12.07,-11.93,16.7,TOTAL,"trim")  # cross
    s.box(CX-0.42,CX+0.42,-12.07,-11.93,17.05,17.19,"trim")
    s.chimney(CX,12.6,9.2,11.2,w=0.65)                      # rear chimney

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'White clapboard nave 9.75x24.7 m + projecting tower, gable roof 10.3 m, lantern/dome/cross to 17.5 m, in west half of merged outline.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))

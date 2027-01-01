#!/usr/bin/env python3
"""Kellow House, Cresco (77000517). Evidence: 1879-80 Second Empire; two-story red brick stretcher bond on dressed stone foundation, basically rectangular with slightly protruding pavilion centre of east side, 52x27 ft including porches; white cut-stone sills, ornamental bracketed wood hoodmolds, 1/1 segmental-arch windows, overscaled mansard roof with gabled dormers, diamond-pattern composition shingle, iron cresting/widow's walk, two corbelled chimneys, three porches on square wood columns (Howard County Historical Society text reproducing nomination description; pdfhost 503, photos not viewed).
Match: NRHP point in footprint (score 90); outline 13.9x15.1 m / 150 m2: long axis matches 52 ft, width far exceeds documented 27 ft even with porches (ML spread). Modelled documented 27 ft main block + east pavilion/porches centred in outline, held too-big; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): steep bell mansard (mansard_poly) with tall gabled dormers on all faces, widow's-walk deck with full cresting rails/finials, bracketed hoodmold/eave bands, flat-roof porches; documented narrow block kept, footprint still too-big, held."""
FOOTPRINTS=[
 {'gersId': '5005ef32-9b83-4cf1-af08-23877b9277d9', 'version': 4, 'outline': [[-92.121349, 43.3756364], [-92.1213507, 43.3756715], [-92.1212837, 43.3756732], [-92.1212885, 43.3757718], [-92.1213957, 43.375769], [-92.1213946, 43.3757464], [-92.121452, 43.3757449], [-92.1214479, 43.3756604], [-92.1213836, 43.3756621], [-92.1213823, 43.3756356], [-92.121349, 43.3756364]]},
]
import math, sys
from pathlib import Path
REF="77000517"; NAME='Kellow House'; GERS="5005ef32-9b83-4cf1-af08-23877b9277d9"
ANG=0; EAVE=6.5; TOTAL=9.8
WALL=[0.52, 0.25, 0.19, 1]; ROOF=[0.34, 0.32, 0.34, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-92.12137280,43.37569713)
WKB="0103000000010000000b000000bf99982ec40757c0f59782da14b0454030f6b935c40757c00745f30016b045406d42b51cc30757c0e9fd350f16b045406138d730c30757c029e1534a19b04540005878f2c40757c0e1ecd63219b045404e3adbedc40757c07ccb417518b045402a029cdec50757c0c491ac6818b04540bfaa69cdc50757c07e33d6a315b045405411b8bfc40757c060ec18b215b045400c3444bac40757c04f9bccd314b04540bf99982ec40757c0f59782da14b04540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-4.1,4.1,-6.4,6.4,0,EAVE)                     # 27 ft wide main block, long axis N-S
    s.B.mansard_poly([s.T(u,v) for u,v in [(-4.45,-6.75),(4.45,-6.75),(4.45,6.75),(-4.45,6.75)]],
                     EAVE,9.4,1.6,mat="roof",bell=True)  # overscaled steep mansard
    s.box(-2.5,2.5,-5.0,5.0,9.4,9.5,"roof")              # widow's walk deck
    s.walls(4.1,5.25,-1.9,1.9,0,EAVE)                     # east pavilion, slight protrusion
    s.B.mansard_poly([s.T(u,v) for u,v in [(4.0,-2.05),(5.4,-2.05),(5.4,2.05),(4.0,2.05)]],
                     EAVE,8.4,0.8,mat="roof",bell=True)
    s.box(5.25,7.0,-2.6,2.6,0,0.55,"trim")                 # front (east) flat-roof porch
    s.box(5.15,7.15,-2.75,2.75,3.15,3.42,"roof")
    s.box(4.1,5.9,1.9,4.3,0,0.55,"trim")                   # small porch in pavilion angle
    s.box(4.05,6.0,1.85,4.4,3.0,3.25,"roof")
    s.box(-5.9,-4.1,-2.2,2.2,0,0.55,"trim")                # west porch (third)
    s.box(-6.05,-4.05,-2.35,2.35,3.05,3.32,"roof")
def openings(s):
    E=((4.1,-6.4),(4.1,6.4)); W=((-4.1,6.4),(-4.1,-6.4))
    N=((4.1,6.4),(-4.1,6.4)); S=((-4.1,-6.4),(4.1,-6.4))
    s.win(((5.25,-1.9),(5.25,1.9)),0.5,1.25,0.55,3.0,"door")
    s.steps(((7.0,-2.6),(7.0,2.6)),0.5,w=2.4,top=0.55,n=4)
    for v in (-5.2,-3.4,3.4,5.2):                         # regular segmental-arch sash
        s.win(E,(v+6.4)/12.8,1.0,1.05,3.15,"arch"); s.win(E,(v+6.4)/12.8,1.0,4.1,6.05,"arch")
    for v in (-5.2,-3.2,3.2,5.2):
        s.win(W,(6.4-v)/12.8,1.0,1.05,3.15,"arch"); s.win(W,(6.4-v)/12.8,1.0,4.1,6.05,"arch")
    for u in (-2.4,0.0,2.4):
        s.win(N,(4.1-u)/8.2,1.0,1.05,3.15,"arch"); s.win(N,(4.1-u)/8.2,1.0,4.1,6.05,"arch")
        s.win(S,(u+4.1)/8.2,1.0,1.05,3.15,"arch"); s.win(S,(u+4.1)/8.2,1.0,4.1,6.05,"arch")
    for v in (-2.45,0.0,2.45): s.column(6.85,v,0.55,3.15,r=0.18)   # square porch columns
    for v in (-2.05,2.05): s.column(-5.75,v,0.55,3.05,r=0.18)
    for v in (-4.4,0.0,4.4): s.dormer(3.95,v,"E",6.75,w=1.35,h=2.2,depth=1.6)  # tall gabled dormers
    for v in (-4.4,0.0,4.4): s.dormer(-3.95,v,"W",6.75,w=1.35,h=2.2,depth=1.6)
    for u in (-2.0,2.0): s.dormer(u,6.25,"N",6.75,w=1.35,h=2.2,depth=1.6)
    for u in (-2.0,2.0): s.dormer(u,-6.25,"S",6.75,w=1.35,h=2.2,depth=1.6)
def refinement(s):
    s.band(-4.1,4.1,-6.4,6.4,0,0.7,mat="trim",off=0.09)   # dressed stone foundation
    s.band(-4.1,4.1,-6.4,6.4,0.92,1.05,mat="trim",off=0.07)  # pale sills
    s.band(-4.1,4.1,-6.4,6.4,3.25,3.45,mat="trim",off=0.09)  # bracketed hoodmolds, ground
    s.band(-4.1,4.1,-6.4,6.4,3.97,4.1,mat="trim",off=0.07)
    s.band(-4.1,4.1,-6.4,6.4,6.12,EAVE,mat="trim",off=0.18)  # bracketed eave cornice
    s.brackets(((4.1,-6.4),(4.1,6.4)),6.12,n=11); s.brackets(((-4.1,6.4),(-4.1,-6.4)),6.12,n=11)
    for p,q,n in (((-2.1,-4.6),(2.1,-4.6),9),((2.1,4.6),(-2.1,4.6),9),
                  ((2.1,-4.6),(2.1,4.6),13),((-2.1,4.6),(-2.1,-4.6),13)):
        s.rail((p,q),9.45,9.95,n=n)                       # widow's walk iron cresting
    for u,v in ((-2.1,-4.6),(2.1,-4.6),(2.1,4.6),(-2.1,4.6)):
        s.cone(u,v,0.14,9.45,10.05,seg=8)                 # cresting finials
    s.chimney(0,-4.6,8.6,10.9,w=0.9,mat="wall")           # two corbelled chimneys
    s.chimney(0,4.6,8.6,10.9,w=0.9,mat="wall")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 6.5 m, total 9.8 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))

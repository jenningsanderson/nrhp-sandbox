#!/usr/bin/env python3
"""First Methodist Church, 302 S. Carroll St., Rock Rapids (78001244).
1895-6, Joseph Schwartz; Romanesque Revival, blue-gray granite random ashlar trimmed with red granite, 68x80 ft, main ridge E-W with smaller gable pavilions N and S, overflow section south under low truncated hip, two-stage square NW tower (base = narthex entrance) with high-pitched shingled spire, shingled gable ends; round-arch triptych windows N and W each under oculus, narrow tower rectangles, round-arch tower entrance and louvred bellchamber openings, alternating red/gray voussoirs, red granite imposts/window heads/narrow tower course/high water table. 1966 south addition: granite-ashlar lobby + square brick education wing under very low mansard, paired very tall round-arch windows. Photos: NW tower/spire + gable triptych/oculus; south addition mansard + brick wing. Match: Index candidate 2e52de3c accepted for identity (point-in-footprint, score 90, 529 m2, 19.2x43.4 m) but footprin
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '2e52de3c-35b2-4ec9-9734-f2614c39f1e7', 'version': 4, 'outline': [[-96.172293, 43.429332], [-96.172296, 43.429195], [-96.172114, 43.429193], [-96.172109, 43.429365], [-96.172184, 43.429366], [-96.172183, 43.429401], [-96.172236, 43.429402], [-96.172231, 43.429585], [-96.172339, 43.429586], [-96.172346, 43.429332], [-96.172293, 43.429332]]},
]
import math, sys
from pathlib import Path
REF="78001244"; NAME="First Methodist Church"; GERS="2e52de3c-35b2-4ec9-9734-f2614c39f1e7"
ANG=0; EAVE=7.2; TOTAL=25.8
WALL=[0.42, 0.45, 0.5, 1]; ROOF=[0.35, 0.24, 0.2, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE="ashlar"  # stage5: ROOF reddish-brown brick-addition tone (4-material palette)
ANCHOR=(-96.17223855,43.42937173)
WKB="0103000000010000000b0000001a1538d9060b58c02a90d959f4b64540d34ecde5060b58c0a94d9cdcefb64540c24b70ea030b58c00856d5cbefb645403a9677d5030b58c00586ac6ef5b645403f390a10050b58c0d6011077f5b64540577bd80b050b58c052efa99cf6b6454068cc24ea050b58c0236b0da5f6b64540df162cd5050b58c014ed2aa4fcb64540d234289a070b58c0e4688eacfcb645402c6684b7070b58c02a90d959f4b645401a1538d9060b58c02a90d959f4b64540"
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
    s.walls(-8.7,4.4,-4.4,23.7,0,EAVE)                      # historic granite mass (north/west lobe)
    s.roof_gable(-8.7,4.4,-4.4,23.7,EAVE,11.8,axis="v",over=0.4)
    s.walls(-8.7,-3.4,18.2,23.7,0,16.5)                     # two-stage NW tower
    s.pyramid(-6.05,21.0,2.95,3.05,16.5,25.0)               # high-pitched spire
    s.cyl(-6.05,21.0,0.12,25.0,TOTAL,mat="trim",seg=8)      # stage5: finial
    for u,v in ((-6.05,23.55),(-6.05,18.45),(-8.55,21.0),(-3.55,21.0)):  # spire dormer blocks
        s.box(u-0.35,u+0.35,v-0.3,v+0.3,17.2,18.6,"trim")
    s.walls(-4.6,1.0,-19.8,-0.6,0,5.2,mat="wall")           # 1966 granite-ashlar lobby (west part)
    s.walls(1.0,10.5,-19.8,-0.6,0,5.2,mat="roof")           # stage5: square brick education wing (brick tone, not grey granite)
    s.roof_hip(-4.6,10.5,-19.8,-0.6,5.2,6.3,1.4,over=0.35)  # stage5: steep low mansard
    s.box(-3.4,9.3,-18.6,-1.8,6.3,6.5,"roof")               # mansard flat cap
    s.box(-9.6,-8.7,19.6,22.4,0,0.8,"trim")
def openings(s):
    W=((-8.7,23.7),(-8.7,-4.4)); N=((-3.4,23.7),(4.4,23.7))
    s.win(((-8.7,23.7),(-8.7,18.2)),0.5,1.7,0.8,3.8,"arch")  # round-arch tower entrance (west)
    s.steps(((-9.6,22.4),(-9.6,19.6)),0.5,w=2.6,top=0.8,n=4)
    for v in (1.5,7.5,13.5):                                # west triptych groups + oculus
        for dv in (-1.5,0,1.5):
            s.win(W,(23.7-(v+dv))/28.1,1.05,2.2,6.4,"arch")
    for u in (-1.5,0.15,1.8):                               # stage5: north triptych (3 lights) + oculus
        s.win(N,(u+3.4)/7.8,1.05,2.2,6.2,"arch")
    s.win(N,0.5,1.4,7.5,9.1,"disc")
    E=((4.4,-4.4),(4.4,23.7))
    for v in (1.5,7.5,13.5):                                # stage5: east nave triptych groups (visible elevation, regular)
        for dv in (-1.5,0,1.5):
            s.win(E,(v+dv+4.4)/28.1,1.05,2.2,6.2,"arch")
    s.win(E,(7.5+4.4)/28.1,1.3,6.35,7.15,"disc")            # east oculus above centre group
    TW=((-8.7,23.7),(-8.7,18.2)); TN=((-8.7,23.7),(-3.4,23.7))
    TE=((-3.4,18.2),(-3.4,23.7)); TS=((-3.4,18.2),(-8.7,18.2))
    for h0,h1 in ((5.5,8.0),(9.5,12.0)):                    # stage5: narrow tower rectangles, all faces
        for seg in (TW,TN,TE,TS): s.win(seg,0.5,0.85,h0,h1)
    for t in (0.32,0.68):                                   # stage5: louvred bellchamber arches, all faces
        for seg in (TW,TN,TE,TS): s.win(seg,t,1.05,14.2,16.1,"arch")
    for u in (-2.0,1.5,5.0,8.5):                            # addition paired tall arched windows
        t=(u+4.6)/15.1; s.win(((-4.6,-19.8),(10.5,-19.8)),t,1.35,1.0,4.6,"arch")
    for v in (-16.0,-11.0,-6.0):
        s.win(((10.5,-19.8),(10.5,-0.6)),(v+19.8)/19.2,1.35,1.0,4.6,"arch")
def refinement(s):
    s.band(-8.7,4.4,-4.4,23.7,0,1.15,mat="trim",off=0.11)   # high water table
    s.band(-8.7,-3.4,18.2,23.7,8.35,8.75,mat="trim",off=0.16)    # stage5: tower stage break
    s.band(-8.7,-3.4,18.2,23.7,13.55,13.95,mat="trim",off=0.16)  # red granite tower course (pale trim in palette)
    for u,v in ((-8.7,23.7),(-3.4,23.7),(-8.7,18.2),(-3.4,18.2)):  # tower corner pilasters
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,16.5,"trim")
    s.band(-8.7,-3.4,18.2,23.7,16.1,16.5,mat="trim",off=0.15)
    s.band(-4.6,10.5,-19.8,-0.6,4.85,5.2,mat="trim",off=0.1)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Blue-gray granite ashlar, red/pale trim, dark shingled roofs/spire; brick addition. Nave eave 7.2 m, ridge 11.8 m, tower 16.5 m, spire 25.0 m + finial 25.8 m; brick addition 5.2 m under low mansard 6.5 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: east+north triptych/oculus, tower stages/windows/bell arches all faces, spire dormers/finial, brick-toned addition under low mansard. Still held: merged historic+1966 outline, split estimated; pending independent re-judge.","footprintProblem":"too-big"}))

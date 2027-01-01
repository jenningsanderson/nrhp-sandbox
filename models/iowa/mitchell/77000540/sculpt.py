#!/usr/bin/env python3
"""Severson, Nels, Barn, N of Carpenter Carpenter (77000540).
Evidence: 1867 two-story irregularly-cut local limestone barn 30x32 ft, 18-inch walls in lime mortar, gable roof (wood shingles replaced by cedar shakes), projecting rafter ends, hewn-timber lintels over door/larger openings, rectangular tie-rod plates at irregular heights below eaves; west double-door animal entrance with hay-loft opening above, long sides with small almost-square wood-framed ventilation openings, east door and two very small openings, south loft opening and several small square openings. Photo viewed (gable end + long side).
Match: index GERS 78ef24d2-ad12-45aa-aa66-caa104171d9d v4, score 27.5, dist 12.5 m, 97.0 m2, Overture 2026-12-16.0. footprintProblem: unsure-match.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '78ef24d2-ad12-45aa-aa66-caa104171d9d', 'version': 4, 'outline': [[-93.0109034, 43.4224835], [-93.0110333, 43.4224937], [-93.0110455, 43.4224116], [-93.0109156, 43.4224014], [-93.0109034, 43.4224835]]},
]
import math, sys
from pathlib import Path
REF="77000540"; NAME="Severson, Nels, Barn"; GERS="78ef24d2-ad12-45aa-aa66-caa104171d9d"
ANG=0; EAVE=5.2; TOTAL=8.4
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.18, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-93.01097444999999, 43.42244755)
WKB="01030000000100000005000000939a2ca4b24057c0c0cc77f013b64540afaa03c5b44057c00d22084614b6454026512ff8b44057c0bbb9539511b645400a4158d7b24057c06e64c33f11b64540939a2ca4b24057c0c0cc77f013b64540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
# Stage-5 fix: narrow vertical wall strips + column-sliced proud openings,
# so the centroid-sorted renderer draws openings in depth order instead of
# interleaving fan triangles as bow-tie shards (judge, stage 3).
_orig_wall,_orig_poly=Builder.wall,Builder.poly
def _strip_wall(self,a,b,h,mat="wall",h0=0.0,off=0.0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/0.5))
    for i in range(n):
        aa=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n]
        bb=[a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n]
        _orig_wall(self,aa,bb,h,mat,h0,off*1.8+0.03 if off else off)
def _clip(poly,u0,u1):
    def clip_edge(p,keep,inter):
        out=[]
        for i in range(len(p)):
            cur,prv=p[i],p[i-1]
            if keep(cur):
                if not keep(prv): out.append(inter(prv,cur))
                out.append(cur)
            elif keep(prv): out.append(inter(prv,cur))
        return out
    def inter_at(u):
        return lambda p,q:(u,p[1]+(q[1]-p[1])*(u-p[0])/((q[0]-p[0]) or 1e-9))
    return clip_edge(clip_edge(poly,lambda p:p[0]>=u0,inter_at(u0)),
                     lambda p:p[0]<=u1,inter_at(u1))
def _sliced_poly(self,a,b,t,width,outline,mat,off=0.07):
    n=max(1,math.ceil(width/0.22))
    for i in range(n):
        piece=_clip(list(outline),-0.5+i/n,-0.5+(i+1)/n)
        if len(piece)>=3:
            _orig_poly(self,a,b,t,width,piece,mat,off+0.18)
Builder.wall,Builder.poly=_strip_wall,_sliced_poly
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.15)
    s.B.c=s.T(0,0)

    s.walls(-4.8,4.8,-4.6,4.6,0,EAVE); s.roof_gable(-4.8,4.8,-4.6,4.6,EAVE,TOTAL,axis="u",over=0.55)  # stone barn, ridge E-W, cedar-shake roof

    W=((-4.8,4.6),(-4.8,-4.6)); E=((4.8,-4.6),(4.8,4.6)); S=((-4.8,-4.6),(4.8,-4.6)); N=((4.8,4.6),(-4.8,4.6))
    for v0,v1 in [(-1.3,0.0),(0.0,1.3)]: s.box(-5.02,-4.8,v0,v1,0.15,2.9,mat="accent")  # west timber double door, clean dark leaves
    s.box(-5.08,-4.8,-0.09,0.09,0.15,2.9,mat="trim")
    s.win(W,0.5,1.1,3.7,5.6)  # hay-loft opening
    s.box(4.8,5.0,-1.95,-0.85,0.15,2.6,mat="accent")  # east timber door, clean dark leaf
    for t in [0.68,0.88]: s.win(E,t,0.55,2.2,2.9)
    s.win(S,0.5,1.0,3.8,5.4)  # south loft opening
    for seg,ts in [(S,[0.16,0.34,0.68,0.86]),(N,[0.2,0.45,0.7,0.9])]:
        for t in ts: s.win(seg,t,0.62,2.5,3.25)  # small square ventilation openings
    for t in [0.25,0.75]: s.win(S,t,0.7,1.0,1.8)

    for u in [-2.6,0.0,2.6]:
        s.box(u-0.28,u+0.28,-4.72,-4.58,4.35,4.75,mat="accent"); s.box(u-0.28,u+0.28,4.58,4.72,4.55,4.95,mat="accent")  # tie-rod plates, irregular heights
    s.box(-4.95,-4.78,-1.55,1.55,2.9,3.25,mat="trim"); s.box(4.78,4.95,-2.05,-0.75,2.6,2.92,mat="trim")  # hewn-timber lintels
    s.brackets(((-4.8,-4.85),(4.8,-4.85)),EAVE,n=12); s.brackets(((4.8,4.85),(-4.8,4.85)),EAVE,n=12)  # projecting rafter ends
    s.band(-4.8,4.8,-4.6,4.6,0,0.45,mat="trim",off=0.10)

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "unsure-match"}))

#!/usr/bin/env python3
"""Deering, Nathaniel Cobb and Lucetia Baily, House, 903 State St. Osage (00001678).
Evidence: Late Victorian brick (stucco-covered) house fronting south to State St at Ninth St corner: 1882 two-story south section, roof pitched on all four sides peaking in middle, south portico with replaced square columns, original tall windows, bracket 'knees' below eaves, limestone foundation; 1887 1.5-story north section with enclosed west porch of 12 double-hung windows under gently sloped roof, gable over west entrance with decorative tin insert, east/west gabled dormers; 1994 matching stucco garage north (modelled low, north-west). Photos viewed (southwest view).
Match: index GERS 287852ca-94f5-43f6-a0cc-80b3799a3f9f v4, score 30.8, dist 9.2 m, 48.3 m2, Overture 2026-12-16.0. footprintProblem: too-small.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '287852ca-94f5-43f6-a0cc-80b3799a3f9f', 'version': 4, 'outline': [[-92.8139469, 43.2846871], [-92.81403, 43.2846885], [-92.814032, 43.2846241], [-92.8139488, 43.2846227], [-92.8139469, 43.2846871]]},
]
import math, sys
from pathlib import Path
REF="00001678"; NAME="Deering, Nathaniel Cobb and Lucetia Baily, House"; GERS="287852ca-94f5-43f6-a0cc-80b3799a3f9f"
ANG=0; EAVE=7.4; TOTAL=9.8
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-92.813989425, 43.2846556)
WKB="010300000001000000050000008f0bbdb4173457c0ea0b7ca070a44540a0fd4811193457c00e863aac70a445407079ac19193457c0a49300906ea445409527b5bc173457c0801942846ea445408f0bbdb4173457c0ea0b7ca070a44540"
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

    s.walls(-6.0,6.0,-9.0,0.0,0,EAVE); s.roof_hip(-6.0,6.0,-9.0,0.0,EAVE,TOTAL,3.4,over=0.6)  # 1882 two-story south section, hip all sides
    s.walls(-5.0,5.0,0.0,9.0,0,5.2,sides="NEW"); s.roof_gable(-5.0,5.0,0.0,9.0,5.2,8.3,axis="v",over=0.5)  # 1887 1.5-story north section
    s.walls(-8.2,-5.0,1.0,8.0,0,3.1,sides="NSW"); s.roof_shed_u(-8.2,-5.0,1.0,8.0,3.1,3.9,over=0.3)  # enclosed west porch
    s.box(-1.8,1.8,-11.2,-9.0,0,0.35,mat="trim"); s.box(-1.8,1.8,-11.2,-9.0,3.4,3.75,mat="roof")  # south portico
    s.walls(-7.0,0.0,9.0,14.0,0,3.4,sides="NEW"); s.roof_gable(-7.0,0.0,9.0,14.0,3.4,5.2,axis="u",over=0.35)  # 1994 matching garage, low

    S=((-6.0,-9.0),(6.0,-9.0)); E=((6.0,-9.0),(6.0,0.0)); W=((-6.0,0.0),(-6.0,-9.0))
    s.win(S,0.5,1.3,0.35,3.1,kind="door")
    for seg,ts in [(S,[0.16,0.84]),(E,[0.3,0.7]),(W,[0.3,0.7])]:
        for t in ts: s.win(seg,t,1.0,1.0,3.6); s.win(seg,t,1.0,4.4,6.9)
    NE=((5.0,0.0),(5.0,9.0)); NW=((-5.0,9.0),(-5.0,0.0))
    for t in [0.25,0.55,0.85]: s.win(NE,t,0.95,1.0,3.5)
    for t in [0.08,0.22,0.36,0.50,0.64,0.78,0.92]: s.win(((-8.2,8.0),(-8.2,1.0)),t,0.72,0.85,2.75)  # enclosed porch west sash (7 of 12)
    for t in [0.2,0.5,0.8]: s.win(((-5.0,8.0),(-8.2,8.0)),t,0.72,0.85,2.75)  # porch north sash (3 of 12)
    for t in [0.18,0.82]: s.win(((-8.2,1.0),(-5.0,1.0)),t,0.62,0.85,2.75)  # porch south sash (2 of 12)
    s.win(((-8.2,1.0),(-5.0,1.0)),0.5,1.0,0.3,2.7,kind="door")
    s.band(-8.2,-5.0,1.0,8.0,2.82,3.1,off=0.16)  # porch frieze under gently sloped roof
    for v in [1.0,8.0]: s.box(-8.38,-8.02,v-0.18,v+0.18,0,3.1,mat="trim")  # porch corner posts
    s.dormer(3.4,4.5,"E",5.6,w=1.4,h=1.7,depth=1.6); s.dormer(-3.4,4.5,"W",5.6,w=1.4,h=1.7,depth=1.6)  # gabled dormers E/W
    for u in [-1.5,1.5]: s.box(u-0.17,u+0.17,-11.07,-10.73,0.35,3.4,mat="trim")  # replaced square portico columns
    s.win(((-7.0,9.0),(0.0,9.0)),0.5,3.2,0.2,2.7,kind="door")  # 1994 garage door, south
    s.box(-5.35,-1.65,8.82,9.0,2.72,2.95,mat="trim"); s.box(-3.62,-3.38,8.82,9.0,0.2,2.7,mat="trim")  # garage-door frame/centre stile
    for t in [0.3,0.7]: s.win(((-7.0,14.0),(-7.0,9.0)),t,0.8,1.2,2.5)  # garage west sash
    s.win(((0.0,9.0),(0.0,14.0)),0.5,0.8,1.2,2.5)
    s.win(((-7.0,9.0),(0.0,9.0)),0.5,0.7,3.9,4.6,kind="disc")  # garage gable vent

    s.band(-6.0,6.0,-9.0,0.0,0,0.8,mat="trim",off=0.14); s.band(-5.0,5.0,0.0,9.0,0,0.8,mat="trim",off=0.14)  # limestone foundation
    s.band(-6.0,6.0,-9.0,0.0,6.95,EAVE,off=0.22); s.brackets(((-6.0,-9.0),(6.0,-9.0)),6.95,n=12); s.brackets(((-5.0,0.0),(-5.0,9.0)),4.85,n=8)  # eave knees/brackets
    s.box(-5.9,-5.0,0.6,2.4,5.2,6.6,mat="trim")  # decorative gable/tin insert over west entrance (stylised)
    s.chimney(6.25,-4.5,0,9.2,w=0.9,mat="wall")  # exterior east chimney

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-small"}))

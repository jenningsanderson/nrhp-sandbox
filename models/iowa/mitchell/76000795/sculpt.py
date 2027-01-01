#!/usr/bin/env python3
"""First Lutheran Church, 212 N. Main St. St. Ansgar (76000795).
Evidence: 1868 vernacular Gothic Revival limestone church, cut limestone coursed rubble walls 2 ft thick, original approx. 36x60 ft (nave 36x45, chancel 15x25, 21 ft ceiling), 92 ft steeple at east end with 1868 bell, lancet side windows in recessed panels, Gothic-arch cornice motif repeated on spire; 1941 stone narthex 14x28 ft at east end; small pre-1875 one-story frame addition at back (west) with wide vertical white siding, brick foundation, gable roof. Photo viewed (east front, tall spire).
Match: index GERS c4c40b86-560c-415f-a33f-8c248653f3b8 v4, score 39.7, dist 0.3 m, 329.3 m2, Overture 2026-12-16.0. footprintProblem: too-big.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c4c40b86-560c-415f-a33f-8c248653f3b8', 'version': 4, 'outline': [[-92.9255825, 43.3800445], [-92.9255841, 43.3801361], [-92.9259837, 43.3801324], [-92.9259821, 43.3800408], [-92.9255825, 43.3800445]]},
]
import math, sys
from pathlib import Path
REF="76000795"; NAME="First Lutheran Church"; GERS="c4c40b86-560c-415f-a33f-8c248653f3b8"
ANG=0; EAVE=6.4; TOTAL=28.0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.26, 0.26, 0.27, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-92.9257831, 43.38008845)
WKB="01030000000100000005000000ffcf61be3c3b57c02843554ca5b04540a5cc17c53c3b57c0b6c3ba4ca8b0454043082351433b57c03313b12da8b045409c0b6d4a433b57c0a6924b2da5b04540ffcf61be3c3b57c02843554ca5b04540"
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

    s.walls(-11.0,7.0,-5.3,5.3,0,EAVE); s.roof_gable(-11.0,7.0,-5.3,5.3,EAVE,10.6,axis="u",over=0.45)  # nave/chancel 36 ft wide
    s.walls(7.0,11.5,-4.3,4.3,0,5.0,sides="NES"); s.roof_gable(7.0,11.5,-4.3,4.3,5.0,8.2,axis="u",over=0.4)  # 1941 stone narthex, east
    s.walls(-15.0,-11.0,-3.0,3.0,0,3.2,sides="NSW"); s.roof_gable(-15.0,-11.0,-3.0,3.0,3.2,4.8,axis="u",over=0.3)  # frame back addition
    s.walls(4.8,7.8,-1.6,1.6,6.4,15.0); s.pyramid(6.3,0.0,1.9,1.9,15.0,27.2)  # east steeple tower + spire (92 ft total)

    S=((-11.0,-5.3),(7.0,-5.3)); N=((7.0,5.3),(-11.0,5.3))
    for seg in (S,N):
        for t in [0.16,0.38,0.60,0.82]: s.win(seg,t,1.15,1.5,5.4,kind="gothic")  # lancets in recessed panels
    E=((11.5,-4.3),(11.5,4.3)); s.win(E,0.5,2.2,0.25,3.4,kind="door")
    for t in [0.16,0.84]: s.win(E,t,1.0,1.4,4.2,kind="gothic")
    s.win(E,0.5,0.9,5.6,7.2,kind="gothic")
    for seg in [((4.8,-1.6),(7.8,-1.6)),((7.8,-1.6),(7.8,1.6)),((7.8,1.6),(4.8,1.6))]:
        s.win(seg,0.5,1.0,11.2,14.2,kind="gothic")  # belfry lancets
    s.win(((-15.0,-3.0),(-11.0,-3.0)),0.5,0.9,1.0,2.6); s.win(((-15.0,3.0),(-15.0,-3.0)),0.5,0.9,0.3,2.4,kind="door")

    s.band(-11.0,7.0,-5.3,5.3,5.9,EAVE,off=0.20); s.brackets(((-11.0,-5.3),(7.0,-5.3)),5.9,n=14); s.brackets(((7.0,5.3),(-11.0,5.3)),5.9,n=14)  # Gothic cornice motif (stylised)
    s.band(4.8,7.8,-1.6,1.6,14.55,15.0,off=0.18); s.band(-11.0,7.0,-5.3,5.3,0,0.7,mat="trim",off=0.12)
    for v in [-5.3,5.3]:  # recessed lancet panels: proud stone surrounds, regular rhythm
        for u in [-8.12,-4.16,-0.2,3.76]:
            s.box(u-0.78,u+0.78,v-0.16 if v<0 else v,v+0.16 if v>0 else v,1.25,5.65,mat="trim")
    s.brackets(((4.8,-1.75),(7.8,-1.75)),15.0,n=6); s.brackets(((7.8,1.75),(4.8,1.75)),15.0,n=6)  # Gothic cornice motif at spire base
    s.box(11.5,11.72,-1.45,1.45,3.45,3.85,mat="trim")  # narthex entrance lintel
    s.box(-15.05,-10.95,-3.05,3.05,0,0.55,mat="accent")  # brick foundation, frame addition
    s.box(6.18,6.42,-0.12,0.12,27.2,TOTAL,mat="accent"); s.box(5.95,6.65,-0.12,0.12,27.55,27.8,mat="accent")  # spire cross

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-big"}))

#!/usr/bin/env python3
"""Saint Ansgar Public School, 202 South Washington St. St. Ansgar (100004976).
Evidence: NPS Text/Photos PDFs not digitized at pdfhost (placeholder image returned 2026-12-31); substitute evidence labelled: South Square/CST history quoting nomination summary - 1929 Modern School by Oren R. Thomas, modified L-shaped plan, gymnasium/auditorium, focal facade with Colonial Revival details, decorative brickwork, stone trim, name blocks, cornerstone, pilasters, fenestration pattern, brick structure. Massing follows the L-shaped Overture outline (north block + south wing + east entrance projection); facade placed east to Washington St. Window rhythm/pilaster spacing are inferred from type, not nomination photos.
Match: index GERS ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c v4, score 90.0, dist 0.0 m, 1437.9 m2, Overture 2026-12-16.0. footprintProblem: none.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c', 'version': 4, 'outline': [[-92.923182, 43.3773948], [-92.9236082, 43.3773933], [-92.9236068, 43.3771849], [-92.9234203, 43.3771856], [-92.9234189, 43.3769845], [-92.9234531, 43.3769844], [-92.9234526, 43.3769039], [-92.9231716, 43.3769049], [-92.923172, 43.3769632], [-92.923196, 43.3769631], [-92.9231977, 43.3771913], [-92.9231845, 43.3771913], [-92.9231848, 43.377243], [-92.9231348, 43.3772431], [-92.9231354, 43.3773393], [-92.9231817, 43.3773391], [-92.923182, 43.3773948]]},
]
import math, sys
from pathlib import Path
REF="100004976"; NAME="Saint Ansgar Public School"; GERS="ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c"
ANG=0; EAVE=8.4; TOTAL=9.8
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-92.923293775, 43.37715060625)
WKB="010300000001000000110000006090f469153b57c019d709794eb04540515491651c3b57c0619d746c4eb045403f17b25f1c3b57c0c405459847b045409a3d7551193b57c0d542249e47b045408800964b193b57c0a94c310741b04540f3f807db193b57c0148d5a0641b04540ff19efd8193b57c0101e12633eb0454025a6553e153b57c0e099756b3eb045404e250340153b57c0d3e5835440b0454013f3aca4153b57c03e26ad5340b04540844fceab153b57c0f9eaf4cd47b0454025eb7074153b57c0f9eaf4cd47b04540840ab375153b57c08dd2a57f49b045402bf3fba3143b57c022927c8049b04540ea3180a6143b57c06e7f78a74cb045400171b268153b57c04400cba54cb045406090f469153b57c019d709794eb04540"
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

    s.walls(-25.0,9.0,4.0,27.0,0,EAVE); s.box(-25.3,9.3,3.7,27.3,EAVE,8.85,mat="roof")  # north classroom block, flat parapet roof
    s.walls(-13.0,8.0,-27.0,4.0,0,EAVE,sides="SEW"); s.box(-13.3,8.3,-27.3,4.3,EAVE,8.85,mat="roof")  # south wing incl. gym/auditorium volume
    s.walls(8.0,12.9,10.0,21.0,0,9.2,sides="NES"); s.box(7.8,13.1,9.8,21.2,9.2,TOTAL,mat="roof")  # focal east entrance projection
    s.walls(-13.0,-10.0,-27.0,-18.0,0,5.0,sides="SW"); s.box(-13.2,-9.8,-27.2,-17.8,5.0,5.35,mat="roof")  # low south-west appendage in outline

    E=((12.9,10.0),(12.9,21.0)); s.win(E,0.5,2.6,0.3,3.6,kind="door"); s.win(E,0.5,2.2,4.6,7.6,kind="arch")
    for t in [0.16,0.84]: s.win(E,t,1.3,1.4,3.8); s.win(E,t,1.3,5.0,7.8)
    NE=((9.0,4.0),(9.0,10.0)); SE=((8.0,-27.0),(8.0,4.0)); N=((-25.0,27.0),(9.0,27.0)); S=((8.0,-27.0),(-13.0,-27.0))
    for seg,ts in [(NE,[0.5]),(SE,[0.14,0.32,0.50,0.68,0.86]),(N,[0.12,0.30,0.48,0.66,0.84]),(S,[0.25,0.55,0.85])]:
        for t in ts: s.win(seg,t,1.7,1.5,3.9); s.win(seg,t,1.7,5.1,7.9)  # grouped classroom sash, two floors
    s.steps(E,0.5,w=3.4,top=0.55,n=3)

    s.band(-25.0,9.0,4.0,27.0,7.95,EAVE,off=0.18); s.band(-13.0,8.0,-27.0,4.0,7.95,EAVE,off=0.18)  # stone-trim cornice/parapet band
    s.band(-25.0,9.0,4.0,27.0,4.35,4.65,off=0.10); s.band(-13.0,8.0,-27.0,4.0,4.35,4.65,off=0.10)  # stone belt course
    s.band(-25.0,9.0,4.0,27.0,0,0.9,mat="trim",off=0.12); s.band(-13.0,8.0,-27.0,4.0,0,0.9,mat="trim",off=0.12)
    for v in [11.2,13.4,17.6,19.8]:  # facade pilasters, proud with capitals/bases
        s.box(12.72,13.14,v-0.38,v+0.38,0.4,9.2,mat="trim")
        s.box(12.68,13.2,v-0.48,v+0.48,8.55,9.2,mat="trim"); s.box(12.68,13.2,v-0.48,v+0.48,0.4,1.05,mat="trim")
    s.box(12.78,13.22,13.95,17.05,8.1,9.0,mat="trim")  # name block over entrance, proud
    s.box(12.78,13.18,10.05,10.95,0,1.0,mat="trim")  # cornerstone, proud
    s.band(-25.0,9.0,4.0,27.0,8.35,EAVE,off=0.24); s.band(-13.0,8.0,-27.0,4.0,8.35,EAVE,off=0.24)  # parapet cap
    for seg,ts in [(SE,[0.14,0.32,0.50,0.68,0.86]),(N,[0.12,0.30,0.48,0.66,0.84])]:
        for t in ts: s.win(seg,t,1.9,3.95,4.18)  # stone lintels over classroom sash (inferred, substitute evidence)

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="substitute evidence; NPS nomination not digitized")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "none"}))

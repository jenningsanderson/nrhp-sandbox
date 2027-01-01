#!/usr/bin/env python3
"""Our Savior's Lutheran Church, 833 Ash St. Osage (100007944).
Evidence: NPS Text/Photos PDFs not digitized at pdfhost (placeholder image returned 2026-12-31); substitute evidence labelled: Mitchell County history - present limestone church on Ash St, groundbreaking 1951, first service 1955, builder/stonecutter E.B. Christoffersen, large walnut cross in front, matching-limestone bell tower erected 1984. Sanctuary modelled as steep-gabled limestone nave with south entrance projection and front cross, bell tower at southeast of nave, lower parish/education wings and the large east addition inside the merged outline. Fenestration inferred, not from nomination photos.
Match: index GERS ce8b946a-71f6-415f-9c24-aff8ba352952 v4, score 120.0, dist 0.0 m, 1974.7 m2, Overture 2026-12-16.0. footprintProblem: too-big.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ce8b946a-71f6-415f-9c24-aff8ba352952', 'version': 4, 'outline': [[-92.8081359, 43.2884399], [-92.8081206, 43.2882694], [-92.8079203, 43.2882789], [-92.807944, 43.2885424], [-92.8079748, 43.2885409], [-92.8079912, 43.2887236], [-92.8081541, 43.2887159], [-92.8081511, 43.2886826], [-92.8081774, 43.2886474], [-92.8081496, 43.2886364], [-92.8081414, 43.2885447], [-92.8082509, 43.2885395], [-92.8082577, 43.2886151], [-92.8082445, 43.2886328], [-92.8083143, 43.2886604], [-92.8087641, 43.2886389], [-92.808771, 43.2887158], [-92.8088658, 43.2887113], [-92.8088459, 43.2884904], [-92.8087825, 43.2884654], [-92.8088541, 43.288462], [-92.8088476, 43.28839], [-92.8087728, 43.2883936], [-92.8087793, 43.2884655], [-92.8086017, 43.288474], [-92.8086038, 43.2884973], [-92.8085478, 43.2885], [-92.8085449, 43.2884678], [-92.808446, 43.2884725], [-92.8084426, 43.2884347], [-92.8082327, 43.2884447], [-92.8081552, 43.2884141], [-92.8081359, 43.2884399]]},
]
import math, sys
from pathlib import Path
REF="100007944"; NAME="Our Savior's Lutheran Church"; GERS="ce8b946a-71f6-415f-9c24-aff8ba352952"
ANG=0; EAVE=7.0; TOTAL=17.5
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-92.80839955, 43.288528371875)
WKB="010300000001000000210000004e4ea37fb83357c046ae4099eba44540540e773fb83357c001b8fe02e6a44540929158f7b43357c03dd0af52e6a44540f73fc05ab53357c032c115f5eea445407f7fefdbb53357c07a8780e8eea445402cddb820b63357c0acca19e5f4a445403668f9cbb83357c0e82a82a4f4a445407e2e64bfb83357c04ef62a8df3a445407297b32db93357c0a889e365f2a44540a19119b9b83357c0b4379d09f2a44540cbe2b496b83357c092f76008efa445409b9dfb61ba3357c0560dc2dceea445405f0f817eba3357c0ded0ef56f1a4454000ab2347ba3357c0c6466aebf1a44540e8d8e66bbb3357c03cd3f0d2f2a4454073eb7fcac23357c03ded951ef2a4454001bd70e7c23357c0536baba3f4a4454096760f75c43357c02abeeb7df4a445403c009821c43357c0e09ae040eda44540f0c4ac17c33357c08783296feca4454013affc43c43357c0c311a452eca44540ae5cb928c43357c0293fa9f6e9a445403d79fdeec23357c01730dc14eaa44540a2cb400ac33357c01c430070eca445405c3f5821c03357c087df4db7eca44540f71a272ac03357c0fe3dc27aeda445402d90453fbf3357c0b0726891eda445403fb61b33bf3357c07b794b83eca4454040a54a94bd3357c0cea5b8aaeca445405eec0786bd3357c00bc4a16deba44540b383a515ba3357c02e9a84c1eba44540e98596d0b83357c0469ad3c0eaa445404e4ea37fb83357c046ae4099eba44540"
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

    s.walls(-34.0,-10.0,-6.0,12.0,0,EAVE); s.roof_gable(-34.0,-10.0,-6.0,12.0,EAVE,11.5,axis="u",over=0.5)  # limestone sanctuary nave
    s.walls(-27.0,-17.0,-10.0,-6.0,0,5.2,sides="SEW"); s.roof_gable(-27.0,-17.0,-10.0,-6.0,5.2,7.8,axis="v",over=0.4)  # south entrance projection
    s.walls(-37.0,-8.0,12.0,20.0,0,4.6,sides="NEW"); s.box(-37.3,-7.7,11.7,20.3,4.6,4.95,mat="roof")  # north parish wing
    s.walls(-10.0,12.0,-6.0,12.0,0,4.6,sides="NS"); s.box(-10.2,12.2,-6.2,12.2,4.6,4.95,mat="roof")  # connector/education wing
    s.walls(12.0,37.0,-27.0,20.0,0,4.3); s.box(11.7,37.3,-27.3,20.3,4.3,4.65,mat="roof")  # east addition lowered so sanctuary dominates (merged outline)
    s.walls(-12.5,-7.5,-11.0,-6.0,0,14.0); s.pyramid(-10.0,-8.5,2.9,2.9,14.0,16.6)  # 1984 matching-limestone bell tower + cap

    S=((-34.0,-6.0),(-27.0,-6.0)); S2=((-17.0,-6.0),(-10.0,-6.0)); N=((-34.0,12.0),(-10.0,12.0))
    for seg in (S,S2):
        for t in [0.3,0.7]: s.win(seg,t,1.1,1.6,5.6,kind="gothic")
    for t in [0.16,0.38,0.60,0.82]: s.win(N,t,1.2,1.6,5.6,kind="gothic")
    s.win(((-27.0,-10.0),(-17.0,-10.0)),0.5,2.4,0.3,3.4,kind="door"); s.win(((-27.0,-10.0),(-17.0,-10.0)),0.5,1.6,4.0,6.4,kind="gothic")
    for seg,ts in [(((12.0,-27.0),(37.0,-27.0)),[0.15,0.35,0.55,0.75,0.92]),(((37.0,-27.0),(37.0,20.0)),[0.2,0.45,0.7,0.9]),(((-37.0,20.0),(-8.0,20.0)),[0.2,0.45,0.7,0.9])]:
        for t in ts: s.win(seg,t,1.35,1.25,3.15)  # addition sash, smaller than sanctuary lancets
    s.win(((-12.5,-11.0),(-7.5,-11.0)),0.5,1.9,10.6,13.6,kind="gothic"); s.win(((-7.5,-11.0),(-7.5,-6.0)),0.5,1.9,10.6,13.6,kind="gothic")  # belfry openings, enlarged
    s.win(((-12.5,-6.0),(-12.5,-11.0)),0.5,1.9,10.6,13.6,kind="gothic")

    s.box(-22.35,-21.65,-12.2,-11.8,0,6.2,mat="accent"); s.box(-23.3,-20.7,-12.2,-11.8,4.3,4.95,mat="accent")  # large front cross (walnut, dark)
    s.box(-10.18,-9.82,-8.68,-8.32,16.6,TOTAL,mat="accent"); s.box(-10.55,-9.45,-8.68,-8.32,17.05,17.35,mat="accent")  # tower cross
    s.band(-34.0,-10.0,-6.0,12.0,6.55,EAVE,off=0.18); s.band(-12.5,-7.5,-11.0,-6.0,13.55,14.0,off=0.16)  # stone cornice bands
    s.band(12.0,37.0,-27.0,20.0,3.95,4.3,off=0.14)
    for u in [-31.5,-27.0,-17.0,-12.5]: s.box(u-0.32,u+0.32,-6.55,-6.0,0,6.2,mat="wall")  # sanctuary south buttresses between lancets
    for u in [-12.5,-7.5]: s.box(u-0.3,u+0.3,-11.45,-10.95,0,14.0,mat="trim")  # bell-tower corner pilasters, matching-limestone read
    s.band(-12.5,-7.5,-11.0,-6.0,10.15,10.6,off=0.2)  # belfry sill band

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="substitute evidence; NPS nomination not digitized")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-big"}))

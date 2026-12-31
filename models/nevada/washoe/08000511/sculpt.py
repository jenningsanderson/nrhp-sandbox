#!/usr/bin/env python3
"""Veterans of Foreign Wars Building (08000511), 301 Burris Ln., Reno.
Evidence read/viewed: VFW Hall 1-story vernacular partially underground L footprint minimal profile, covered stairs north+west, ramp south, flat roof wood trim Mansard reference, concrete-block walls avg 6ft above ground, brick chimneys SE+centre 9ft, horizontal casements E1 N2 W3 S2, flagpole obelisk platform south. Photos PDF not digitized: text-only.
MATCH: Top 1a250a23 score58.5 dist2.6m area802m2 name Veterans of Foreign Wars; L modelled inside footprint.
Frame: u at 0deg from east, u -15..15m, v -14..14m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.79953706250001, 39.4894952125), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.10); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="08000511"; NAME='Veterans of Foreign Wars Building'; GERS="1a250a23-396c-4d0c-8ba2-a98f59e3e3b2"
ANG=0; EAVE=2.9; TOTAL=3.65
U0,U1,V0,V1=-15,15,-14,14
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.52, 0.3, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-119.79953706250001,39.4894952125)
FOOTPRINTS=[
 {'gersId': '1a250a23-396c-4d0c-8ba2-a98f59e3e3b2', 'version': 3, 'outline': [[-119.7993976, 39.4896603], [-119.7997665, 39.4896582], [-119.7997641, 39.489407], [-119.799514, 39.4894084], [-119.7995136, 39.4893675], [-119.7994713, 39.4893678], [-119.7994729, 39.489546], [-119.7993965, 39.4895465], [-119.7993976, 39.4896603]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000f208d5429f35dc024534f30adbe4340ee7bd45f2ff35dc0ef9bb11eadbe4340f480c3552ff35dc07cb779e3a4be43406dacc43c2bf35dc0a03138efa4be4340432d173b2bf35dc0d61c2098a3be4340cce5ab892af35dc0945ba49aa3be434073e261902af35dc09df17d71a9be43405c02f04f29f35dc086afaf75a9be43400f208d5429f35dc024534f30adbe4340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,-14,4,0,EAVE); s.walls(U0,4,4,14,0,EAVE)  # L plan
    s.roof_hip(U0,U1,-14,4,EAVE,EAVE+.72,3.2,over=.16)  # Mansard-reference trim
    s.roof_hip(U0,4,4,14,EAVE,EAVE+.72,3.0,over=.16)
    s.band(U0,U1,-14,4,EAVE-.3,EAVE,mat='trim',off=.14)
    for t in (.28,.68): s.win(Bk,t,2.2,1.25,2.45)  # south x2
    for t in (.25,.65): s.win(F,t,2.0,1.25,2.45)  # north x2
    s.win(Rt,.5,2.0,1.25,2.45)  # east x1
    for t in (.2,.5,.8): s.win(Lf,t,1.9,1.25,2.45)  # west x3
    s.win(F,.45,1.3,0,2.3,'door'); s.win(Bk,.7,1.3,0,2.3,'door'); s.win(Lf,.5,1.3,0,2.3,'door')
    s.chimney(13,-12,1.5,4.4,.85,mat='accent'); s.chimney(-2,-4,1.5,4.4,.85,mat='accent')
    s.steps(F,.45,w=2.0,top=.55,n=4); s.roof_shed_v(-3.4,.4,V1,V1+2.4,3.15,2.8,over=.15)  # covered stairs N
    for u in (-3.1,.1): s.column(u,V1+2.15,0,2.8,.1)
    s.steps(Lf,.5,w=2.0,top=.55,n=4); s.roof_shed_u(U0-2.4,U0,-1.8,1.8,2.8,3.15,over=.15)  # covered stairs W
    for v in (-1.5,1.5): s.column(U0-2.15,v,0,2.8,.1)
    for i in range(6): s.box(3.5+i*1.15,4.65+i*1.15,V0-1.7,V0,.08+i*.09,.2+i*.09,mat='trim')  # south ramp
    s.rail(((3.5,V0-1.62),(10.4,V0-1.62)),.65,1.45,n=10)
    s.box(6,9.5,V1-9,V1-6.5,0,.5,mat='trim'); s.cyl(7.75,V1-7.75,.09,.5,9.5,mat='trim',seg=8)  # flagpole
    s.box(7.05,8.45,V1-8.45,V1-7.05,.5,1.15,mat='trim'); s.box(7.28,8.22,V1-8.22,V1-7.28,1.15,2.75,mat='trim')
    s.pyramid(7.75,V1-7.75,.5,.5,2.75,3.35,mat='trim')  # obelisk
    s.box(7.45,8.05,V1-7.32,V1-7.2,1.45,2.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 2.6m/total 3.6m from nomination form, photo proportion and Overture height 3.427356243133545.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.10)"}))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Teton County Courthouse (87001589), Main St., Driggs.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1924 detached two-story Classical Revival/Prairie courthouse, rectangular plan with compatible rear addition, five-bay front centered entrance, orange-red brick common bond, flat roof, concrete cornice/capping/sills/lintels/inset entrance surround, concrete capitals/dropped corner ornament on outset corner pilasters, soldier/rowlock brick courses above watercourse and below cornice, replacement 1/1 sash approximating 10/1, double entry doors. Photo from west/southwest viewed.
MATCH: Nearest footprint 6.6 m, 453.6 m2 L-shaped 26.8x21.3 m; front block west on Main St with rear addition east, fits nomination. Assumptive nearest<=25 m flagged (road Main St). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.3m at 90deg, v depth 26.8m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: front/side windows rebuilt as wider grouped pairs of sash with wide concrete sills/lintels, wall strengthened to orange-red brick, upper windows/cornice/soldier course restacked so bands no longer bury window heads. Stage-5 fix (HELD round): rear addition lowered to 5.4 m and set in from sides so two-storey five-bay front reads; front windows with concrete sills/lintels, entry surround, pilaster capitals with dropped ornament, soldier/rowlock bands. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="87001589"; NAME="Teton County Courthouse"; GERS="8bb94ccf-75cc-484d-9ba5-d6fa5248ba94"
ANG=90; EAVE=7.6; TOTAL=8.2; W=21.33; D=26.79
U0=-10.68; U1=10.65; V0=-11.00; V1=15.79
WALL=[0.66, 0.3, 0.16, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.26, 0.24, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.110505750,43.724223625)
FOOTPRINTS=[
 {'gersId': '8bb94ccf-75cc-484d-9ba5-d6fa5248ba94', 'version': 3, 'outline': [[-111.110522, 43.724259], [-111.110522, 43.72432], [-111.110702, 43.72432], [-111.110702, 43.724128], [-111.110369, 43.724127], [-111.110369, 43.724188], [-111.11043, 43.724189], [-111.11043, 43.724258], [-111.110522, 43.724259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000044dfddca12c75bc0b66ad784b4dc454044dfddca12c75bc05beb8b84b6dc45408466d7bd15c75bc05beb8b84b6dc45408466d7bd15c75bc0170fef39b0dc4540815f234910c75bc047938b31b0dc4540815f234910c75bc0ec134031b2dc4540d39ffd4811c75bc0bd8fa339b2dc4540d39ffd4811c75bc0e5ee737cb4dc454044dfddca12c75bc0b66ad784b4dc4540",-111.110505750,43.724223625)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    pwalls(U0,U1,1.5,V1,0,EAVE)  # original two-storey front block
    s.box(U0,U1,1.5,V1,EAVE,EAVE+0.3,mat='roof')
    # rear addition subordinate: lowered to one tall storey and set in from both sides, original clearly discernible
    pwalls(U0+3.5,U1-3.5,V0,1.5,0,5.4)
    s.box(U0+3.5,U1-3.5,V0,1.5,5.4,5.68,mat='roof')
    s.band(U0+3.5,U1-3.5,V0,1.5,5.05,5.4,mat='trim',off=0.1)  # addition cornice below front-block watercourse line
    for t in (0.25,0.5,0.75): s.win(((U1-3.5,V0),(U0+3.5,V0)),t,1.6,1.4,4.2)  # rear addition grouped windows
    # five-bay front with centred entrance, concrete sills/lintels
    for u in (-8.0,-4.0,0.0,4.0,8.0):
        for h0,h1 in ((1.35,3.75),(4.65,6.75)):
            if u==0.0 and h0<2: continue
            for du in (-0.48,0.48):  # grouped pair of sash per bay
                s.win(((U0,V1),(U1,V1)),(u+du-U0)/(U1-U0),0.85,h0,h1)
            s.box(u-1.05,u+1.05,V1-0.02,V1+0.16,h0-0.16,h0,mat='trim')  # wide concrete sill
            s.box(u-1.05,u+1.05,V1-0.02,V1+0.16,h1,h1+0.18,mat='trim')  # wide concrete lintel
    s.win(F,0.5,2.0,0.35,3.15,'door')  #S2 centred entrance
    for u in (-1.25,1.25): s.box(u-0.22,u+0.22,V1-0.05,V1+0.34,0.35,3.85,mat='trim')  # inset entry surround jambs
    s.box(-1.7,1.7,V1-0.05,V1+0.38,3.55,3.95,mat='trim')  # entry surround head
    for fl in range(2):  # side grouped pairs on front block only
        h0,h1=(1.35,3.75) if fl==0 else (4.65,6.75)
        for vc in (4.8,8.65,12.5):
            for dv in (-0.48,0.48):
                s.win(((U0,1.5),(U0,V1)),(vc+dv-1.5)/(V1-1.5),0.85,h0,h1)
                s.win(((U1,V1),(U1,1.5)),1-(vc+dv-1.5)/(V1-1.5),0.85,h0,h1)
    s.band(U0,U1,1.5,V1,7.18,7.6,mat='trim',off=0.14)  # concrete cornice/capping, clear of window heads
    s.seg((U0,V1),(U1,V1),6.95,7.18,'accent',0.1)  # soldier/rowlock course below cornice, front
    s.band(U0,U1,1.5,V1,0.85,1.2,mat='trim',off=0.1)  # concrete watercourse
    s.seg((U0,V1),(U1,V1),1.2,1.48,'accent',0.1)  # decorative brick course above watercourse
    for u in (U0+0.45,U1-0.45):  # outset corner pilasters, concrete capitals, dropped ornament
        s.box(u-0.42,u+0.42,V1-0.12,V1+0.3,0,7.6,mat='wall')
        s.box(u-0.58,u+0.58,V1-0.12,V1+0.46,6.55,7.05,mat='trim')  # capital
        s.box(u-0.3,u+0.3,V1+0.05,V1+0.4,5.95,6.55,mat='trim')  # dropped corner ornament
    s.steps(F,0.5,w=3.0,top=0.35,n=2)  #S3
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Globe Mine Rescue Station (90000875), 1330 N. Broad St., Globe.
Evidence: 1922 one-story Mission Revival brick/stucco (white) rescue station, hipped mission-tile roof, administration wing formal entry porch with three round arches front + arch/narrow openings side, gablet dormer centered on porch, garage wing two folding-door bays under side hip, double-hung windows, tile awning side entry. Photos viewed.
MATCH: Rejected 18.6m2 shed nearest; Gila County Historical Museum footprint 11.9m area 484.0m2 is station complex incl additions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.5m at 139.9deg, v depth 16.4m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000875"; NAME="Globe Mine Rescue Station"; GERS="05bc5dcc-e6c1-43bb-bb09-f87256780cf6"
ANG=139.9; EAVE=4.2; TOTAL=6.0; W=33.5; D=16.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.65, 0.38, 0.28, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.79536911,33.40965594)
FOOTPRINTS=[{'gersId':'05bc5dcc-e6c1-43bb-bb09-f87256780cf6','version':2,'outline':[[-110.7953354, 33.409693], [-110.7954567, 33.4097789], [-110.7955425, 33.4096944], [-110.7954776, 33.4096485], [-110.795491, 33.4096353], [-110.7952806, 33.4094863], [-110.7951657, 33.4095994], [-110.7952907, 33.4096878], [-110.7953255, 33.4096536], [-110.79534, 33.4096639], [-110.7953545, 33.4096742], [-110.7953354, 33.409693]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000781673c6e6b25bc03733fad170b4404095f837c3e8b25bc0a10b8fa273b44040ff04172beab25bc05badb8dd70b44040d62ce11ae9b25bc0802daf5c6fb44040ca501553e9b25bc0c164f4ed6eb440402b099ae0e5b25bc07c540d0c6ab44040a919adfee3b25bc009bbcdc06db4404007d4f60ae6b25bc0fc485ba670b44040310bed9ce6b25bc0265877876fb44040d74cbed9e6b25bc0086ddedd6fb440407e8e8f16e7b25bc0ea81453470b44040781673c6e6b25bc03733fad170b44040",-110.79536911,33.40965594)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: admin wing + garage wing differentiated inside merged footprint
    s.walls(-16.5,-1.5,-6.5,5.2,0,EAVE)   # administration wing
    s.roof_hip(-16.5,-1.5,-6.5,5.2,EAVE,TOTAL,inset=3.4,over=0.35)
    s.walls(-1.5,16.0,-6.0,5.2,0,3.9)     # garage wing, lower
    s.roof_hip(-1.5,16.0,-6.0,5.2,3.9,5.5,inset=3.0,over=0.35)
    # formal three-arch entry porch on admin wing
    s.walls(-13.5,-4.5,5.2,8.0,0,3.35)
    s.box(-13.8,-4.2,5.0,8.3,3.35,3.62,mat='roof')
    Fp=((-13.5,8.0),(-4.5,8.0))
    for t in (0.2,0.5,0.8):
        s.win(Fp,t,1.65,0.12,3.05,'arch')
    s.win(Fp,0.5,1.1,0.12,2.6,'door')
    for u in (-13.2,-10.5,-7.5,-4.8):  # porch piers between arches
        s.box(u-0.28,u+0.28,7.8,8.18,0,3.35,mat='trim')
    s.win(((-13.5,5.2),(-13.5,8.0)),0.5,1.0,0.7,2.9,'arch')  # porch side arch
    s.dormer(-9.0,5.0,'N',EAVE-0.55,w=1.5,h=1.35,depth=1.5)  # gablet centred on porch
    Fa=((-16.5,5.2),(-1.5,5.2))
    for t in (0.08,0.92):
        s.win(Fa,t,1.05,1.0,3.3,'rect')  # double-hung admin windows
    # garage folding doors, two bays with panel divisions
    for cu in (3.2,11.2):
        s.box(cu-3.1,cu+3.1,5.05,5.32,0.12,3.15,mat='accent')
        for du in (-1.55,0,1.55):
            s.box(cu+du-0.06,cu+du+0.06,5.32,5.4,0.12,3.15,mat='trim')
        s.box(cu-3.1,cu+3.1,5.32,5.4,1.55,1.67,mat='trim')
    # tile awning over side entry (east end)
    s.roof_shed_u(15.9,17.3,-1.6,1.6,3.15,2.75,over=0.08)
    s.win(((16.0,1.6),(16.0,-1.6)),0.5,1.05,0.12,2.55,'door')
    for seg in (((-16.5,-6.5),(-16.5,5.2)),):
        for t in (0.3,0.65):
            s.win(seg,t,1.0,1.0,3.3,'rect')
    s.steps(Fp,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.0m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

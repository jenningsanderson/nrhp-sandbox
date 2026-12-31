#!/usr/bin/env python3
"""Poison Creek Stage Station (78001089), S of Homedale off Jump Creek Rd., Homedale.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1913 two-story sandstone main house (station complex also barn/root cellars/schoolhouse/coop/outhouse, not modelled), hipped roof, shuttered front windows, stone porch with 1930s timber railing/balcony. Photo from southeast viewed: stone walls, wide eaves, front balcony over porch, chimney.
MATCH: Nearest footprint 2.3 m, 203.0 m2, 14.9x13.5 m rotated rectangle fits main house; only candidate within 600 m. Complex flagged: matched building is main house only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.9m at -15.2deg, v depth 13.7m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (HELD round): stone porch/balcony thickened and post-supported with timber rails; paired shutters on all front windows; steps moved to porch front. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="78001089"; NAME="Poison Creek Stage Station"; GERS="647b3711-6d46-454a-bb4e-a81615452244"
ANG=-15.2; EAVE=6.2; TOTAL=8.6; W=14.88; D=13.66
U0=-7.44; U1=7.45; V0=-6.80; V1=6.86
WALL=[0.66, 0.58, 0.47, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.938265400,43.502235450)
FOOTPRINTS=[
 {'gersId': '647b3711-6d46-454a-bb4e-a81615452244', 'version': 2, 'outline': [[-116.9383324, 43.5023117], [-116.9383764, 43.5021937], [-116.9381984, 43.5021587], [-116.9381544, 43.5022777], [-116.9383324, 43.5023117]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000bdb156a30d3c5dc0f7f2f1bf4bc04540a555e35b0e3c5dc0ede016e247c04540364a4d710b3c5dc071f37cbc46c045404ea6c0b80a3c5dc04b81bba24ac04540bdb156a30d3c5dc0f7f2f1bf4bc04540",-116.938265400,43.502235450)
T,_th=uv_transform(ANG)
F=((U1,V0+1.9),(U0,V0+1.9)); Bk=((U0,V1),(U1,V1)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    pwalls(U0,U1,V0+1.9,V1,0,EAVE)
    s.roof_hip(U0,U1,V0+1.9,V1,EAVE,TOTAL,3.2,over=0.55)
    s.box(U0+0.3,U1-0.3,V0,V0+1.9,0,0.75,mat='wall')  # stone porch deck/platform
    s.box(U0+0.3,U1-0.3,V0-0.08,V0+0.25,0,0.9,mat='wall')  # stone porch front wall
    for t in (0.2,0.8): s.win(F,t,0.95,1.15,2.75)  #S2 front lower, shuttered below
    for t in (0.2,0.5,0.8): s.win(F,t,0.95,3.9,5.55)  #S2 front upper, shuttered below
    s.win(F,0.5,1.15,0.75,3.0,'door')  #S2
    # documented shutters flanking every front window (regular pairs)
    for u in (-4.47,4.47):
        for h0,h1 in ((1.15,2.75),(3.9,5.55)):
            for du in (-0.82,0.82): s.box(u+du-0.24,u+du+0.24,V0+1.78,V0+1.88,h0,h1,mat='accent')
    for du in (-0.82,0.82): s.box(du-0.24,du+0.24,V0+1.78,V0+1.88,3.9,5.55,mat='accent')
    # side/rear elevations undocumented: regular rhythm retained, not credited as verified
    for t in (0.3,0.7): s.win(Lf,t,0.9,1.2,2.8); s.win(Lf,t,0.9,3.9,5.5); s.win(Rt,t,0.9,1.2,2.8); s.win(Rt,t,0.9,3.9,5.5)  #S2
    for t in (0.3,0.7): s.win(Bk,t,0.9,1.2,2.8); s.win(Bk,t,0.9,3.9,5.5)  #S2
    # stone balcony: thick supported slab, timber posts/rails (1930s), not a floating sheet
    s.box(U0+0.3,U1-0.3,V0,V0+1.9,3.18,3.58,mat='wall')  # balcony stone slab/fascia
    s.box(U0+0.3,U1-0.3,V0-0.06,V0+0.14,3.58,3.72,mat='accent')  # timber balcony edge
    for u in (U0+0.85,-3.6,0.0,3.6,U1-0.85):
        s.box(u-0.13,u+0.13,V0+0.28,V0+0.54,0.75,3.18,mat='accent')  # timber porch posts
        s.box(u-0.2,u+0.2,V0+0.21,V0+0.61,2.92,3.18,mat='accent')  # post capitals/brackets
    s.rail(((U0+0.45,V0+0.22),(U1-0.45,V0+0.22)),3.72,4.55,n=15)  # timber balcony rail, front
    s.rail(((U0+0.45,V0+0.22),(U0+0.45,V0+1.75)),3.72,4.55,n=3)  # rail return
    s.rail(((U1-0.45,V0+1.75),(U1-0.45,V0+0.22)),3.72,4.55,n=3)  # rail return
    s.chimney(U1-2.2,(V0+V1)/2,TOTAL-1.2,TOTAL+0.9,0.65)  #S3
    s.band(U0,U1,V0+1.9,V1,5.85,6.2,mat='trim',off=0.08)  #S3
    s.steps(((U1,V0),(U0,V0)),0.5,w=2.0,top=0.75,n=3)  # steps to porch front, not wall line
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

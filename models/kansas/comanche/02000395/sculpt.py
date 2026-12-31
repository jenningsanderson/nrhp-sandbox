#!/usr/bin/env python3
"""Comanche County Courthouse (02000395), 201 S. New York Ave., Coldwater.
Evidence: 1927/28 Classical Revival four-story (raised ground + 3) buff-brick courthouse, dressed limestone sill course/window sills/lintels/cornice, simple parapet, composition flat roof, 11 bays on east/west facades and 5 bays on north/south, primary west entrance in projecting pavilion with paired columns ~7 ft bases, stepped parapet panel reading 'Comanche County' (lettering not modelled), tripartite 9/9 windows in pavilion, secondary north entrance with limestone hood, east ground-floor door, 12/12 courtroom windows with transoms on east second floor, 3/3 ground windows, 6/6 elsewhere. Section 7 read (poor OCR) and Photos PDF exterior photo 1 viewed.
MATCH: named candidate ca65db80 score 62.3, dist 2.2 m, 544.0 m2, margin ~60 over next; footprint 20.8x29.2 m with central east projection. Anchor=footprint ring vertex-mean. Frame u=east, v=north; main block u -9.0..7.6, v -14.6..14.6, east wing to u 11.3.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000395"; NAME="Comanche County Courthouse"; GERS="ca65db80-7156-4c7f-94f7-b526f9265fdb"
ANG=0.3; EAVE=13.2; TOTAL=14.1
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-99.32604036,37.26840167)
FOOTPRINTS=[
 {'gersId': 'ca65db80-7156-4c7f-94f7-b526f9265fdb', 'version': 2, 'outline': [[-99.3261361, 37.2684378], [-99.3261457, 37.2684379], [-99.3261466, 37.2683663], [-99.3261377, 37.2683663], [-99.3261389, 37.2682708], [-99.3259546, 37.2682694], [-99.325954, 37.2683217], [-99.3259134, 37.2683214], [-99.3259115, 37.268481], [-99.3259558, 37.2684813], [-99.3259551, 37.2685324], [-99.3261349, 37.2685338], [-99.3261361, 37.2684378]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e1e2f269dfd458c04e017a2b5ca24240c9ce3692dfd458c0e3c0502c5ca24240e72cfd95dfd458c09cecb0d359a2424088dfa870dfd458c09cecb0d359a24240055db175dfd458c0633c94b256a24240c5beae70dcd458c03fc2d5a656a2424006802a6edcd458c050278f5d58a242400195e0c3dbd458c091e80a5b58a24240fb78e8bbdbd458c0774cdd955da24240423cb775dcd458c0358b61985da24240b99dc772dcd458c04cf509455fa242406465ea64dfd458c0706fc8505fa24240e1e2f269dfd458c04e017a2b5ca24240",-99.32604036,37.26840167)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.0,7.6,-14.6,14.6
Wf=((U0,V1),(U0,V0)); Ef=((11.3,8.8),(11.3,-8.9)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main block + central east projection, flat roof/parapet
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(7.6,11.3,-8.9,8.8,0,EAVE,sides='NES')
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE,EAVE+0.25,mat='roof')
    s.box(7.8,11.1,-8.7,8.6,EAVE,EAVE+0.25,mat='roof')
    s.band(U0,U1,V0,V1,EAVE,EAVE+0.7,mat='wall',off=0.12)  # parapet
    s.box(U0-0.85,U0+0.1,-3.6,3.6,0,13.7,mat='wall')  # west entrance pavilion
    s.box(U0-1.0,U0+0.1,-2.2,2.2,13.7,TOTAL,mat='wall')  # stepped parapet panel
    # Stage 2: bay rhythm 11 E/W, 5 N/S; ground 3/3, upper 6/6, east courtroom 12/12 taller
    floors=[(0.85,2.25,0.85),(3.55,6.05,1.0),(6.95,9.75,1.0),(10.45,12.55,0.95)]
    for i in range(11):
        v=-13.0+i*2.6
        if abs(v)>4.2:
            seg=((U0,v+1.3),(U0,v-1.3))
            for h0,h1,w in floors: s.win(seg,0.5,w,h0,h1)
        seg=((11.3,v+1.3),(11.3,v-1.3)) if abs(v)<8.6 else ((U1,v+1.3),(U1,v-1.3))
        for j,(h0,h1,w) in enumerate(floors):
            if j==2 and abs(v)<8.6: s.win(seg,0.5,1.25,6.8,10.1)  # courtroom
            else: s.win(seg,0.5,w,h0,h1)
    for i in range(5):
        u=-7.2+i*3.35
        for seg in (((u+1.6,V1),(u-1.6,V1)),((u-1.6,V0),(u+1.6,V0))):
            for h0,h1,w in floors: s.win(seg,0.5,w,h0,h1)
    s.win(((U0-0.85,1.6),(U0-0.85,-1.6)),0.5,1.9,0.2,3.1,'door')  # west main doors
    for v in (-2.3,0.0,2.3):
        seg=((U0-0.85,v+1.0),(U0-0.85,v-1.0))
        s.win(seg,0.5,1.15,3.8,6.4); s.win(seg,0.5,1.15,7.2,9.9); s.win(seg,0.5,1.0,10.6,12.6)
    s.win(Nf,0.5,1.5,0.2,3.0,'door')  # north secondary entrance
    s.win(((11.3,1.2),(11.3,-1.2)),0.5,1.2,0.2,2.7,'door')  # east ground door
    # Stage 3: limestone cornice/sill course/base, pavilion columns, north hood, steps
    s.band(U0,U1,V0,V1,12.65,13.2,mat='trim',off=0.16)  # limestone cornice
    s.band(U0,U1,V0,V1,3.05,3.35,mat='trim',off=0.10)  # first-floor sill course
    s.band(U0,U1,V0,V1,0,0.7,mat='accent',off=0.08)  # recessed-brick base
    for v in (-3.1,3.1):
        s.column(U0-1.25,v,2.1,10.8,0.42,mat='trim')
        s.box(U0-1.65,U0-0.85,v-0.45,v+0.45,0,2.1,mat='trim')  # ~7ft column bases
        s.box(U0-1.6,U0-0.9,v-0.4,v+0.4,10.8,11.25,mat='trim')  # capitals
    s.box(U0-1.05,U0+0.05,-2.0,2.0,12.55,13.05,mat='trim')  # inscription panel (lettering not modelled)
    s.box(-1.6,0.2,V1,V1+0.75,3.15,3.45,mat='trim')  # north entrance limestone hood
    s.steps(((U0-0.85,1.8),(U0-0.85,-1.8)),0.5,w=3.0,top=0.45,n=3)
    s.steps(Nf,0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 14.1m from four storeys in photo 1 + Section 7; Overture height 9.1m rejected as too low for ground+3 floors. OCR dimension line garbled, not relied on.",photo_credit="NRHP nomination (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

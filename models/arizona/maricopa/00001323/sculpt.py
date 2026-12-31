#!/usr/bin/env python3
"""Irving School (00001323), 155 N. Center St., Mesa.
Evidence read/viewed: 1936 one-storey E-plan school, overall approx 168x240ft, symmetrical Federal Moderne front with Ranch low gable roofs, ribbon windows with stylized lintels, central entry. Photo 1 viewed (later MAC signage not modelled).
MATCH: score90 point-in-footprint E-shaped 2660m2; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001323"; NAME="Irving School"; GERS="c419b167-8d8b-4575-9af5-3e3c2849cff6"
ANG=0; EAVE=3.6; TOTAL=5.4
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.83089925,33.41879608)
FOOTPRINTS=[{'gersId': 'c419b167-8d8b-4575-9af5-3e3c2849cff6', 'version': 2, 'outline': [[-111.8310873, 33.4185722], [-111.8311956, 33.4185731], [-111.8311967, 33.4184818], [-111.8305433, 33.4184763], [-111.8305421, 33.4185777], [-111.8308827, 33.4185805], [-111.8308808, 33.4187445], [-111.8306826, 33.4187428], [-111.8306807, 33.4188946], [-111.8308795, 33.4188962], [-111.8308782, 33.4189999], [-111.8306561, 33.4189981], [-111.8306542, 33.4191565], [-111.8311786, 33.4191609], [-111.8311799, 33.4190534], [-111.8310816, 33.4190526], [-111.8310873, 33.4185722]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000bd67c98830f55bc0e4011bc693b5404010a5074f32f55bc020bea7cd93b54040c3c2a45332f55bc0517cc6cf90b540405dda159f27f55bc05753a3a190b54040e05c0d9a27f55bc0de2a3ef493b54040fbd3a12e2df55bc0251fbb0b94b54040f5b7a9262df55bc0a070766b99b54040cd165ae729f55bc0bdb7335d99b54040c7fa61df29f55bc04abc97569eb54040adda35212df55bc097b503649eb5404066fdc11b2df55bc07ec3e9c9a1b5404044ee337829f55bc0074bd0baa1b540403ed23b7029f55bc0f2b391eba6b54040a508ba0732f55bc087a17a10a7b54040ece52d0d32f55bc08923b48aa3b54040ac13e17030f55bc0e226fe83a3b54040bd67c98830f55bc0e4011bc693b54040",-111.83089925,33.41879608)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.05)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # opening centred at (u,v) on a modelled wall; segment along the wall
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(-5,2)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-26,-15,-35,39,0,3.6); s.roof_gable(-26,-15,-35,39,3.6,5.4,axis='v',over=0.4)
    for v0,v1 in ((26,39),(-6,7),(-35,-22)):
     pw(s,-15,30,v0,v1,0,3.6); s.roof_gable(-15,30,v0,v1,3.6,5.4,axis='u',over=0.4)
    # Stage 2: openings/features
    for v in (-28,-18,-8,10,20,32): wa(s,-26,v,'y',1.6,1.1,2.9)
    wa(s,-26,1.5,'y',2.2,0.2,3.0,'door')
    for v0,v1 in ((26,39),(-6,7),(-35,-22)):
     for u in range(-10,29,6):
      wa(s,u,v0,'x',2.2,1.1,2.9); wa(s,u,v1,'x',2.2,1.1,2.9)
     s.win(((30,(v0+v1)/2),(30,(v0+v1)/2+0.1)),0.5,1.6,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(-28.5,-26,-1.5,4.5,3.2,3.5,mat='trim')
    for v in (-1,4): s.column(-28.2,v,0,3.2,0.16)
    s.band(-26,-15,-35,39,3.3,3.6,mat='trim',off=0.06)
    s.steps(((-28.5,-1),(-28.5,4)),0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

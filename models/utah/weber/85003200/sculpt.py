#!/usr/bin/env python3
"""Browning Apartments (2703 Washington Blvd., Ogden).
Evidence: 1916 Browning Apartments, Prairie Style: 3-story brick + half basement, rectangular, broad eastern facade front, 8-bay symmetrical facade, full-height projecting porches framing two entrances, wide overhanging cornice, dark brick band lower quarter, projecting sun parlors with geometric leaded glass, telescoping side bays widening to rear. Photo p.1: east front, four porch/sun-parlor shafts, deep cornice.
MATCH: Nearest 6.5 m score 33.5 (<34, assumptive), margin 6.8, 413 m2/18x32 m, 4 floors, class apartments converging with broad-east-facade plan; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="85003200"; NAME='Browning Apartments'; GERS="fb364295-78f1-45bd-b26e-437352269f3b"
ANG=0; EAVE=11.8; TOTAL=12.4
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97091698,41.2162)
FOOTPRINTS=[
 {'gersId': 'fb364295-78f1-45bd-b26e-437352269f3b', 'version': 4, 'outline': [[-111.9709719, 41.2163413], [-111.9710295, 41.2163417], [-111.9710304, 41.2162804], [-111.9710175, 41.2162803], [-111.9710196, 41.2161208], [-111.9710336, 41.2161209], [-111.9710344, 41.2160633], [-111.9709821, 41.2160629], [-111.9709699, 41.2160711], [-111.9709396, 41.2160711], [-111.970927, 41.2160809], [-111.9708391, 41.21608], [-111.9708385, 41.2161119], [-111.9708714, 41.2161123], [-111.970871, 41.2161322], [-111.9708372, 41.2161318], [-111.9708366, 41.2161648], [-111.9708709, 41.2161652], [-111.9708697, 41.2162316], [-111.9708352, 41.2162312], [-111.9708345, 41.2162648], [-111.9708682, 41.2162652], [-111.9708679, 41.2162839], [-111.9708342, 41.2162835], [-111.9708336, 41.2163213], [-111.9709195, 41.2163222], [-111.9709309, 41.216332], [-111.9709615, 41.2163315], [-111.9709719, 41.2163413]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000070f5526724fe5bc017235c12b19b4440e17cea5825fe5bc06a21b715b19b4440ffdab05c25fe5bc006627e13af9b4440ff95952625fe5bc071a2a712af9b44409a71642f25fe5bc020feabd8a99b44404cd41c6a25fe5bc0b5bd82d9a99b44409fd2776d25fe5bc0d4ae53f6a79b444017201b9224fe5bc080b0f8f2a79b4440a079ef5e24fe5bc02d0ec237a89b44400b19d9df23fe5bc02d0ec237a89b44406bf3ffaa23fe5bc02765f789a89b4440660b523a22fe5bc0eba86a82a89b4440a7cccd3722fe5bc06263038ea99b4440cae7cbc122fe5bc0b5615e91a99b4440a1681ec022fe5bc0674e4d38aa9b444060ef593222fe5bc01450f234aa9b4440a1b0d52f22fe5bc0f045c549ab9b4440d608b3bf22fe5bc04344204dab9b4440598baaba22fe5bc04e2e217aad9b44408f73f62922fe5bc0fb2fc676ad9b444006d5062722fe5bc053a3a190ae9b44407dee5fb422fe5bc0a7a1fc93ae9b44401ecf1db322fe5bc05f93da30af9b4440a7b5c42522fe5bc00c957f2daf9b4440e976402322fe5bc0cf76966ab09b44401de38a8b23fe5bc00b332372b09b4440418b5bbb23fe5bc0058a58c4b09b4440350bb43b24fe5bc01dcc26c0b09b444070f5526724fe5bc017235c12b19b4440",-111.97091698,41.2162)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+1,U1-1.8,V0+0.7,V1-0.7,11.8)
     for v in (V0+4.2,V0+11.5,V1-11.5,V1-4.2):
      s.walls(U1-1.8,U1-0.2,v-2.4,v+2.4,0,11.8)  # projecting porch/sun-parlor shafts, east
      s.box(U1-2.0,U1-0.0,v-2.6,v+2.6,11.8,12.15,mat='trim')

def openings(s):
     for b in (1.6,5.0,8.4):
      rows(s,((U1-1.8,V0+2),(U1-1.8,V1-2)),8,1.35,b,b+2.1)  # main-wall bays between shafts (stage 5)
      rows(s,((U0+2,V1-0.7),(U1-3,V1-0.7)),4,1.4,b,b+2.0)
      rows(s,((U1-3,V0+0.7),(U0+2,V0+0.7)),4,1.4,b,b+2.0)
      rows(s,((U0+1,V1-2),(U0+1,V0+2)),6,1.4,b,b+2.0)
     for v in (CV-3.6,CV+3.6): s.win(((U1-1.8,v-1.1),(U1-1.8,v+1.1)),0.5,1.6,0.3,3.2,'door')

def refine(s):
     s.box(U0+0.4,U1-0.2,V0+0.1,V1-0.1,11.8,12.4,mat='roof')  # wide overhanging cornice slab, flat roof
     s.band(U0+0.9,U1-1.7,V0+0.6,V1-0.6,0.2,1.35,mat='accent',off=0.06)  # dark brick lower band (dark accent)
     s.band(U0+0.9,U1-0.1,V0+0.6,V1-0.6,11.35,11.8,mat='trim',off=0.14)

def stage5(s):
    # Browning: four full-height porch/sun-parlor shafts, east front (photo)
    for v in (V0+4.2,V0+11.5,V1-11.5,V1-4.2):
        s.walls(U1-1.8,U1+0.75,v-2.8,v+2.8,0,11.8)
        s.box(U1-2.0,U1+1.05,v-3.15,v+3.15,11.8,12.25,mat='trim')
        for dv in (-2.8,2.8): s.box(U1+0.42,U1+1.02,v+dv-0.34,v+dv+0.34,0,11.8,mat='trim')  # light shaft piers
        for b in (1.6,5.0,8.4):
            s.win(((U1+0.75,v-1.9),(U1+0.75,v+1.9)),0.5,3.3,b,b+2.1)  # leaded-glass sun-parlor window
            s.box(U1+0.72,U1+0.98,v-0.09,v+0.09,b,b+2.1,mat='trim')  # centre mullion
        for h in (3.85,7.25): s.box(U1+0.55,U1+0.95,v-2.45,v+2.45,h,h+0.95,mat='trim')  # spandrel panels
    s.box(U0+0.15,U1+1.15,V0-0.15,V1+0.15,11.8,12.45,mat='roof')  # wide overhanging cornice
    for v in (CV-3.6,CV+3.6):  # two entrances framed by shafts
        s.box(U1-2.05,U1-1.55,v-1.55,v+1.55,3.25,3.65,mat='trim')
        s.steps(((U1-1.4,v-1.3),(U1-1.4,v+1.3)),0.5,w=2.4,top=0.5,n=3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + half basement eave 11.8, cornice 12.4; Overture h 7.14 ML below eave, floors=4.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Johansen, Peter, House (N of Castle Dale off UT 29, Castle Dale).
Evidence: Johansen House: large one-and-a-half-story Victorian brick farm house on poured concrete foundation, main hip-roofed block with four projecting gable-roofed bays (one each side), two brick chimneys corbelled caps, modillion-bracket cornice with large gable returns, stone sills/lintels, 1/1 windows, large fixed front/south bay windows with stained-glass transoms, two-story front (west) porch NW corner with three Doric columns, modillion cornice, balustrades both levels and pedimented second-story door shelter, one-story SE side porch enclosed. Log outbuildings not modelled.
MATCH: Nearest footprint 23.0 m, 186 m2, 11.4x17.9 m; 126 m2 footprint 23.4 m north rejected as smaller neighbour/outbuilding. Score 17, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="80003900"; NAME='Johansen, Peter, House'; GERS="35b5da73-0371-4d42-86b1-bbce03ffa348"
ANG=0; EAVE=5.2; TOTAL=8.6
WALL=[0.56, 0.31, 0.23, 1]; ROOF=[0.36, 0.3, 0.27, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-111.01953350000001, 39.226278883333336)
FOOTPRINTS=[
 {'gersId': '35b5da73-0371-4d42-86b1-bbce03ffa348', 'version': 2, 'outline': [[-111.0194501, 39.2261997], [-111.0194542, 39.2263596], [-111.0195678, 39.2263578], [-111.0195658, 39.2262794], [-111.0195826, 39.2262791], [-111.0195805, 39.2261977], [-111.0194501, 39.2261997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dad9a1ab3ec15bc0b9ee9c1cf49c43404531d4bc3ec15bc05d91f359f99c434080434d9940c15bc0e618da4af99c4340afc7e99040c15bc017612fb9f69c434086a460d740c15bc05822abb6f69c4340ebc891ce40c15bc018f7d50bf49c4340dad9a1ab3ec15bc0b9ee9c1cf49c4340",-111.01953350000001,39.226278883333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-5.05,6.75,-8.55,8.55,0,0.65,mat='trim')  # concrete foundation tight to bays/porch
    s.walls(-1.5,4.5,-5.5,5.5,0.65,5.2)  # main hip block
    s.roof_hip(-1.5,4.5,-5.5,5.5,5.2,8.6,2.6,over=0.55)
    s.walls(-3.6,-1.5,-2.6,2.6,0.65,5.0); s.roof_gable(-3.6,-1.5,-2.6,2.6,5.0,7.6,axis='u',over=0.4)  # west front bay
    s.walls(4.5,6.6,-2.6,2.6,0.65,5.0); s.roof_gable(4.5,6.6,-2.6,2.6,5.0,7.6,axis='u',over=0.4)  # east bay
    s.walls(-0.5,3.5,5.5,8.4,0.65,5.0); s.roof_gable(-0.5,3.5,5.5,8.4,5.0,7.6,axis='v',over=0.4)  # north bay
    s.walls(-0.5,3.5,-8.4,-5.5,0.65,5.0); s.roof_gable(-0.5,3.5,-8.4,-5.5,5.0,7.6,axis='v',over=0.4)  # south bay
    s.box(-5.0,-3.55,2.55,6.45,0.5,0.68,mat='trim'); s.box(-5.0,-3.55,2.55,6.45,3.3,3.55,mat='trim'); s.roof_hip(-5.0,-1.5,2.55,6.45,6.1,6.95,1.0,over=0.3)  # two-story NW porch decks/roof, projecting
    for v in (2.95,4.5,6.05): s.column(-4.8,v,0.68,3.3,0.18); s.column(-4.8,v,3.55,6.1,0.16)  # Doric columns both levels
    W((-3.6,-2.6),(-3.6,2.6),[0.5],1.9,1.1,3.6)  # front fixed window stained transom
    W((-0.5,-8.4),(3.5,-8.4),[0.5],1.9,1.1,3.6)  # south fixed window
    W((-3.6,-2.6),(-3.6,2.6),[0.5],1.0,3.9,5.4); W((-0.5,8.4),(3.5,8.4),[0.5],1.0,1.2,3.3); W((6.6,-2.6),(6.6,2.6),[0.5],1.0,1.2,3.3)
    W((-1.5,5.5),(-1.5,2.6),[0.5],1.15,0.65,3.1,'door')
    s.band(-1.5,4.5,-5.5,5.5,4.85,5.22,mat='trim',off=0.12)  # modillion cornice
    s.brackets(((-1.5,5.62),(4.5,5.62)),4.8,n=8); s.brackets(((-1.5,-5.62),(4.5,-5.62)),4.8,n=8)
    s.rail(((-4.8,2.75),(-4.8,6.25)),0.68,1.65,n=9); s.rail(((-4.8,2.75),(-4.8,6.25)),3.55,4.55,n=9)  # balustrades both levels
    s.chimney(1.5,0,7.8,9.3,0.9,mat='wall'); s.chimney(1.5,-6.8,6.8,8.2,0.85,mat='wall')
    s.pyramid(-4.25,4.5,0.85,1.15,5.55,6.25)  # pedimented second-story porch door shelter
    W((-1.5,6.45),(-1.5,2.55),[0.5],1.05,3.7,5.5,'door')  # second-story porch door
    for seg in (((-3.72,-2.6),(-3.72,2.6)),((-0.5,-8.52),(3.5,-8.52))): s.box(seg[0][0]-0.12,seg[1][0]+0.12 if seg[0][0]!=seg[1][0] else seg[0][0]+0.12,seg[0][1]-0.12,seg[1][1]+0.12 if seg[0][1]!=seg[1][1] else seg[0][1]+0.12,3.62,3.92,mat='trim')  # stone lintels over fixed windows
    s.brackets(((-3.72,-2.6),(-3.72,2.6)),4.85,n=6); s.brackets(((6.72,-2.6),(6.72,2.6)),4.85,n=6)  # modillions on projecting bays
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2/ridge 8.6 m 1.5-story large house photo proportion; Overture 3.2 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

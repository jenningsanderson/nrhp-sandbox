#!/usr/bin/env python3
"""DeLoach, George W., House (82002412), S. Railroad Ave., and Strickland St., Hagan.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. George W. DeLoach House (1896): two-story Victorian Eclectic, multi-gabled balloon frame, weatherboards, brick pier foundation with brick lattice infill front, two-story porch wrapping front and part of both sides with sawn/turned woodwork, lattice frieze, turned balusters/supports, rear wing with one-story porch, three interior corbeled chimneys, 5V crimp tin roof, 1/1 sash, bay window + large stained-glass front window, lighted door with transom/sidelights. Photo 1 (front facade, photographer facing southeast) viewed.
MATCH: Score 38.9, dist 1.1m, area 398.8m2 (house+wrap porch), margin 32.9 over 110.3m2 outbuilding-scale candidate. Identity confident.
Frame: u width 26.4m at 100.7deg, v depth 18.9m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="82002412"; NAME="DeLoach, George W., House"; GERS="a0715997-b94a-48c4-bcd3-595af27e1015"
ANG=100.7; EAVE=6.4; TOTAL=9.8; W=26.4; D=18.9
WALL=[0.80, 0.74, 0.62, 1]; ROOF=[0.55, 0.56, 0.57, 1]; ACCENT=[0.3, 0.34, 0.36, 1]; TEXTURE="weatherboard"
ANCHOR=(-81.93333715,32.15528755)
FOOTPRINTS=[{'gersId': 'a0715997-b94a-48c4-bcd3-595af27e1015', 'version': 4, 'outline': [[-81.9333283, 32.1552685], [-81.9333088, 32.1551808], [-81.9332171, 32.1551954], [-81.9332692, 32.1554301], [-81.9334661, 32.1553987], [-81.9334334, 32.1552518], [-81.9333283, 32.1552685]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009a3b9fa6bb7b54c0abcc94d6df1340406b44d554bb7b54c0ca7be6f6dc134040592437d4b97b54c0acbe5f71dd1340404d17bdaeba7b54c031282e22e51340402edb98e8bd7b54c0a32bc71ae41340409f7f715fbd7b54c094d27d4adf1340409a3b9fa6bb7b54c0abcc94d6df134040",-81.93333715,32.15528755)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-7.5,4),(7.5,4)); Bk=((7.5,-5.5),(-7.5,-5.5)); Lf=((-7.5,-5.5),(-7.5,4)); Rt=((7.5,4),(7.5,-5.5))
def build():
    # stage-5: replace flattened hip with multi-gabled silhouette, enlarge wrap two-story porch/bay/stained glass
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,7.5,-5.5,4,0.7,EAVE)
    s.roof_gable(-7.5,7.5,-5.5,4,EAVE,9.2,axis='u',over=0.45)
    s.roof_gable(-3.1,3.1,0.5,5.4,6.4,8.9,axis='v',over=0.35)  # front gabled portico/cross gable
    s.walls(-2.5,3.5,-8.5,-5.5,0.7,3.6); s.roof_gable(-2.5,3.5,-8.5,-5.5,3.6,5.1,axis='v',over=0.3)
    s.box(-8.8,8.8,4,7.2,0.7,1.1,mat='trim'); s.box(-8.8,8.8,4,7.2,3.9,4.2,mat='trim')
    s.box(-8.8,-7.5,-1,4,0.7,1.1,mat='trim'); s.box(7.5,8.8,-1,4,0.7,1.1,mat='trim')
    s.box(-8.8,-7.5,-1,4,3.9,4.2,mat='trim'); s.box(7.5,8.8,-1,4,3.9,4.2,mat='trim')
    for t in (0.13,0.68,0.87):
        s.win(F,t,1.1,1.5,3.7); s.win(F,t,1.1,4.7,6.2)
    s.win(F,0.5,1.45,1.1,3.7,'door'); s.win(F,0.5,1.1,4.7,6.2)
    s.win(F,0.32,2.0,1.4,3.8)  # large stained-glass window
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,1.5,3.7); s.win(seg,t,1.0,4.7,6.2)
    for u in (-8.5,-5.2,-1.8,1.8,5.2,8.5):
        s.column(u,6.9,1.1,3.9,0.15); s.column(u,6.9,4.2,6.35,0.15)
    for v in (-0.6,1.8,3.8):
        s.column(-8.55,v,1.1,3.9,0.14); s.column(8.55,v,1.1,3.9,0.14)
        s.column(-8.55,v,4.2,6.35,0.14); s.column(8.55,v,4.2,6.35,0.14)
    s.rail(((-8.8,7.0),(8.8,7.0)),1.15,2.1,n=23); s.rail(((-8.8,7.0),(8.8,7.0)),4.25,5.2,n=23)
    s.band(-8.8,8.8,4,7.2,3.55,3.9,mat='trim',off=0.06)
    s.band(-8.8,8.8,4,7.2,6.05,6.4,mat='trim',off=0.06)
    s.box(5.0,7.4,4,5.5,1.1,3.85,mat='wall'); s.win(((5.0,5.5),(7.4,5.5)),0.5,1.7,1.5,3.7)
    for u,v in ((-4,-1),(0,0.5),(4,-2)): s.chimney(u,v,8.0,9.8,0.7)
    s.band(-7.5,7.5,-5.5,4,0,0.7,mat='accent',off=0.06)
    s.steps(((-8.8,7.2),(8.8,7.2)),0.5,w=2.8,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

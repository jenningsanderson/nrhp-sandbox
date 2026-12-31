#!/usr/bin/env python3
"""United Baptist Church of Lakeport (85001198), 23 Park St., Laconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). Victorian wooden church facing NW to Park St, 2.5 stories, cruciform plan with wide transepts, intersecting steep slate gables, brick lower story, clapboard+decorative shingle main level, large semicircular memorial windows (4 rectangular + rose) in front and both transept gables, semicircular stained-glass side windows, round NE stair tower with conical slate roof, square 5-stage SW entry-belfry tower (buttresses, paired arched windows, open belfry, clock stage, octagonal slate spire with pinnacles), 2 brick chimneys on NE roof slopes. Photo 1 (NW front) viewed.
MATCH: CONFIDENT: score115.0, point-in-footprint, name-sim 1.00 'United Baptist Church of Lakeport', 405.6m2 cruciform outline.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 55deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001198"; NAME="United Baptist Church of Lakeport"; GERS="fb0dda83-920f-41d0-9c0a-276f9f5671d7"
ANG=55; EAVE=8.5; TOTAL=24.0
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.38, 1]; ACCENT=[0.45, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-71.462910072,43.548986533)
FOOTPRINTS=[
 {'gersId': 'fb0dda83-920f-41d0-9c0a-276f9f5671d7', 'version': 2, 'outline': [[-71.4627947, 43.5488583], [-71.462709, 43.5489564], [-71.462764, 43.5489816], [-71.462746, 43.5490022], [-71.4628883, 43.5490675], [-71.4629062, 43.5490469], [-71.4629392, 43.5490621], [-71.462937, 43.5490713], [-71.4629458, 43.5490797], [-71.4629611, 43.5490813], [-71.4629719, 43.5490747], [-71.4630708, 43.5489615], [-71.4630298, 43.5489427], [-71.4630151, 43.5489596], [-71.4629852, 43.5489458], [-71.4630045, 43.5489237], [-71.462866, 43.5488601], [-71.4628467, 43.5488822], [-71.4627947, 43.5488583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000c750a96d9edd51c0af5120fd40c6454027a435069ddd51c007770c3444c645400971e5ec9ddd51c0890d710745c64540b51666a19ddd51c04d373fb445c64540de8c3ff69fdd51c0f3e505d847c6454067875341a0dd51c02fbc372b47c645405402bdcba0dd51c08e7cb9aa47c64540efc682c2a0dd51c00b56e6f747c6454084b46be7a0dd51c0e1325d3e48c645407ef49727a1dd51c02e2cc94b48c64540e35de454a1dd51c0cfc76b1448c64540e26eb5f3a2dd51c0ada1d45e44c64540b304be47a2dd51c060f01fc143c645407803160aa2dd51c0a269e44e44c645400d22ad8ca1dd51c0662321db43c64540a759a0dda1dd51c0eabfbd2143c645408b1bb7989fdd51c026ca390c41c64540f0e3c3479fdd51c0a32d9dc541c64540c750a96d9edd51c0af5120fd40c64540",-71.462910072,43.548986533)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    s.walls(-6.5,6.5,-15,6,0,EAVE)  # nave
    s.roof_gable(-6.5,6.5,-15,6,EAVE,12.5,axis="v",over=0.35)
    s.walls(-10,10,-11,-4,0,EAVE)  # transepts
    s.roof_gable(-10,10,-11,-4,EAVE,12.5,axis="u",over=0.35)
    s.walls(-5,5,6,9.5,0,EAVE)  # front gable projection
    s.roof_gable(-5,5,6,9.5,EAVE,12.5,axis="v",over=0.3)
    s.cyl(7.6,7.2,2.3,0,9.5)  # round stair tower NE
    s.cone(7.6,7.2,2.7,9.5,13.5,seg=12)
    s.walls(-10,-6,4.5,9.7,0,16.0)  # belfry tower SW
    s.pyramid(-8,7.1,2.2,2.8,16.0,18.2)
    s.cone(-8,7.1,1.9,17.6,TOTAL,seg=8)  # octagonal spire
    # --- stage 2 openings
    F=((-5,9.5),(5,9.5))
    s.win(F,0.5,4.2,3.2,8.6,'arch')
    for u in (-3.2,-1.1,1.1,3.2): s.win(F,(u+5)/10,1.2,0.5,1.8)
    for seg in (((-10,-4),(-10,-11)),((10,-11),(10,-4))):
        s.win(seg,0.5,4.0,3.2,8.6,'arch')
        s.win(seg,0.18,1.0,3.4,7.6,'arch'); s.win(seg,0.82,1.0,3.4,7.6,'arch')
    for t in (0.18,0.82):
        s.win(((-6.5,-15),(-6.5,6)),t,1.1,3.4,7.4,'arch')
        s.win(((6.5,6),(6.5,-15)),t,1.1,3.4,7.4,'arch')
    s.win(((-10,9.7),(-6,9.7)),0.5,1.7,0.6,3.6,'arch')
    for u in (-8.9,-7.1): s.win(((-10,9.7),(-6,9.7)),(u+10)/4,0.95,5.2,9.2,'arch')
    s.win(((-10,9.7),(-6,9.7)),0.5,1.9,11.2,14.2,'arch')
    s.win(((-10,9.7),(-6,9.7)),0.5,1.6,14.6,15.9,'disc')
    s.win(((5.3,9.5),(9.9,9.5)),0.5,1.0,4.2,7.6,'arch')
    # --- stage 3 refinement
    s.band(-6.5,6.5,-15,9.5,0,2.6,mat='accent',off=0.07)
    s.band(-10,10,-11,-4,0,2.6,mat='accent',off=0.07)
    s.band(-6.5,6.5,-15,9.5,7.9,EAVE,mat='trim',off=0.12)
    s.band(-10,10,-11,-4,7.9,EAVE,mat='trim',off=0.12)
    s.band(-10,-6,4.5,9.7,10.2,10.6,mat='trim',off=0.14)
    s.band(-10,-6,4.5,9.7,15.6,16.0,mat='trim',off=0.14)
    for u in (-10,-6): s.cone(u,9.5,0.55,16.0,19.0,seg=8)
    s.chimney(3.5,2.5,10.5,13.6,0.9,mat='accent'); s.chimney(3.5,-13,10.5,13.6,0.9,mat='accent')
    s.steps(((-10,9.7),(-6,9.7)),0.5,w=2.2,top=0.6,n=4)
    s.brackets(((-5,9.8),(5,9.8)),8.4,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 24.0m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

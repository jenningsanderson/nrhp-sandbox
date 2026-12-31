#!/usr/bin/env python3
"""Freewill Baptist Church--Peoples Baptist Church--New Hope Church (03000925), 45 Pearl St., Portsmouth.
Evidence: NPS nomination Section 7 + photos as noted. Pearl Street Church 1857/1868 Italianate: uniform rectangle 40'6x60', eave 28ft gable peak 45ft, clapboard timber frame on rubble stone, west front 3 symmetrical bays, north/south sides 3 regularly spaced tall arched bays (short ground + tall second story), wide overhanging eaves, asphalt gable, large square two-stage belfry at western roof end on tall plinth with pilasters, round-arch belfry openings hood moldings, octagonal spire ball finial, front door sidelights/fanlight, cinder-block chimney south wall (later). Photos viewed.
MATCH: Top 768257f0 score56.0 dist9.0m area233.2 name 'The Pearl' 17.3x13.6m vs nomination 18.3x12.3m - confident; name is converted church. Rejected 2f825acf 94.6m2 house at 1.4m (adjacent dwelling, too small for 40x60 church), 876c8c0b apartments north.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 43deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000925"; NAME='Freewill Baptist Church--Peoples Baptist Church--New Hope Church'; GERS="768257f0-5eff-48fe-a76a-eee98a12fdcb"
ANG=43; EAVE=8.5; TOTAL=13.7
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.23, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-70.763158725, 43.075602825000004)
FOOTPRINTS=[
 {'gersId': '768257f0-5eff-48fe-a76a-eee98a12fdcb', 'version': 2, 'outline': [[-70.7631391, 43.075701], [-70.763294, 43.0755936], [-70.7631784, 43.0755046], [-70.7630234, 43.0756121], [-70.7631391, 43.075701]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000021336145d7b051c023a30392b0894540eace13cfd9b051c0b9e4130dad894540df4037ead7b051c04ad97d22aa8945404b451960d5b051c0485744a8ad89454021336145d7b051c023a30392b0894540",-70.763158725,43.075602825000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.7,8.7,-6.85,6.85,0,8.5); s.roof_gable(-8.7,8.7,-6.85,6.85,8.5,13.7,axis='u',over=0.45)
    s.walls(-8.2,-4.6,-1.9,1.9,10.5,15.2); s.walls(-7.7,-5.1,-1.45,1.45,15.2,18.6)
    for v in (-6.85,6.85):
        for u in (-3.5,1.5,6.0):
            s.win(((-8.7,v),(8.7,v)),(u+8.7)/17.4,1.25,3.6,7.6,'arch')
            s.win(((-8.7,v),(8.7,v)),(u+8.7)/17.4,1.0,0.9,2.7,'arch')
    for t in (0.22,0.78):
        s.win(((-8.7,-6.85),(-8.7,6.85)),t,1.25,3.6,7.6,'arch')
        s.win(((-8.7,-6.85),(-8.7,6.85)),t,1.0,0.9,2.7,'arch')
    s.win(((-8.7,-6.85),(-8.7,6.85)),0.5,1.5,0.15,3.1,'door')
    s.win(((-8.7,-6.85),(-8.7,6.85)),0.5,1.1,5.2,8.2,'arch')
    for seg in (((-7.7,-1.45),(-5.1,-1.45)),((-7.7,1.45),(-5.1,1.45)),((-7.7,-1.45),(-7.7,1.45)),((-5.1,-1.45),(-5.1,1.45))):
        s.win(seg,0.5,1.15,15.9,18.1,'arch')
    s.cone(-6.4,0,2.05,18.6,22.4,seg=8)
    s.column(-6.4,0,22.4,23.0,0.09)
    s.band(-8.7,8.7,-6.85,6.85,8.05,8.5,mat='trim',off=0.12)
    s.band(-8.2,-4.6,-1.9,1.9,14.85,15.2,mat='trim',off=0.1)
    s.chimney(3.8,-7.0,0,9.6,0.8,mat='accent')
    s.steps(((-8.7,-6.85),(-8.7,6.85)),0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m (28ft) / gable 13.7m (45ft) verbatim nomination; spire to 22.4 above total_height field (gable).',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

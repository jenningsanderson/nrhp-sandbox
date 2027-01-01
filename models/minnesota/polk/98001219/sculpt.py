#!/usr/bin/env python3
"""Cathedral of the Immaculate Conception (98001219), N. Ash St. at 2nd Ave., Crookston.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1912 Late Gothic Revival cathedral, approx 122x79ft cruciform plan E-W, five-sided conical-capped apse east, vestries N/S of chancel flat-roofed, transepts extend ~9ft, triple spires central 123ft flanking 98ft, towers square to bell opening then octagonal, four louvered belfry openings each, gold-leaf cross each spire, galvanized ornament, reddish-brown pressed brick, concrete foundation, steeply pitched asphalt shingle roof, west main facade three entrances one at base of each spire with double doors, stone steps, tall gabled pediments with crosses, N/S facades five bays broken by buttresses, gothic-arch windows quatrefoil tracery (trefoil transepts), granite sills.
MATCH: score 39.1, dist 0.9m, area 686.3m2, margin 5.2 over 334.8m2 neighbour (rectory/related building); footprint extent 37.7x21.5m matches nominated 122x79ft (37.2x24.1m) cruciform. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 61.2deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001219"; NAME="Cathedral of the Immaculate Conception"; GERS="cd4caf44-6002-4354-85ce-61cfb849ded4"
ANG=61.2; EAVE=11.0; TOTAL=37.5
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.78, 0.66, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-96.60422091,47.77425772)
FOOTPRINTS=[
 {'gersId': 'cd4caf44-6002-4354-85ce-61cfb849ded4', 'version': 2, 'outline': [[-96.6044101, 47.774459], [-96.6045385, 47.7743028], [-96.6043537, 47.7742342], [-96.6043651, 47.7742202], [-96.6042462, 47.774176], [-96.6042185, 47.7742096], [-96.6041789, 47.7741949], [-96.6041582, 47.7742201], [-96.6040608, 47.7741839], [-96.6039923, 47.7742673], [-96.6040758, 47.7742983], [-96.6040528, 47.7743263], [-96.6044101, 47.774459]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d037b3a7ae2658c0e38bf67821e3474011ab3fc2b02658c0c299a95a1ce34740dd2d24bbad2658c0ed38341b1ae3474000d6f4eaad2658c08873c3a519e34740deee40f8ab2658c08eacfc3218e34740d8481284ab2658c0e71fd84c19e34740ba1bfaddaa2658c0701d88d118e347400ea72787aa2658c0f3b3eca419e34740eb32a1eea82658c07ccb417518e347404be251cfa72658c05deedd301be3474086538b2da92658c098ece9341ce34740aa4313cda82658c06277cb1f1de34740d037b3a7ae2658c0e38bf67821e34740",-96.60422091,47.77425772)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.1,10.5,-12.5,19.0,0,EAVE)  # nave
    s.roof_gable(-7.1,10.5,-12.5,19.0,EAVE,16.5,axis='v',over=0.35)
    s.walls(-8.8,12.7,-2.7,7.5,0,EAVE)  # transepts
    s.roof_gable(-8.8,12.7,-2.7,7.5,EAVE,16.0,axis='u',over=0.35)
    s.prism([(-4.5,19.0),(7.5,19.0),(9.2,23.2),(1.5,25.0),(-6.2,23.2)],0,9.5,mat='wall',cap='roof')  # apse
    for u,h in ((-5.5,29.9),(1.7,37.5),(9.0,29.9)):
        s.walls(u-2.4,u+2.4,-15.2,-10.4,0,h-11.5)
        s.cyl(u,-12.8,2.55,h-11.5,h-7.5,mat='wall',seg=8)
        s.cone(u,-12.8,2.75,h-7.5,h,mat='roof',seg=8)
    # Stage 2: openings/features
    for t in (0.12,0.30,0.70,0.88):
        s.win(((-7.1,-12.5),(-7.1,19.0)),t,1.5,3.0,9.2,'gothic')
        s.win(((10.5,19.0),(10.5,-12.5)),t,1.5,3.0,9.2,'gothic')
    s.win(((-8.8,-2.7),(-8.8,7.5)),0.5,2.6,3.0,9.6,'gothic')
    s.win(((12.7,7.5),(12.7,-2.7)),0.5,2.6,3.0,9.6,'gothic')
    for u in (-5.5,1.7,9.0):
        t=(u+8.8)/21.5
        s.win(((-8.8,-15.2),(12.7,-15.2)),t,2.0,0.6,4.6,'gothic')
        s.win(((-8.8,-15.2),(12.7,-15.2)),t,1.7,7.0,13.5,'gothic')
    # Stage 3: materials/refinement
    for v in (-10,-5,0.5,6,11.5,17):
        s.box(-7.75,-7.0,v-0.4,v+0.4,0,10.2,mat='wall'); s.box(10.4,11.15,v-0.4,v+0.4,0,10.2,mat='wall')
    for u,h in ((-5.5,29.9),(1.7,37.5),(9.0,29.9)):
        s.column(u,-12.8,h-0.5,h+1.6,0.07,mat='accent')  # gold cross finial (simplified)
        s.pyramid(u,-15.2,1.9,0.5,4.8,7.2,mat='wall')
    s.band(-7.1,10.5,-12.5,19.0,10.45,11.0,mat='trim',off=0.1)
    s.steps(((-8.8,-15.2),(12.7,-15.2)),0.49,w=3.4,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 37.5m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

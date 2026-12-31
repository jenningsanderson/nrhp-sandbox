#!/usr/bin/env python3
"""Larkin--Rice House (79000205), 180 Middle St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1813-15 three-story square brick house, east front facade: five Palladian windows in brick relieving arches (three second story, two flanking central door with circular fanlight), small square third-story windows, simple classical cornice, low roof with four chimneys and widow walk, rear covered walk/stable-carriage house (NumCBldg 2). Photo 1 eastern elevation viewed.
MATCH: Chosen 9f1b08db score33.7 dist6.3m area339.6m2, nearest; 15.3x14.6m square main block + rear ell converges with square-house description and 180 Middle St position south of Langley Boardman/Middle St Baptist candidates. Below 34: assumptive, identity_held. Rejected 64127408 Middle Street Baptist Church (named, 62.6m) and 82a9a249 Langley Boardman House (named, 34.9m); 6f508115 at 15.2m north is a neighbouring house, not the square Palladian block nearest the NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 70deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000205"; NAME="Larkin--Rice House"; GERS="9f1b08db-c90c-493d-a765-8dfb1fb84f51"
ANG=70; EAVE=9.5; TOTAL=12.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-70.7615929,43.0735242)
FOOTPRINTS=[{'gersId': '9f1b08db-c90c-493d-a765-8dfb1fb84f51', 'version': 3, 'outline': [[-70.7615742, 43.0734316], [-70.7615648, 43.0734505], [-70.761475, 43.0734267], [-70.7614099, 43.0735573], [-70.7615796, 43.0736024], [-70.7615813, 43.0735989], [-70.7616869, 43.073627], [-70.7617237, 43.073553], [-70.761649, 43.0735332], [-70.7616849, 43.073461], [-70.7615742, 43.0734316]]}]
UVPTS=[(-9.09, -4.93), (-6.87, -4.93), (-6.84, -12.7), (8.53, -12.73), (8.5, 1.94), (8.09, 1.94), (8.07, 11.07), (-0.64, 11.08), (-0.62, 4.63), (-9.12, 4.64)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008d9eb6a1bdb051c0193fe834668945403a72497abdb051c0fbaf73d3668945402f6ea301bcb051c09c93cd0b6689454071d696f0bab051c0e7f05a536a89454040d35cb8bdb051c01c74aecd6b894540b12f7ebfbdb051c0c34252b06b894540aa52697abfb051c0228d0a9c6c894540a405c314c0b051c0e7c2482f6a894540fe8172dbbeb051c0ca95308969894540dad60572bfb051c00744882b678945408d9eb6a1bdb051c0193fe83466894540",-70.7615929,43.0735242)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: square house stands alone; side wing suppressed and
    # rear stable/carriage house modelled detached with a clear gap
    # (covered walk removed), not as attached hip-roofed ells.
    # Palladian windows as triple-light units; sides regular sash.
    s.walls(-6.8,8.5,-12.7,1.9,0,9.5)
    s.roof_hip(-6.8,8.5,-12.7,1.9,9.5,11.8,4.2,over=0.35)
    # detached stable/carriage house, lower, gabled, carriage doors
    s.walls(-0.6,8.1,3.6,11.1,0,4.6); s.roof_gable(-0.6,8.1,3.6,11.1,4.6,6.6,axis='v',over=0.3)
    for t in (0.3,0.7): s.win(((-0.6,3.6),(8.1,3.6)),t,2.0,0.1,3.1,'door')
    for t in (0.3,0.7): s.win(((8.1,3.6),(8.1,11.1)),t,0.85,1.3,3.4)
    F=((-6.8,-12.7),(8.5,-12.7))
    def palladian(t,h0,h1):
        s.win(F,t,1.15,h0,h1,'arch')
        s.win(F,t-0.062,0.42,h0+0.25,h1-0.75); s.win(F,t+0.062,0.42,h0+0.25,h1-0.75)
    for t in (0.18,0.82): palladian(t,1.2,4.3); palladian(t,5.0,8.1)
    palladian(0.5,5.0,8.1)
    s.win(F,0.5,1.4,0.5,3.6,'door'); s.win(F,0.5,1.2,3.7,4.6,'disc')
    for t in (0.18,0.5,0.82): s.win(F,t,0.95,8.35,9.25)
    for seg in (((8.5,-12.7),(8.5,1.9)),((-6.8,1.9),(-6.8,-12.7))):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,0.95,1.5,3.9); s.win(seg,t,0.95,5.3,7.7); s.win(seg,t,0.8,8.35,9.25)
    s.band(-6.8,8.5,-12.7,1.9,9.05,9.5,mat='trim',off=0.16)
    s.band(-6.8,8.5,-12.7,1.9,0,0.7,mat='roof',off=0.07)
    for u,v in ((-5.2,-10.8),(6.9,-10.8),(-5.2,-0.2),(6.9,-0.2)): s.chimney(u,v,10.2,12.6,0.95,mat='wall')
    s.box(-1.8,3.6,-7.6,-3.4,11.55,11.75,mat='trim')
    s.rail(((-1.8,-7.6),(3.6,-7.6)),11.75,12.45,n=10); s.rail(((3.6,-3.4),(-1.8,-3.4)),11.75,12.45,n=10)
    s.steps(F,0.5,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 12.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

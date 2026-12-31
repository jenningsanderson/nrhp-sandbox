#!/usr/bin/env python3
"""Stonum (9th and Washington Sts., New Castle). Evidence: Section 7: oldest portion 'to the right-rear which is now occupied by the kitchen, dates from around 1730'; 'Two and one-half stories with a four-bay facade, the plan was basically L-shaped'; 'In 1850, a room was added in the northwest corner, in the crook of the L'; 'Most of the original brick superstructure has been stuccoed and painted yellow, the roofs are of sheet metal, and there is a large cinder-block front porch which was added in the 1920s'; 'wooden cornice with its modillion course, and the exceptionally high 9 over 9 windows of the facade'. Photos viewed: four-bay front with full-width porch on stone/cinder-block piers, tall shuttered windows, dormer in front roof slope, large chimney at gable, deep side elevation. MATCH: Top candidate chosen: exact name, point-in-footprint, polygon-overlap 1.00, score 145. Identity confident. Footprint decomposed as main front block plus rear wing (L plan); front porch in photos projects beyond the footprint outline and is modelled projecting from the SE front face, flagged here. Frame u at 45 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000524"; NAME='Stonum'; GERS="168a51d0-a1d5-47b3-84ac-baebe550f0ae"
ANG=45; EAVE=6.8; TOTAL=9.8
WALL=[0.78, 0.66, 0.42, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.57652554285714, 39.6603449)
FOOTPRINTS=[
 {'gersId': '168a51d0-a1d5-47b3-84ac-baebe550f0ae', 'version': 2, 'outline': [[-75.5764948, 39.6602737], [-75.576396, 39.6603485], [-75.576527, 39.660451], [-75.5766174, 39.6603825], [-75.5765702, 39.6603456], [-75.5765786, 39.6603393], [-75.5764948, 39.6602737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001a14724ae5e452c057f43dd983d44340e5620cace3e452c038bbb54c86d44340b49080d1e5e452c025ce8aa889d443407ed3aa4ce7e452c0e42cec6987d443404936b286e6e452c05c07623486d44340b4a4eda9e6e452c0bbe188ff85d443401a14724ae5e452c057f43dd983d44340",-75.57652554285714,39.6603449)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-3.8,8.3,-7.7,2.9,0,0.35,mat='trim'); s.box(-2.8,8.3,2.7,8.6,0,0.35,mat='trim')
    s.walls(-3.7,8.2,-7.6,2.8,0,6.8)                      # main four-bay block
    s.roof_gable(-3.7,8.2,-7.6,2.8,6.8,9.8,axis="u",over=0.4)
    s.walls(-2.7,8.2,2.8,8.5,0,6.2)                       # rear wing (L plan)
    s.roof_gable(-2.7,8.2,2.8,8.5,6.2,8.9,axis="u",over=0.4)
def openings(s):
    # SE front (v=-7.6): four bays, door second from one end, tall 9/9 sash
    W(s,((-3.7,-7.6),(8.2,-7.6)),[0.14,0.38,0.62,0.86],1.05,3.9,6.4)
    W(s,((-3.7,-7.6),(8.2,-7.6)),[0.14,0.62,0.86],1.05,0.9,3.3)
    W(s,((-3.7,-7.6),(8.2,-7.6)),[0.38],1.15,0.15,3.0,"door")
    W(s,((8.2,-7.6),(8.2,8.5)),[0.18,0.45,0.72,0.92],0.95,1.0,3.3); W(s,((8.2,-7.6),(8.2,8.5)),[0.18,0.45,0.72],0.95,4.0,6.2)
    W(s,((-3.7,2.8),(-3.7,-7.6)),[0.3,0.7],0.95,1.0,3.3); W(s,((-3.7,2.8),(-3.7,-7.6)),[0.5],0.95,4.0,6.2)
    W(s,((-2.7,8.5),(8.2,8.5)),[0.25,0.55,0.85],0.95,1.0,3.2); W(s,((-2.7,8.5),(8.2,8.5)),[0.4,0.7],0.95,3.9,5.9)
    W(s,((-2.7,2.8),(-2.7,8.5)),[0.5],0.9,1.0,3.0)
def refine(s):
    s.band(-3.7,8.2,-7.6,2.8,6.5,6.8,mat='trim',off=0.1)  # modillion cornice course
    s.band(-2.7,8.2,2.8,8.5,5.95,6.2,mat='trim',off=0.09)
    # 1920s cinder-block front porch: flat/shed roof on square piers (projects past footprint)
    s.box(-3.85,8.35,-9.45,-7.45,3.4,3.6,mat='roof')
    for u in (-3.3,-0.4,2.5,5.4,7.9): s.box(u-0.24,u+0.24,-9.25,-8.75,0,3.4,mat='trim')
    s.box(-3.7,8.2,-9.3,-7.6,0,0.28,mat='trim')
    s.dormer(0.6,-6.4,"S",7.35,w=1.15,h=1.35,depth=1.5)   # front-slope dormer in photos
    s.chimney(7.6,1.5,8.2,10.6,w=0.95); s.chimney(-3.1,1.5,8.2,10.4,w=0.9); s.chimney(7.6,7.8,7.6,9.7,w=0.85)
    s.steps(((-3.7,-9.3),(8.2,-9.3)),0.38,w=2.0,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m, ridge 9.8 m (2.5 stories) from photos; Overture height 4.35 m/floors 2 not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

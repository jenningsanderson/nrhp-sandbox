#!/usr/bin/env python3
"""Woman's Club of Newport (15 N. Augustine St., Christiana Hundred, Newport).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). 1934 Tudor Revival clubhouse, now Newport Town Hall: 'one-story, T-plan', three-bay/two-bay gable-roofed front section facing north, broad south wing with slightly higher roof ending in clipped jerkinhead gable, brick vestibule/open porch with flared posts in east reentrant corner, rough polychrome brick, exterior chimney east gable end (stone base/brick stack), north central entrance under gabled half-timbered hood flanked by large windows, multi-pane metal casements throughout, wing east two large casements, west three, south central doorway flanked by large windows + attic window. Photo p.1 east/south-east viewed.
MATCH: Top candidate chosen: named 'Newport Town Hall', the nomination's other name ('now the Newport Town Hall'), point-in-footprint, T-plan footprint matches text. Anchor = footprint ring vertex-mean, unverified.
Frame u at 6 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="93000629"; NAME="Woman's Club of Newport"; GERS="b9dcde62-5c5e-46e7-93ac-bfccaa58e71b"
ANG=6; EAVE=3.6; TOTAL=7.6
WALL=[0.55, 0.34, 0.27, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.60606290999999, 39.71486149)
FOOTPRINTS=[
 {'gersId': 'b9dcde62-5c5e-46e7-93ac-bfccaa58e71b', 'version': 2, 'outline': [[-75.6061221, 39.714744], [-75.6060072, 39.7147541], [-75.6060166, 39.7148232], [-75.6059978, 39.7148242], [-75.6060138, 39.7149156], [-75.6060608, 39.7149098], [-75.606062, 39.7149187], [-75.6061024, 39.714915], [-75.6060997, 39.7149077], [-75.6061467, 39.7149026], [-75.6061221, 39.714744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000803859b4cae652c091813cbb7cdb4340fe486cd2c8e652c04917f60f7ddb43405275d9f9c8e652c006369d537fdb4340ab1cffaac8e652c0d7b1005c7fdb43402efb1aeec8e652c03ab3b85a82db4340ced83cb3c9e652c0824b112a82db43404b5645b8c9e652c040e6b97482db4340bc81b861cae652c0bd35b05582db434063676556cae652c04c94731882db43400345871bcbe652c0a669abed81db4340803859b4cae652c091813cbb7cdb4340",-75.60606290999999,39.71486149)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-6.7,5.1,-4.7,5.5,0,3.4); s.roof_gable(-6.7,5.1,-4.7,5.5,3.4,6.4,axis="u",over=0.45)  # front section
    s.walls(-6.4,3.5,-12.4,-4.6,0,3.8); s.roof_gable(-6.4,3.5,-12.4,-4.6,3.8,7.0,axis="v",over=0.45)  # south wing, jerkinhead clipped end approx.
    s.walls(3.5,5.1,-4.7,-0.6,0,2.9,mat='wall'); s.roof_hip(3.5,5.1,-4.7,-0.6,2.9,3.9,inset=0.7,over=0.25)  # vestibule/porch projection
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-6.7,5.5),(5.1,5.5),[0.18,0.82],1.9,0.95,2.95); s.win(((-6.7,5.5),(5.1,5.5)),0.5,1.35,0.15,2.85,"door")
    W((-6.7,5.5),(5.1,5.5),[0.62],0.75,1.5,2.6)  # small central window beside entrance
    for u in (-6.7,5.1):  # gable ends: two ground + attic (east south bay = chimney)
        p,q=((u,5.5),(u,-4.7)) if u<0 else ((u,-4.7),(u,5.5))
        W(p,q,[0.28,0.72] if u<0 else [0.72],1.15,0.95,2.9); W(p,q,[0.5],0.7,4.3,5.5)
    W((3.5,-12.4),(3.5,-4.6),[0.42,0.75],1.8,0.95,3.1)  # wing east casements
    W((-6.4,-4.6),(-6.4,-12.4),[0.22,0.5,0.78],1.8,0.95,3.1)  # wing west
    W((3.5,-12.4),(-6.4,-12.4),[0.18,0.82],1.7,0.95,3.1); s.win(((3.5,-12.4),(-6.4,-12.4)),0.5,1.3,0.15,2.9,"door")
    W((3.5,-12.4),(-6.4,-12.4),[0.5],0.7,4.6,5.7)
    s.win(((5.1,-4.7),(5.1,-0.6)),0.5,1.15,0.15,2.7,"door")
def refine(s):
    s.band(-6.7,5.1,-4.7,5.5,0,0.5,mat='trim',off=0.07); s.band(-6.4,3.5,-12.4,-4.6,0,0.5,mat='trim',off=0.07)
    s.roof_gable(-2.1,0.5,5.4,6.5,3.0,3.95,axis="v",over=0.12)  # half-timbered entrance hood
    s.box(-1.95,0.35,6.32,6.48,3.0,3.8,mat='trim')
    s.column(4.95,-4.5,0,2.9,0.14); s.column(4.95,-0.8,0,2.9,0.14)  # flared porch posts
    s.chimney(5.35,-3.4,0,7.6,w=1.05,mat='wall')  # east gable chimney, stone base
    s.box(4.75,5.95,-4.0,-2.8,0,1.1,mat='trim')
    s.steps(((-2.1,5.5),(0.5,5.5)),0.5,w=2.0,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Front eave 3.4/ridge 6.4, wing eave 3.8/ridge 7.0 (slightly higher, text), chimney 7.6 m from photo; Overture height 4.14 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

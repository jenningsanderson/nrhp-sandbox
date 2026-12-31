#!/usr/bin/env python3
"""Holy Trinity (7th and Church Sts., Wilmington).
Evidence: NPS Text + Photos pp.1-4 viewed. Holy Trinity (Old Swedes) Church 1698-99: 'measuring 66 x 36 ft, rectangular with hooded gable ends, native graystone, walls 3 ft thick and 20 ft high', 'large arched porch of stone and brick added on south side' (1749), 'tower and belfry, stone and brick, 12x14 ft and 34 ft in height, added at west end' (1802), steep shingled gable roof; photos show brick tower, white belfry/cupola with dome, arched windows/door, gabled south porch with large arch.
MATCH: Top candidate chosen: Overture name 'Old Swedes Church', religious/church class, score 68.5, dist 1.5 m, polygon-overlap 1.00, area 372.2 m2. Footprint south strip (v-11.1) extends beyond porch along nave, likely merged porch/wall; porch modelled mid-south only per photos.
Frame u at 3.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="66000261"; NAME="Holy Trinity"; GERS="9988390d-119e-4321-848c-671f29d1322c"
ANG=3.7; EAVE=6.1; TOTAL=14.8
WALL=[0.42, 0.38, 0.34, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.13, 0.16, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.54056487333334, 39.73853471333334)
FOOTPRINTS=[
 {'gersId': '9988390d-119e-4321-848c-671f29d1322c', 'version': 2, 'outline': [[-75.5406943, 39.7385391], [-75.5406913, 39.7385], [-75.540643, 39.7384938], [-75.5406417, 39.7384691], [-75.5405787, 39.7384701], [-75.5405733, 39.738434], [-75.5403856, 39.7384433], [-75.540402, 39.7385947], [-75.5404419, 39.7385928], [-75.5404449, 39.7386092], [-75.5404888, 39.7386062], [-75.5404848, 39.7385908], [-75.5406538, 39.7385794], [-75.5406547, 39.7385591], [-75.5406943, 39.7385391]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000008de843bc9ae252c09ca8007388de4340d5aeaeaf9ae252c04a0c022b87de4340edf318e599e252c03ea6fff686de4340a516a5df99e252c0a4cdcc2786de4340825a67d798e252c07449303086de4340d025c1c098e252c092205c0185de4340adce7bad95e252c0a4b95f4f85de43405a2c45f295e252c0ddbf68458ade4340d7789f9996e252c0d18778358ade43408fb234a696e252c02a430bbf8ade4340adf6555e97e252c0b9cfe0a58ade43400cff8e4d97e252c03090b1248ade4340525d65129ae252c0e93f10c589de434070bb2b169ae252c0e454c61a89de43408de843bc9ae252c09ca8007388de4340",-75.54056487333334,39.73853471333334)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def massing(s):
    s.walls(-7.0,14.3,-6.8,5.7,0,6.1); s.roof_gable(-7.0,14.3,-6.8,5.7,6.1,11.0,axis="u",over=0.4)
    s.walls(-11.0,-7.0,-3.1,3.2,0,8.8); s.roof_hip(-11.0,-7.0,-3.1,3.2,8.8,9.7,inset=1.4,over=0.3)
    s.walls(-10.3,-7.7,-1.9,1.9,9.5,12.1,mat='trim'); s.cone(-9.0,0.0,2.0,12.1,14.5,mat='roof',seg=8)
    s.walls(1.0,7.0,-11.1,-6.8,0,4.1); s.roof_gable(1.0,7.0,-11.1,-6.8,4.1,6.9,axis="v",over=0.35)
def openings(s):
    for u in (-4.5,-0.5,9.5,12.5): winS(s,-6.8,-7.0,14.3,u,1.15,1.6,4.9,"arch")
    for u in (-4.5,0.5,5.5,10.5): winN(s,5.7,-7.0,14.3,u,1.15,1.6,4.9,"arch")
    winE(s,14.3,-6.8,5.7,-0.55,1.5,1.7,5.2,"arch")
    winW(s,-11.0,-3.1,3.2,0.05,1.5,0.1,3.1,"arch"); winW(s,-11.0,-3.1,3.2,0.05,0.95,4.2,6.0,"arch"); winW(s,-11.0,-3.1,3.2,0.05,0.85,6.9,8.4)
    winS(s,-11.1,1.0,7.0,4.0,2.7,0.05,3.7,"arch")
    winS(s,-3.1,-11.0,-7.0,-9.0,0.9,4.4,6.2,"arch"); winN(s,3.2,-11.0,-7.0,-9.0,0.9,4.4,6.2,"arch")
    winW(s,-10.3,-1.9,1.9,0.0,0.9,10.0,11.8,"arch"); winS(s,-1.9,-10.3,-7.7,-9.0,0.9,10.0,11.8,"arch"); winN(s,1.9,-10.3,-7.7,-9.0,0.9,10.0,11.8,"arch")
def refine(s):
    s.band(-11.0,-7.0,-3.1,3.2,8.45,8.8,mat='trim',off=0.12)
    s.cone(-9.0,0.0,0.14,14.4,14.8,mat='trim',seg=8)
    for u in (-6.2,1.8,8.2,13.6): s.box(u-0.35,u+0.35,-7.45,-6.75,0,2.6,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave walls 6.1 m (20 ft text), ridge 11.0 m; tower+belfry/cupola 14.8 m (34 ft tower text + cupola in photos); Overture height 3.33 m not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

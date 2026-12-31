#!/usr/bin/env python3
"""Learned, Benjamin, House (83004042), Upper Jaffrey Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form, Section 7 equivalent) + Photos PDF, cache-cheshire-6. 1767-70 1.5-story 5-bay Cape farmhouse, 9/6 windows, double shed dormers (8/8, c.1900), aluminum siding 1979, small 1-story ell on east end (not in footprint, omitted), original fireplaces. Photo 1 viewed: white clapboard, grey gable roof, two wide shed dormers each paired sash, central door with sidelights, two brick chimneys, ell right/east.
MATCH: Chosen 42d94948 v4 score31.3 dist8.7m area102.7m2 (12.6x8.2m rectangle = main Cape block); nearest by far, next 39.6m 277m2 rejected as oversize/other farmstead building. Assumptive identity_held: score<34, no road/name evidence in candidate, but <=25m nearest with size/form convergence. Anchor = footprint ring vertex-mean, never NRHP point [-72.05980484999998, 42.89613357600007].
Frame: u at 121.0deg from east, dimensions explicit per footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004042"; NAME="Learned, Benjamin, House"; GERS="42d94948-3176-4f25-b806-8df9925faa99"
ANG=121.0; EAVE=3.0; TOTAL=5.9
WALL=[0.93,0.92,0.88,1]; ROOF=[0.42,0.42,0.44,1]; ACCENT=[0.45,0.26,0.2,1]; TEXTURE="clapboard"
ANCHOR=(-72.05998514999999, 42.89612855)
FOOTPRINTS=[{'gersId': '42d94948-3176-4f25-b806-8df9925faa99', 'version': 4, 'outline': [[-72.0599817, 42.8961965], [-72.0600686, 42.8961584], [-72.0599886, 42.8960606], [-72.0599017, 42.8960987], [-72.0599817, 42.8961965]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1f67bbdd60352c014252191b67245400e21f829d80352c091048651b572454080c86cdad60352c0f81d1e1db2724540639ef06dd50352c07b3eb95cb3724540f1f67bbdd60352c014252191b6724540",-72.05998514999999,42.89612855)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: 1-storey east ell added (photo; outside main-block footprint,
    # documented fragment), chimneys slimmed, roof pitch softened 6.2->5.9.
    s.walls(-6.3,6.3,-4.1,4.1,0,EAVE)
    s.roof_gable(-6.3,6.3,-4.1,4.1,EAVE,TOTAL,axis='u',over=0.35)
    # east ell, set back from front face
    s.walls(6.3,10.0,-3.0,2.4,0,2.7)
    s.roof_gable(6.3,10.0,-3.0,2.4,2.7,4.2,axis='u',over=0.3)
    for t in (0.3,0.7):
        s.win(((6.3,2.4),(10.0,2.4)),t,0.85,0.9,2.35)
        s.win(((10.0,-3.0),(6.3,-3.0)),t,0.85,0.9,2.35)
    s.win(((10.0,2.4),(10.0,-3.0)),0.5,0.85,0.9,2.35)
    s.chimney(8.2,-0.3,3.6,4.9,w=0.55,mat='accent')
    F=((-6.3,4.1),(6.3,4.1)); Bk=((6.3,-4.1),(-6.3,-4.1))
    for u in (-4.8,-2.4,2.4,4.8): s.win(F,(u+6.3)/12.6,0.95,0.9,2.55)
    s.win(F,0.5,1.15,0.15,2.5,'door')
    for u in (-3.6,3.6):  # double shed dormers, paired 8/8 sash
        s.walls(u-1.5,u+1.5,1.1,3.7,3.2,4.8)
        s.roof_shed_v(u-1.5,u+1.5,1.1,3.7,5.25,4.75,over=0.15)
        for du in (-0.72,0.72): s.win(((u-1.5,3.7),(u+1.5,3.7)),(du+1.5)/3.0,0.85,3.45,4.65)
    for u in (-4.8,-1.6,1.6,4.8): s.win(Bk,(6.3-u)/12.6,0.9,0.9,2.5)
    for seg in (((-6.3,-4.1),(-6.3,4.1)),((6.3,4.1),(6.3,2.4))):
        s.win(seg,0.3,0.85,0.9,2.5); s.win(seg,0.7,0.85,0.9,2.5)
    s.win(((-6.3,-4.1),(-6.3,4.1)),0.5,0.75,3.4,4.7)
    s.chimney(-2.8,0,4.4,6.6,w=0.65,mat='accent'); s.chimney(3.4,0,4.4,6.6,w=0.6,mat='accent')
    s.band(-6.3,6.3,-4.1,4.1,0,0.45,mat='trim',off=0.05)
    s.band(-6.3,6.3,-4.1,4.1,2.72,3.0,mat='trim',off=0.07)
    s.steps(F,0.5,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 6.2m from 1.5-story Cape form + photo proportion; Overture height 3.35m not used as ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Ricks, Ferdinand A., House (82002482), S. Collins and E. Calhoun Sts., Reynolds.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga14). 1905, remodeled c.1925, two-story Georgian Revival, buff brick stretcher bond, low-pitched hipped green-tile roof, projecting modillion cornice, one-story sunrooms flanking (north screened, south enclosed), rear central stair tower with one-story service/bedroom wing, four exterior end chimneys plus fifth in back wing, three-bay west front, central doorway with leaded sidelights and elliptical fanlight under one-story semicircular portico with balcony above, 1/1 sash, stone lintels first floor/flat arches second, triple windows flanking entry (Photos 1-4 viewed).
MATCH: score 90.0 point-in-footprint, margin 58.3 over 16.3m2 neighbour; stepped 20.0x19.9m outline fits west-front main block + south sunroom + rear east wing. Identity high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW; dimensions in metres from footprint outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002482"; NAME='Ricks, Ferdinand A., House'; GERS="ed6a70ff-9660-4c45-ba29-e1fcc0215d82"
ANG=0; EAVE=7.1; TOTAL=8.7
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.25, 0.42, 0.36, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-84.09293347,32.55768703)
FOOTPRINTS=[
 {'gersId': 'ed6a70ff-9660-4c45-ba29-e1fcc0215d82', 'version': 4, 'outline': [[-84.092908, 32.5577707], [-84.0929078, 32.5577798], [-84.093043, 32.5577818], [-84.0930467, 32.5576033], [-84.092977, 32.5576022], [-84.0929762, 32.5576384], [-84.0929038, 32.5576373], [-84.0929037, 32.5576441], [-84.0928356, 32.5576431], [-84.0928329, 32.5577696], [-84.092908, 32.5577707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005a626534f20555c06195c10765474040c6a28e33f20555c049af175465474040ca87a06af40555c0eaa6de64654740400c60257af40555c022d2808b5f474040ef91cd55f30555c0bd9646825f4740409b937252f30555c0347ff1b16047404025abc722f20555c0cf43b7a8604740405a4b5c22f20555c05727c2e160474040e479ba04f10555c087ab5ed9604740408b5f67f9f00555c0fc5987fe644740405a626534f20555c06195c10765474040",-84.09293347,32.55768703)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main block (west front at u=-10.6), south sunroom, rear wing, stair tower
    s.walls(-10.6,2.8,-5.5,10.4,0,7.1); s.roof_hip(-10.6,2.8,-5.5,10.4,7.1,8.7,inset=4.2,over=0.45)
    s.walls(-10.6,-4.0,-9.4,-5.5,0,3.4); s.roof_hip(-10.6,-4.0,-9.4,-5.5,3.4,4.0,inset=1.8,over=0.3)
    s.walls(2.8,9.4,-4.9,9.1,0,3.6); s.roof_hip(2.8,9.4,-4.9,9.1,3.6,4.5,inset=2.6,over=0.3)
    s.walls(2.4,4.6,0.8,4.1,0,7.9); s.pyramid(3.5,2.45,1.35,1.9,7.9,8.8)
    W=((-10.6,-5.5),(-10.6,10.4))
    for t in (0.225,0.31,0.395,0.605,0.69,0.775): s.win(W,t,0.95,1.0,3.25)  # triple windows
    for t in (0.31,0.69): s.win(W,t,1.15,4.45,6.65)
    s.win(W,0.5,1.55,0.2,3.1,'door'); s.win(W,0.5,1.2,4.3,6.6,'door')
    N=(( -10.6,10.4),(2.8,10.4)); S=((2.8,-5.5),(-10.6,-5.5))
    for t in (0.18,0.42,0.66,0.88):
        s.win(N,t,1.0,1.1,3.1); s.win(N,t,1.0,4.5,6.6); s.win(S,t,1.0,1.1,3.1); s.win(S,t,1.0,4.5,6.6)
    SW=((-10.6,-9.4),(-10.6,-5.5)); SS=((-4.0,-9.4),(-10.6,-9.4))
    for t in (0.25,0.55,0.85): s.win(SW,t,1.3,0.8,2.9)
    for t in (0.3,0.7): s.win(SS,t,1.3,0.8,2.9)
    E=((9.4,9.1),(9.4,-4.9)); RS=((9.4,-4.9),(2.8,-4.9))
    for t in (0.2,0.45,0.7,0.9): s.win(E,t,1.0,1.0,2.9)
    s.win(RS,0.5,1.1,0.2,2.7,'door'); s.win(RS,0.2,1.0,1.0,2.9)
    s.band(-10.6,2.8,-5.5,10.4,6.82,7.1,mat='trim',off=0.09)  # modillion cornice (brackets below)
    s.brackets(((-10.6,-5.5),(-10.6,10.4)),6.82,n=14)
    s.cyl(-10.6,2.45,2.35,3.32,3.58,mat='trim',seg=20)  # semicircular portico roof/balcony deck
    for a in (105,142,180,218,255):
        u=-10.6+2.08*math.cos(math.radians(a)); v=2.45+2.08*math.sin(math.radians(a))
        s.column(u,v,0.25,3.32,0.14)
        s.column(u,v,3.58,4.45,0.035)  # balcony balusters (sparse)
    # Stage 5 fix: open balcony rail -- balusters + segmented top rail, no solid disc
    for a in range(95,270,14):
        u=-10.6+2.08*math.cos(math.radians(a)); v=2.45+2.08*math.sin(math.radians(a))
        s.column(u,v,3.58,4.45,0.03,mat='accent')
        s.box(u-0.28,u+0.28,v-0.05,v+0.05,4.42,4.52,mat='accent')
    s.win(W,0.5,1.5,3.05,3.55,'disc')  # elliptical fanlight approximated
    for v in (-0.55,6.45):  # shutters beside upper front windows
        s.box(-10.72,-10.58,v-0.95,v-0.62,4.45,6.65,mat='accent'); s.box(-10.72,-10.58,v+0.62,v+0.95,4.45,6.65,mat='accent')
    for u,v in ((-9.6,10.25),(-1.0,10.25),(-9.6,-5.35),(-1.0,-5.35)): s.chimney(u,v,6.4,9.3,0.85)
    s.chimney(6.0,-4.4,3.4,5.4,0.75)
    # Stage 5 fix: projecting screened north sunroom (flanking, Photos 3-4), mirror of south
    s.box(-10.6,-4.0,10.4,14.2,0,0.35,mat='trim')
    s.box(-10.6,-4.0,10.4,14.2,0.35,0.85,mat='wall')  # low sunroom wall
    s.box(-10.68,-10.52,10.4,14.2,0.85,3.05,mat='accent')  # west screen
    s.box(-10.6,-4.0,14.04,14.2,0.85,3.05,mat='accent')  # north screen
    s.box(-4.16,-4.0,10.4,14.2,0.85,3.05,mat='accent')  # east screen
    for u,v in ((-10.55,14.1),(-7.3,14.1),(-4.05,14.1)): s.column(u,v,0.35,3.05,0.09)
    s.roof_hip(-10.6,-4.0,10.4,14.2,3.05,3.75,inset=1.6,over=0.3)
    s.steps(W,0.5,w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.1m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

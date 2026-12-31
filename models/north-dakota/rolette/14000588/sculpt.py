#!/usr/bin/env python3
"""U.S. Inspection Station-St. John (1931), ND 30 at Canadian border.
Evidence read: Section 7 (Photos PDF NOT digitized - placeholder):
rectangular 1.5-story side-gabled wood frame, English bond brick veneer,
faces northeast onto curving ND 30; two 1-story hipped-roof 4-bay garage
wings either side, painted metal clapboard; wood shingle roofs; 1/1 metal
double-hung windows first level; centred front brick kiosk addition across
three middle bays, 4 window bays front, storefront aluminium door + sidelight
+ transom at side facing south/southeast; exposed end front bays jack arch +
concrete keystone/sills, commemorative plaque; ogee cornice; flat-roofed
two-lane porte-cochere on thin metal columns (groups of three at outer
corners) on concrete islands, fascia lettering not modelled; garage doors
metal shiplap, inner bays converted (pedestrian entry south, window/office
north), expanded bay south wing end, paired windows north wing end; rear
paired windows + slit windows, basement rear entry, rear shed dormer four
bays, centred brick chimney; gable ends paired small windows, cornice
returns; wings rear four window bays each. Noncontributing garage behind,
flagpole, paving not modelled.
Match: named 'United States Customs and Border Protection', score 36.6,
3.4m, 272.4m2 complex outline 40m long axis NW-SE. Anchor = ring vertex-mean.
Frame u SE along long axis (ang -45), v NE to front/porte-cochere.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="14000588"; NAME='U.S. Inspection Station--St. John, North Dakota'; GERS="906913ef-1745-487f-a744-49516e01ecf7"
ANG=-45; EAVE=5.2; TOTAL=8.6
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-99.65858851666667,48.99871983333333)
FOOTPRINTS=[
 {"gersId": "906913ef-1745-487f-a744-49516e01ecf7", "version": 3, "outline": [[-99.6583722, 48.998604], [-99.6585273, 48.9987092], [-99.6586067, 48.9987604], [-99.6587613, 48.9988628], [-99.6588263, 48.9988207], [-99.6584373, 48.9985619], [-99.6583722, 48.998604]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001ee626c522ea58c0d0d38041d27f48407c41b04f25ea58c06f1bfcb3d57f48404c5bb79c26ea58c01b457b61d77f4840b5d7272529ea58c0729879bcda7f4840a90fc9352aea58c0af88505bd97f4840dc7d33d623ea58c00cc457e0d07f48401ee626c522ea58c0d0d38041d27f4840",-99.65858851666667,48.99871983333333)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-7,7,-5,5,0,5.2)                           # central 1.5-story brick block
    s.roof_gable(-7,7,-5,5,5.2,8.0,axis="u",over=0.4)  # side gable, wood shingle
    s.walls(-19,-7,-4.5,4.5,0,3.6,mat="trim")          # garage wings: painted metal clapboard, distinct from brick centre
    s.walls(7,19,-4.5,4.5,0,3.6,mat="trim")
    s.roof_hip(-19,-7,-4.5,4.5,3.6,5.4,inset=3.0,over=0.35)
    s.roof_hip(7,19,-4.5,4.5,3.6,5.4,inset=3.0,over=0.35)
    s.walls(-4.2,4.2,5,6.7,0,3.5)                      # front kiosk addition
    s.box(-4.4,4.4,4.9,6.9,3.5,3.75,mat="roof")
    s.box(-8.5,8.5,6.7,12.0,4.15,4.5,mat="trim")       # flat light-membrane porte-cochere canopy
def identity(s):
    for u in (-3.15,-1.05,1.05,3.15):                  # kiosk front window bays
        s.win(((-4.2,6.7),(4.2,6.7)),(u+4.2)/8.4,1.15,1.0,3.0)
    s.win(((4.2,5),(4.2,6.7)),0.5,1.3,0.15,3.1,"door")  # storefront entry, side
    for u in (-5.9,5.9):                               # exposed end front bays, jack arch + keystone
        s.win(((-7,5),(7,5)),(u+7)/14,1.25,1.1,3.4,"arch")
        s.box(u-0.78,u+0.78,4.95,5.18,0.92,1.1,mat="trim")  # concrete sill
    # innermost bays converted: south (+u) pedestrian entry, north (-u) window/office
    s.win(((7,4.5),(19,4.5)),(8.8-7)/12,1.15,0.12,2.75,"door")
    s.box(-9.7,-7.9,4.5,4.64,0.1,3.0,mat="trim")
    s.win(((-19,4.5),(-7,4.5)),(-8.8+19)/12,1.35,1.0,2.8)
    for wing in (-1,1):                                # remaining 3 shiplap garage doors each wing
        for i in range(1,4):
            u=wing*(8.8+i*2.9)
            s.box(u-1.22,u+1.22,4.48,4.62,0.05,2.98,mat="accent")
            s.box(u-1.12,u+1.12,4.6,4.72,0.14,2.88,mat="trim")  # light shiplap door
            for z in (0.85,1.55,2.25): s.box(u-1.12,u+1.12,4.7,4.76,z,z+0.07,mat="accent")
        for i in range(4):                             # wing rear window bays
            u=wing*(8.8+i*2.9)
            s.win(((19,-4.5),(-19,-4.5)),(19-u)/38,1.0,1.2,2.8)
    s.win(((-19,-4.5),(-19,4.5)),0.5,2.2,1.2,2.9)      # north wing end paired windows
    s.win(((19,4.5),(19,-4.5)),0.5,2.6,0.1,3.1,"door")  # expanded south wing end bay
    for u in (-4.5,-2.8,2.8,4.5):                      # rear paired windows
        s.win(((7,-5),(-7,-5)),(7-u)/14,1.05,1.1,3.3)
    for u in (-0.5,0.5):                               # rear slit windows
        s.win(((7,-5),(-7,-5)),(7-u)/14,0.45,1.6,3.3)
    for seg in [((7,5),(7,-5)),((-7,-5),(-7,5))]:      # gable-end paired small windows
        s.win(seg,0.42,0.7,5.9,7.0); s.win(seg,0.58,0.7,5.9,7.0)
    s.walls(-3.6,3.6,-5.7,-3.3,5.25,7.15)              # rear shed dormer raised, four clear bays
    s.roof_shed_v(-3.6,3.6,-5.7,-3.3,6.35,7.55,over=0.2)
    for u in (-2.7,-0.9,0.9,2.7):
        s.win(((3.6,-5.7),(-3.6,-5.7)),(3.6-u)/7.2,0.95,5.55,7.0)
    s.win(((7,-5),(-7,-5)),(7-(-6.0))/14,1.05,0.1,2.35,"door")  # basement rear entry
    s.steps(((7,-5),(-7,-5)),(7-(-6.0))/14,w=1.5,top=0.35,n=2)
def finish(s):
    for u in (-8.2,-4.1,0,4.1,8.2):                    # porte-cochere columns
        s.column(u,11.6,0,4.15,0.09,mat="trim")
    for du in (-0.35,0,0.35):                          # groups of three at outer corners
        s.column(-8.2+du,11.6,0,4.15,0.08,mat="trim")
        s.column(8.2+du,11.6,0,4.15,0.08,mat="trim")
    s.box(-8.5,8.5,11.85,12.05,3.55,4.15,mat="accent")  # fascia lettering band (lettering not modelled)
    s.box(-8.5,8.5,11.15,12.0,0,0.18,mat="trim"); s.box(-8.5,8.5,8.85,9.7,0,0.18,mat="trim")  # concrete porte islands
    s.band(-7,7,-5,5,4.95,5.25,mat="trim",off=0.09)    # ogee cornice approx
    s.box(-6.5,-5.3,5.02,5.16,0.5,1.5,mat="trim")      # commemorative plaque
    s.chimney(0,-1.5,7.4,8.6,1.0,mat="wall")           # centred rear brick chimney

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central 1.5-story eave 5.2m/ridge 8.0m, garage wings eave 3.6m/hip 5.4m, chimney 8.6m from Section 7 + form; Photos PDF not digitized, text-only. No Overture height. Porte-cochere modelled per text, extends NE beyond chosen footprint (separate Overture roof polygon).',photo_credit='NRHP nomination Text PDF (Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

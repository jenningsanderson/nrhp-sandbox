#!/usr/bin/env python3
"""Burke County World War Memorial Hall (1931 Art Deco), 101 1st St, Flaxton.
Section 7 viewed (Photos PDF not digitized): two-story brick 50x100ft, entrance
SW on First St up five concrete steps between concrete walls, double doors,
limestone architrave inscription (lettering not modelled), 4ft vertical brick
pilasters corners/centre with limestone geometric detail, cloistered entry
pilasters, pair 6/6 windows each level either side of entry with brick triangles
above, three narrow 4-lite centre windows, stepped brick parapet, flat tar roof;
NW Davis Ave side five bays pilasters, paired/triple windows, overhead door NE
bay; NE rear projected entry shed roof; SW side boarded windows, 1-story
concrete-block bathroom addition first bay; stucco concrete foundation windows.
Match: certain: point-in-footprint, plan 31.7x14.0m in frame vs nomination 50x100ft, SW front on First St. Chosen e67d877c-3a69-434f-9442-bddada7ca73b v4 score 90.0 0.0m 448.7m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows, sculptor does not self-judge)."""
import sys
from pathlib import Path
REF="100001952"; NAME='Burke County World War Memorial Hall'; GERS="e67d877c-3a69-434f-9442-bddada7ca73b"
ANG=45; EAVE=8.6; TOTAL=9.4
WALL=[0.52, 0.34, 0.27, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-102.392789025,48.899556175)
FOOTPRINTS=[
 {"gersId": "e67d877c-3a69-434f-9442-bddada7ca73b", "version": 4, "outline": [[-102.3925666, 48.899611], [-102.3927015, 48.8997013], [-102.3930115, 48.8995014], [-102.3928765, 48.899411], [-102.3925666, 48.899611]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f20a9cf1f9959c0990f087426734840c5e57805229959c097d5856929734840ecdcb419279959c065daa3dc227348407cb779e3249959c0d2544fe61f7348401f20a9cf1f9959c0990f087426734840",-102.392789025,48.899556175)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-15.8,15.8,-7.0,7.0,0,8.6)                  # 50x100ft hall block
    s.box(-16.0,16.0,-7.2,7.2,8.6,9.0,mat="wall")       # parapet, flat roof
    s.box(-15.2,15.2,-6.4,6.4,8.95,9.05,mat="roof")
    s.walls(-17.2,-15.8,-2.2,2.2,0,4.6)                 # cloistered SW entry projection
    s.box(-17.4,-15.6,-2.5,2.5,4.6,5.0,mat="trim")
    s.walls(15.8,17.4,-2.0,2.0,0,5.6)                   # NE rear projected entry
    s.roof_shed_u(15.8,17.6,-2.0,2.0,6.2,5.6,over=0.2)
    s.walls(-15.8,-10.5,-9.0,-7.0,0,3.2)                # SW bathroom addition
    s.roof_shed_v(-15.8,-10.5,-9.0,-7.0,3.2,3.8,over=0.2)

def identity(s):
    s.win(((-17.2,-2.2),(-17.2,2.2)),0.5,1.9,1.0,3.6,"door") # double front doors
    for v in (-4.6,4.6):                                # facade window pairs, 2 levels
        for d in (-0.85,0.85):
            s.win(((-15.8,7.0),(-15.8,-7.0)),(7.0-(v+d))/14.0,1.15,2.2,4.6)
            s.win(((-15.8,7.0),(-15.8,-7.0)),(7.0-(v+d))/14.0,1.15,5.6,7.9)
    for v in (-1.5,0,1.5):                              # three narrow centre windows
        s.win(((-15.8,7.0),(-15.8,-7.0)),(7.0-v)/14.0,0.75,5.8,7.9)
    for u in (-12.6,-6.3,0,6.3,12.6):                   # NW five bays
        for d in (-1.1,0,1.1):
            s.win(((-15.8,7.0),(15.8,7.0)),(u+d+15.8)/31.6,1.1,3.4,6.6)
        s.win(((-15.8,7.0),(15.8,7.0)),(u+15.8)/31.6,1.4,0.7,2.0)
    for u in (-6.3,0,6.3,12.6):                         # SW side windows
        s.win(((15.8,-7.0),(-15.8,-7.0)),(15.8-u)/31.6,1.6,3.4,6.6)
    s.win(((15.8,-7.0),(-15.8,-7.0)),(15.8-12.6)/31.6,3.0,0.4,3.2,"door") # overhead door zone
    s.win(((17.4,-2.0),(17.4,2.0)),0.5,1.1,0.4,2.8,"door")   # rear door

def finish(s):
    for v in (-6.6,-2.4,2.4,6.6):                       # facade pilasters
        s.box(-16.15,-15.8,v-0.6,v+0.6,0,9.2,mat="wall")
        s.box(-16.3,-16.1,v-0.45,v+0.45,7.6,8.5,mat="trim")  # limestone detail
    for u in (-15.6,-9.45,-3.15,3.15,9.45,15.6):        # NW bay pilasters
        s.box(u-0.55,u+0.55,7.0,7.35,0,8.9,mat="wall")
    s.box(-16.2,-15.85,-2.6,2.6,4.95,5.75,mat="trim")   # inscription architrave block
    s.box(-16.05,-15.8,-1.2,1.2,8.9,9.4,mat="trim")     # stepped centre badge
    s.steps(((-17.2,-2.2),(-17.2,2.2)),0.5,w=3.2,top=1.0,n=5)
    s.band(-15.8,15.8,-7.0,7.0,0,1.5,mat="accent",off=0.05)  # stucco foundation

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story hall+basement parapet 8.6m, stepped centre 9.4m; interior ceiling 19ft. Frame u NE long axis, front -u (SW). Photos not digitized; Text-PDF figures viewed.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""First Presbyterian Church of Steele (1922, Harry Wild Jones), Mitchell Ave N, Steele.
Section 7 + Photos #1-6 viewed: one-story light-tan stucco Richardsonian Romanesque/
Gothic/Craftsman, faces east; rectangular main block, steep side-gable asphalt roof,
wide eaves exposed rafters, three triangular gable dormers each E/W slope; square
bell tower attached to east wall behind gabled vestibule, parapet, dark shingle
cladding, wide gothic louver + white cross each side; rose window 74in in north
gable, inset gothic-arch window series in south gable; E/W sanctuary windows
63x76in leaded stained glass (three pairs + two singles each wall), basement
paired sash; red brick chimney NW corner; five concrete steps (now facing south).
Match: assumptive reassignment: unnamed N-S rectangle 7.9x19.8m matches stucco nave, rose N/gothic S gables, E tower; Depot-named 15.3x21.5m footprint rejected as moved depot, 5.5x18.8m W building rejected as house. Chosen 63cdee44-578e-43f3-85c8-be2500362606 v1 score 29.2 10.8m 153.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD 3.0). Stage-5 fix: dark-shingle tower, wide pale louvers + larger crosses, regular 3-pair+2-single stained-glass rhythm, paired basement sash, concrete (not blue) basement, wall baseColorFactor."""
import sys
from pathlib import Path
REF="04000467"; NAME='First Presbyterian Church of Steele'; GERS="63cdee44-578e-43f3-85c8-be2500362606"
ANG=0; EAVE=5.6; TOTAL=11.4
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.25, 0.35, 0.42, 1]; TEXTURE="stucco"
ANCHOR=(-99.91610725000001,46.854847125)
FOOTPRINTS=[
 {"gersId": "63cdee44-578e-43f3-85c8-be2500362606", "version": 1, "outline": [[-99.9160556, 46.8547598], [-99.9160554, 46.8549386], [-99.9161589, 46.8549303], [-99.9161591, 46.8547598], [-99.9160556, 46.8547598]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000055d4aaa7a0fa58c0be77e5c4686d4740c014d4a6a0fa58c0448bc7a06e6d47401e5cf058a2fa58c0036e275b6e6d4740b31bc759a2fa58c0be77e5c4686d474055d4aaa7a0fa58c0be77e5c4686d4740",-99.91610725000001,46.854847125)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-3.9,3.9,-9.7,10.1,0,5.6)                    # stucco nave block
    s.roof_gable(-3.9,3.9,-9.7,10.1,5.6,9.2,axis="v",over=0.55)  # steep side gable, ridge N-S
    s.walls(3.9,6.6,-9.2,-4.6,0,11.0,mat="roof")         # dark-shingled bell tower, E wall S end
    s.box(3.75,6.75,-9.35,-4.45,11.0,11.4,mat="roof")   # tower parapet (dark shingle)
    s.walls(6.6,8.3,-8.3,-5.5,0,3.6)                    # gabled entry vestibule
    s.roof_gable(6.6,8.3,-8.3,-5.5,3.6,5.0,axis="u",over=0.3)
    s.band(-3.9,3.9,-9.7,10.1,0,1.1,mat="trim",off=0.05)    # concrete basement

def identity(s):
    for v in (-7.3,-6.1,-3.4,-0.6,0.6,3.4,6.1,7.3):    # 3 pairs + 2 singles, regular rhythm
        s.win(((3.9,-9.7),(3.9,10.1)),(v+9.7)/19.8,0.95,2.2,4.6,"gothic")
        s.win(((-3.9,10.1),(-3.9,-9.7)),(10.1-v)/19.8,0.95,2.2,4.6,"gothic")
    s.win(((-3.9,10.1),(3.9,10.1)),0.5,1.9,4.9,6.8,"disc")   # north rose window
    for u in (-1.8,1.8):
        s.win(((-3.9,10.1),(3.9,10.1)),(u+3.9)/7.8,1.0,2.4,4.2)
    s.win(((3.9,-9.7),(-3.9,-9.7)),0.5,2.6,2.0,6.4,"gothic") # south gothic series
    for u in (-2.2,2.2):
        s.win(((3.9,-9.7),(-3.9,-9.7)),(3.9-u)/7.8,0.9,0.5,1.3)
    for v in (-6.7,-3.4,0.0,3.4,6.7):                   # basement paired sash under bays
        for d in (-0.45,0.45):
            s.win(((3.9,-9.7),(3.9,10.1)),(v+d+9.7)/19.8,0.7,0.35,1.15)
            s.win(((-3.9,10.1),(-3.9,-9.7)),(10.1-v-d)/19.8,0.7,0.35,1.15)
    s.win(((8.3,-8.3),(8.3,-5.5)),0.5,1.7,0.4,3.0,"door")    # double entry doors
    for seg,t in [(((6.6,-9.2),(6.6,-4.6)),0.5),(((3.9,-9.2),(6.6,-9.2)),0.5),
                  (((6.6,-4.6),(3.9,-4.6)),0.5)]:      # tower louvers
        s.win(seg,t,2.1,7.4,10.3,"gothic",mat="trim")  # wide pale louver on dark tower
    for v in (-2.5,1.5,5.5):                            # triangular dormers E/W slopes
        s.dormer(2.6,v,"E",6.4,w=1.3,h=1.5,depth=1.6)
        s.dormer(-2.6,v,"W",6.4,w=1.3,h=1.5,depth=1.6)

def finish(s):
    s.chimney(-3.0,9.0,7.8,10.4,0.7,mat="roof")        # NW red brick chimney
    for u,v in ((5.25,-9.45),(5.25,-4.35),(6.85,-6.9)): # large white crosses above louvers
        s.box(u-0.1,u+0.1,v-0.1,v+0.1,10.3,11.35,mat="trim")
        s.box(u-0.45,u+0.45,v-0.1,v+0.1,10.85,11.05,mat="trim")
    s.steps(((8.3,-8.3),(8.3,-5.5)),0.5,w=2.4,top=0.4,n=3)
    s.band(3.9,6.6,-9.2,-4.6,6.9,7.25,mat="trim",off=0.07)   # tower string course

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 9.2m/tower parapet 11.4m from 2003 photos (basement+sanctuary, steep side gable); plan 7.9x19.8m footprint.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Indian Mission Church (Jct. of Rt. 5 and CR 48, Millsboro).
Evidence: Text Sec.7 (Nanticoke inventory item 1): 'wood frame, clapboard-covered, gothic style' church; 'The gable front has a large lancet window with intersecting tracery. The main entrance is through the base of a two-story, hipped-roof tower with a bracket cornice. The double door and window above form a lancet opening with y-tracery. Side windows are simple lancets. All windows have stained glass borders with textured glass center panes.' Photos PDF not digitized (placeholder); one photo embedded in Text PDF p.5 (view to northeast) viewed: white clapboard nave, steep dark gable, corner tower with steep hipped/pyramidal roof and cross, louvered upper tower openings, three SE side lancets, large gable-front lancet.
MATCH: Top candidate chosen: exact Overture name 'Indian Mission Church', score 48.0, dist 17.0 m, area 170.0 m2; next candidates score 0 at >210 m. Footprint in nave frame (u NE 40deg) reads nave u-3.7..9.9 x v-0.9..9.0 with tower block u-4.9..2.0 x v-6.5..1.4 attached at the SW/SE corner, matching the photo.
Frame u at 40 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003307"; NAME="Indian Mission Church"; GERS="fd30e443-6c78-4efb-b7f5-30821bedccb7"
ANG=40; EAVE=4.2; TOTAL=11.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.16, 0.20, 0.24, 1]; TEXTURE="clapboard"  # stage-5: dark stained glass/louvers, not blue
ANCHOR=(-75.23449274, 38.67347151)
FOOTPRINTS=[
 {'gersId': 'fd30e443-6c78-4efb-b7f5-30821bedccb7', 'version': 2, 'outline': [[-75.2345009, 38.6734301], [-75.2344748, 38.6734065], [-75.2344271, 38.6734387], [-75.2344687, 38.6734762], [-75.2343982, 38.6735238], [-75.2344735, 38.6735918], [-75.2345916, 38.6735121], [-75.2345346, 38.6734605], [-75.2345458, 38.6734529], [-75.2345122, 38.6734225], [-75.2345009, 38.6734301]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000007c18101002cf52c02dd21ff5325643401d6f97a201cf52c0f834272f32564340f4f285da00cf52c02d2e443d33564340e19b018901cf52c033d1d6773456434071cf4e6100cf52c0f009230736564340d591239d01cf52c048ed8f4138564340a57a7c8c03cf52c0eb7afda435564340f331699d02cf52c0eb5223f433564340821a63cc02cf52c0bc7262b433564340d560753f02cf52c0fef15eb5325643407c18101002cf52c02dd21ff532564340",-75.23449274,38.67347151)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.9,10.1,-1.1,9.2,0,0.35,mat='trim'); s.box(-5.0,-1.0,-4.6,-0.7,0,0.35,mat='trim')
    s.walls(-3.7,9.9,-0.9,9.0,0,4.2)  # nave
    s.roof_gable(-3.7,9.9,-0.9,9.0,4.2,8.0,axis="u",over=0.4)
    s.walls(-4.8,-1.2,-4.4,-0.8,0,8.2)  # stage-5: narrow 3.6m-square corner tower per Text p.5 photo (was 6.9x7.9 merged-footprint block swallowing nave front); excess merged footprint SE of tower not modelled as tower
    s.pyramid(-3.0,-2.6,2.0,2.0,8.2,11.2)  # steep hipped tower roof (photo)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="gothic": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-3.7,-0.9),(-3.7,9.0),[0.5],2.4,1.0,5.6)  # stage-5: centred on full gable width  # large gable-front lancet, intersecting tracery
    W((-4.8,-4.4),(-1.2,-4.4),[0.5],1.5,0.1,2.7,"door")  # double door, tower base
    W((-4.8,-4.4),(-1.2,-4.4),[0.5],1.1,3.1,5.4)  # lancet above door (y-tracery)
    W((-4.8,-4.4),(-1.2,-4.4),[0.5],0.65,6.3,7.8)  # pointed louvered upper tower opening (photo)
    W((-4.8,-4.4),(-4.8,-0.8),[0.5],0.65,6.3,7.8)
    W((-1.2,-4.4),(-1.2,-0.8),[0.5],0.65,3.4,5.6)
    for cu in (3.6,6.1,8.6):  # three SE side lancets (photo)
        s.win(((cu-0.55,-0.9),(cu+0.55,-0.9)),0.5,0.95,1.2,3.9,"gothic")
        s.win(((cu+0.55,9.0),(cu-0.55,9.0)),0.5,0.95,1.2,3.9,"gothic")  # NW inferred
    W((9.9,9.0),(9.9,-0.9),[0.5],1.4,1.2,4.6)  # rear gable lancet inferred
def refine(s):
    s.band(-4.8,-1.2,-4.4,-0.8,7.85,8.2,mat='trim',off=0.16)  # bracket cornice
    s.brackets(((-4.8,-4.4),(-1.2,-4.4)),7.85,n=5); s.brackets(((-4.8,-4.4),(-4.8,-0.8)),7.85,n=5)
    s.band(-4.8,-1.2,-4.4,-0.8,4.05,4.3,mat='trim',off=0.08)  # tower stage band (photo)
    s.box(-3.1,-2.9,-2.7,-2.5,11.2,11.75,mat='trim'); s.box(-3.3,-2.7,-2.68,-2.52,11.5,11.62,mat='trim')  # cross finial
    s.steps(((-4.8,-4.4),(-1.2,-4.4)),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 4.2/ridge 8.0 m, tower roof apex 11.2 m (total 11.4 with cross) from Text p.5 photo proportions (two-story tower above nave ridge); Overture height 2.67 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

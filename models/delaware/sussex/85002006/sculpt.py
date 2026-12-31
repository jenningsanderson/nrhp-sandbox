#!/usr/bin/env python3
"""Peter S. Faucett House (W. Laurel St., Georgetown).
Evidence: NPS Text Sec.7 + Photos 1-3 viewed (facade/west end, west end/rear, rear). Two-story single-pile wood frame, six bays, dark-gray sawn shingles, white trim/shutters, heavy corner pilasters, moulded box cornice with frieze + sawn brackets, Victorian Gothic cross gable with four-light lancet at center of front roof plane, uneven front openings (5 first floor incl. central-ish door with transom/sidelights, 6 second), six-over-six sash, panelled shutters first floor/louvered second; two joined three-bay houses; two-story rear wing one room deep from southwest portion with one-story lean-tos each side.
MATCH: Top candidate chosen (score 37.7, dist 2.3 m, 82.2 m2): clean 11.2x7.2 m rectangle = six-bay single-pile front core, facade SW. Candidate 1360559b (99.7 m2, 11.4 m NE) rejected as neighbouring house along Laurel St. Footprint covers front core only; rear wing/lean-tos are absent from Overture and are modelled inferred behind the west portion, flagged. Identity probable-confident.
Frame u at -47 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002006"; NAME="Peter S. Faucett House"; GERS="2b0a4ddc-40a2-4baa-8a6c-15dcfa808663"
ANG=-47; EAVE=5.6; TOTAL=8.4
WALL=[0.27, 0.27, 0.29, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.12, 0.15, 0.2, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.3879967, 38.690216725)
FOOTPRINTS=[
 {'gersId': '2b0a4ddc-40a2-4baa-8a6c-15dcfa808663', 'version': 4, 'outline': [[-75.3880106, 38.6902762], [-75.3880721, 38.6902308], [-75.3879828, 38.6901572], [-75.3879213, 38.6902027], [-75.3880106, 38.6902762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001660692ad5d852c0841a74f85a5843405d7f5c2cd6d852c091589c7b59584340465acfb5d4d852c0aa8c351257584340ff3adcb3d3d852c0320ee48f585843401660692ad5d852c0841a74f85a584340",-75.3879967,38.690216725)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.8,5.8,-3.8,3.8,0,0.35,mat='trim')
    s.walls(-5.6,5.6,-3.6,3.6,0,5.6)
    s.roof_gable(-5.6,5.6,-3.6,3.6,5.6,8.2,axis="u",over=0.4)
    # rear wing (Sec.7 + rear photo; absent from Overture footprint, inferred)
    # one room deep (Sec.7): 3.4 m projection, not 4.8; still beyond Overture outline, flagged
    s.walls(-5.2,-1.8,3.6,7.0,0,5.2); s.roof_gable(-5.2,-1.8,3.6,7.0,5.2,7.3,axis="v",over=0.35)
    s.walls(-6.3,-5.2,3.9,6.7,0,2.7); s.roof_shed_u(-6.3,-5.2,3.9,6.7,2.7,3.4)  # lean-to, SW side
    s.walls(-1.8,-0.7,3.9,6.7,0,2.7); s.roof_shed_u(-1.8,-0.7,3.9,6.7,3.4,2.7)  # lean-to, NE side
def openings(s):
    F=((-5.6,-3.6),(5.6,-3.6))
    for u in (-4.4,-2.6,-0.6,4.3): s.win(((-5.6,-3.6),(5.6,-3.6)),(u+5.6)/11.2,0.95,0.95,2.75)
    s.win(F,(2.2+5.6)/11.2,1.15,0.1,2.85,"door",mat='trim')
    for u in (-4.6,-3.0,-1.2,0.8,2.8,4.5): s.win(F,(u+5.6)/11.2,0.9,3.55,5.25)  # uneven six, Sec.7
    for seg in (((-5.6,3.6),(-5.6,-3.6)),((5.6,-3.6),(5.6,3.6))):
        for t in (0.3,0.7):
            s.win(seg,t,0.9,0.95,2.75); s.win(seg,t,0.9,3.55,5.25)
        s.win(seg,0.5,0.65,6.35,7.35)  # attic light, gable end (Photo 1 west end)
    for seg in (((-5.2,7.0),(-5.2,3.6)),((-1.8,3.6),(-1.8,7.0))):
        for t in (0.35,0.75): s.win(seg,t,0.85,3.3,4.9)
    s.win(((-5.2,7.0),(-1.8,7.0)),0.5,0.9,0.95,2.7); s.win(((-5.2,7.0),(-1.8,7.0)),0.5,0.85,3.3,4.9)
def refine(s):
    for u in (-5.6,5.6):
        for v in (-3.6,3.6): s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,5.6,mat='trim')  # corner pilasters
    s.band(-5.6,5.6,-3.6,3.6,5.15,5.62,mat='trim',off=0.13)  # box cornice + frieze
    s.brackets(((-5.6,-3.6),(5.6,-3.6)),5.15,n=11)
    for u in (-4.4,-2.6,-0.6,4.3,-4.6,-3.0,-1.2,0.8,2.8,4.5):  # white shutters, front
        h0,h1=(0.95,2.75) if u in (-4.4,-2.6,-0.6,4.3) else (3.55,5.25)
        s.box(u-0.78,u-0.52,-3.72,-3.6,h0,h1,mat='trim'); s.box(u+0.52,u+0.78,-3.72,-3.6,h0,h1,mat='trim')
    s.dormer(1.8,-3.45,'S',5.35,w=1.7,h=1.9,depth=2.3)  # Victorian Gothic cross gable
    s.win(((0.95,-3.45),(2.65,-3.45)),0.5,0.7,5.65,7.05,"gothic")
    s.chimney(-4.7,0,7.4,8.4,0.8)  # one chimney evidenced (Photos 1-2, SW end); unevidenced NE chimney removed, top = stated total

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.2 m, cross-gable 8.4 m from Photos 1-3 proportions (two-story single-pile, steep roof); Overture height 5.15 m is below ridge, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Briggs, Joseph, House--Coventry Town Farm (87000997), Coventry, Kent County, RI.
Evidence: Coventry Town Farm ca.1790/1851: 2.5-story clapboard gable roof, main body rectangular five bays facing Town Farm Rd, 1.5-story gable ell rear (1851 Greek Revival, wide entablature cornice, corner pilasters, 6/6 first + short 3/3 second breaking entablature, entrances both sides 3-light transom, 3 small 3/3 at SE end), Greek-key cornice, splayed lintel caps, central entrance triangular pediment broken by semicircular fanlight, fluted pilasters dentils/modillions, 6/6 sash, rubblestone foundation. Photo ph-01 front+side: white clapboard, center chimney (rebuilt), 5 bays.
Match: Chosen 8b85935f score37.6 dist2.4m area181.7, plan main SW block + rear ell NE converges. Rejected 81d16e49 (213.7m2 dist33.9 neighbour). Identity: confident/assumptive nearest, merged main+ell.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -23 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="87000997"; NAME="Briggs, Joseph, House--Coventry Town Farm"; GERS="8b85935f-f181-41a8-b53a-a06e75b6b027"
ANG=-23; EAVE=6.0; TOTAL=8.6
WALL=[0.9, 0.88, 0.83]; ROOF=[0.25, 0.24, 0.23]; ACCENT=[0.47, 0.40, 0.35]; TEXTURE="clapboard"
ANCHOR=(-71.61472332, 41.70841364)
FOOTPRINTS=[
 {'gersId': '8b85935f-f181-41a8-b53a-a06e75b6b027', 'version': 4, 'outline': [[-71.6147109, 41.7084005], [-71.6146357, 41.7083769], [-71.6145873, 41.7084628], [-71.6147139, 41.7085026], [-71.6147575, 41.7084251], [-71.6147973, 41.7084376], [-71.6148376, 41.7083661], [-71.6147464, 41.7083375], [-71.6147109, 41.7084005]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000aaff626c57e751c02bfc19deacda44400f9df93056e751c0f55e2118acda44405d82f86555e751c05f37b6e8aeda44406239f87857e751c0c4109436b0da4440205ed72f58e751c0301576acadda4440d34ac6d658e751c0dda05115aeda44407916ce7f59e751c02b8c88bdabda44405cd5480158e751c0e4839ecdaada4440aaff626c57e751c02bfc19deacda4440",-71.61472332,41.70841364)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main block SW, rear ell NE
    s.walls(-6.7,1.5,-8.5,0.1,0,6.0); s.roof_gable(-6.7,1.5,-8.5,0.1,6.0,8.6,axis="u")
    # stage-5 ell subordinated: true 1.5-story, stepped roof/walls, plan kept
    s.walls(-3.1,2.6,0.0,9.4,0,3.9); s.roof_gable(-3.1,2.6,0.0,9.4,3.9,5.6,axis="u")
    s.walls(2.6,8.3,0.0,9.4,0,3.6); s.roof_gable(2.6,8.3,0.0,9.4,3.6,5.2,axis="u")
    # STAGE2
    for u in (-5.9,-4.7,-0.5,0.7):  # paired, symmetric about door u=-2.6
        s.win(((-6.7,-8.5),(1.5,-8.5)),(u+6.7)/8.2,0.85,1.1,3.1,mat="roof"); s.win(((-6.7,-8.5),(1.5,-8.5)),(u+6.7)/8.2,0.85,3.8,5.7,mat="roof")
    s.win(((-6.7,-8.5),(1.5,-8.5)),0.5,0.85,3.8,5.7,mat="roof"); s.win(((-6.7,-8.5),(1.5,-8.5)),0.5,1.15,0.4,2.7,"door",mat="roof")
    s.win(((-6.7,-8.5),(1.5,-8.5)),0.5,1.0,2.8,3.5,"arch",mat="roof")
    for v in (-6.5,-4.2,-1.9):
        s.win(((1.5,-8.5),(1.5,0.1)),(v+8.5)/8.6,0.9,1.1,3.1,mat="roof"); s.win(((1.5,-8.5),(1.5,0.1)),(v+8.5)/8.6,0.9,3.8,5.7,mat="roof")
        s.win(((-6.7,0.1),(-6.7,-8.5)),(v+8.5)/8.6,0.9,1.1,3.1,mat="roof"); s.win(((-6.7,0.1),(-6.7,-8.5)),(v+8.5)/8.6,0.9,3.8,5.7,mat="roof")
    for u in (-1.5,1.5,7.0):
        s.win(((-3.1,0.0),(8.3,0.0)),(u+3.1)/11.4,0.9,1.0,2.9,mat="roof"); s.win(((-3.1,9.4),(8.3,9.4)),(u+3.1)/11.4,0.9,1.0,2.9,mat="roof")
        s.win(((-3.1,0.0),(8.3,0.0)),(u+3.1)/11.4,0.8,3.05,3.8,mat="roof"); s.win(((-3.1,9.4),(8.3,9.4)),(u+3.1)/11.4,0.8,3.05,3.8,mat="roof")
    for seg in [((-3.1,0.0),(8.3,0.0)),((-3.1,9.4),(8.3,9.4))]:  # ell entrances + 3-light transoms
        s.win(seg,(4.5+3.1)/11.4,1.05,0.35,2.65,"door",mat="roof"); s.win(seg,(4.5+3.1)/11.4,1.0,2.75,3.05,mat="roof")
    s.steps(((-3.1,0.0),(8.3,0.0)),(4.5+3.1)/11.4,w=1.7,top=0.35,n=3)
    s.steps(((-3.1,9.4),(8.3,9.4)),(4.5+3.1)/11.4,w=1.7,top=0.35,n=3)
    for v in (2.2,4.7,7.2): s.win(((8.3,0.0),(8.3,9.4)),v/9.4,0.65,1.2,2.4,mat="roof")
    s.chimney(-2.6,-4.2,7.4,9.4,w=1.0,mat="accent")
    s.steps(((-6.7,-8.5),(1.5,-8.5)),0.5,w=1.8,top=0.4,n=3)
    # STAGE3
    s.band(-6.7,1.5,-8.5,0.1,5.72,6.02,mat="trim",off=0.09); s.band(-6.7,1.5,-8.5,0.1,0,0.5,mat="accent",off=0.07)
    s.band(-3.1,2.6,0.0,9.4,3.58,3.92,mat="trim",off=0.1); s.band(2.6,8.3,0.0,9.4,3.3,3.62,mat="trim",off=0.1); s.band(-3.1,8.3,0.0,9.4,0,0.5,mat="accent",off=0.07)
    for u in (-3.85,-1.35): s.box(u-0.13,u+0.13,-8.72,-8.48,0.4,3.1,mat="trim")
    s.pyramid(-2.6,-8.85,1.05,0.45,3.55,4.15,mat="trim")
    # stage-5 splayed lintels, dentil/Greek-key bands, ell corner pilasters
    for u in (-5.9,-4.7,-0.5,0.7):
        s.box(u-0.65,u+0.65,-8.68,-8.44,3.13,3.35,mat="trim"); s.box(u-0.6,u+0.6,-8.66,-8.45,5.73,5.92,mat="trim")
    s.brackets(((-6.7,-8.5),(1.5,-8.5)),5.72,n=14)
    s.brackets(((-3.1,0.0),(8.3,0.0)),3.58,n=16); s.brackets(((-3.1,9.4),(8.3,9.4)),3.58,n=16)
    for (u,v) in [(-3.1,0.0),(8.3,0.0),(-3.1,9.4),(8.3,9.4)]:
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.5,3.55,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 8.6m 2.5 stories photo; Overture h4.91 under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

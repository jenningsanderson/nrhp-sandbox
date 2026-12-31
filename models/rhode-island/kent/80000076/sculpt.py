#!/usr/bin/env python3
"""Isaac Bowen House (80000076), Coventry, Kent County, RI.
Evidence: 1795 main block two-and-one-half-storey gable-roof centre-chimney timber frame, clapboards, five-bay facade facing south on Maple Valley Rd; mid-18th-c. ell at northeast corner (not in chosen footprint, flagged).
Evidence: Six-panel entrance, fluted Ionic pilasters, raised pediment with dentils round semicircular fanlight with keystone; splayed lintels except under eaves, second-storey front/rear windows abut eaves cornice mitered round frames; fieldstone foundation.
Evidence: Photos viewed: barn/garage from south (ph.1), farmyard/barn (ph.3), interior parlour (ph.5); exterior house form from Section 7.
Match: REASSIGNED/UNMATCHED in candidates file (0 candidates; nearest Overture footprint 273m from NPS centroid of huge circumscribed polygon 490x714m). Chosen from overture-ri-candidates.json: 4b65a147 v2, 11.6x9.5m rectangle h7.72m at (-71.69880,41.71671), inside NPS polygon, at published Isaac Bowen House coords 41.7167,-71.6990 / 1670 Maple Valley Rd (Parker Woodland caretaker house), size/height converging with 2.5-storey five-bay main block; barn cluster footprints immediately north (11bf8c6a, 2e3569d7). NE ell not in footprint. Identity provisional/unverified, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000076"; NAME="Isaac Bowen House"; GERS="4b65a147-13a3-4a39-b252-4d7873ab15cd"
ANG=-7; EAVE=6.2; TOTAL=9.0
WALL=[0.88, 0.85, 0.78]; ROOF=[0.3, 0.28, 0.26]; ACCENT=[0.35, 0.22, 0.18]; TEXTURE="clapboard"
ANCHOR=(-71.698799875, 41.71670655)
FOOTPRINTS=[
 {'gersId': '4b65a147-13a3-4a39-b252-4d7873ab15cd', 'version': 2, 'outline': [[-71.6987219, 41.7167411], [-71.6988601, 41.7167571], [-71.6988778, 41.716672], [-71.6987397, 41.716656], [-71.6987219, 41.7167411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef5f0fdcb7ec51c07b19202cbedb4440ad7eb61fbaec51c081d657b2bedb4440a1b9f369baec51c0befa78e8bbdb4440aefab726b8ec51c0b83d4162bbdb4440ef5f0fdcb7ec51c07b19202cbedb4440",-71.698799875,41.71670655)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-5.8,5.8,-4.7,4.7,0,6.2); s.roof_gable(-5.8,5.8,-4.7,4.7,6.2,9.0,axis="u")
    s.chimney(0,0,7.6,10.0,w=1.25,mat="accent")
    # stage-2 identity/openings
    for u in (-4.6,-2.3,2.3,4.6):
        s.win(((u-0.75,-4.7),(u+0.75,-4.7)),0.5,0.95,1.1,3.2); s.win(((u-0.75,-4.7),(u+0.75,-4.7)),0.5,0.95,4.0,6.05)
    s.win(((-0.65,-4.7),(0.65,-4.7)),0.5,1.1,0.15,3.0,"door"); s.win(((-0.65,-4.7),(0.65,-4.7)),0.5,0.95,4.3,6.05)
    for u in (-4.6,-2.3,0,2.3,4.6):
        s.win(((u-0.75,4.7),(u+0.75,4.7)),0.5,0.9,1.1,3.2); s.win(((u-0.75,4.7),(u+0.75,4.7)),0.5,0.9,4.0,6.05)
    for v in (-2.4,0,2.4):  # stage-5 west end now matches east, both floors
        s.win(((5.8,v-0.7),(5.8,v+0.7)),0.5,0.9,1.1,3.2); s.win(((-5.8,v-0.7),(-5.8,v+0.7)),0.5,0.9,1.1,3.2)
        s.win(((5.8,v-0.7),(5.8,v+0.7)),0.5,0.9,4.0,6.0); s.win(((-5.8,v-0.7),(-5.8,v+0.7)),0.5,0.9,4.0,6.0)
    s.win(((-0.45,-4.7),(0.45,-4.7)),0.5,0.85,3.05,3.65,"arch")  # fanlight clear of door/upper window
    # stage-3 materials/refinement
    s.band(-5.8,5.8,-4.7,4.7,5.95,6.22,mat="trim",off=0.1); s.band(-5.8,5.8,-4.7,4.7,0,0.65,mat="roof",off=0.08)
    # stage-5 Ionic pilasters (fluted strips+capitals), dentils, flattened raised pediment
    for u in (-1.08,-0.94,0.82,0.96): s.box(u,u+0.11,-4.86,-4.7,0.15,3.68,mat="trim")
    for u in (-1.18,0.72): s.box(u,u+0.46,-4.9,-4.68,3.55,3.72,mat="trim")
    for i in range(8): s.box(-0.88+i*0.24,-0.78+i*0.24,-4.94,-4.8,3.72,3.84,mat="trim")
    s.box(-0.95,0.95,-4.95,-4.68,3.84,3.98,mat="trim"); s.pyramid(0,-4.82,0.98,0.13,3.98,4.32)
    for u in (-4.6,-2.3,0,2.3,4.6): s.box(u-0.65,u+0.65,-4.86,-4.68,3.2,3.38,mat="trim")
    s.steps(((-0.65,-4.7),(0.65,-4.7)),0.5,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 9.0m from documented storeys/form and nomination photos; Overture height 7.719456672668457.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

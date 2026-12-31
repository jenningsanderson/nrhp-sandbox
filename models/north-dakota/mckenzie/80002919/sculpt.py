#!/usr/bin/env python3
"""Grassy Butte Post Office (80002919), Grassy Butte, McKenzie County, ND.
Evidence: 1914 Ukrainian log/clay-plaster post office: rectangular corner-notched juniper log, wattle-and-daub/clay-straw plaster (later clay-cement over chicken wire), low-pitch pole roof tin/tar/earth/scoria, east-west axis.
Evidence: Entries at both ends flanked by tall double-sash windows; single south window, north facade unbroken; west entry sheltered by frame ante-room with shed roof and south door; earth bank insulated north/west walls.
Evidence: Photos: pale plaster, white ante-room, small brick chimney.
Match: Chosen 3e5e1fee nearest 2.6m, 10.1x6.6m, size/form convergence with photos; no name evidence, flagged assumptive. Next candidate 23.5m/167m2 rejected as too large/far.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80002919"; NAME="Grassy Butte Post Office"; GERS="3e5e1fee-b989-4c78-929d-558788675e49"
ANG=0; EAVE=2.6; TOTAL=3.15
WALL=[0.78, 0.7, 0.58]; ROOF=[0.45, 0.38, 0.3]; ACCENT=[0.2, 0.16, 0.12]; TEXTURE="stucco"
ANCHOR=(-103.2469922, 47.39431355)
FOOTPRINTS=[
 {'gersId': '3e5e1fee-b989-4c78-929d-558788675e49', 'version': 4, 'outline': [[-103.2470588, 47.3942831], [-103.2469247, 47.3942841], [-103.2469256, 47.394344], [-103.2470597, 47.394343], [-103.2470588, 47.3942831]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000198cb6cfcfcf59c0c9ee5dde77b24740c6c4419dcdcf59c0996ac1e677b24740e42208a1cdcf59c0d9af3bdd79b2474036ea7cd3cfcf59c00934d8d479b24740198cb6cfcfcf59c0c9ee5dde77b24740",-103.2469922,47.39431355)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-3.2,5.05,-3.3,3.3,0,2.6); s.roof_gable(-3.2,5.05,-3.3,3.3,2.6,3.15,axis="u",over=0.8)  # stage-5 low-pitch pole roof
    s.walls(-5.05,-3.2,-2.7,2.7,0,2.35); s.roof_shed_u(-5.05,-3.2,-2.7,2.7,2.15,2.65,over=0.35)

    s.win(((5.05,-3.3),(5.05,3.3)),0.5,1.05,0.1,2.25,"door")
    for v in (-2.1,2.1): s.win(((5.05,-3.3),(5.05,3.3)),(v+3.3)/6.6,0.95,0.75,2.35)
    s.win(((-5.05,-2.7),(-5.05,2.7)),0.62,0.95,0.75,2.2)
    s.win(((-5.05,-2.7),(-3.2,-2.7)),0.5,0.95,0.1,2.15,"door")
    s.win(((-3.2,-3.3),(5.05,-3.3)),(1.2+3.2)/8.25,0.95,0.85,2.3)

    s.chimney(0.8,0,3.0,4.1,w=0.55,mat="accent")
    for u,v in ((-3.2,-3.3),(-3.2,3.3),(5.05,-3.3),(5.05,3.3)): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,2.6,mat="accent")
    s.box(-3.4,5.2,3.3,3.95,0,0.55,mat="wall"); s.box(-5.7,-5.05,-2.9,2.9,0,0.5,mat="wall")  # pale earth bank N/W
    s.brackets(((-3.2,-3.85),(5.05,-3.85)),2.55,n=10); s.brackets(((5.05,3.85),(-3.2,3.85)),2.55,n=10)
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for k in range(11):                                      # exposed pole ends under eaves
        u=-3.0+k*0.8
        s.box(u-0.11,u+0.11,-3.95,-3.55,2.42,2.64,mat="accent")
        s.box(u-0.11,u+0.11,3.55,3.95,2.42,2.64,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.6m/ridge 3.5m low pitch from photos (door scale).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

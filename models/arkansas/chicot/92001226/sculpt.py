#!/usr/bin/env python3
"""Epstein, Sam, House (92001226), 488 Lake Shore Dr., Lake Village.
Evidence: Two-story wood-frame Colonial Revival with Craftsman additions, T-plan: gable-roof front section intersected at rear by gable ell, asphalt shingles, novelty siding, brick piers, single-story gable front porch (stuccoed piers, square posts, half-timber/stucco pediment, bracketed cornice), wall dormer with triple diamond-pane windows behind porch, hipped dormer with diamond casements to north, two small interior brick chimneys through front gable peak + exterior chimney on rear ell gable end, three-sided pedimented bay on north, diamond panes in front windows, servant's quarters + garage also in nomination (not modelled).
MATCH: Chosen score 90.0 point-in-footprint, area 267.8m2, margin 62.5 over Carlton House footprint to south; distinct GERS from 91000692, no duplicate claim.
Frame: u along front facade at -90deg, front at +v, W=15.0m D=15m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001226"; NAME="Epstein, Sam, House"; GERS="2178b0c6-df9d-4ea3-9258-b652b35f0c03"
ANG=-90; EAVE=6.2; TOTAL=8.8; W=15.0; D=15
U0=-7.5; U1=7.5; V0=-8; V1=7
WALL=[0.83, 0.8, 0.72, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.42, 0.38, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-91.2830651,33.32623474)
FOOTPRINTS=[
 {'gersId': '2178b0c6-df9d-4ea3-9258-b652b35f0c03', 'version': 4, 'outline': [[-91.2831204, 33.3262107], [-91.2831218, 33.3261717], [-91.283036, 33.3261696], [-91.2830349, 33.3261997], [-91.2829813, 33.3261984], [-91.2829789, 33.3262678], [-91.2830044, 33.3262684], [-91.2830025, 33.3263221], [-91.2831834, 33.3263266], [-91.2831874, 33.3262124], [-91.2831204, 33.3262107]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000026b506a51ed256c0790db045c1a9404038f2e5aa1ed256c0bc3088febfa94040cde506431dd256c08679eaecbfa940401bc8693e1dd256c085bb69e9c0a940404b38995d1cd256c0f70082dec0a94040513d88531cd256c0725ead24c3a94040f1a77cbe1cd256c0efdbb529c3a94040eb8b84b61cd256c024bb2decc4a94040497144ad1fd256c04e68ed11c5a94040ea680bbe1fd256c05cc6f253c1a9404026b506a51ed256c0790db045c1a94040",-91.2830651,33.32623474)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V1-8,V1,0,EAVE)  # front section
    s.roof_gable(U0,U1,V1-8,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-4.5,4.5,V0,V1-6,0,5.6)  # rear ell
    s.roof_gable(-4.5,4.5,V0,V1-6,5.6,8.0,axis='v',over=0.35)
    s.box(0.5,6.5,V1,V1+2.6,0,0.35,mat='trim')  # front porch deck (south portion)
    # Openings/features

    s.win(F,0.72,1.2,0.25,2.7,'door')
    for t in (0.58,0.86): s.win(F,t,1.0,1.0,2.9)
    for t in (0.14,0.3): s.win(F,t,1.0,1.0,2.9); s.win(F,t,1.0,3.9,5.8)
    for seg in (Lf,Rt):
        for t in (0.72,0.88):
            s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,3.9,5.8)
    s.win(Bk,0.5,1.1,0.25,2.6,'door')
    for t in (0.3,0.7): s.win(Bk,t,1.0,3.6,5.2)
    # Materials/refinement

    for u in (0.8,3.5,6.2): s.box(u-0.3,u+0.3,V1+2.3,V1+2.6,0.35,1.1,mat='accent')  # stuccoed piers
    for u in (0.8,3.5,6.2): s.column(u,V1+2.45,1.1,3.1,0.11)
    s.roof_gable(0.5,6.5,V1,V1+2.6,3.1,4.5,axis='v',over=0.25)  # porch gable, stucco pediment simplified
    s.dormer(3.5,V1-0.2,'N',4.6,w=2.6,h=1.6,depth=1.6)  # wall dormer triple diamond windows simplified
    s.dormer(-4.5,V1-0.2,'N',4.6,w=2.2,h=1.5,depth=1.6)  # hipped dormer simplified as gable dormer
    s.chimney(-2.5,V1-4,7.6,9.4,0.7); s.chimney(2.5,V1-4,7.6,9.4,0.7); s.chimney(0,V0+0.3,6.8,8.6,0.8)
    s.prism([(U0,1.5),(U0,5.5),(U0-1.4,4.6),(U0-1.4,2.4)],0.6,4.6)  # north three-sided bay
    s.steps(F,0.72,w=2.2,top=0.35,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

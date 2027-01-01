#!/usr/bin/env python3
"""Armstrong House (315 North St., Ripley).
Evidence: Greek Revival brick house c.1848, single-pile two-story rectangle with two-story rear ell (modified T) and late two-story shed addition, five-bay front, centre trabeated doorway with 7-light transom and sidelights, interior end chimneys, paired gable-end openings, dentil brick cornice, 6/6 sash, stone lintels/lugsills, ashlar foundation, white-painted brick, standing-seam tin roof, front porch removed. Photo: white 5-bay front, dark shutters, low gable.
MATCH: Dist 3.8 m score 36.2, 175.1 m2 T footprint; accepted.
Frame u at 92 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004023"; NAME='Armstrong House'; GERS="14dbc22f-3348-4820-8ece-bf76ba230dfb"
ANG=92; EAVE=6.6; TOTAL=9.0
WALL=[0.92, 0.89, 0.83, 1]; ROOF=[0.46, 0.48, 0.47, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-81.7141305875, 38.820141025)
FOOTPRINTS=[
 {'gersId': '14dbc22f-3348-4820-8ece-bf76ba230dfb', 'version': 4, 'outline': [[-81.7141511, 38.8202031], [-81.7142262, 38.8202016], [-81.7142216, 38.8200638], [-81.7140566, 38.820067], [-81.7140587, 38.8201297], [-81.7140897, 38.8201291], [-81.7140909, 38.8201675], [-81.7141499, 38.8201664], [-81.7141511, 38.8202031]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c1b9d0a6b46d54c0f649496afc68434091bccee1b56d54c03d10b45dfc684340328683ceb56d54c016d1c0d9f76843408d1f741ab36d54c0b1c398f4f768434027fb4223b36d54c039fd8f02fa68434045fa48a5b36d54c0bc7f87fdf9684340c27751aab36d54c0fcdea63ffb684340443cc8a1b46d54c097a36c36fb684340c1b9d0a6b46d54c0f649496afc684340",-81.7141305875,38.820141025)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-8.3,6.9,-6.2,8.1,0,0.7,mat='trim')
    s.walls(-8.3,2.8,-6.2,8.1,0.7,6.6)
    s.roof_gable(-8.3,2.8,-6.2,8.1,6.6,9.0,axis='v',over=0.3)
    s.walls(2.8,6.9,1.6,8.1,0.7,6.1)
    s.roof_gable(2.8,6.9,1.6,8.1,6.1,8.2,axis='u',over=0.3)
    s.walls(2.8,6.9,-3.5,1.6,0.7,5.2); s.roof_shed_u(2.8,6.9,-3.5,1.6,5.2,6.0,over=0.2)
    W(((-8.3,-6.2),(-8.3,8.1)),[0.14,0.32,0.68,0.86],0.95,1.4,3.9); W(((-8.3,-6.2),(-8.3,8.1)),[0.14,0.32,0.5,0.68,0.86],0.9,4.5,6.3)
    W(((-8.3,-6.2),(-8.3,8.1)),[0.5],1.45,0.7,3.8,'door')
    W(((-8.3,8.1),(2.8,8.1)),[0.3,0.7],0.95,1.4,3.9); W(((-8.3,8.1),(2.8,8.1)),[0.3,0.7],0.9,4.5,6.3)
    W(((2.8,-6.2),(-8.3,-6.2)),[0.3,0.7],0.95,1.4,3.9); W(((2.8,-6.2),(-8.3,-6.2)),[0.3,0.7],0.9,4.5,6.3)
    W(((6.9,1.6),(6.9,8.1)),[0.35,0.7],0.9,1.4,3.7); W(((6.9,1.6),(6.9,8.1)),[0.35,0.7],0.85,4.3,5.9)
    s.band(-8.3,2.8,-6.2,8.1,6.3,6.6,mat='trim',off=0.08)
    s.chimney(-2.75,-5.9,7.2,9.7,w=0.95); s.chimney(-2.75,7.8,7.2,9.7,w=0.95)
    s.steps(((-8.3,-6.2),(-8.3,8.1)),0.5,w=2.0,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m / total 9.0 m from nomination description + photo proportion; Overture height 4.3940324783325195 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

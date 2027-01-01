#!/usr/bin/env python3
""" VanMeter, Garrett, House (Off Reynolds Gap Rd., Old Fields).
Evidence: Section7: ca.1830 two-story brick, stone foundation, Flemish front/American elsewhere, side-gable standing-seam metal, corbeled brick cornice, interior end chimneys N/S, two-story rear ell 3ft lower, 1-story brick summer kitchen north of ell, centered portico east, five-bay front 9/6 first 6/6 second, basement windows. Footprint 328m2 complex; model main+rear ell+summer kitchen.
MATCH: Top candidate score 90.0, dist 0.0m, area 328.3m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: complex footprint main+ell+kitchen.
Frame u at -46 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="01000264"; NAME='VanMeter, Garrett, House'; GERS="ba48b8ec-1a57-4a43-8420-967ac2694a54"
ANG=-46; EAVE=7.0; TOTAL=9.6
WALL=[0.57, 0.31, 0.25, 1]; ROOF=[0.48, 0.49, 0.5, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-78.93684408, 39.13731866)
FOOTPRINTS=[
 {'gersId': 'ba48b8ec-1a57-4a43-8420-967ac2694a54', 'version': 2, 'outline': [[-78.9368211, 39.1374248], [-78.9368871, 39.1374784], [-78.9369648, 39.1374208], [-78.9369116, 39.1373777], [-78.936949, 39.13735], [-78.9368644, 39.1372813], [-78.9369205, 39.1372397], [-78.9368521, 39.1371842], [-78.9368219, 39.1372066], [-78.9367987, 39.1371878], [-78.9367193, 39.1372466], [-78.9367486, 39.1372704], [-78.9367235, 39.137289], [-78.9368575, 39.1373978], [-78.9368211, 39.1374248]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000faac7ce0f4bb53c065d4c62297914340d6a24ff5f5bb53c005f467e4989143403460353bf7bb53c024e53801979143408e4f125cf6bb53c09059ac97959143404641f0f8f6bb53c0840d4faf9491434059b21996f5bb53c01aed026f92914340ed9c6681f6bb53c03f9b0b129191434017ac8262f5bb53c093437a408f9143404dabd7e3f4bb53c0cee561fc8f914340dcdb8882f4bb53c08134ad5e8f9143400cc28135f3bb53c05c3eed4b91914340b96466b0f3bb53c0bb5a93139291434042791f47f3bb53c0df8c9aaf92914340cae02879f5bb53c06cc5484096914340faac7ce0f4bb53c065d4c62297914340",-78.93684408,39.13731866)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): centred east portico enlarged/widened with
    # pediment, entablature, 4 columns and raised deck so it reads on the
    # five-bay front; main/ell roof pitch lowered (side-gable per photo);
    # interior end chimneys moved to the gable ends; corbeled cornice,
    # basement windows, summer-kitchen chimney.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-13.08,5.21,-9.8,3.47,0,7.0)
    s.roof_gable(-13.08,5.21,-9.8,3.47,7.0,8.9,axis='u',over=0.35)
    s.walls(-8.22,3.21,3.06,9.19,0,6.1)
    s.roof_gable(-8.22,3.21,3.06,9.19,6.1,7.9,axis='v',over=0.35)
    s.walls(2.36,11.79,3.47,8.57,0,3.6)
    s.roof_gable(2.36,11.79,3.47,8.57,3.6,5.2,axis='u',over=0.35)
    # centred portico (door centre u=-3.94)
    s.box(-7.5,-0.4,-12.5,-9.8,0,0.55,mat='trim')
    s.box(-7.65,-0.25,-12.65,-9.7,3.9,4.2,mat='trim')  # entablature
    s.roof_gable(-7.65,-0.25,-12.65,-9.7,4.2,5.55,axis='v',over=0.15)  # pediment
    # --- openings/features ---
    W(((5.21,-9.8),(-13.08,-9.8)),[0.1,0.3,0.7,0.9],1.05,1.0,3.6)
    W(((-13.08,3.47),(5.21,3.47)),[0.125,0.375,0.625,0.875],1.05,1.0,3.6)
    W(((5.21,3.47),(5.21,-9.8)),[0.167,0.5,0.833],1.05,1.0,3.6)
    W(((-13.08,-9.8),(-13.08,3.47)),[0.167,0.5,0.833],1.05,1.0,3.6)
    W(((5.21,-9.8),(-13.08,-9.8)),[0.1,0.3,0.5,0.7,0.9],1.05,4.3,6.5)
    W(((-13.08,3.47),(5.21,3.47)),[0.125,0.375,0.625,0.875],1.05,4.3,6.5)
    W(((5.21,3.47),(5.21,-9.8)),[0.167,0.5,0.833],1.05,4.3,6.5)
    W(((-13.08,-9.8),(-13.08,3.47)),[0.167,0.5,0.833],1.05,4.3,6.5)
    W(((5.21,-9.8),(-13.08,-9.8)),[0.1,0.3,0.7,0.9],0.8,0.25,0.8)  # basement
    W(((3.21,3.06),(-8.22,3.06)),[0.25,0.5,0.75],0.95,1.1,3.1)
    W(((3.21,9.19),(3.21,3.06)),[0.3,0.7],0.95,1.1,3.1)
    W(((11.79,3.47),(2.36,3.47)),[0.25,0.5,0.75],0.95,1.1,3.1)
    W(((11.79,8.57),(11.79,3.47)),[0.3,0.7],0.95,1.1,3.1)
    W(((5.21,-9.8),(-13.08,-9.8)),[0.5],1.7,0.4,3.0,'door')
    W(((5.21,-9.8),(-13.08,-9.8)),[0.5],1.1,3.15,3.65,'arch')  # fanlight
    for u in (-7.2,-4.95,-2.9,-0.7):
        s.column(u,-12.25,0.55,3.9,r=0.19,mat='trim')
        s.box(u-0.26,u+0.26,-12.51,-11.99,3.65,3.9,mat='trim')
    s.steps(((-0.4,-12.5),(-7.5,-12.5)),0.5,w=3.2,top=0.55,n=4)
    s.chimney(-11.6,-3.16,6.2,9.6,w=1.05,mat='wall')  # interior end chimneys
    s.chimney(3.7,-3.16,6.2,9.6,w=1.05,mat='wall')
    s.chimney(10.6,6.0,4.2,6.1,w=0.8,mat='wall')      # summer kitchen
    # --- materials/refinement: corbeled brick cornice ---
    s.band(-13.08,5.21,-9.8,3.47,6.55,7.0,mat='wall',off=0.14)
    s.brackets(((-13.08,-9.95),(5.21,-9.95)),6.55,n=24)
    s.band(-13.08,5.21,-9.8,3.47,0,0.85,mat='trim',off=0.05)
    s.band(-8.22,3.21,3.06,9.19,5.68,6.1,mat='trim',off=0.07)
    s.band(-8.22,3.21,3.06,9.19,0,0.85,mat='trim',off=0.05)
    s.band(2.36,11.79,3.47,8.57,3.18,3.6,mat='trim',off=0.07)
    s.band(2.36,11.79,3.47,8.57,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + side gable; ell 0.9m lower per text.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

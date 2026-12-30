#!/usr/bin/env python3
"""Hotel Higgins, 416 W. Birch, Glenrock (83004280).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1916-17 2.5-story U-shaped hotel, hipped roof, 2 pent dormers, exposed eaves, 7-bay front, central 1-story covered entry, 1-story rear addition, green asbestos siding (1953-54) over lap siding, shutters on primary facade. REASSIGNED to Overture-named 'Hotel Higgins' footprint; footprint is solid where building is U-shaped (footprintProblem), recess modelled inside it.
Local frame u east / v north (angle 0 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. HELD at stage 3 (mean 2.8); stage 5 fix PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '8d8ad694-8317-45db-8745-8b679a7f472a', 'version': 2, 'outline': [[-105.8733061, 42.8617318], [-105.8733051, 42.8615717], [-105.8728987, 42.8615729], [-105.8728997, 42.8617331], [-105.8730125, 42.8617328], [-105.8730132, 42.8618398], [-105.8731687, 42.8618393], [-105.8731681, 42.8617323], [-105.8733061, 42.8617318]]},
]
import math, sys
from pathlib import Path
REF="83004280"; NAME="Hotel Higgins"
GERS="8d8ad694-8317-45db-8745-8b679a7f472a"
ANG=0; EAVE=7.0; TOTAL=10.0
WALL=[0.55, 0.62, 0.55, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.36, 0.43, 0.47, 1]; TEXTURE="clapboard"
ANCHOR=(-105.8730965,42.8617192)
WKB="010300000001000000090000006db9443fe4775ac02c76453a4d6e454085fb123be4775ac05e5441fb476e4540234e8292dd775ac0584f5205486e45400c0cb496dd775ac0bb302d454d6e4540f31fd26fdf775ac0fcf1a8424d6e45407cbec172df775ac012b23dc4506e45400399f8fee1775ac02af40bc0506e4540455a74fce1775ac01434773e4d6e45406db9443fe4775ac02c76453a4d6e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -17.1..16.14, v -16.31..13.33
U0,U1,V0,V1=-17.1,16.14,-16.31,13.33
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(-17.1, 1.39), (-17.02, -16.31), (16.14, -16.17), (16.06, 1.54), (6.86, 1.5), (6.8, 13.33), (-5.89, 13.27), (-5.84, 1.45)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 5 (HELD stage-3 mean 2.8, footprintProblem wrong-shape): the
    # embedded footprint is a solid rectangle where Section 7 documents a
    # U-shaped plan. The U is now cut 6.0 m deep inside that footprint --
    # two separated wing hips, a lower recessed centre, entry volume in
    # the court -- and the mismatch stays flagged, not smoothed over.
    W=11.5            # wing width; centre court ~10.2 m wide
    CY=Y0+6.0         # recessed centre front
    s.walls(X0,X0+W,Y0,Y0+17.8,0,7.0); s.roof_hip(X0,X0+W,Y0,Y0+17.8,7.0,9.6,3.6,over=0.55)
    s.walls(X1-W,X1,Y0,Y0+17.8,0,7.0); s.roof_hip(X1-W,X1,Y0,Y0+17.8,7.0,9.6,3.6,over=0.55)
    s.walls(X0+W,X1-W,CY,Y0+17.8,0,7.0); s.roof_hip(X0+W,X1-W,CY,Y0+17.8,7.0,8.9,2.8,over=0.45)
    # Distinct one-story rear addition in the footprint's north bump.
    s.walls(X0+11.3,X0+24,Y0+17.8,Y1,0,3.4); s.roof_hip(X0+11.3,X0+24,Y0+17.8,Y1,3.4,4.7,3.2,over=0.4)
    s.band(X0+11.3,X0+24,Y0+17.8,Y1,3.05,3.4,mat="trim",off=0.09)
    s.band(X0+11.3,X0+24,Y0+17.8,Y1,0,0.55,mat="trim",off=0.08)
    # Seven-bay front: six large double-hung windows, regular rhythm,
    # wider/lighter sash, thin dark shutters on the primary facade only.
    front=(X0+2.6,X0+5.9,X0+9.2,X1-9.2,X1-5.9,X1-2.6)
    for u in front:
        for h0,h1 in ((1.15,3.25),(4.25,6.25)):
            s.win(((u+1.5,Y0),(u-1.5,Y0)),0.5,1.35,h0,h1,"rect")
            s.box(u-1.02,u-0.76,Y0-0.09,Y0+0.02,h0,h1,"roof")
            s.box(u+0.76,u+1.02,Y0-0.09,Y0+0.02,h0,h1,"roof")
    # Recessed centre: central single door + flanking windows, both floors.
    s.win(((X0+W,CY),(X1-W,CY)),0.5,1.5,0.55,2.95,"door")
    for t in (0.18,0.82):
        s.win(((X0+W,CY),(X1-W,CY)),t,1.3,1.15,3.25,"rect")
        s.win(((X0+W,CY),(X1-W,CY)),t,1.3,4.25,6.25,"rect")
    # One-story covered entry volume in the court: deck, 4 posts, thick
    # hipped roof with fascia, steps and side rails.
    s.box(X0+13.2,X1-13.2,Y0+0.6,CY,0,0.55,"trim")
    s.roof_hip(X0+12.9,X1-12.9,Y0+0.3,CY+0.2,3.55,4.15,1.6,over=0.25)
    s.box(X0+12.9,X1-12.9,Y0+0.3,Y0+0.52,3.30,3.58,"trim")
    for u in (X0+13.5,X0+15.3,X1-15.3,X1-13.5):
        s.column(u,Y0+0.85,0.55,3.35,r=0.14)
    s.steps(((X0+W,Y0+0.6),(X1-W,Y0+0.6)),0.5,w=2.8,top=0.55,n=3)
    s.rail(((X0+13.3,Y0+0.7),(X0+13.3,CY-0.3)),0.55,1.45,n=7)
    s.rail(((X1-13.3,CY-0.3),(X1-13.3,Y0+0.7)),0.55,1.45,n=7)
    # Prominent pent (shed) dormers on both wing front slopes.
    for u in (X0+5.9,X1-5.9):
        s.walls(u-1.8,u+1.8,Y0+1.1,Y0+4.6,7.0,8.65)
        s.roof_shed_v(u-1.95,u+1.95,Y0+0.9,Y0+4.8,8.65,9.15,over=0.12)
        s.win(((u+1.8,Y0+1.1),(u-1.8,Y0+1.1)),0.5,2.7,7.25,8.45,"rect")
    # Side elevations regular 3x2; rear main upper windows flanking bump;
    # rear addition windows regular on rear and sides.
    for uu,sgn in ((X0,1),(X1,-1)):
        seg=((uu,Y0),(uu,Y0+17.8)) if sgn<0 else ((uu,Y0+17.8),(uu,Y0))
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.3,1.15,3.25,"rect"); s.win(seg,t,1.3,4.25,6.25,"rect")
    for u in (X0+3.0,X0+7.5,X1-7.5,X1-3.0):
        s.win(((u-1.5,Y0+17.8),(u+1.5,Y0+17.8)),0.5,1.3,4.25,6.25,"rect")
    for u in (X0+14.0,X0+17.6,X0+21.2):
        s.win(((u-1.4,Y1),(u+1.4,Y1)),0.5,1.3,1.0,2.85,"rect")
    s.chimney((X0+X1)/2,Y0+12.5,8.4,10.0,w=0.8,mat="accent")
    # Exposed-eave trim + brackets, foundation band (front wings only for
    # brackets so the court stays clean).
    s.band(X0,X0+W,Y0,Y0+17.8,6.70,7.0,mat="trim",off=0.15)
    s.band(X1-W,X1,Y0,Y0+17.8,6.70,7.0,mat="trim",off=0.15)
    s.band(X0,X1,Y0,Y0+17.8,0,0.65,mat="trim",off=0.08)
    s.brackets(((X0,Y0-0.35),(X0+W,Y0-0.35)),7.0,n=9)
    s.brackets(((X1-W,Y0-0.35),(X1,Y0-0.35)),7.0,n=9)
    # Vertical hotel sign: light panel blade with dark border, on a post
    # in front of the court (photo signage; lettering not modelled).
    cx=(X0+X1)/2
    s.box(cx-0.07,cx+0.07,Y0-2.3,Y0-2.16,0,6.0,"trim")
    s.box(cx-0.58,cx+0.58,Y0-2.38,Y0-2.08,3.7,5.9,"trim")
    for vv in (Y0-2.40,Y0-2.10):
        s.box(cx-0.58,cx-0.46,vv,vv+0.04,3.7,5.9,"roof")
        s.box(cx+0.46,cx+0.58,vv,vv+0.04,3.7,5.9,"roof")
        s.box(cx-0.58,cx+0.58,vv,vv+0.04,3.7,3.86,"roof")
        s.box(cx-0.58,cx+0.58,vv,vv+0.04,5.74,5.9,"roof")
    for hh in (4.15,4.65,5.15,5.6):
        s.box(cx-0.34,cx+0.34,Y0-2.42,Y0-2.38,hh,hh+0.16,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"HELD stage3 mean 2.8 footprintProblem wrong-shape solid footprint vs U-plan; stage5 pending-rejudge"}))

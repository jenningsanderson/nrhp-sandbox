#!/usr/bin/env python3
"""Douglas City Hall, 130 S. Third St., Douglas (94000167).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1915-16 two-story brick Georgian Revival city hall/fire station/jail: moderate hip clay-tile roof, exposed rafters, symmetrical east front with broken-pediment entry (ram's-head medallion), north windows vs south fire doors (enclosed, cedar overhang), soldier string course, terra-cotta keystones, 3-story rear hose-drying tower offset south of centreline with round window, louvered top, hipped cap. Top candidate accepted provisionally; L-shaped footprint vs rectangular nomination (footprintProblem), Enterprise-named neighbour rejected by name/address order.
Local frame u east / v north (angle 0 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. HELD at stage 3 (mean 2.4); stage 5 fix PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': 'de6e0a80-4c14-4ef0-b17e-377bb61b4721', 'version': 1, 'outline': [[-105.3844097, 42.757808], [-105.3842705, 42.7578072], [-105.3842686, 42.7579948], [-105.3846209, 42.7579967], [-105.3846223, 42.7578569], [-105.3844093, 42.7578557], [-105.3844097, 42.757808]]},
]
import math, sys
from pathlib import Path
REF="94000167"; NAME="Douglas City Hall"
GERS="de6e0a80-4c14-4ef0-b17e-377bb61b4721"
ANG=0; EAVE=7.7; TOTAL=14.2
WALL=[0.5, 0.31, 0.24, 1]; ROOF=[0.48, 0.26, 0.18, 1]; ACCENT=[0.30, 0.36, 0.40, 1]; TEXTURE="brick"
ANCHOR=(-105.3844335,42.7578866)
WKB="01030000000100000007000000f970242b9a585ac0d65240daff60454053944be397585ac030568ad3ff6045404d7853db97585ac0df443ef905614540ebb6faa09d585ac0eb7c2e0906614540fdf3d9a69d585ac02346747401614540cff176299a585ac0294b636a01614540f970242b9a585ac0d65240daff604540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -15.43..13.48, v -8.77..12.18
U0,U1,V0,V1=-15.43,13.48,-8.77,12.18
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(1.95, -8.68), (13.33, -8.77), (13.48, 11.97), (-15.31, 12.18), (-15.43, -3.28), (1.98, -3.41)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 5 (HELD stage-3 mean 2.4, footprintProblem wrong-shape,
    # identity PROVISIONAL): evidence does not resolve whether the L
    # footprint's west wing is historic or merged fabric, so the plan is
    # kept honest and flagged; the fix unifies it under one moderate
    # clay-tile hip reading, rebuilds the hose tower tall/slender at the
    # documented 5.5 ft south offset, and corrects the fenestration to
    # rectangular Georgian sash with terra-cotta keystones (Section 7).
    def sash(seg,t,w,h0,h1):
        s.win(seg,t,w,h0,h1,"rect")
    def keystone_e(v,h):
        s.box(X1-0.02,X1+0.14,v-0.14,v+0.14,h,h+0.42,"trim")
    # Massing: east block + west wing, equal eaves/ridges, steeper hips,
    # deep overhangs with exposed rafters.
    s.walls(X1-11.5,X1,Y0,Y1,0,7.7); s.roof_hip(X1-11.5,X1,Y0,Y1,7.7,10.8,3.4,over=0.85)
    s.walls(X0,X1-11.5,Y0+5.3,Y1,0,7.7); s.roof_hip(X0,X1-11.5,Y0+5.3,Y1,7.7,10.8,4.2,over=0.85)
    # Tall slender hose tower 2.8x2.8 at rear west end, centre v=0.02
    # (5.5 ft south of the 1.70 centreline), louvered top, hipped cap.
    TX0,TX1,TV0,TV1=X0,X0+2.8,-1.38,1.42
    s.walls(TX0,TX1,TV0,TV1,0,12.8)
    s.roof_hip(TX0,TX1,TV0,TV1,12.8,14.2,1.1,over=0.4)
    s.band(TX0,TX1,TV0,TV1,11.55,12.8,mat="accent",off=0.07)  # louvers, 4 sides
    for i in range(4):
        s.band(TX0,TX1,TV0,TV1,11.75+i*0.28,11.83+i*0.28,mat="trim",off=0.09)
    # Tower windows: round east window (radial arch, Section 7) as a
    # trim-ringed disc panel; narrow sash S/W; small base window west.
    s.box(TX1-0.02,TX1+0.10,-0.48,0.52,9.55,10.55,"trim")
    s.box(TX1+0.08,TX1+0.16,-0.34,0.38,9.69,10.41,"accent")
    s.win(((TX0,TV0),(TX1,TV0)),0.5,0.75,9.55,10.85,"rect")
    s.win(((TX0,TV1),(TX0,TV0)),0.5,0.75,9.55,10.85,"rect")
    s.win(((TX0,TV1),(TX0,TV0)),0.5,0.7,1.3,2.5,"rect")
    # East front ground: two north windows (6.5x7.1 ft documented),
    # panelled enclosed fire doors south, central entry.
    for t in (0.68,0.86):
        sash(((X1,Y0),(X1,Y1)),t,1.95,1.05,3.55); keystone_e(Y0+(Y1-Y0)*t,3.55)
    for t in (0.14,0.32):
        v=Y0+(Y1-Y0)*t
        s.box(X1-0.04,X1+0.10,v-1.22,v+1.22,0.05,3.55,"wall")   # panelled enclosure
        for dv in (-0.82,-0.28,0.28,0.82):
            s.box(X1+0.08,X1+0.16,v+dv-0.05,v+dv+0.05,0.25,2.75,"trim")
        s.box(X1+0.08,X1+0.16,v-1.05,v+1.05,2.78,3.38,"accent")  # top light strip
        keystone_e(v,3.55)
    s.win(((X1,Y0),(X1,Y1)),0.5,1.6,0.9,3.7,"door")
    # East upper: four rectangular sash over ground openings + central
    # three-panel window, all with keystones.
    for t in (0.14,0.32,0.68,0.86):
        sash(((X1,Y0),(X1,Y1)),t,1.35,4.7,6.9); keystone_e(Y0+(Y1-Y0)*t,6.9)
    sash(((X1,Y0),(X1,Y1)),0.5,1.95,4.7,6.9); keystone_e((Y0+Y1)/2,6.9)
    for dv in (-0.42,0.42):
        s.box(X1-0.02,X1+0.12,(Y0+Y1)/2+dv-0.07,(Y0+Y1)/2+dv+0.07,4.7,6.9,"trim")
    # South elevation: 3 upper / 2 ground rectangular sash (Section 7).
    for u in (X1-9.5,X1-6,X1-2.5):
        sash(((u+1.4,Y0),(u-1.4,Y0)),0.5,1.3,4.7,6.9)
        s.box(u-0.14,u+0.14,Y0-0.14,Y0+0.02,6.9,7.32,"trim")
    for u in (X1-6,X1-2.5):
        sash(((u+1.4,Y0),(u-1.4,Y0)),0.5,1.3,1.2,3.4)
    # North elevation: regular matched bays, rectangular both floors.
    for u in (X0+4.5,X0+8.5,X0+12.5,X0+16.5,X1-6,X1-2.5):
        sash(((u-1.4,Y1),(u+1.4,Y1)),0.5,1.3,1.2,3.4)
        sash(((u-1.4,Y1),(u+1.4,Y1)),0.5,1.3,4.7,6.9)
        s.box(u-0.14,u+0.14,Y1-0.02,Y1+0.14,6.9,7.32,"trim")
    # West rear: three ground doors, four upper sash (mixed in text,
    # kept regular), clear of the hose tower.
    for v in (Y0+8.2,Y0+13.5,Y0+18.0):
        s.win(((X0,v+1.2),(X0,v-1.2)),0.5,1.15,0.15,2.9,"door")
    for v in (Y0+8.2,Y0+11.5,Y0+14.8,Y0+18.0):
        sash(((X0,v+1.2),(X0,v-1.2)),0.5,1.15,4.7,6.8)
    # Tall brick chimney seated through the west-wing roof slope (photo).
    s.box(-8.6,-7.6,5.4,6.4,8.6,12.5,"wall")
    s.box(-8.75,-7.45,5.25,6.55,12.5,12.68,"trim")
    s.steps(((X1,Y0),(X1,Y1)),0.5,w=2.8,top=0.9,n=4)
    # Entry: enlarged pilasters/entablature/broken pediment, ram medallion
    # disc, CITY HALL inscription plaque with letter ticks.
    cy=(Y0+Y1)/2
    for dv in (-1.45,1.45):
        s.box(X1,X1+0.5,cy+dv-0.30,cy+dv+0.30,0.9,4.3,"trim")
        s.box(X1,X1+0.58,cy+dv-0.38,cy+dv+0.38,4.02,4.3,"trim")
    s.box(X1,X1+0.6,cy-2.05,cy+2.05,4.3,4.72,"trim")
    s.roof_gable(X1-0.05,X1+0.7,cy-2.1,cy+2.1,4.72,5.55,axis="u",over=0.08,mat="trim",gable="trim")
    s.win(((X1+0.72,cy-1.3),(X1+0.72,cy+1.3)),0.5,1.15,4.55,5.7,"disc",mat="trim")
    s.box(X1+0.72,X1+0.82,cy-0.28,cy+0.28,4.86,5.42,"accent")
    s.box(X1+0.55,X1+0.68,cy-1.15,cy+1.15,4.32,4.68,"accent")
    for i in range(8):
        v=cy-0.98+i*0.28
        s.box(X1+0.66,X1+0.72,v,v+0.15,4.40,4.60,"trim")
    # Cedar mansard overhang over fire doors, thicker, on brackets.
    s.roof_shed_u(X1,X1+1.3,Y0+0.6,Y0+8.7,4.25,3.7,over=0.1,mat="roof")
    s.box(X1+1.22,X1+1.42,Y0+0.6,Y0+8.7,3.55,3.78,"roof")
    s.brackets(((X1+1.15,Y0+0.8),(X1+1.15,Y0+8.5)),3.7,n=7)
    # Soldier string course, concrete water table, rafter tails.
    s.band(X1-11.5,X1,Y0,Y1,4.32,4.58,mat="trim",off=0.09)
    s.band(X0,X1-11.5,Y0+5.3,Y1,4.32,4.58,mat="trim",off=0.09)
    s.band(X1-11.5,X1,Y0,Y1,0,0.9,mat="trim",off=0.08)
    s.brackets(((X1+0.55,Y0),(X1+0.55,Y1)),7.7,n=14)
    s.brackets(((X1,Y0-0.55),(X1-11.5,Y0-0.55)),7.7,n=8)
    s.brackets(((X0,Y1+0.55),(X1,Y1+0.55)),7.7,n=16)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"HELD stage3 mean 2.4 footprintProblem wrong-shape provisional identity L vs rectangular; stage5 pending-rejudge"}))

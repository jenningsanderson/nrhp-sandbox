#!/usr/bin/env python3
"""West Rutland Town Hall (83003221), West Rutland, Rutland County, VT.
Evidence: 1908 West Rutland Town Hall: Colonial Revival 2-story hip-roofed brick, blue marble trim, high rock-faced marble foundation/water table, stamped-metal entablature, slate roof with finials, gabled pavilion + columned entrance porch + Palladian window on 3-bay southeast facade, 6-bay side elevations.
Match: Chosen 50ab1d98 score 115.0, dist 0.0m, area 497m2, named 'West Rutland Town Hall'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'West Rutland Town Hall'"]. Rejected neighbours: b5ca6ab3 (20, 20m), 6604ea49 (16, 47m).
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 138 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Gabled entrance pavilion built on the three-bay southeast (front) facade: projecting pavilion with its own gable roof, Palladian window (central arch with flanking sash), columned entrance porch and steps, replacing the generic porch slab; stamped-metal entablature shown as double trim band with dentil brackets, slate-roof finials at the hip ridge ends, and a high rock-faced marble foundation/water table in trim; six-bay side elevations restored by the bay-count fix with regular narrower sash.
"""
import math, sys
from pathlib import Path
REF="83003221"; NAME='West Rutland Town Hall'; GERS="50ab1d98-b3e4-4cfc-b261-916bfc55e30b"
ANG=138; EAVE=8.2; TOTAL=12.4; FRONT="E"
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.22, 0.3, 1]; TEXTURE="brick"  # dark glazing; blue marble trim in trim
ANCHOR=(-73.04847625, 43.5949859)
FOOTPRINTS=[{'gersId': '50ab1d98-b3e4-4cfc-b261-916bfc55e30b', 'version': 2, 'outline': [[-73.0482679, 43.5949462], [-73.0485492, 43.5951327], [-73.0486846, 43.5950256], [-73.0484033, 43.5948391], [-73.0482679, 43.5949462]]}]
U0,U1,V0,V1=(-15.42, 15.42, -8.12, 8.12)  # footprint bounds in frame (m)
BANDS=[(1.6, 4.0), (5.2, 7.4)]; BAYS_FRONT=3; BAYS_SIDE=6; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000095fc3ed2164352c093f0733227cc4540ce8f1a6e1b4352c0dda3ed4e2dcc4540683403a61d4352c0322482cc29cc45402fa1270a194352c0e87008b023cc454095fc3ed2164352c093f0733227cc4540",-73.04847625,43.5949859)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)


    # generic porch removed stage-5; columned pavilion porch below
    # openings / identity features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for h0,h1 in BANDS[1:]: s.band(u0,u1,v0,v1,h0-0.55,h0-0.3,mat='trim',off=0.08)  # belt course
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: gabled entrance pavilion, Palladian window, entablature, finials
    s.walls(u1-0.2,u1+1.25,vc-2.5,vc+2.5,0,EAVE)
    s.roof_gable(u1-0.7,u1+1.45,vc-2.75,vc+2.75,EAVE,EAVE+2.1,axis='u')
    seg=((u1+1.25,vc-2.5),(u1+1.25,vc+2.5))
    s.win(seg,0.5,1.15,4.9,7.7,'arch')  # Palladian centre
    s.win(seg,0.24,0.75,5.15,7.15,'rect'); s.win(seg,0.76,0.75,5.15,7.15,'rect')
    s.box(u1+1.25,u1+2.9,vc-2.3,vc+2.3,3.55,3.85,mat='roof')  # columned porch roof
    for vv in (vc-2.05,vc-0.7,vc+0.7,vc+2.05): s.column(u1+2.65,vv,0.35,3.55,r=0.15)
    s.box(u1+1.1,u1+3.0,vc-2.45,vc+2.45,0,0.35,mat='trim')
    s.win(seg,0.5,1.6,0.35,3.35,'door')
    for sd in ('N','S','E','W'): s.brackets(segs[sd],EAVE-0.15,n=14)
    s.band(u0,u1,v0,v1,EAVE-0.78,EAVE-0.45,mat='trim',off=0.15)  # stamped-metal entablature
    s.band(u0,u1,v0,v1,0,1.65,mat='trim',off=0.15)  # high marble foundation
    s.band(u0,u1,v0,v1,1.65,1.92,mat='trim',off=0.18)  # water table
    for uu in (uc-7.5,uc+7.5): s.cone(uu,vc,0.32,TOTAL-0.25,TOTAL+1.15,seg=8)  # roof finials
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 12.4m from documented stories/roof form in Section 7; Overture height 6.081959247589111 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()

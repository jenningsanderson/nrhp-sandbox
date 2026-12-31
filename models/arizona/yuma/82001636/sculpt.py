#!/usr/bin/env python3
"""Gandolfo Theater (82001636), 200 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, main facades from northeast). 1917 Gandolfo Theater, originally three stories, two stories after 1927 fire destroyed most upper floor, fly loft retains original cornice/brickwork segments, parapets corbeled string courses conceal flat roof, rectangular corner elements + central pediment decorative brickwork above main parapet, front facade three bays, central bay deeply recessed segmental arch main entry, side bays offices slightly inset, two-story auditorium behind, overall 50x125 ft.
MATCH: Nearest candidate 13.5 m, score 26.5, area 142.3 m2, footprint 10.7x13.5 m vs documented 15.2x38.1 m: front fragment only, auditorium depth missing/truncated in Overture; 704 m2 candidate east across 1st Ave rejected wrong side. Identity held, footprint too-small.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -5.3..5.3, v -6.7..6.7 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001636"; NAME="Gandolfo Theater"; GERS="ef5da309-c950-42b3-92dd-d1f9251a168a"
ANG=0; EAVE=7.5; TOTAL=8.6
U0=-5.3; U1=5.3; V0=-6.7; V1=6.7; CU=0.0; CV=0.0
WALL=[0.58, 0.36, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.24, 0.26, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-114.62114200,32.72314083)
FOOTPRINTS=[
 {'gersId': 'ef5da309-c950-42b3-92dd-d1f9251a168a', 'version': 2, 'outline': [[-114.621086, 32.7232017], [-114.6211987, 32.7232012], [-114.6211987, 32.7230796], [-114.6210846, 32.7230808], [-114.621086, 32.7232017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("0103000000010000000500000039807edfbfa75cc0aff490df915c4040553431b8c1a75cc0c7365fdb915c4040553431b8c1a75cc0cf3351df8d5c404027439fd9bfa75cc0c92e62e98d5c404039807edfbfa75cc0aff490df915c4040",-114.62114200,32.72314083)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-5.3,5.3,-6.7,6.7,0,7.5)
    FR.slab(s.B,-5.0,5.0,-6.4,6.4,7.5,7.75,mat='roof')  # flat roof behind parapet
    # Stage 5: two-story auditorium extended west to the documented
    # 125 ft depth (front fragment anchors placement; inference flagged)
    s.walls(-32.8,-5.3,-7.6,7.6,0,7.5)
    FR.slab(s.B,-33.0,-5.1,-7.8,7.8,7.5,7.78,mat='roof')
    s.band(-32.8,-5.3,-7.6,7.6,7.5,8.1,mat='wall',off=0.12)  # auditorium parapet
    s.walls(-32.8,-26.0,-4.2,4.2,7.5,9.6)  # fly loft over rear stage end
    FR.slab(s.B,-33.0,-25.8,-4.4,4.4,9.6,9.85,mat='trim')
    # Stage 2: openings/features
    s.win(F,0.5,3.2,0.15,4.6,'arch')  # recessed central bay, segmental arch entry
    for t in (0.14,0.86):
        s.win(F,t,2.2,0.9,3.1); s.win(F,t,2.2,4.5,6.8)  # office side bays
    for t in (0.25,0.55,0.85):
        s.win(N,t,1.1,4.8,6.6); s.win(S,t,1.1,4.8,6.6)
    for t in (0.15,0.35,0.55,0.75,0.92):  # auditorium side openings, modelled walls
        s.win(((-32.8,7.6),(-5.3,7.6)),t,1.1,4.8,6.6)
        s.win(((-5.3,-7.6),(-32.8,-7.6)),t,1.1,4.8,6.6)
    s.win(((-32.8,4.2),(-32.8,-4.2)),0.5,1.4,5.5,8.6)  # fly-loft rear window
    # Stage 3: materials/refinement
    s.band(-5.3,5.3,-6.7,6.7,7.5,8.25,mat='wall',off=0.12)  # parapet
    s.band(-5.3,5.3,-6.7,6.7,7.05,7.35,mat='trim',off=0.18)  # corbeled string course
    s.band(-5.3,5.3,-6.7,6.7,3.9,4.18,mat='trim',off=0.12)
    for v0,v1,hh in ((-2.6,2.6,8.65),(-1.8,1.8,9.05),(-0.9,0.9,9.45)):  # stepped central pediment
        s.box(5.0,5.8,v0,v1,8.25,hh,mat='wall')
    s.box(5.0,5.8,-6.9,-5.0,8.25,9.2,mat='wall'); s.box(5.0,5.8,5.0,6.9,8.25,9.2,mat='wall')  # corner elements
    s.box(5.3,5.62,-1.9,1.9,4.6,4.95,mat='trim')  # entry arch impost band
    FR.slab(s.B,4.2,6.1,-2.0,2.0,0,0.3,mat='trim')
    s.steps(F,0.5,w=3.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two story + parapet/pediment, fly loft higher, from sheet/photo; Overture height 6.1 m below parapet estimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

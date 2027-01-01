#!/usr/bin/env python3
"""Durham, E. A., House (110 Chelsea St., Sistersville).
Evidence: 1921 Durham House Italian Villa, pale stone+stucco, low pitched green tile roofs, carved Quattrocento stone panels, two loggie open porch + sun room, Ionic stone columns, pediment front entry, porch balustrades, carved shields/della robbia panels, iron grille doors/2nd balconies, scrolled eaves, Italian tile porches, 20 rooms. Photo viewed: pale stucco villa, green tile hip roofs, central pedimented entry porch, loggia right, chimneys, varied windows.
MATCH: Top score 36.4 dist 3.6 m, 173.7 m2, 15.9x11.5 m frame, margin 15. Accepted provisional.
Frame u at 47 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="73001924"; NAME='Durham, E. A., House'; GERS="34f1bac3-916f-4046-be06-7077880a506a"
ANG=47; EAVE=7.8; TOTAL=10.9  # chimney cap; main hip 10.2
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.3, 0.48, 0.42, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stucco"  # pale stone+stucco, not siding (stage-5)
ANCHOR=(-81.0004007, 39.55167326666667)
FOOTPRINTS=[
 {'gersId': '34f1bac3-916f-4046-be06-7077880a506a', 'version': 4, 'outline': [[-81.0005104, 39.55164], [-81.0004123, 39.5515698], [-81.0002866, 39.5516745], [-81.0003703, 39.5517343], [-81.0004051, 39.5517053], [-81.0004195, 39.5517157], [-81.0005104, 39.55164]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b4d3c55c084054c02d95b7239cc6434008c14fc1064054c00b3bd6d699c64340216816b2044054c0c1c41f459dc64340f1982611064054c06d4ac33a9fc643401ad01ca3064054c0d3437e479ec64340f7b182df064054c04a18bc9e9ec64340b4d3c55c084054c02d95b7239cc64340",-81.0004007,39.55167326666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: front +v, asymmetric villa wings + loggie
    s.walls(-7.8,1.5,-5.2,4.6,0,7.8)
    s.roof_hip(-7.8,1.5,-5.2,4.6,7.8,10.2,inset=4.4)
    s.walls(1.5,6.6,-4.4,3.8,0,7.0)
    s.roof_hip(1.5,6.6,-4.4,3.8,7.0,9.4,inset=3.8)
    s.walls(4.2,7.4,3.8,5.9,0,4.6)  # sun-room loggia
    s.roof_hip(4.2,7.4,3.8,5.9,4.6,5.9,inset=1.8)
    s.walls(-2.4,0.6,4.6,6.3,0,3.9,sides="EW")  # entry porch
    s.roof_gable(-2.4,0.6,4.6,6.3,3.9,5.3,axis='v',over=0.3)
    s.box(-8.0,-5.6,4.6,6.1,3.5,3.75,mat='roof')  # open porch loggia left
    # openings/features
    W(((-7.8,4.6),(-2.4,4.6)),[0.25,0.65],1.25,1.2,3.5); W(((-7.8,4.6),(-2.4,4.6)),[0.25,0.65],1.05,4.7,7.0)
    W(((0.6,4.6),(1.5,4.6)),[0.5],0.8,4.7,7.0)
    W(((-2.4,4.6),(0.6,4.6)),[0.5],1.45,0,3.6,'door')
    W(((1.5,3.8),(4.2,3.8)),[0.5],1.3,1.2,3.6); W(((1.5,3.8),(6.6,3.8)),[0.28,0.72],1.15,4.5,6.5)
    W(((4.2,5.9),(7.4,5.9)),[0.22,0.5,0.78],1.15,0.8,3.9,'arch')
    # rear/side windows on ACTUAL wall planes (stepped rear split at u=1.5; was diagonal segment);
    # rhythm INFERENCE labelled - varied sizes, not uniform grid
    W(((-7.8,-5.2),(-7.8,4.6)),[0.25,0.55,0.82],1.05,1.2,3.5); W(((-7.8,-5.2),(-7.8,4.6)),[0.4,0.75],0.95,4.7,7.0,'arch')
    W(((6.6,3.8),(6.6,-4.4)),[0.3,0.7],1.05,1.2,3.5); W(((6.6,3.8),(6.6,-4.4)),[0.5],1.0,4.5,6.5,'arch')
    W(((1.5,-5.2),(-7.8,-5.2)),[0.25,0.55,0.85],1.05,1.2,3.5); W(((1.5,-5.2),(-7.8,-5.2)),[0.4,0.75],0.95,4.7,7.0)
    W(((6.6,-4.4),(1.5,-4.4)),[0.35,0.75],1.0,1.2,3.5); W(((6.6,-4.4),(1.5,-4.4)),[0.55],0.95,4.5,6.5)
    # materials/refinement
    for u in (-2.15,-0.9,0.35): s.column(u,6.1,0,3.9,r=0.15)  # Ionic entry columns
    for u in (-7.7,-6.8,-5.8): s.column(u,5.9,0,3.5,r=0.11)
    s.band(-7.8,1.5,-5.2,4.6,7.45,7.8,mat='trim',off=0.09)
    s.brackets(((-7.8,4.65),(1.5,4.65)),7.45,n=12)  # scrolled eaves read
    # balcony on real slab (was floating rail), iron-grille balustrade, clear of sun-room loggia
    s.box(1.5,4.2,3.8,4.55,3.95,4.12,mat='trim')
    for u in (1.8,2.85,3.9): s.box(u-0.09,u+0.09,4.25,4.5,3.55,3.95,mat='trim')
    s.rail(((1.55,4.5),(4.15,4.5)),4.12,4.95,n=9)
    # carved Quattrocento/shield/della-robbia panels on front: trim frame, accent inset, shield disc
    # Stage-6: panels moved/resized into clear wall between windows (stage-5 panels at
    # u=2.85 and u=-7.0 overlapped upper front windows; lower u=-5.37 panel also clipped
    # both lower windows). Checked all elevations: panels are front-only; side/rear/loggia
    # openings carry no panels. Front window spans: left upper u=-6.45/-4.29 (w1.05),
    # left lower u=-6.45/-4.29 (w1.25), right upper u=2.93/5.17 (w1.15) - every panel
    # below sits in the clear gap between/ beside those spans, identity retained.
    def panel(u,v,h,w=1.1):
        s.box(u-w/2,u+w/2,v,v+0.14,h,h+1.25,mat='trim')
        s.box(u-w/2+0.15,u+w/2-0.15,v+0.1,v+0.2,h+0.15,h+1.1,mat='accent')
        W(((u-w/2+0.05,v+0.22),(u+w/2-0.05,v+0.22)),[0.5],min(0.55,w-0.3),h+0.35,h+0.95,'disc')
    panel(-5.37,4.6,4.9,w=0.85); panel(-5.37,4.6,1.6,w=0.7)
    panel(4.05,3.8,5.0,w=0.9); panel(-7.39,4.6,4.9,w=0.65)
    # pedimented entry: entablature + stepped pediment + column capitals over Ionic columns
    s.box(-2.55,0.75,6.05,6.45,3.85,4.22,mat='trim')
    for i in range(4):
        s.box(-2.55+i*0.42,0.75-i*0.42,6.08,6.42,4.22+i*0.24,4.46+i*0.24,mat='trim')
    for u in (-2.15,-0.9,0.35): s.box(u-0.24,u+0.24,5.86,6.34,3.55,3.9,mat='trim')
    # iron grille over entry door
    for i in range(5): s.box(-1.55+i*0.32,-1.43+i*0.32,4.62,4.74,0.25,3.35,mat='accent')
    # loggia detail: arched open-porch front left + balustrade; sun-room arch surrounds
    W(((-8.0,6.1),(-5.6,6.1)),[0.27,0.73],0.95,0.7,3.35,'arch')
    s.rail(((-7.95,6.05),(-5.65,6.05)),0.1,0.85,n=8)
    for u in (4.9,5.8,6.7): s.box(u-0.68,u+0.68,5.9,6.04,3.9,4.12,mat='trim')
    s.chimney(-5.8,-1.5,9.4,10.9,w=0.9); s.chimney(4.8,-2.5,8.8,10.4,w=0.8)
    s.steps(((-2.4,4.6),(0.6,4.6)),0.5,w=2.2,top=0.4,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8/total 10.4 from 2.5 stories+low tile roofs/photo; Overture height 2.78 implausible, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

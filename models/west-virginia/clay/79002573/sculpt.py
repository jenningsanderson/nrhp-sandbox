#!/usr/bin/env python3
"""Old Clay County Courthouse (Main St., Clay).
Evidence: 1902 Old Clay County Courthouse (Frank L. Packard): square pressed blond-brick building, three central bays each elevation flanked by shallow single-bay setbacks, raised rock-face limestone basement, rusticated first story, rock-face beltcourse between floors, flathead first-floor windows vs arched second-floor windows in recessed panels, broken-pediment portico-front-piece with coupled Roman Doric columns at arched entrance, dentiled/modillioned cornice, hipped roof with deck surmounted by domed cupola with coupled columns each side. Photos viewed: front/side with 5 arched upper windows, small portico, cupola; rear detail with eyebrow dormer and compound chimney.
MATCH: Top candidate score 35.8, dist 4.2 m, 494 m2 near-square 23.4x21.2 m on Main St hilltop, no Overture name; next named candidate 316 m away. Identity accepted on location/form; new courthouse across street is separate. Confidence medium-high.
Frame u at 154.9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002573"; NAME='Old Clay County Courthouse'; GERS="1225856e-7372-4e12-8d1f-e605550716c4"
ANG=154.9; EAVE=8.2; TOTAL=14.2
WALL=[0.74, 0.62, 0.44, 1]; ROOF=[0.63, 0.61, 0.56, 1]; ACCENT=[0.15, 0.18, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-81.08339565, 38.46028955)
FOOTPRINTS=[
 {'gersId': '1225856e-7372-4e12-8d1f-e605550716c4', 'version': 1, 'outline': [[-81.0832225, 38.4603316], [-81.0834643, 38.4604209], [-81.0835688, 38.4602475], [-81.083327, 38.4601582], [-81.0832225, 38.4603316]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a6f27684534554c05ea85725ec3a43408cb8a57a574554c08cf27112ef3a4340d2bdf330594554c06b48dc63e93a4340ecf7c43a554554c03dfec176e63a4340a6f27684534554c05ea85725ec3a4340",-81.08339565,38.46028955)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
    # Stage-5 fix (largest first): low hipped roof with explicit deck and a
    # proper domed coupled-column cupola; shallow setback bays; portico/steps.
    s.box(-11.9,11.9,-10.8,10.8,0,1.1,mat='trim')  # raised rock-face limestone basement plinth
    # Plan: three central bays project on each elevation, single flanking
    # bays recessed 0.45 m (corner notch where recessed planes meet).
    plan=[(-7.0,10.6),(7.0,10.6),(7.0,10.15),(11.25,10.15),(11.25,6.36),(11.7,6.36),
          (11.7,-6.36),(11.25,-6.36),(11.25,-10.15),(7.0,-10.15),(7.0,-10.6),(-7.0,-10.6),
          (-7.0,-10.15),(-11.25,-10.15),(-11.25,-6.36),(-11.7,-6.36),(-11.7,6.36),
          (-11.25,6.36),(-11.25,10.15),(-7.0,10.15)]
    s.prism(plan,1.1,8.2)  # square blond-brick block with setbacks, front v+
    # Low hip rising only 1.2 m to a flat deck (photo: hip barely above cornice)
    deck=[(-6.2,-5.2),(6.2,-5.2),(6.2,5.2),(-6.2,5.2)]; eave=[(-12.1,-11.0),(12.1,-11.0),(12.1,11.0),(-12.1,11.0)]
    for i in range(4):
        a,b=eave[i],eave[(i+1)%4]; c,d=deck[(i+1)%4],deck[i]
        s.B.roof_quad('roof',(s.T(*a),8.2),(s.T(*b),8.2),(s.T(*c),9.4),(s.T(*d),9.4))
    s.box(-6.2,6.2,-5.2,5.2,9.35,9.55,mat='roof')  # explicit flat roof deck
    s.rail(((-6.2,5.2),(6.2,5.2)),9.55,10.05,n=14); s.rail(((6.2,-5.2),(-6.2,-5.2)),9.55,10.05,n=14)
    s.rail(((6.2,5.2),(6.2,-5.2)),9.55,10.05,n=12); s.rail(((-6.2,-5.2),(-6.2,5.2)),9.55,10.05,n=12)  # deck balustrade
    # Cupola: square drum, open coupled-column lantern, hemispherical dome
    s.box(-2.3,2.3,-2.3,2.3,9.55,9.9,mat='trim')  # cupola base/cornice
    s.box(-1.5,1.5,-1.5,1.5,9.9,12.15,mat='wall')  # lantern core
    for u,v in [(-1.95,-1.45),(-1.45,-1.95),(1.45,-1.95),(1.95,-1.45),(1.95,1.45),(1.45,1.95),(-1.45,1.95),(-1.95,1.45)]:
        s.column(u,v,9.9,12.15,r=0.17)  # coupled columns, pair at each corner/side
    s.box(-2.35,2.35,-2.35,2.35,12.15,12.5,mat='trim')  # lantern entablature/cornice
    for r,h0,h1 in [(2.05,12.5,13.05),(1.9,13.05,13.55),(1.55,13.55,13.95),(1.05,13.95,14.2),(0.5,14.2,14.2)]:
        if h1>h0: s.cyl(0,0,r,h0,h1,mat='trim',seg=20)  # stepped hemisphere dome
    # Broken-pediment portico-front-piece at entrance scale, floor on plinth
    s.box(-2.7,2.7,10.55,11.75,0.95,1.12,mat='trim')  # portico floor slab landing on basement plinth
    for u in (-2.05,-1.45,1.45,2.05): s.column(u,11.45,1.12,5.55,r=0.23)  # coupled Roman Doric columns
    s.box(-2.75,2.75,10.55,11.8,5.55,5.95,mat='trim')  # portico entablature
    for sgn in (-1,1):  # broken pediment: two sloped halves, centre gap
        x0,x1=(sgn*2.75,sgn*0.45)
        s.B.g.triangle('trim',P(s.T(x0,11.8),5.95),P(s.T(x1,11.8),5.95),P(s.T(x1,11.8),6.75))
        s.B.roof_quad('trim',(s.T(x0,11.8),5.95),(s.T(x1,11.8),6.75),(s.T(x1,10.55),6.75),(s.T(x0,10.55),5.95))
    # openings/features: central bays on projecting plane, side bays recessed
    W(((-7.0,10.6),(7.0,10.6)),[0.5],2.0,1.12,4.6,'arch')  # arched entrance
    for seg,ts in [(((-7.0,10.6),(7.0,10.6)),[1/6,5/6]),(((7.0,10.15),(11.25,10.15)),[0.5]),(((-11.25,10.15),(-7.0,10.15)),[0.5])]:
        W(seg,ts,1.15,1.9,4.2)  # front flathead first floor (centre bay = entrance)
    elevations=[(((-7.0,10.6),(7.0,10.6)),((7.0,10.15),(11.25,10.15)),((-11.25,10.15),(-7.0,10.15))),
                (((7.0,-10.6),(-7.0,-10.6)),((-7.0,-10.15),(-11.25,-10.15)),((11.25,-10.15),(7.0,-10.15))),
                (((11.7,6.36),(11.7,-6.36)),((11.25,-6.36),(11.25,-10.15)),((11.25,10.15),(11.25,6.36))),
                (((-11.7,-6.36),(-11.7,6.36)),((-11.25,6.36),(-11.25,10.15)),((-11.25,-10.15),(-11.25,-6.36)))]
    for centre,side1,side2 in elevations:
        if centre[0][1]!=10.6: W(centre,[1/6,0.5,5/6],1.15,1.9,4.2); W(side1,[0.5],1.15,1.9,4.2); W(side2,[0.5],1.15,1.9,4.2)
        for seg,ts in [(centre,[1/6,0.5,5/6]),(side1,[0.5]),(side2,[0.5])]:
            W(seg,ts,1.75,4.95,7.85,'arch',mat='trim')  # recessed panel behind arched window
            W(seg,ts,1.25,5.1,7.7,'arch')  # arched second floor, five per elevation
    W(((-11.9,10.8),(11.9,10.8)),[0.16,0.84],1.0,0.18,0.98); W(((11.9,-10.8),(-11.9,-10.8)),[0.16,0.5,0.84],1.0,0.18,0.98)
    W(((11.9,10.8),(11.9,-10.8)),[0.25,0.75],1.0,0.18,0.98); W(((-11.9,-10.8),(-11.9,10.8)),[0.25,0.75],1.0,0.18,0.98)  # basement windows, full size
    for seg in [((-1.5,1.5),(1.5,1.5)),((1.5,-1.5),(-1.5,-1.5)),((1.5,1.5),(1.5,-1.5)),((-1.5,-1.5),(-1.5,1.5))]:
        W(seg,[0.5],0.95,10.15,11.95,'arch')  # cupola lantern arched openings
    s.chimney(8.5,-6.0,8.4,11.0,w=1.1,mat='wall')  # compound chimney (rear photo)
    # materials/refinement: bands follow the setback plan, not a flat square
    for i in range(len(plan)):
        a,b=plan[i],plan[(i+1)%len(plan)]
        s.seg(a,b,4.55,4.9,'trim',off=0.09)  # rock-face beltcourse
        s.seg(a,b,7.85,8.2,'trim',off=0.11)  # dentiled/modillioned cornice
        s.seg(a,b,1.1,1.4,'trim',off=0.07)
        for h in (2.05,2.85,3.65): s.seg(a,b,h,h+0.09,'trim',off=0.035)  # rusticated first story joints
    s.steps(((-2.7,10.6),(2.7,10.6)),0.5,w=3.4,top=1.12,n=5)  # steps land on plinth at entrance plane
    s.brackets(((-7.0,10.6),(7.0,10.6)),7.9,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2 m / total 14.2 m (cupola dome) from raised basement + two stories + hipped deck roof + cupola in Section 7/photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

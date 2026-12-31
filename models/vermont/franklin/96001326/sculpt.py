#!/usr/bin/env python3
"""Fairfield Street School (96001326), St. Albans, Franklin County, VT.
Evidence: 1911 Colonial Revival brick school, large two-story rectangle, concrete foundation, flat asphalt roof, raised basement/limestone watertable (Section 7).
Evidence: Three recessed front bays, regular 4/4 sash, decorative brick bands, denticulated metal cornice/modillions and parapet.
Evidence: Centred recessed entrance with pillars/steps, stepped parapet/datstone; photos confirm flat-roof brick school/entrance.
Match: confident: point-in footprint. Chosen 6e06b13d-f86f-4915-b080-7c365182509b score 90.0 dist 0.0m.
Footprint problem: simplified rectangle; recessed bays/entrance approximated by projections/bands
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -30.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="96001326"; NAME='Fairfield Street School'; GERS="6e06b13d-f86f-4915-b080-7c365182509b"
ANG=-30.9; EAVE=9.4; TOTAL=11.05
WALL=[0.52, 0.27, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.078884325, 44.8085626)
FOOTPRINTS=[
 {'gersId': '6e06b13d-f86f-4915-b080-7c365182509b', 'version': 2, 'outline': [[-73.07897, 44.8087178], [-73.0791178, 44.8085439], [-73.0787986, 44.8084074], [-73.0786509, 44.8085813], [-73.07897, 44.8087178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ed72fd80d4552c0b6589b108467464004e21a44104552c0adf0d35d7e6746401e7e48090b4552c0156cc8e47967464043d3c89d084552c01ed48f977f6746405ed72fd80d4552c0b6589b1084674640",-73.078884325,44.8085626)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    # stage-5: recessed three-bay front, pillared entrance, stepped parapet
    s.walls(-14.8,14.8,-11.2,11.2,0,9.4,mat="wall")
    s.box(-15.0,15.0,-11.4,11.4,9.4,9.95,mat="roof")  # flat asphalt roof
    s.band(-14.8,14.8,-11.2,11.2,8.95,9.45,mat="trim",off=0.16)  # denticulated cornice
    s.brackets(((-14.8,-11.32),(14.8,-11.32)),8.95,n=30)
    s.band(-14.8,14.8,-11.2,11.2,0,1.05,mat="trim",off=0.1)  # limestone watertable / raised basement
    front=((-14.8,-11.2),(14.8,-11.2)); rear=((14.8,11.2),(-14.8,11.2))
    bays=[0.05,0.15,0.25,0.35,0.65,0.75,0.85,0.95]
    for seg,ts in [(front,bays),(rear,[0.05,0.15,0.25,0.35,0.45,0.55,0.65,0.75,0.85,0.95])]:
        W(seg,ts,1.2,2.85,5.35); W(seg,ts,1.2,6.25,8.7); W(seg,ts,1.0,0.35,1.85)
    W(front,[0.45,0.55],1.2,6.25,8.7)
    for seg in [((-14.8,11.2),(-14.8,-11.2)),((14.8,-11.2),(14.8,11.2))]:
        W(seg,[0.1,0.27,0.43,0.6,0.77,0.93],1.15,2.85,5.35)
        W(seg,[0.1,0.27,0.43,0.6,0.77,0.93],1.15,6.25,8.7)
    for h in (5.65,2.45): s.band(-14.8,14.8,-11.2,11.2,h,h+0.3,mat="trim",off=0.08)  # decorative bands
    # recessed three-bay front: projecting brick piers frame the recess
    for u in (-6.4,-3.2,3.2,6.4): s.box(u-0.55,u+0.55,-11.85,-11.05,0,9.4,mat="wall")
    P(front,0.5,5.6,0.15,5.6,mat="accent",off=0.06)  # recessed entrance bay
    s.win(front,0.5,2.3,0.3,4.1,"door"); W(front,[0.42,0.58],1.05,2.85,5.35)
    # centred pillared entrance porch with steps
    s.box(-3.9,3.9,-13.35,-11.1,4.35,4.75,mat="trim")
    for u in (-3.35,-1.15,1.15,3.35): s.column(u,-13.0,0,4.35,r=0.21)
    s.box(-3.9,3.9,-13.45,-11.1,0,0.35,mat="trim"); s.steps(((-3.9,-13.35),(3.9,-13.35)),0.5,w=5.0,top=0.35,n=3)
    # stepped parapet with datestone
    s.box(-4.6,4.6,-11.55,-10.95,9.4,10.35,mat="wall"); s.box(-2.9,2.9,-11.55,-10.95,10.35,11.05,mat="wall")
    P(((-4.6,-11.55),(4.6,-11.55)),0.5,1.7,10.45,10.95,mat="trim",off=0.1)  # datestone
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.4m/flat 10.0m; Overture height 8.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

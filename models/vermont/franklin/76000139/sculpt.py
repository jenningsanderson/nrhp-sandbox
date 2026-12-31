#!/usr/bin/env python3
"""St. John's Episcopal Churdh (76000139), Highgate Falls, Franklin County, VT.
Evidence: 1831-33 brick Gothic/Federal church, high one story, common bond, ashlar limestone foundation, narrow central entrance pavilion (old-form Section 7).
Evidence: Gothicized Palladian window over paired doors/fanlight, pointed-arch side windows three bays, marble sills.
Evidence: Five-stage steeple: brick base, octagonal belfry, cross-gablets, conical roof, octagonal stage and spire; photos confirm.
Match: defensible weak match: nearest footprint 17.2m, height 16.8m signals steeple. Chosen 80354e9d-c0c7-436f-88c1-aa95aaa21c04 score 22.8 dist 17.2m.
Footprint problem: simplified trapezoid footprint; vestry/lean-to at rear simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -6.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="76000139"; NAME="St. John's Episcopal Churdh"; GERS="80354e9d-c0c7-436f-88c1-aa95aaa21c04"
ANG=-6.1; EAVE=5.8; TOTAL=17.6
WALL=[0.5, 0.26, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.18, 0.24, 0.36]; TEXTURE="brick"
ANCHOR=(-73.04810855, 44.93023275)
FOOTPRINTS=[
 {'gersId': '80354e9d-c0c7-436f-88c1-aa95aaa21c04', 'version': 1, 'outline': [[-73.0479939, 44.9301751], [-73.0479695, 44.9302732], [-73.04822, 44.9302881], [-73.0482508, 44.9301946], [-73.0479939, 44.9301751]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000014ba0155124352c0da0649fa0f774640266daaee114352c0322c353113774640d7c05609164352c0d2ad32ae137746406000868a164352c039f5dc9d1077464014ba0155124352c0da0649fa0f774640",-73.04810855,44.93023275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def LOUVER(seg,t,w,h0,h1):
        P(seg,t,w,h0,h1,mat="accent",off=0.1)
        for i in range(5):
            hh=h0+(h1-h0)*(i+0.5)/5; P(seg,t,w*0.92,hh-0.045,hh+0.045,mat="trim",off=0.13)
    # stage-5: five-stage steeple, Palladian front, pointed-arch sides, vestry
    s.walls(-10.7,10.4,-5.4,5.6,0,5.8,mat="wall"); s.roof_gable(-10.7,10.4,-5.4,5.6,5.8,9.8,axis="u",over=0.4)
    s.box(-10.9,10.6,-5.6,5.8,0,0.6,mat="trim")  # ashlar limestone foundation
    for seg in [((-10.7,-5.4),(10.4,-5.4)),((10.4,5.6),(-10.7,5.6))]:
        W(seg,[0.18,0.5,0.82],1.45,1.15,5.25,kind="gothic")
    W(((10.4,-5.4),(10.4,5.6)),[0.5],1.45,1.15,5.25,kind="gothic")
    # narrow entrance pavilion + five-stage steeple
    s.walls(-12.5,-9.1,-2.15,2.15,0,8.55,mat="wall"); s.band(-12.5,-9.1,-2.15,2.15,8.1,8.55,mat="trim",off=0.12)
    front=((-12.5,-2.15),(-12.5,2.15))
    for t in (0.3,0.7): s.win(front,t,1.05,0.25,3.15,"door")
    s.win(front,0.5,1.7,3.55,4.45,"disc")  # fanlight over paired doors
    s.win(front,0.5,1.55,4.7,8.15,"gothic")  # Gothicized Palladian centre
    W(front,[0.14,0.86],0.6,4.7,7.3,kind="gothic")
    s.cyl(-10.8,0,1.72,8.55,11.05,mat="trim",seg=8)  # octagonal belfry
    LOUVER(((-12.35,-0.75),(-12.35,0.75)),0.5,1.0,9.0,10.65)
    LOUVER(((-11.55,-1.55),(-10.05,-1.55)),0.5,1.0,9.0,10.65)
    LOUVER(((-10.05,1.55),(-11.55,1.55)),0.5,1.0,9.0,10.65)
    for seg in [((-12.5,-2.15),(-12.5,2.15)),((-12.5,-2.15),(-9.1,-2.15)),((-9.1,2.15),(-12.5,2.15))]:
        P(seg,0.5,1.5,11.05,11.05,mat="trim",off=0.1)
    s.pyramid(-10.8,0,1.95,1.95,11.05,11.85,mat="trim")  # cross-gablet stage
    TRI([(-12.75,-0.85,11.05),(-12.75,0.85,11.05),(-12.75,0,12.15)],mat="trim")
    TRI([(-11.65,-1.95,11.05),(-9.95,-1.95,11.05),(-10.8,-1.95,12.15)],mat="trim")
    TRI([(-9.95,1.95,11.05),(-11.65,1.95,11.05),(-10.8,1.95,12.15)],mat="trim")
    s.cone(-10.8,0,1.62,11.8,14.35,seg=8)  # conical stage
    s.cyl(-10.8,0,0.88,14.3,15.55,mat="trim",seg=8)  # octagonal stage
    LOUVER(((-11.6,-0.45),(-11.6,0.45)),0.5,0.62,14.55,15.3)
    s.cone(-10.8,0,0.82,15.55,17.6,seg=8)  # spire
    # rear vestry as a real volume with shed roof and windows
    s.walls(8.6,11.3,-3.1,3.1,0,4.55,mat="wall"); s.roof_shed_u(8.6,11.3,-3.1,3.1,6.35,4.9)
    W(((11.3,-3.1),(11.3,3.1)),[0.5],1.15,1.1,3.9,kind="gothic")
    W(((8.6,-3.1),(11.3,-3.1)),[0.5],1.0,1.1,3.6,kind="gothic")
    s.band(-10.7,10.4,-5.4,5.6,5.4,5.8,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/ridge 9.8m/spire 17.0m; Overture height 16.8m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

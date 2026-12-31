#!/usr/bin/env python3
"""Valley City Municipal Auditorium, 320 Central Ave. S., Valley City.
Evidence: Valley City Municipal Auditorium (1936), 320 Central Ave S. Section 7 (Photos PDF not digitized; Text photos): two-story brown brick/limestone Art Deco, facing east, 92ft N-S x 156ft E-W incl. stage/stair, two entrance stairs with 1995 elevator addition between, three door bays with divided glass to 15ft, limestone trim/coping, flat tar/gravel roof, rear stage west. Footprint point-in 45x29m = 156x92ft, named Connect Church (reuse). Front east (+u).
Match: certain: point-in score 90, dims = nomination; Connect Church is reuse name. GERS 46bab521-a603-491d-b6a3-62a519846730 v2, score 90.0, 0.0m from NRHP point, 1152.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.00358571000001, 46.920862795), never the NRHP point. Frame u at 2deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='07001341'; NAME='Valley City Municipal Auditorium'; GERS='46bab521-a603-491d-b6a3-62a519846730'
ANG=2; EAVE=9.6; TOTAL=11.0
WALL=[0.52, 0.38, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-98.00358571000001,46.920862795)
FOOTPRINTS=[
 {"gersId": '46bab521-a603-491d-b6a3-62a519846730', "version": 2, "outline": [[-98.0032906, 46.9209217], [-98.0033085, 46.9209214], [-98.0033104, 46.9209676], [-98.003392, 46.920966], [-98.0033931, 46.9209923], [-98.0037942, 46.9209847], [-98.0037931, 46.9209585], [-98.0038667, 46.9209571], [-98.0038651, 46.9209188], [-98.0038789, 46.9209185], [-98.0038739, 46.920795], [-98.0038601, 46.9207952], [-98.0038587, 46.9207608], [-98.0037852, 46.9207622], [-98.0037839, 46.9207303], [-98.0033828, 46.9207379], [-98.0033841, 46.9207697], [-98.0033025, 46.9207713], [-98.0033042, 46.9208133], [-98.0032862, 46.9208136], [-98.0032906, 46.9209217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001500000097d8c6e9358058c09fd623c3e075474020d3da34368058c0e0979fc0e075474026efd23c368058c07a562d44e27547405b441493378058c02d5dc136e27547400d62b197378058c0152f6013e3754740873a072a3e8058c0e54e9fd3e2754740d41c6a253e8058c0923cd7f7e1754740c8821d5a3f8058c06fc218ece1754740218667533f8058c0c322d0aae07547403f29498d3f8058c004e44ba8e0754740b67350783f8058c000a94d9cdc75474098d06e3e3f8058c02a28fb9ddc75474086938f383f8058c02ab8697ddb7547405d8d47043e8058c04e322889db75474016b0d3fe3d8058c0d8778f7dda7547409cd77d6c378058c0075850bdda754740e4b4f171378058c0e95212c8db754740af5fb01b368058c0364c7ed5db75474020bcd122368058c0659cd035dd754740cd6152d7358058c024db5438dd75474097d8c6e9358058c09fd623c3e0754740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-21,15,-14,14,0,9.6)
    s.box(-21,15,-14,14,9.6,9.85,mat="roof")
    s.walls(15,22,-11,11,0,8.6)
    s.box(15,22,-11,11,8.6,8.85,mat="roof")
    s.walls(20,22.8,-4,4,0,10.6)

def identity(s):
    row(s,((22,-11),(22,11)),[0.14,0.3,0.7,0.86],1.6,1.8,6.8)
    s.win(((22.8,-4),(22.8,4)),0.5,2.6,0.4,5.2,"door")
    row(s,((22.8,-4),(22.8,4)),[0.18,0.82],1.3,1.8,6.8)
    for seg in [((-21,-14),(15,-14)),((15,14),(-21,14))]:
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.5,5.6,8.6)
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.4,1.8,4.4)
    row(s,((-21,14),(-21,-14)),[0.3,0.5,0.7],1.5,5.6,8.6)

def finish(s):
    s.band(-21,15,-14,14,9.15,9.65,mat="trim",off=0.14)
    s.band(15,22,-11,11,8.15,8.65,mat="trim",off=0.12)
    for v in (-8,-4,4,8): s.box(21.85,22.2,v-0.35,v+0.35,0,8.6,mat="trim")
    s.box(22.55,22.95,-1.4,1.4,8.8,10.2,mat="trim")
    s.steps(((22.8,-4),(22.8,4)),0.5,w=4.2,top=0.8,n=4)

def refine(s):
    # Limestone Art Deco trim + tall divided-glass entrance bays (two surviving
    # bays flanking the 1995 elevator bay, reading as the original three-bay rhythm)
    for v in (-2.7,0,2.7):
        s.box(22.75,23.05,v-0.9,v+0.9,0.25,5.0,mat="trim")
        s.box(22.95,23.12,v-0.68,v+0.68,0.4,4.75,mat="accent")
        for h in (1.55,2.7,3.85): s.box(23.05,23.16,v-0.68,v+0.68,h,h+0.09,mat="trim")
        s.box(23.05,23.16,v-0.05,v+0.05,0.4,4.75,mat="trim")
    s.band(-21,15,-14,14,4.9,5.2,mat="trim",off=0.12)
    s.band(15,22,-11,11,5.0,5.3,mat="trim",off=0.12)
    s.band(-21,15,-14,14,0.15,0.75,mat="trim",off=0.1)
    for v in (-10.5,-6,6,10.5): s.box(21.9,22.25,v-0.32,v+0.32,0,8.6,mat="trim")
    for i,w in enumerate((3.2,2.3,1.4)): s.box(21.7,22.9,-w,w,8.85+i*0.55,9.4+i*0.55,mat="trim" if i%2 else "wall")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 9.6m two stories + basement, central bay 11m; Overture height 7.12m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

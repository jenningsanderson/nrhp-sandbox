#!/usr/bin/env python3
"""Clover Ward LDS Meetinghouse (630 S. West Shambip Rd., Rush Valley).
Evidence: 1907 one-story unreinforced red brick Clover Ward meetinghouse 24x33ft10in + north brick addition 16ft7x12ft5in skewed west, steep front gable south facade, double doors transom segmental arch flanked elongated 2/2 windows, recessed round arch in gable, cornice returns, three 2/2 windows each side, cream brick foundation, chimney north slope; cupola removed 1944-60 NOT modelled. Utah SHPO nomination form Sec.7 viewed (NPS PDF not digitized).
MATCH: Point-in-footprint score 90, 129.2m2 8x16m = main+addition length; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100012012"; NAME='Clover Ward LDS Meetinghouse'; GERS="dbcd2082-4510-481f-8912-3b8ecc021181"
ANG=0; EAVE=4.8; TOTAL=8.0
WALL=[0.6, 0.25, 0.17, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.46128619999999, 40.33925895)
FOOTPRINTS=[
 {'gersId': 'dbcd2082-4510-481f-8912-3b8ecc021181', 'version': 5, 'outline': [[-112.4613347, 40.33933], [-112.4613347, 40.3391879], [-112.4612377, 40.339188], [-112.4612377, 40.3393299], [-112.4613347, 40.33933]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a340fa81861d5cc09d465a2a6f2b4440a340fa81861d5cc076d954826a2b4440aa4b21eb841d5cc00b992b836a2b4440aa4b21eb841d5cc0098783296f2b4440a340fa81861d5cc09d465a2a6f2b4440",-112.46128619999999,40.33925895)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-4.1,4.1,-7.9,7.9  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c+5,d,0,0.6,mat='trim'); s.walls(a,b,c+5,d,0.6,4.8)
    s.roof_gable(a,b,c+5,d,4.8,8.0,axis='v',over=0.5)
    s.walls(a+0.4,b-1.6,c,c+5.5,0.6,4.2); s.roof_hip(a+0.4,b-1.6,c,c+5.5,4.2,6.0,1.8,over=0.4)
    # identity: openings/features

    W(((a,d),(b,d)),[.5],1.7,0.6,3.8,'door'); W(((a,d),(b,d)),[.16,.84],1.0,1.2,4.1,'arch'); W(((a,d),(b,d)),[.5],0.85,5.8,7.0,'arch')
    for seg in [((b,c+5),(b,d)),((a,d),(a,c+5))]: W(seg,[.22,.5,.78],1.0,1.4,4.0,'arch')
    W(((a+0.4,c),(b-1.6,c)),[.3,.7],0.95,1.4,3.8,'arch')
    # materials/refinement

    s.band(a,b,c+5,d,4.45,4.85,mat='trim',off=0.16)
    s.box(a-0.25,b+0.25,d-0.2,d+0.25,4.8,5.25,mat='trim')
    s.chimney(1.2,c+4,4.6,8.2,0.62,mat='accent')
    s.steps(((a,d),(b,d)),0.5,w=2.2,top=0.6,n=3)
    # Stage 5: red brick/cream foundation, slim chimney (above), recessed round arch, returns
    s.band(a,b,c+5,d,0,0.62,mat='trim',off=0.16)
    W(((a,d),(b,d)),[.5],0.95,5.65,7.25,'arch'); s.box(-0.75,0.75,d-0.12,d+0.22,5.45,5.75,mat='trim')
    s.box(a-0.4,a+0.25,d-0.25,d+0.3,4.7,5.3,mat='trim'); s.box(b-0.25,b+0.4,d-0.25,d+0.3,4.7,5.3,mat='trim')
    W(((a,d),(b,d)),[.5],1.85,0.6,3.9,'door'); W(((a,d),(b,d)),[.16,.84],1.05,1.15,4.2,'arch')
    for seg in [((b,c+5),(b,d)),((a,d),(a,c+5))]: W(seg,[.36,.64],0.98,1.35,4.05,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, ridge 8.0 steep gable from form/photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

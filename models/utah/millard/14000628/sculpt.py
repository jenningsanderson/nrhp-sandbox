#!/usr/bin/env python3
"""Princess Recreation Hall, The-Lynndyl LDS Meetinghouse (98 E. Center St., Lynndyl).
Evidence: 1914 wood-frame recreation hall/gym + 1936-38 LDS meetinghouse addition, stucco finish, L plan, north facade gable end of gym + side of perpendicular wing, 6/6 double-hung windows, vestibule double doors north and west, tall brick chimney at wing junction, decorative eaves. NPS Text Sec.7 + embedded photos viewed.
MATCH: Point-in-footprint score 90, 558.7m2; strong match (trace includes both wings).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="14000628"; NAME='Princess Recreation Hall, The-Lynndyl LDS Meetinghouse'; GERS="6bdc84a4-5e11-4dee-99d8-cede02efd392"
ANG=0; EAVE=5.0; TOTAL=8.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.37406687000001, 39.518962970000004)
FOOTPRINTS=[
 {'gersId': '6bdc84a4-5e11-4dee-99d8-cede02efd392', 'version': 5, 'outline': [[-112.3739387, 39.5188089], [-112.3739357, 39.5191618], [-112.3740517, 39.5191629], [-112.3740527, 39.5190389], [-112.3741977, 39.5190389], [-112.3741986, 39.5189308], [-112.3740906, 39.5189299], [-112.3740907, 39.5188738], [-112.3740557, 39.5188739], [-112.3740566, 39.5188099], [-112.3739387, 39.5188089]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005ccd959cee175cc0d72f7d5468c24340a4930090ee175cc08f2ad4e473c24340d8a08a76f0175cc0f4650eee73c24340c05ebc7af0175cc0086ddedd6fc2434042efe8daf2175cc0086ddedd6fc24340604dafdef2175cc08d710f536cc243406d2fb319f1175cc052b5824b6cc24340378f1e1af1175cc029e0e8746ac2434079985187f0175cc0be9fbf756ac2434097f6178bf0175cc0a7abe05c68c243405ccd959cee175cc0d72f7d5468c24340",-112.37406687000001,39.518962970000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.3,11.3,-17.0,22.1  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(0,b,c,d,0,5.0); s.roof_gable(0,b,c,d,5.0,8.0,axis='v',over=0.5)
    s.walls(a,1,d-11,d,0,4.6); s.roof_gable(a,1,d-11,d,4.6,7.2,axis='u',over=0.45)
    # identity: openings/features

    W(((0,d),(b,d)),[.3,.7],1.1,1.6,4.2); W(((a,d),(1,d)),[.22,.5,.8],1.1,1.6,4.2)
    W(((b,c),(b,d)),[.25,.55,.85],1.1,1.6,4.2)
    W(((a,d-11),(a,d)),[.5],1.7,0.4,3.4,'door'); W(((a,d-11),(a,d)),[.18,.82],1.0,1.6,4.0)
    W(((0,c),(b,c)),[.5],1.7,0.4,3.4,'door')
    for seg in [((a,d-11),(1,d-11)),((0,c),(0,d))]: W(seg,[.3,.7],1.05,1.6,4.2)
    # materials/refinement

    s.band(0,b,c,d,4.65,5.0,off=0.16); s.band(a,1,d-11,d,4.3,4.6,off=0.14)
    s.box(-1.6,1.6,d-0.4,d+1.8,0.4,3.9,mat='wall'); s.roof_gable(-1.6,1.6,d-0.4,d+1.8,3.9,5.0,axis='v',over=0.3)
    s.chimney(1.2,d-9,7.0,9.2,0.95,mat='accent')
    s.steps(((-1.6,d+1.8),(1.6,d+1.8)),0.5,w=2.0,top=0.5,n=4)
    # Stage 5: regular 6/6 bays both wings, vestibule doors, decorative eaves
    for seg in [((0,d),(b,d)),((a,d),(1,d))]: W(seg,[.5],1.05,1.6,4.2)
    W(((b,c),(b,d)),[.4,.7],1.05,1.6,4.2)
    for seg in [((a,d-11),(1,d-11)),((0,c),(0,d))]: W(seg,[.5],1.0,1.6,4.2)
    W(((a,d-11),(a,d)),[.5],1.85,0.4,3.5,'door'); W(((0,c),(b,c)),[.5],1.85,0.4,3.5,'door')
    s.brackets(((0.3,d+0.25),(b-0.3,d+0.25)),4.85,n=12); s.brackets(((a+0.3,d+0.25),(0.7,d+0.25)),4.45,n=12)
    s.band(0,b,c,d,0.35,0.7,mat='accent',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, ridge 8.0 gym from photos; Overture ML 3.7 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

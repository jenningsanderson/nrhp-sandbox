#!/usr/bin/env python3
"""Enosburg Opera House (78000235), Enosburg Falls, Franklin County, VT.
Evidence: 1892 opera house, large frame building, three-bay south facade with attached stair tower c.3.5 stories, narrow clapboards (old-form Section 7).
Evidence: Tower bands/stringcourse/shingle flare, blind oculus, dentil entablature, pyramidal slate roof with round-arch dormers/finial.
Evidence: Main block modified hip slate roof, recessed centre entry, tall stained-glass windows, blank rear; photo confirms tower/hall.
Match: confident: point-in footprint. Chosen 6a9fd8c3-370e-47b7-be36-4c59b88bc62f score 90.0 dist 0.0m.
Footprint problem: merged hall/tower footprint; tower roof simplified as steep hip/pyramid
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -87.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000235"; NAME='Enosburg Opera House'; GERS="6a9fd8c3-370e-47b7-be36-4c59b88bc62f"
ANG=-87.2; EAVE=8.6; TOTAL=15.25
WALL=[0.94, 0.92, 0.87]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.2, 0.26, 0.38]; TEXTURE="clapboard"
ANCHOR=(-72.80211702, 44.908657829999996)
FOOTPRINTS=[
 {'gersId': '6a9fd8c3-370e-47b7-be36-4c59b88bc62f', 'version': 1, 'outline': [[-72.8019939, 44.9088695], [-72.8022047, 44.9088624], [-72.8021894, 44.9086372], [-72.8022283, 44.9086359], [-72.8022246, 44.9085811], [-72.8021538, 44.9085835], [-72.8021552, 44.9086033], [-72.8020227, 44.9086078], [-72.802022, 44.908598], [-72.8019756, 44.9085996], [-72.8019939, 44.9088695]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000db0539de533352c07b6af5d555744640a4cc6152573352c03348669a55744640aa8c3512573352c0eaf648394e7446403e1b5eb5573352c05b3c612e4e744640fd42d9a5573352c0c121af624c7446402d57e47c563352c0b517d1764c7446403f94c382563352c0d344e91c4d74464093c90457543352c0fcf1a8424d7446400a2b1554543352c0029b73f04c744640298c7791533352c05094dffd4c744640db0539de533352c07b6af5d555744640",-72.80211702,44.908657829999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    # stage-5: 3.5-story stair tower with pyramidal slate roof; modified-hip hall
    s.walls(-22.9,2.0,-5.8,10.8,0,8.6,mat="wall")
    s.roof_hip(-22.9,2.0,-5.8,10.8,8.6,11.55,5.6); s.box(-17.6,-3.3,-0.4,5.4,11.45,11.85,mat="roof")  # modified-hip flat deck
    s.walls(2.0,8.1,-2.9,7.2,0,8.6,mat="wall"); s.roof_hip(2.0,8.1,-2.9,7.2,8.6,10.9,2.4)
    front=((-22.9,-5.8),(2.0,-5.8))
    W(front,[0.18,0.82],1.6,1.5,7.9,kind="arch")  # tall stained-glass windows
    P(front,0.5,3.4,0.1,4.6,mat="accent",off=0.07)  # recessed centre entry
    s.win(front,0.5,1.7,0.25,3.6,"door"); s.win(front,0.5,2.2,4.85,7.9,"arch")
    s.steps(front,0.5,w=3.2,top=0.5,n=3)
    for seg in [((2.0,10.8),(-22.9,10.8))]:
        W(seg,[0.14,0.36,0.58,0.8],1.25,1.3,4.1); W(seg,[0.14,0.36,0.58,0.8],1.25,5.2,8.0)
    W(((-22.9,10.8),(-22.9,-5.8)),[0.25,0.55,0.85],1.25,1.3,4.1); W(((-22.9,10.8),(-22.9,-5.8)),[0.25,0.55,0.85],1.25,5.2,8.0)
    W(((8.1,7.2),(8.1,-2.9)),[0.25,0.55,0.85],1.2,1.3,4.0); W(((8.1,7.2),(8.1,-2.9)),[0.25,0.55,0.85],1.2,5.1,7.9)
    # attached stair tower, full 3.5 stories, at the front corner
    s.walls(2.0,8.1,-8.9,-2.7,0,10.75,mat="wall")
    for h in (3.55,7.1): s.band(2.0,8.1,-8.9,-2.7,h,h+0.34,mat="trim",off=0.12)  # tower bands/stringcourse
    s.band(2.0,8.1,-8.9,-2.7,9.95,10.35,mat="trim",off=0.16)  # shingle flare
    s.band(2.0,8.1,-8.9,-2.7,10.35,10.75,mat="trim",off=0.2)
    s.brackets(((2.1,-8.95),(8.0,-8.95)),10.35,n=10)  # dentil entablature
    tfront=((2.0,-8.9),(8.1,-8.9))
    s.win(tfront,0.5,1.35,0.25,3.3,"door"); W(tfront,[0.5],1.15,4.2,6.8,kind="arch")
    s.win(tfront,0.5,1.45,7.75,9.55,"disc")  # blind oculus
    W(((8.1,-8.9),(8.1,-2.7)),[0.5],1.15,4.2,6.8,kind="arch"); W(((8.1,-8.9),(8.1,-2.7)),[0.5],1.15,1.2,3.3,kind="arch")
    s.pyramid(5.05,-5.8,3.45,3.45,10.75,14.55)  # pyramidal slate roof
    s.dormer(5.05,-8.55,"S",11.35,w=1.15,h=1.25,depth=1.15)  # round-arch dormer in the pyramid
    s.cyl(5.05,-5.8,0.09,14.45,15.25,mat="trim",seg=8)  # finial
    s.band(-22.9,8.1,-5.8,10.8,8.2,8.6,mat="trim",off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/hall ridge 12.4m/tower 15.2m; Overture height 13.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

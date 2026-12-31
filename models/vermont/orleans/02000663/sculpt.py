#!/usr/bin/env python3
"""King Block (02000663), Barton, Orleans County, VT.
Evidence: Three-story 12x3-bay clapboard tenement, long rectangular wood frame on full-height basement/concrete foundation, east-facing front on High St.
Evidence: Southern three bays under east-west gable roof, northern nine under nearly flat roof intersecting gable slope; asphalt/EPDM roofing, wide eaves, beaded frieze, corner boards.
Evidence: Four evenly spaced front entry doors with gable-hooded stoops; rear multi-level wooden porch full length, turned/chamfered posts, stick railing. Photos 1-3 front/rear/south.
Match: Chosen a40db55e score49.2 name-sim 1.00 dist15.8m, 26.9x11.6m = 12x3-bay tenement; neighbours rejected by name/size.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 120 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="02000663"; NAME='King Block'; GERS="a40db55e-e6be-448b-8a8d-1a67ca1474e3"
ANG=120; EAVE=9.8; TOTAL=12.4
WALL=[0.42, 0.3, 0.24]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.82, 0.8, 0.74]; TEXTURE="clapboard"
ANCHOR=(-72.1769363, 44.749444275)
FOOTPRINTS=[
 {'gersId': 'a40db55e-e6be-448b-8a8d-1a67ca1474e3', 'version': 1, 'outline': [[-72.1769569, 44.7495748], [-72.1770828, 44.7495245], [-72.1769157, 44.7493137], [-72.1767898, 44.7493641], [-72.1769569, 44.7495748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c930843530b52c0eff32911f25f4640c8ab1853550b52c07f86376bf05f464088693a96520b52c0eef8e582e95f46400c512a86500b52c0f325af29eb5f46404c930843530b52c0eff32911f25f4640",-72.1769363,44.749444275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-13.5,13.5,-5.8,5.8,0,9.8)
    s.roof_gable(-13.5,-6.8,-5.8,5.8,9.8,12.4,axis="v")
    s.box(-6.8,13.7,-6.0,6.0,9.8,10.15,mat="roof")
    s.band(-6.8,13.5,-5.8,5.8,9.25,9.8,mat="trim",off=0.12)
    # stage-2 identity/openings
    doors=(-9.5,-3.2,3.2,9.5)
    for i in range(12):
        u=-12.4+i*2.25
        if any(abs(u-d)<1.2 for d in doors):
            s.win(((-13.5,-5.8),(13.5,-5.8)),(u+13.5)/27,1.15,3.1,5.6,"door")
            s.roof_gable(u-0.95,u+0.95,-7.3,-5.8,5.75,6.55,axis="v",over=0.12)
            s.box(u-0.95,u+0.95,-7.3,-5.8,2.55,3.1,mat="trim")
        else:
            W(((-13.5,-5.8),(13.5,-5.8)),((u+13.5)/27,),1.0,3.6,5.7)
        if i%2==0: W(((-13.5,-5.8),(13.5,-5.8)),((u+13.5)/27,),1.0,6.9,8.9)
    for h0 in (1.0,4.2,7.2):
        W(((-13.5,-5.8),(-13.5,5.8)),(0.25,0.5,0.75),1.0,h0,h0+1.9)
    W(((13.5,-5.8),(13.5,5.8)),(0.3,0.5,0.7),1.0,7.0,8.9); W(((13.5,-5.8),(13.5,5.8)),(0.3,0.7),1.0,3.8,5.8)
    for lvl,z in enumerate((0.5,3.6,6.7)):  # rear multi-level porch
        s.box(-13.2,13.2,5.8,7.9,z,z+0.25,mat="trim")
        s.rail(((-13.2,7.9),(13.2,7.9)),z+0.25,z+1.3,n=20)
        for u in range(-13,14,4): s.column(u,7.75,z+0.25,z+3.1,r=0.11)
    s.box(-6.8,13.2,5.8,8.1,9.55,9.85,mat="roof")
    # stage-3 materials/refinement
    s.dormer(-10.1,-3.4,"S",10.6,w=1.1,h=1.4)
    for u in (-11,-7.5,-4,0,4,8,12): W(((-13.5,5.8),(13.5,5.8)),((u+13.5)/27,),1.0,7.0,8.9)
    s.chimney(-9,0,11.2,13.1,w=0.75,mat="accent"); s.chimney(8,0,10.0,11.6,w=0.75,mat="accent")
    s.band(-13.5,13.5,-5.8,5.8,2.85,3.15,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.8m/gable ridge 12.4m from 3-story (2 + exposed basement) block in photos; Overture height 11.0m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

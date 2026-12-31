#!/usr/bin/env python3
"""Old Christ Church (08000159), Bethel, Windsor County, VT.
Evidence: Federal gable-front wood clapboard church, stone foundation, slate roof over wood shingles, 34.5x46.5ft (Section 7).
Evidence: Front (west) elevation two identical entrances on granite slab steps; tower first tier clapboarded with corner boards/frieze, pyramidal hipped metal tower roof.
Evidence: Timber frame pegged construction; tall sash windows sides. Photos viewed.
Match: confident-ish (named 'Old Church', 18.4m, score 40.1); footprint 18.4x12.1m larger than documented 14.2x10.5m, modelled inside footprint. Chosen 7f4086e1-66cd-4f8c-91df-60d8883bc805 score 40.1 dist 18.4m.
Footprint problem: footprint oversize vs documented dimensions (may include tower/appendage); mass scaled to footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -14.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="08000159"; NAME='Old Christ Church'; GERS="7f4086e1-66cd-4f8c-91df-60d8883bc805"
ANG=-14.0; EAVE=4.8; TOTAL=8.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.64727457000001, 43.87508866)
FOOTPRINTS=[
 {'gersId': '7f4086e1-66cd-4f8c-91df-60d8883bc805', 'version': 1, 'outline': [[-72.6472522, 43.8750189], [-72.6472364, 43.8750637], [-72.6472356, 43.8750661], [-72.6472285, 43.8750861], [-72.647228, 43.8750877], [-72.6472211, 43.8751071], [-72.6472203, 43.8751093], [-72.6472152, 43.8751239], [-72.6474352, 43.8751649], [-72.6474732, 43.8750589], [-72.6472522, 43.8750189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000e6d07d946c2952c0e2708b9e00f04540f8b138526c2952c058b55a1602f04540a5b3dd4e6c2952c04cab7c2a02f04540812216316c2952c0935742d202f045408d43fd2e6c2952c0e150aedf02f04540fe710c126c2952c0ab7f6b8203f04540ab73b10e6c2952c075f6df9403f04540585e4df96b2952c05739590f04f04540df910c946f2952c0b60d486705f0454055c26e33702952c070c916ee01f04540e6d07d946c2952c0e2708b9e00f04540",-72.64727457000001,43.87508866)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-14.7,3.7,-7.0,5.1,0,4.8)
    s.roof_gable(-14.7,3.7,-7.0,5.1,4.8,8.2,axis='u')
    # stage-2 identity/openings
    W(((-14.7,-7.0),(3.7,-7.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,4.0)
    W(((3.7,5.1),(-14.7,5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,4.0)
    W(((-14.7,5.1),(-14.7,-7.0)),[0.167, 0.5, 0.833],1.05,1.2,4.0)
    W(((3.7,-7.0),(3.7,5.1)),[0.167, 0.5, 0.833],1.05,1.2,4.0)
    s.win(((-14.7,5.1),(-14.7,-7.0)),0.35,1.25,0.25,2.85,'door')
    s.win(((-14.7,5.1),(-14.7,-7.0)),0.72,1.25,0.25,2.85,'door')
    # stage-3 materials/refinement
    s.band(-14.7,3.7,-7.0,5.1,4.4,4.8,mat='trim',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: small open belfry on front roof; twin identical entrances
    s.box(-13.5,-11.5,-1.95,0.05,7.4,8.2,mat='wall')  # clapboarded first tier/frieze
    s.band(-13.5,-11.5,-1.95,0.05,7.95,8.2,mat='trim',off=0.08)
    for u in (-13.3,-11.7):
        for v in (-1.75,-0.15): s.column(u,v,8.2,9.6,r=0.13)
    for seg in (((-13.5,-1.95),(-11.5,-1.95)),((-13.5,0.05),(-11.5,0.05)),
                ((-13.5,-1.95),(-13.5,0.05)),((-11.5,-1.95),(-11.5,0.05))):
        s.win(seg,0.5,0.85,8.3,9.5,'arch')  # open belfry arches
    s.pyramid(-12.5,-0.95,1.25,1.25,9.6,11.0,mat='roof')  # pyramidal metal cap
    front=((-14.7,5.1),(-14.7,-7.0))
    for t in (0.35,0.72):  # identical entrances, granite slab steps, hoods
        s.steps(front,t,w=1.9,top=0.35,n=2)
        v=5.1-12.1*t; s.box(-15.35,-14.7,v-0.95,v+0.95,3.0,3.22,mat='roof')
        s.brackets(((-15.2,v-0.8),(-15.2,v+0.8)),3.0,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/ridge 8.2m, tower 12.8m; Overture height 9.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

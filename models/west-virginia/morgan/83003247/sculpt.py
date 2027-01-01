#!/usr/bin/env python3
"""Dawson, T. H. B., House (300 S. Green St., Berkeley Springs).
Evidence: 1880 L-shaped two-story red brick Italianate-Gothic house, gabled corrugated-tin roofs with interior gable-end chimneys and massive open-work eave screens, segmental window/door openings with heavy wooden cornice heads and louvered shutters, massive steep cross gable framing central front bay, two three-sided bays flanking entrance linked by roof and balustraded deck forming recessed porch across first story, centered doorway with segmental transom and sidelights, ornate side porch. Section 7 + Photos viewed (brick cross gable, white ornate porch, bays).
MATCH: Top candidate score 53.3, name 'T.H.B. Dawson House', dist 3.4 m, 172.7 m2. Accepted.
Frame u at -7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: bays lowered to first-storey prisms linked by balustraded deck/recessed porch, eave-screen band, shutters and heavy cornice heads added, ell/porch projection trimmed toward the footprint. Stage 6 fix: solid eave-screen bands replaced with true open-work (top/bottom rails + dense vertical spindles with brick showing through the gaps, brackets below) on front and west eaves, matching open-work spandrel under the recessed porch deck; ell trimmed 9.8->9.0 m, bay faces 7.0->6.45 m and porch/deck edge 7.35->6.55 m toward the footprint outline, columns/rails/steps moved in."""
import math, sys
from pathlib import Path
REF="83003247"; NAME='Dawson, T. H. B., House'; GERS="4016739d-e1d3-4995-b793-8b2cbc17f165"
ANG=-7; EAVE=7.2; TOTAL=11.2
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-78.22723151666666, 39.62427923333333)
FOOTPRINTS=[
 {'gersId': '4016739d-e1d3-4995-b793-8b2cbc17f165', 'version': 2, 'outline': [[-78.227283, 39.6243694], [-78.2273589, 39.6242648], [-78.2272594, 39.624222], [-78.2272205, 39.6242757], [-78.2271521, 39.6242463], [-78.2271152, 39.6242972], [-78.227283, 39.6243694]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f4fbfecd8b8e53c0c3cf2456ebcf434017fd570c8d8e53c0a105b2e8e7cf434059ad026b8b8e53c0ccb8a981e6cf4340c51edac78a8e53c000982144e8cf4340ef2df6a8898e53c01393814de7cf43402b1b310e898e53c0007e7cf8e8cf4340f4fbfecd8b8e53c0c3cf2456ebcf4340",-78.22723151666666,39.62427923333333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-7.7,9.2,-5.7,6.55,0,0.8,mat='trim')
    s.walls(-7.5,7.5,-5.5,5.5,0.8,7.2)
    s.roof_gable(-7.5,7.5,-5.5,5.5,7.2,10.4,axis='u',over=0.45)
    s.roof_gable(-3.2,3.2,-5.5,5.5,7.2,11.2,axis='v',over=0.45)
    s.walls(7.5,9.0,-5.5,0.5,0.8,6.6)
    s.roof_gable(7.5,9.0,-5.5,0.5,6.6,9.2,axis='v',over=0.3)
    for uc in (-5.2,5.2):
        s.prism([(uc-1.9,5.5),(uc-1.2,6.45),(uc+1.2,6.45),(uc+1.9,5.5)],0.8,4.15,cap='trim')
    s.box(-7.2,7.2,5.5,6.55,0.8,1.25,mat='trim')
    s.box(-7.35,7.35,5.4,6.6,4.15,4.45,mat='roof')


    for uc in (-5.2,5.2):
        W(((uc-1.2,6.45),(uc+1.2,6.45)),[0.5],0.95,1.7,4.0,'arch')
        W(((uc-1.9,5.5),(uc-1.2,6.45)),[0.5],0.65,1.7,4.0,'arch')
        W(((uc+1.2,6.45),(uc+1.9,5.5)),[0.5],0.65,1.7,4.0,'arch')
        W(((-7.5,5.5),(7.5,5.5)),[(uc+7.5)/15],1.0,4.9,6.9,'arch')
    W(((-7.5,5.5),(7.5,5.5)),[0.5],1.45,1.25,4.1,'arch')
    W(((-7.5,5.5),(7.5,5.5)),[0.5],1.5,4.9,6.9,'arch')
    for seg in [((-7.5,-5.5),(-7.5,5.5)),((9.0,-5.5),(9.0,0.5)),((-7.5,-5.5),(9.0,-5.5))]:
        W(seg,[0.28,0.72],1.0,1.7,4.1,'arch'); W(seg,[0.28,0.72],1.0,4.9,6.9,'arch')


    s.band(-7.5,7.5,-5.5,5.5,6.85,7.2,mat='trim',off=0.09)
    # open-work eave screens: rails + dense spindles, gaps open to the brick
    # (no solid band), brackets below, under front and west eaves
    for h0,h1 in [(6.78,6.9),(6.28,6.4)]:
        s.seg((-7.5,5.5),(7.5,5.5),h0,h1,mat='trim',off=0.14)
        s.seg((-7.5,-5.5),(-7.5,5.5),h0,h1,mat='trim',off=0.14)
    u=-7.25
    while u<=7.26:
        s.box(u-0.045,u+0.045,5.55,5.69,6.36,6.82,mat='trim'); u+=0.55
    v=-5.25
    while v<=5.26:
        s.box(-7.69,-7.55,v-0.045,v+0.045,6.36,6.82,mat='trim'); v+=0.55
    s.brackets(((-7.3,5.68),(7.3,5.68)),6.3,n=20)
    s.brackets(((-7.68,-5.3),(-7.68,5.3)),6.3,n=14)
    # recessed first-storey porch under the linking deck, open-work spandrel
    for u in range(-7,8,2): s.column(u,6.38,1.25,4.15,r=0.12)
    s.rail(((-7.1,6.42),(7.1,6.42)),1.25,2.15,n=26)
    for h0,h1 in [(4.0,4.12),(3.58,3.68)]:
        s.seg((-7.2,6.45),(7.2,6.45),h0,h1,mat='trim',off=0.06)
    u=-7.0
    while u<=7.01:
        s.box(u-0.04,u+0.04,6.47,6.59,3.64,4.04,mat='trim'); u+=0.5
    s.brackets(((-7.3,6.5),(7.3,6.5)),4.15,n=18)
    # balustraded deck above the bays/porch, with returns
    s.rail(((-7.25,6.45),(7.25,6.45)),4.45,5.32,n=28)
    s.rail(((-7.25,5.55),(-7.25,6.45)),4.45,5.32,n=3)
    s.rail(((7.25,6.45),(7.25,5.55)),4.45,5.32,n=3)
    # heavy cornice heads + louvered shutters on the front openings
    for u,w,h in [(-5.2,1.0,6.9),(0,1.5,6.9),(5.2,1.0,6.9),(0,1.45,4.1)]:
        s.box(u-w/2-0.28,u+w/2+0.28,5.44,5.78,h,h+0.34,mat='trim')
    for uc in (-5.2,5.2):
        s.box(uc-0.85,uc+0.85,6.39,6.65,4.0,4.3,mat='trim')
    for u in (-5.2,0,5.2):
        for du in (-0.85,0.85):
            s.box(u+du-0.21,u+du+0.21,5.5,5.64,4.9,6.9,mat='accent')
    s.chimney(-7,0,9.4,11.6,w=0.85); s.chimney(8.25,-2.5,8.2,10.2,w=0.8)
    s.steps(((-7.5,6.55),(7.5,6.55)),0.5,w=2.6,top=1.25,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m / total 11.2 m cross gable from two tall stories + photo; Overture height 5.74 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

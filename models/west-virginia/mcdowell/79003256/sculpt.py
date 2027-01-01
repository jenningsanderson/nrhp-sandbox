#!/usr/bin/env python3
"""McDowell County Courthouse (Wyoming St., Welch).
Evidence: 1893-94 Romanesque Revival courthouse, 90x56 ft rectangular 2.5-story native rock-faced stone block, square 3-story tower at NE corner with pyramidal roof, clock faces and louvered belfry, intersecting truncated hip slate roofs, wall dormers with circular windows and gable finials, west entrance recessed under Byzantine columns supporting balustraded architrave, paired double-hung windows flat-headed first floor and arched second, stone dentil cornice, three tall square corbeled chimneys; 1909 north annex same materials joined by porte-cochere connector. Section 7 + Photos viewed (rock-faced stone tower/entrance). Later stone-veneered additions in footprint not modelled in detail.
MATCH: Top candidate score 53.6, exact name, dist 11.4 m, 1041.9 m2 merged original+annex+later additions. Accepted, flagged merged/partial.
Frame u at 89 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="79003256"; NAME='McDowell County Courthouse'; GERS="730c2401-55a1-4083-bc01-b7f04559c844"
ANG=89; EAVE=10.0; TOTAL=18.8  # stage-5 tower raised so clock/belfry read
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-81.584134603125, 37.432611471875)
FOOTPRINTS=[
 {'gersId': '730c2401-55a1-4083-bc01-b7f04559c844', 'version': 2, 'outline': [[-81.5840073, 37.4325289], [-81.5840065, 37.4325766], [-81.5840412, 37.4325765], [-81.5840416, 37.4326043], [-81.5840418, 37.4326176], [-81.5840626, 37.4326174], [-81.5840636, 37.4326746], [-81.5840636, 37.4326769], [-81.5841288, 37.4326763], [-81.5841293, 37.432704], [-81.5840712, 37.4327045], [-81.5840753, 37.4329529], [-81.5840754, 37.4329605], [-81.5842471, 37.4329588], [-81.584243, 37.4327028], [-81.5841833, 37.4327034], [-81.5841831, 37.4326911], [-81.5841828, 37.4326757], [-81.5842444, 37.4326751], [-81.5842434, 37.4326156], [-81.5842599, 37.4326154], [-81.584259, 37.4325613], [-81.5842578, 37.4324845], [-81.5842355, 37.4324847], [-81.5842344, 37.4324153], [-81.5842342, 37.4324042], [-81.5842336, 37.4323695], [-81.584058, 37.4323713], [-81.5840596, 37.4324654], [-81.5840599, 37.4324865], [-81.5840397, 37.4324867], [-81.5840404, 37.4325288], [-81.5840073, 37.4325289]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002100000004882760606554c09509641b5db74240b189cc5c606554c0e70187ab5eb74240106157ee606554c05342b0aa5eb742403ae004f0606554c0f34de4935fb74240ce9fdbf0606554c046d6750360b7424045741948616554c01c57c80160b742402d324b4c616554c0aa679ce161b742402d324b4c616554c0099ee7f461b74240b629c35d626554c08c20dfef61b74240aa08dc5f626554c0986c3cd862b7424045a22b6c616554c0802a6edc62b74240b0f95d7d616554c0ab1a29006bb742407b59c97d616554c0dbfae93f6bb742401ad2f24d646554c0f941a7316bb74240af7ac03c646554c09e712bce62b74240a4175a42636554c01bef33d362b742400f588341636554c098e2056c62b74240af384140636554c00fa3d6ea61b74240c1b79f42646554c09225cee561b74240d9f96d3e646554c0a5deaef25fb7424050b7a283646554c07c5f01f15fb742403259dc7f646554c0f4812e2b5eb74240b5dbd37a646554c072c3efa65bb74240626a4b1d646554c09c429da85bb74240af4cae18646554c020e5716259b742401a8dd717646554c097d3540559b742405c4e5315646554c0d9243fe257b74240e63dce34616554c0509d58f157b742408d3a843b616554c066d3b6065bb74240ec59c63c616554c013bbb6b75bb7424034c40ce8606554c03c3a64b95bb74240bd62fcea606554c0004a8d1a5db7424004882760606554c09509641b5db74240",-81.584134603125,37.432611471875)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)

    s.walls(-24,3,-8.5,8.5,0,10)
    # intersecting truncated hips: hip planes stop at a flat deck (stage 5)
    s.roof_hip(-24,3,-8.5,8.5,10,12.9,inset=8.5,over=0.4)
    s.roof_hip(-14.5,-5.5,-8.5,8.5,10,13.1,inset=7.6,over=0.35)  # cross hip
    s.box(-16.5,-4.5,-2.4,2.4,12.85,13.1,mat='roof')  # truncated deck
    s.walls(10,32,-8,8,0,9.6)
    s.roof_hip(10,32,-8,8,9.6,12.5,inset=7.8,over=0.4)
    s.box(15,27,-2.2,2.2,12.45,12.7,mat='roof')
    s.walls(3,10,-4,4,3.2,8.6)
    s.box(3,10,-4.4,4.4,8.6,9.0,mat='roof')
    # stage-5 fix: square 3-story tower projecting at the NE corner
    # (u+ = north, v- = east in this frame), clear of annex/connector
    s.walls(-2.5,4.9,-11.6,-3.6,0,15.6)
    s.band(-2.5,4.9,-11.6,-3.6,9.55,10.0,mat='trim',off=0.12)
    s.band(-2.5,4.9,-11.6,-3.6,15.15,15.6,mat='trim',off=0.14)
    s.pyramid(1.2,-7.6,4.35,4.35,15.6,18.8)
    s.cone(1.2,-7.6,0.22,18.55,19.25,mat='accent')  # tower finial
    for uc in (-16,-6,18,26):  # west wall dormers
        s.walls(uc-1.6,uc+1.6,7.6,9.0,8.2,11.4)
        s.roof_gable(uc-1.6,uc+1.6,7.6,9.0,11.4,12.6,axis='v',over=0.2)
        s.cone(uc,9.05,0.16,12.55,13.25,mat='accent')  # gable finial
    for vc in (-4.2,4.2):  # south wall dormers (stage 5)
        s.walls(-25.4,-22.8,vc-1.6,vc+1.6,8.2,11.4)
        s.roof_gable(-25.4,-22.8,vc-1.6,vc+1.6,11.4,12.6,axis='u',over=0.2)
        s.cone(-25.45,vc,0.16,12.55,13.25,mat='accent')

        # openings/features

    def WP(seg,ts,h0,h1,kind='rect'):  # documented paired double-hung windows
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); dt=0.48/L
        for t in ts: W(seg,[t-dt,t+dt],0.72,h0,h1,kind)
    for seg,ts in [(((-24,8.5),(3,8.5)),[0.12,0.28,0.44,0.62,0.80]),(((10,8),(32,8)),[0.15,0.35,0.55,0.75,0.90]),(((-24,-8.5),(-2.5,-8.5)),[0.18,0.45,0.72]),(((10,-8),(32,-8)),[0.2,0.45,0.7,0.9])]:
        WP(seg,ts,1.4,4.6); WP(seg,ts,5.6,9.0,'arch')  # flat-headed below, arched above
    W(((-12,8.5),(-8,8.5)),[0.5],2.2,0,4.2,'arch')
    for uc in (-16,-6,18,26):
        W(((uc-1.6,9.0),(uc+1.6,9.0)),[0.5],0.95,9.0,10.9,'disc')  # circular dormer window
    for vc in (-4.2,4.2):
        W(((-25.4,vc-1.6),(-25.4,vc+1.6)),[0.5],0.95,9.0,10.9,'disc')
    # tower: paired windows, clock face and louvered belfry on four elevations
    tower_faces=[((-2.5,-11.6),(4.9,-11.6)),((4.9,-3.6),(-2.5,-3.6)),
                 ((4.9,-11.6),(4.9,-3.6)),((-2.5,-3.6),(-2.5,-11.6))]
    for seg in tower_faces:
        WP(seg,[0.5],1.4,4.6); WP(seg,[0.5],5.6,9.0,'arch')
        W(seg,[0.5],2.0,10.55,12.55,'disc',mat='trim')  # clock face
        W(seg,[0.5],1.45,12.85,14.85,'arch')  # belfry opening
        a,b=seg; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        dx,dy=(b[0]-a[0]),(b[1]-a[1]); L=math.hypot(dx,dy); dx,dy=dx/L,dy/L
        for h in (13.25,13.65,14.05,14.45):  # belfry louvers / ornate grille
            s.seg((mx-dx*0.62,my-dy*0.62),(mx+dx*0.62,my+dy*0.62),h,h+0.1,'trim',off=0.13)
    for ue in (-24,32):
        WP(((ue,-8.5),(ue,8.5)),[0.3,0.7],1.4,4.6); WP(((ue,-8.5),(ue,8.5)),[0.3,0.7],5.6,9.0,'arch')

        # materials/refinement

    s.band(-24,3,-8.5,8.5,9.55,10.0,mat='trim',off=0.1)
    s.band(10,32,-8,8,9.15,9.6,mat='trim',off=0.1)
    s.band(-24,3,-8.5,8.5,5.05,5.4,mat='trim',off=0.07)
    for du in (-1.7,1.7): s.column(-10+du,9.35,0,4.2,r=0.34,mat='trim')
    s.box(-12.4,-7.6,8.5,9.7,4.2,4.75,mat='trim')
    s.rail(((-12.3,9.6),(-7.7,9.6)),4.75,5.55,n=9)
    # dentil cornice rows + rock-faced course lines (stage 5)
    s.brackets(((-24,8.5),(3,8.5)),9.55,n=36); s.brackets(((-24,-8.5),(-2.5,-8.5)),9.55,n=28)
    s.brackets(((-24,-8.5),(-24,8.5)),9.55,n=22); s.brackets(((10,8),(32,8)),9.15,n=30)
    for h in (2.6,7.4):
        s.seg((-24,8.5),(3,8.5),h,h+0.14,'accent',off=0.035)
        s.seg((-24,-8.5),(-2.5,-8.5),h,h+0.14,'accent',off=0.035)
    for u in (-20,-12,14):  # three tall square chimneys, corbeled caps
        s.chimney(u,-3,11.5,14.6,w=1.0)
        s.box(u-0.68,u+0.68,-3.68,-2.32,13.85,14.2,mat='trim')
        s.box(u-0.58,u+0.58,-3.58,-2.42,14.2,14.45,mat='wall')
    for v in (-3.6,3.6):
        s.column(3.4,v,0,3.2,r=0.3); s.column(9.6,v,0,3.2,r=0.3)
    s.steps(((-12,8.5),(-8,8.5)),0.5,w=3.0,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0 m / total 18.8 m (tower, stage-5 raised) from 2.5 stories + 3-story tower photo proportion; Overture height 12.88 m is between eave and tower top.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""130 E Flaming Gorge Way (Sweetwater Auto Company, Green River Downtown Historic District Building No. 3), 130 E. Flaming Gorge Way, Green River (08001306).
Evidence: 1919 one-story rectilinear concrete/brick auto garage, curved barrel roof, raised concrete basement, square brick corner piers corbelled above roofline, 3-bay NE facade central recessed driveway/garage, flanking elevated recessed entrances/display windows, brick-red stucco tympanum; 9-bay sides pilasters/9-light windows/paired basement windows; rear 3 bays. Photos in Text PDF viewed (Collier 2008, SW view of NNE front, barrel arch). Photos PDF not digitized.
Match: DISTRICT/COMPLEX-PARTIAL + SPLIT FOOTPRINT: ref is Green River Downtown Historic District (12 contributing); principal assigned building No.3 Sweetwater Auto only, other members+overpass unmodelled. Overture splits it d0420a21 161m2 5.1m + adjacent 0703f873 194m2 sharing edge; combined 17.6m width x ~20m depth converges with 3-bay/9-bay description and boundary (~60ft row). Both FOOTPRINTS modelled as one. footprintProblem: split, neither half alone is building; anchor primary ring mean unverified.
u at -37deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf. No generator/textures. STAGE5 judge-fix round (HELD stage3, pending-rejudge); see README."""
FOOTPRINTS=[{'gersId': 'd0420a21-4fa2-459c-b4fd-279bcd0301ea', 'version': 1, 'outline': [[-109.4666169, 41.5277267], [-109.4667552, 41.5275861], [-109.4666772, 41.5275412], [-109.4665369, 41.5276821], [-109.4666169, 41.5277267]]}, {'gersId': '0703f873-1e5d-4c63-8eaa-9f09b37234f7', 'version': 1, 'outline': [[-109.466608, 41.5277357], [-109.4666983, 41.5277854], [-109.4668455, 41.5276359], [-109.4667552, 41.5275861], [-109.4666169, 41.5277267], [-109.466608, 41.5277357]]}]
import math, sys
from pathlib import Path
REF="08001306"; NAME='130 E Flaming Gorge Way (Sweetwater Auto Company, Green River Downtown Historic District Building No. 3)'; GERS="d0420a21-4fa2-459c-b4fd-279bcd0301ea"
ANG=-37; EAVE=4.6; TOTAL=7.2
WALL=[0.52, 0.30, 0.22, 1]; ROOF=[0.20, 0.21, 0.24, 1]; ACCENT=[0.58, 0.26, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-109.46664061999999, 41.52765256); WKB="01030000000100000005000000b350210ddd5d5bc0eedc6a8c8cc344403acf3351df5d5bc07fa9faf087c344407df20b0ade5d5bc074a5547886c3444024f895bddb5d5bc0a11749168bc34440b350210ddd5d5bc0eedc6a8c8cc34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m total 7.2m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Massing: combined split footprint, concrete raised basement, brick story
    s.walls(-13.4,4.1,-9.7,10.2,0,1.4,mat="trim"); s.walls(-13.4,4.1,-9.7,10.2,1.4,4.6)
    # Smooth barrel roof: 25 facets following the shallow arch in Collier photo
    N=25
    for i in range(N):
        a=-13.4+17.5*i/N; b=-13.4+17.5*(i+1)/N
        ha=4.6+2.4*math.sin(math.pi*i/N); hb=4.6+2.4*math.sin(math.pi*(i+1)/N)
        s.B.roof_quad("roof",(s.T(a,-9.9),ha),(s.T(b,-9.9),hb),(s.T(b,10.4),hb),(s.T(a,10.4),ha))
    # Brick-red stucco tympanums as smooth arch polygons (front+rear), not stepped boxes
    for v in (10.22,-9.72):
        cx=-4.65
        for i in range(N):
            a=-13.4+17.5*i/N; b=-13.4+17.5*(i+1)/N
            ha=4.55+2.45*math.sin(math.pi*i/N); hb=4.55+2.45*math.sin(math.pi*(i+1)/N)
            s.B.g.triangle("accent",P(s.T(cx,v),4.55),P(s.T(a,v),ha),P(s.T(b,v),hb))
    # Square brick corner piers, concrete bases, corbel caps above eave line
    for u in (-13.4,4.1):
        for v in (-9.7,10.2):
            s.box(u-0.5,u+0.5,v-0.5,v+0.5,0,1.4,"trim")
            s.box(u-0.45,u+0.45,v-0.45,v+0.45,1.4,5.05,"accent")
            s.box(u-0.62,u+0.62,v-0.62,v+0.62,4.85,5.2,"accent")
    # Front: dark recessed central driveway/garage (4 small lights), glazed flanks
    s.win(((-7.4,10.2),(-1.9,10.2)),0.5,5.2,0.35,4.25,"rect","roof")
    for u in (-6.2,-5.2,-4.2,-3.2):
        s.win(((u-0.32,10.24),(u+0.32,10.24)),0.5,0.55,3.35,3.85,"rect","trim")
    # west bay: central entrance flanked by display glass; east bay: offset entrance, 3 display windows
    s.win(((-13.0,10.2),(-12.0,10.2)),0.5,0.9,1.55,4.05,"rect","roof")
    s.win(((-11.9,10.2),(-10.6,10.2)),0.5,1.15,1.45,3.95,"door")
    s.win(((-10.4,10.2),(-7.7,10.2)),0.5,2.5,1.55,4.05,"rect","roof")
    for a,b in ((-1.6,0.6),(0.75,2.4)):
        s.win(((a,10.2),(b,10.2)),0.5,b-a-0.15,1.55,4.05,"rect","roof")
    s.win(((2.55,10.2),(3.75,10.2)),0.5,1.05,1.45,3.95,"door")
    # paired basement windows below east display windows (only east pair visible per text)
    for u in (-0.6,1.5):
        s.win(((u-0.55,10.2),(u+0.55,10.2)),0.5,0.95,0.35,1.15,"rect","roof")
    # 9-bay sides: pilasters, regular 9-light windows, paired basement windows
    for side in (-13.4,4.1):
        for i in range(10):
            v=-9.7+i*19.9/9
            s.box(side-0.16,side+0.16,v-0.22,v+0.22,1.4,4.6,"accent")
        for i in range(9):
            v=-8.6+i*2.15
            s.win(((side,v-0.75),(side,v+0.75)),0.5,1.35,2.15,4.25,"rect","roof")
            s.win(((side,v-0.75),(side,v+0.75)),0.5,1.15,0.35,1.2,"rect","roof")
    # Rear 3 bays + basement garage/door
    for u in (-10.5,-4.65,1.2):
        s.win(((u-1.3,-9.7),(u+1.3,-9.7)),0.5,2.2,2.15,4.25,"rect","roof")
    s.win(((-6.2,-9.7),(-3.1,-9.7)),0.5,2.8,0,2.4,"rect","roof")
    s.win(((0.4,-9.7),(1.6,-9.7)),0.5,1.0,0,2.2,"door")
    # Rowlock band + modest concrete entrance steps (documented)
    s.band(-13.4,4.1,-9.7,10.2,1.35,1.58,mat="accent",off=0.08)
    s.steps(((-11.9,10.2),(-10.6,10.2)),0.5,w=1.5,top=1.45,n=3)
    s.steps(((2.55,10.2),(3.75,10.2)),0.5,w=1.4,top=1.45,n=3)
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3,wall_color=[1,1,1,1],extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":"HELD stage3 mean 2.20; stage5 fix pending independent re-judge; footprintProblem: one-of-several/split; see README"}))

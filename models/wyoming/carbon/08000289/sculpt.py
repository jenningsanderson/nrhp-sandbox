#!/usr/bin/env python3
"""The Fossil Cabin + Boylan Stone House, US 30 east of Medicine Bow
(08000289). Evidence read/seen: NPS nomination Section 7 + embedded
photo pages (Text PDF fetched to shared Wyoming NPS cache 2026-12-30;
Photos PDF not digitized separately -- photos are in the Text PDF:
site overviews, cabin east front, north/south sides, west rear,
interior, house south front + east/west sides + north rear, house+
garage, chicken coop). Cabin (1932, contributing): one storey,
28 ft 4 in x 18 ft 4 in, faces east (photo captions; Section 7 says
southwest), walls of dinosaur bones in random courses with wide mortar
joints, no visible foundation, no chimney; east facade three bays --
paired 4/1 double-hung, 3 ft 4 in door with three divided lites,
single 4/1 double-hung, concrete-overlay sills, wood frames no
surrounds; west rear two 3-lite fixed, north side paired 4/1 + single
3-lite fixed, south side two 4/1; gable roof asphalt shingles (1987,
replaced flat roof), ridge N-S, plain gable ends; picket fence front
(not modelled). Stone House (c.1932, contributing): 1.5-storey
gable-roofed frame sided with sandstone, 40 ft 4 in x 36 ft 5 in,
short wing wall at SE and SW ends of the south front extending facade
to 70 ft 3 in, small rock shed in each wing wall (north side, small
door), paired double-hung on facade, single double-hung elsewhere,
facade entrance, double door north to basement (grade slopes S to N),
gable ends weatherboard above stone. Chicken house (contributing,
23 x 17 ft 8 in, sandstone slabs, crenellated parapet) NOT modelled --
no defensible candidate footprint; garage non-contributing, not
modelled. footprintProblem: one-of-several.
Match scrutinized: named 85c4de5b 'Fossil Bone Cabin' (15.4x13.1 m,
202.5 m2) is ~4x the documented cabin area and matches the Stone
House plan (12.3x11.1 m + wing walls) far better -- the OSM name sits
on the house footprint. Unnamed f6405fcc SW of it (10.2 N-S x 7.0 m,
71.6 m2) matches the cabin orientation/position (west of house,
east front to parking lot) though oversize vs documented 8.64x5.59 m;
cabin modelled inset to documented dimensions inside it. 1f1c2c46 NE
(7.3x2.9 m) fits neither chicken house nor garage plan; rejected.
Anchor = cabin footprint ring vertex-mean, never NRHP point; house
offset +22.2 E, +17.2 N from anchor per footprint centroids.
Frame u east, v north. Stages 1-3 judged HELD 3.00 (one-of-several);
stage 5 judge fix pending re-judge: low thin wing walls at documented
70 ft 3 in overall facade, small rock sheds behind, geometric bone/
sandstone coursing (wide pale mortar cabin, darker sparser sandstone
joints house, weatherboard gable ends), 4/1 lite bars + concrete sill
overlays + sign board, paired house facade windows. candidate.gltf =
rounds/stage-5.gltf byte-identical; judged stage-1..3 retained.
No generic generator, no photo textures. HELD pending re-judge."""
FOOTPRINTS=[{'gersId': 'f6405fcc-e7d6-475a-a2aa-6765ded49210', 'version': 1, 'outline': [[-106.07342, 41.8650607], [-106.0735044, 41.8650635], [-106.07351, 41.8649717], [-106.0734256, 41.8649688], [-106.07342, 41.8650607]]}, {'gersId': '85c4de5b-066b-41b8-8f05-b8a4e2e58783', 'version': 1, 'outline': [[-106.0731114, 41.8652362], [-106.0732967, 41.8652243], [-106.0732831, 41.8651066], [-106.0730978, 41.8651185], [-106.0731114, 41.8652362]]}]
import sys
from pathlib import Path
REF="08000289"; NAME="The Fossil Cabin"
GERS="f6405fcc-e7d6-475a-a2aa-6765ded49210"
ANG=0; EAVE=3.6; TOTAL=6.2
WALL=[0.66,0.58,0.47,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.15,0.16,0.17,1]
TEXTURE="stone"
ANCHOR=(-106.073465, 41.8650162)
WKB="01030000000100000005000000d4b7cce9b2845ac006c71b4fbaee44402d87cc4bb4845ac04dbb9866baee4440747b4963b4845ac096bb8564b7ee44401bac4901b3845ac0ba07324cb7ee4440d4b7cce9b2845ac006c71b4fbaee4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
CAB=(-2.8,2.8,-4.32,4.32)          # documented 5.59 x 8.64 m, inset
HX,HY=22.2,17.2                    # house centre rel cabin anchor
HOU=(HX-6.15,HX+6.15,HY-5.55,HY+5.55)  # documented 12.3 x 11.1 m

def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    s.B.c=s.T(11,8)
    # Stage 1 massing: cabin block + N-S gable; house block + E-W gable,
    # south wing walls with rock sheds.
    s.prism([(CAB[0],CAB[2]),(CAB[1],CAB[2]),(CAB[1],CAB[3]),(CAB[0],CAB[3])],0,3.0,mat="wall")
    s.roof_gable(CAB[0],CAB[1],CAB[2],CAB[3],3.0,4.35,axis="v",over=0.45)
    s.prism([(HOU[0],HOU[2]),(HOU[1],HOU[2]),(HOU[1],HOU[3]),(HOU[0],HOU[3])],0,EAVE,mat="wall")
    s.roof_gable(HOU[0],HOU[1],HOU[2],HOU[3],EAVE,TOTAL,axis="u",over=0.5)
    for sgn in (-1,1):  # wing walls extending the south facade
        u0=HX+sgn*6.15; u1=HX+sgn*10.7
        lo,hi=min(u0,u1),max(u0,u1)
        s.prism([(lo,HOU[2]),(hi,HOU[2]),(hi,HOU[2]+0.55),(lo,HOU[2]+0.55)],0,2.5,mat="wall")
        s.box(lo+0.4,hi-0.4,HOU[2]+0.55,HOU[2]+2.3,0,2.3,"wall")  # rock shed
        s.roof_shed_v(lo+0.4,hi-0.4,HOU[2]+0.55,HOU[2]+2.3,2.55,2.3,over=0.15)
    if stage<2: return s
    # Stage 2 cabin openings: east front paired window, door, single.
    s.B.c=s.T(0,0)  # outward reference = cabin centre
    s.win(((CAB[1],3.55),(CAB[1],1.55)),0.5,1.7,1.15,2.55,"rect")
    s.win(((CAB[1],0.52),(CAB[1],-0.52)),0.5,1.02,0.05,2.5,"door")
    s.win(((CAB[1],-1.85),(CAB[1],-3.15)),0.5,1.1,1.15,2.55,"rect")
    # West rear two 3-lite fixed; north gable end paired + fixed;
    # south gable end two 4/1 (Section 7 + side photos).
    for v in (2.2,-2.2):
        s.win(((CAB[0],v-0.55),(CAB[0],v+0.55)),0.5,1.1,1.35,2.5,"rect")
    s.win(((-1.75,CAB[3]),(0.05,CAB[3])),0.5,1.6,1.15,2.55,"rect")
    s.win(((0.75,CAB[3]),(1.85,CAB[3])),0.5,1.0,1.45,2.5,"rect")
    for u in (-1.35,1.35):
        s.win(((u+0.55,CAB[2]),(u-0.55,CAB[2])),0.5,1.1,1.15,2.55,"rect")
    # House south front: paired windows flanking facade entrance.
    s.B.c=s.T(HX,HY)  # outward reference = house centre
    for du in (-4.1,4.1):
        s.win(((HX+du-0.85,HOU[2]),(HX+du+0.85,HOU[2])),0.5,1.6,1.15,2.75,"rect")
    s.win(((HX-0.55,HOU[2]),(HX+0.55,HOU[2])),0.5,1.05,0.15,2.7,"door")
    s.steps(((HX+1.1,HOU[2]-0.15),(HX-1.1,HOU[2]-0.15)),0.5,w=1.8,top=0.15,n=2)
    # House north rear: double basement door + windows; gable ends.
    s.win(((HX-0.85,HOU[3]),(HX+0.85,HOU[3])),0.5,1.6,0.1,2.5,"door")
    for du in (-4.2,4.2):
        s.win(((HX+du-0.55,HOU[3]),(HX+du+0.55,HOU[3])),0.5,1.05,1.3,2.75,"rect")
    for u,sgn in ((HOU[0],-1),(HOU[1],1)):
        for v in (HY-2.6,HY+2.6):
            seg=((u,v-0.5),(u,v+0.5)) if sgn<0 else ((u,v+0.5),(u,v-0.5))
            s.win(seg,0.5,1.0,1.3,2.75,"rect")
        seg=((u,HY-0.42),(u,HY+0.42)) if sgn<0 else ((u,HY+0.42),(u,HY-0.42))
        s.win(seg,0.5,0.8,4.35,5.35,"rect")  # gable-end attic window
    # Wing-wall shed doors (north side of each shed).
    for sgn in (-1,1):
        u=HX+sgn*8.4
        s.win(((u-0.42,HOU[2]+2.3),(u+0.42,HOU[2]+2.3)),0.5,0.8,0.05,2.0,"door")
    s.chimney(HX+3.4,HY,5.4,6.85,w=0.65,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: cabin concrete sill band + sign
    # board over door, house watertable/cornice bands, gable-end
    # weatherboard triangles suggested by trim band at eave.
    s.band(CAB[0],CAB[1],CAB[2],CAB[3],2.78,3.02,mat="trim",off=0.1)
    s.box(CAB[1]-0.05,CAB[1]+0.22,-1.5,1.5,2.62,2.95,"trim")
    s.band(HOU[0],HOU[1],HOU[2],HOU[3],0,0.55,mat="trim",off=0.1)
    s.band(HOU[0],HOU[1],HOU[2],HOU[3],EAVE-0.4,EAVE,mat="trim",off=0.16)
    for sgn in (-1,1):
        u0=HX+sgn*6.15; u1=HX+sgn*10.7; lo,hi=min(u0,u1),max(u0,u1)
        s.box(lo,hi,HOU[2]-0.08,HOU[2]+0.62,2.42,2.62,"trim")
    return s

def build5():
    # Stage 5 judge fix (HELD 3.00): low wing walls, coursing read,
    # 4/1 detail. Overall facade HX+-10.7 = 21.4 m = documented
    # 70 ft 3 in (not overshot); chicken house NOT modelled.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    s.B.c=s.T(11,8)
    # Massing: cabin + house as judged, weatherboard (trim) gables
    s.prism([(CAB[0],CAB[2]),(CAB[1],CAB[2]),(CAB[1],CAB[3]),(CAB[0],CAB[3])],0,3.0,mat="wall")
    s.roof_gable(CAB[0],CAB[1],CAB[2],CAB[3],3.0,4.35,axis="v",over=0.45,gable="trim")
    s.prism([(HOU[0],HOU[2]),(HOU[1],HOU[2]),(HOU[1],HOU[3]),(HOU[0],HOU[3])],0,EAVE,mat="wall")
    s.roof_gable(HOU[0],HOU[1],HOU[2],HOU[3],EAVE,TOTAL,axis="u",over=0.5,gable="trim")
    for sgn in (-1,1):  # LOW thin wing walls (judge fix 1): 1.05 m,
        # well below sill mid-height, 0.35 thick, stone cap; small
        # rock shed set behind (north of) each wall, near outer end
        u0=HX+sgn*6.15; u1=HX+sgn*10.7
        lo,hi=min(u0,u1),max(u0,u1)
        s.prism([(lo,HOU[2]),(hi,HOU[2]),(hi,HOU[2]+0.35),(lo,HOU[2]+0.35)],0,1.05,mat="wall")
        s.box(lo-0.03,hi+0.03,HOU[2]-0.05,HOU[2]+0.42,1.05,1.18,"trim")
        cu=HX+sgn*8.9
        s.box(cu-1.25,cu+1.25,HOU[2]+0.5,HOU[2]+2.05,0,1.85,"wall")
        s.roof_shed_v(cu-1.25,cu+1.25,HOU[2]+0.5,HOU[2]+2.05,1.78,2.02,over=0.14)
    # Geometric coursing (judge fix 2; texture carries wall colour,
    # mortar geometry makes it read): cabin random courses, wide
    # pale mortar joints; house sandstone, darker sparser joints.
    def courses(u0,u1,v0,v1,heights,mat,thick,off,jstep):
        # horizontal joints on all four faces + staggered verticals
        faces=[((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]
        for a,b in faces:
            for h in heights:
                s.seg(a,b,h,h+thick,mat,off=off)
            L=((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5
            hs=[0.12]+heights
            for k in range(len(hs)-1):
                x=jstep*(0.5 if k%2 else 0.05)
                while x<L-0.25:
                    f0,f1=x/L,(x+0.07)/L
                    p0=(a[0]+(b[0]-a[0])*f0,a[1]+(b[1]-a[1])*f0)
                    p1=(a[0]+(b[0]-a[0])*f1,a[1]+(b[1]-a[1])*f1)
                    s.seg(p0,p1,hs[k]+0.03,hs[k+1]-0.03,mat,off=off)
                    x+=jstep
    s.B.c=s.T(0,0)  # outward ref = cabin centre
    courses(CAB[0],CAB[1],CAB[2],CAB[3],
            [0.42,0.88,1.26,1.74,2.14,2.58],"trim",0.13,0.03,0.8)
    s.B.c=s.T(HX,HY)  # outward ref = house centre
    courses(HOU[0],HOU[1],HOU[2],HOU[3],
            [0.62,1.24,1.86,2.48,3.1],"accent",0.09,0.025,1.35)
    # Weatherboard siding lines on house gable ends (trim triangles
    # above eave): horizontal accent lines narrowing with height
    for u in (HOU[0]-0.03,HOU[1]+0.03):
        for h,wdt in ((4.15,4.55),(4.75,3.3),(5.35,2.05)):
            s.seg((u,HY-wdt),(u,HY+wdt),h,h+0.06,"accent",off=0.01)
    # Cabin openings with 4/1 lite bars + concrete sill overlays
    s.B.c=s.T(0,0)
    def cabin_win(seg,w,h0=1.15,h1=2.55):
        s.win(seg,0.5,w,h0,h1,"rect")
        a,b=seg; cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
        # upper-sash lite bar (4 lites over 1) + sill overlay slab
        if abs(a[0]-b[0])<0.01:  # east/west face
            s.box(cx-0.05,cx+0.13,cy-w/2,cy+w/2,h1-0.42,h1-0.34,"trim")
            s.box(cx-0.06,cx+0.2,cy-w/2-0.1,cy+w/2+0.1,h0-0.13,h0-0.02,"trim")
        else:  # north/south face
            s.box(cx-w/2,cx+w/2,cy-0.05,cy+0.13,h1-0.42,h1-0.34,"trim")
            s.box(cx-w/2-0.1,cx+w/2+0.1,cy-0.06,cy+0.2,h0-0.13,h0-0.02,"trim")
    cabin_win(((CAB[1],3.55),(CAB[1],1.55)),1.7)   # paired 4/1
    s.win(((CAB[1],0.52),(CAB[1],-0.52)),0.5,1.02,0.05,2.5,"door")
    cabin_win(((CAB[1],-1.85),(CAB[1],-3.15)),1.1)  # single 4/1
    for v in (2.2,-2.2):
        cabin_win(((CAB[0],v-0.55),(CAB[0],v+0.55)),1.1,1.35,2.5)
    cabin_win(((-1.75,CAB[3]),(0.05,CAB[3])),1.6)
    cabin_win(((0.75,CAB[3]),(1.85,CAB[3])),1.0,1.45,2.5)
    for u in (-1.35,1.35):
        cabin_win(((u+0.55,CAB[2]),(u-0.55,CAB[2])),1.1)
    # House facade rhythm: paired double-hung flanking entrance
    s.B.c=s.T(HX,HY)
    for du in (-4.1,4.1):
        for d2 in (-0.48,0.48):
            s.win(((HX+du+d2-0.36,HOU[2]),(HX+du+d2+0.36,HOU[2])),0.5,0.72,1.15,2.75,"rect")
    s.win(((HX-0.55,HOU[2]),(HX+0.55,HOU[2])),0.5,1.05,0.15,2.7,"door")
    s.steps(((HX+1.1,HOU[2]-0.15),(HX-1.1,HOU[2]-0.15)),0.5,w=1.8,top=0.15,n=2)
    s.win(((HX-0.85,HOU[3]),(HX+0.85,HOU[3])),0.5,1.6,0.1,2.5,"door")
    for du in (-4.2,4.2):
        s.win(((HX+du-0.55,HOU[3]),(HX+du+0.55,HOU[3])),0.5,1.05,1.3,2.75,"rect")
    for u,sgn in ((HOU[0],-1),(HOU[1],1)):
        for v in (HY-2.6,HY+2.6):
            seg=((u,v-0.5),(u,v+0.5)) if sgn<0 else ((u,v+0.5),(u,v-0.5))
            s.win(seg,0.5,1.0,1.3,2.75,"rect")
        seg=((u,HY-0.42),(u,HY+0.42)) if sgn<0 else ((u,HY+0.42),(u,HY-0.42))
        s.win(seg,0.5,0.8,4.35,5.35,"rect")
    for sgn in (-1,1):  # rock-shed doors, north side
        u=HX+sgn*8.9
        s.win(((u-0.4,HOU[2]+2.05),(u+0.4,HOU[2]+2.05)),0.5,0.78,0.05,1.72,"door")
    s.chimney(HX+3.4,HY,5.4,6.85,w=0.65,mat="wall")
    # Bands + sign board over cabin door (abstract letter ticks)
    s.B.c=s.T(0,0)
    s.band(CAB[0],CAB[1],CAB[2],CAB[3],2.8,3.02,mat="trim",off=0.1)
    s.box(CAB[1]-0.02,CAB[1]+0.2,-1.45,1.45,2.6,2.94,"accent")
    for v in (-1.2,-0.85,-0.5,-0.15,0.2,0.55,0.9,1.2):
        s.box(CAB[1]+0.18,CAB[1]+0.24,v-0.09,v+0.09,2.7,2.84,"trim")
    s.band(HOU[0],HOU[1],HOU[2],HOU[3],0,0.5,mat="trim",off=0.09)
    s.band(HOU[0],HOU[1],HOU[2],HOU[3],EAVE-0.34,EAVE,mat="trim",off=0.14)
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Cabin eave 3.0 m ridge 4.35 m; Stone House eave 3.6 m ridge 6.2 m, estimated from photos/documented plans; chicken house unmodelled, one-of-several (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5 judge fix: low wing walls, bone/sandstone coursing; cabin eave 3.0 m ridge 4.35 m, house eave 3.6 m ridge 6.2 m; chicken house unmodelled, one-of-several (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

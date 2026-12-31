"""Park Addition School, 1100 Richardson Court, Cheyenne (05000703).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-31 (south front, front+west, front+east,
north rear+east). 1921 1-1/2 story side-gabled English-bond red brick
(80 ft E-W x 25 ft N-S) with truncated hipped northern component
(46x60 ft), raised basement, asphalt shingles, exposed rafter ends,
light-brick belt course, full-height advance pavilion with pedimented
semi-circular-arch entry, fanlight/sidelights, decorative brickwork and
corbeling, terra-cotta sign band and end-gable medallions, large boarded
window bays flanking the pavilion, five basement windows a side,
bricked-in end-gable bays; ca.1949 parapeted flat-roof brick addition
(72x36 ft, lighter brick) on the north, all bays boarded (vacant).
Match: top candidate d7c6b397 v2 named "Park Addition" (OSM+Microsoft
ML, 646.2 m2, height 4.92 m, score 109.7, point-in-footprint,
name-sim 0.79); outline 26.2x30.3 m T-plan but merges the hip component
and 1949 addition into one 19.5x21 m rectangle and the south block is
26.2x9.1 m vs documented 24.4x7.6 m. footprintProblem: wrong-shape.
Frame u east / v north; origin = footprint ring vertex-mean, never
NRHP point. No arguments; writes rounds/stage-1..2.gltf and
candidate.gltf (= rounds/stage-3.gltf). No generic generator, no photo
textures. Stage 5 fix (judge HELD 3.1, wrong-shape): inset
segmented boarded bays, every window boarded pale, roof break
between side gable and truncated hip with lowered roof mass,
articulated arched entry, lighter-brick 1949 addition with
boarded banding on east/north/west. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'd7c6b397-798b-4008-880a-df025c0c098b', 'version': 2, 'outline': [[-104.8336993, 41.1428109], [-104.8339303, 41.1428132], [-104.8339319, 41.1426195], [-104.8339719, 41.1426206], [-104.8339704, 41.1425429], [-104.8336623, 41.1425394], [-104.8336592, 41.1426218], [-104.8336962, 41.1426218], [-104.8336993, 41.1428109]]}]
import sys
from pathlib import Path
REF="05000703"; NAME="Park Addition School"
GERS="d7c6b397-798b-4008-880a-df025c0c098b"
ANG=0; EAVE=5.4; TOTAL=8.6
WALL=[0.58, 0.32, 0.23, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.22, 0.26, 0.3, 1]
TEXTURE="brick"
ANCHOR=(-104.8338152, 41.1426488)
WKB="01030000000100000009000000ae0c4f545b355ac09481a8a0479244402f69311d5f355ac0f3b7f3b347924440d565e7235f355ac0cd22145b419244401c12adcb5f355ac0325e4e6441924440407562c55f355ac075e382d83e9244401f9a1eb95a355ac01bb226bb3e9244409c001eac5a355ac02c595f6e419244402b734e475b355ac02c595f6e41924440ae0c4f545b355ac09481a8a047924440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,2)
    # Stage 1 massing: south side-gabled block (wings recessed behind the
    # advance pavilion), full-height central pavilion, truncated-hip
    # northern component, 1949 parapeted flat-roof addition behind it.
    for u0,u1 in ((-13,-2.6),(2.6,13)):
        s.prism([(u0,-11.4),(u1,-11.4),(u1,-3),(u0,-3)],0,5.4,mat="wall")
    s.roof_gable(-13,13,-11.4,-3,5.4,7.7,axis="u",over=0.45)  # stage-5: lowered
    s.prism([(-2.6,-12.4),(2.6,-12.4),(2.6,-3),(-2.6,-3)],0,6.2,mat="wall")
    s.roof_gable(-2.6,2.6,-12.4,-3,6.2,8.6,axis="v",over=0.35)
    s.prism([(-9.7,-3),(9.7,-3),(9.7,7),(-9.7,7)],0,5.35,mat="wall")
    s.roof_hip(-9.7,9.7,-3,7,5.35,7.15,6.8,over=0.4)  # stage-5: hip below gable, real break
    s.prism([(-9.7,7),(9.7,7),(9.7,18),(-9.7,18)],0,6.8,mat="wall",cap="roof")
    if stage<2: return s
    # Stage 2 openings: boarded large south bays flanking the pavilion,
    # five basement windows a side, arched fanlight entry with sidelights,
    # bricked-in end-gable bays with medallions, boarded 1949 bands,
    # brick + round metal chimneys.
    for sgn in (-1,1):
        ua,ub=(sgn*3.6,sgn*12.0) if sgn>0 else (-12.0,-3.6)
        # stage-5: inset boarded bay, dark boarded upper + pale
        # boarded/bricked lower, brick piers dividing it in three
        s.win(((ua,-11.4),(ub,-11.4)),0.5,7.2,3.85,4.9,"rect",mat="accent")
        s.win(((ua,-11.4),(ub,-11.4)),0.5,7.2,2.78,3.85,"rect",mat="trim")
        for f in (1/3,2/3):
            pu=ua+(ub-ua)*f
            s.box(pu-0.28,pu+0.28,-11.62,-11.34,2.64,5.05,"wall")
        for k in range(5):
            u=sgn*(4.2+k*1.95)
            s.win(((u-0.45,-11.4),(u+0.45,-11.4)),0.5,0.85,0.75,2.05,"rect",mat="trim")  # boarded basement
    s.win(((1.15,-12.4),(-1.15,-12.4)),0.5,2.1,0.35,3.9,"arch")
    for du in (-1.85,1.85):
        s.win(((du+0.3,-12.4),(du-0.3,-12.4)),0.5,0.55,0.5,3.2,"rect")
    s.steps(((2.0,-12.5),(-2.0,-12.5)),0.5,w=3.2,top=0.35,n=2)
    s.win(((0.65,-12.4),(-0.65,-12.4)),0.5,1.2,4.9,6.0,"arch")
    s.win(((0.42,-12.4),(-0.42,-12.4)),0.5,0.8,6.55,7.35,"disc",mat="trim")
    for u,sgn in ((-13,-1),(13,1)):
        seg=((u,-9.6),(u,-4.8)) if sgn<0 else ((u,-4.8),(u,-9.6))
        s.win(seg,0.5,2.2,2.7,4.9,"rect",mat="trim")
        s.win(seg,0.5,0.85,6.15,7.0,"disc",mat="trim")
        seg2=((u,0.5),(u,5.5)) if sgn<0 else ((u,5.5),(u,0.5))
        # hip-component side windows sit on its own u=+-9.7 walls
        uu=sgn*9.7
        seg2=((uu,0.0),(uu,6.0)) if sgn<0 else ((uu,6.0),(uu,0.0))
        for t in (0.28,0.72):
            s.win(seg2,t,1.5,2.6,4.8,"rect",mat="trim")  # boarded
    s.win(((-8.6,18),(8.6,18)),0.5,15.5,4.6,6.05,"rect",mat="accent")
    s.win(((-8.6,18),(8.6,18)),0.5,15.5,3.65,4.6,"rect",mat="trim")
    s.win(((-8.6,18),(8.6,18)),0.5,2.0,0.3,2.6,"door")
    for u,sgn in ((-9.7,-1),(9.7,1)):
        seg=((u,8.5),(u,16.5)) if sgn<0 else ((u,16.5),(u,8.5))
        s.win(seg,0.5,6.8,4.6,6.05,"rect",mat="accent")
        s.win(seg,0.5,6.8,3.65,4.6,"rect",mat="trim")
    s.chimney(0,3.2,6.4,8.8,w=1.0,mat="wall")
    s.cyl(-6.5,12.5,0.32,6.8,8.4,mat="accent",seg=10)
    s.cyl(6.5,12.5,0.32,6.8,8.4,mat="accent",seg=10)
    if stage<3: return s
    # Stage 3 materials: light-brick belt course / watertable, terra-cotta
    # sign panel, corbelled cornice bands, exposed rafter ends, parapet cap.
    for (u0,u1,v0,v1) in ((-13,13,-11.4,-3),(-9.7,9.7,-3,7),(-9.7,9.7,7,18)):
        s.band(u0,u1,v0,v1,2.32,2.64,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,0,0.55,mat="trim",off=0.08)
    s.band(-13,13,-11.4,-3,5.05,5.4,mat="trim",off=0.16)
    s.band(-2.6,2.6,-12.4,-3,5.85,6.2,mat="trim",off=0.16)
    s.band(-9.7,9.7,7,18,6.45,6.85,mat="trim",off=0.18)
    s.box(-2.3,2.3,-12.62,-12.38,4.25,4.72,"trim")
    for k in range(13):
        u=-12+k*2
        if abs(u)>3:
            s.box(u-0.09,u+0.09,-11.85,-11.35,5.05,5.32,"trim")
    for sgn in (-1,1):
        for k in range(4):
            s.box(sgn*2.45-0.3,sgn*2.45+0.3,-12.55,-12.3,4.9+k*0.34,5.12+k*0.34,"trim")
    if stage<5: return s
    # Stage 5: boarding divisions on every boarded bay/window.
    for sgn in (-1,1):
        ua,ub=(3.6,12.0) if sgn>0 else (-12.0,-3.6)
        for h in (3.12,3.48,4.2,4.55):
            s.box(ua,ub,-11.56,-11.42,h,h+0.07,"accent")
        for k in range(5):                               # basement boards
            u=sgn*(4.2+k*1.95)
            s.box(u-0.45,u+0.45,-11.56,-11.42,1.36,1.44,"accent")
            s.box(u-0.04,u+0.04,-11.56,-11.42,0.75,2.05,"accent")
        # end-gable bricked bay divisions
        u=sgn*13.0
        for h in (3.4,4.1):
            s.box(min(u,u+sgn*0.16),max(u,u+sgn*0.16),-9.4,-5.0,h,h+0.07,"accent")
    # Roof break: pale flashing/valley strips where hip meets the
    # side-gabled block, so the two roofs no longer merge.
    s.box(-9.9,9.9,-3.35,-2.95,5.28,5.52,"trim")
    s.box(-13.1,13.1,-3.3,-3.0,5.32,5.56,"trim")
    for sgn in (-1,1):
        s.box(sgn*9.7-0.22,sgn*9.7+0.22,-3.4,7.2,5.28,5.5,"trim")
    # Entry articulation inside the arch: fanlight, sidelights, door
    # leaf with divisions, keystone and arch surround.
    s.win(((0.85,-12.52),(-0.85,-12.52)),0.5,1.6,3.15,4.05,"arch",mat="trim")
    s.box(-0.62,0.62,-12.58,-12.44,0.35,3.15,"accent")   # door leaf
    s.box(-0.05,0.05,-12.62,-12.5,0.35,3.15,"trim")
    for h in (1.25,2.15):
        s.box(-0.62,0.62,-12.62,-12.5,h,h+0.08,"trim")
    for du in (-1.85,1.85):                              # sidelight boards
        s.box(du-0.3,du+0.3,-12.56,-12.44,0.5,3.2,"trim")
        s.box(du-0.3,du+0.3,-12.6,-12.48,1.8,1.88,"accent")
    s.box(-0.22,0.22,-12.66,-12.42,3.95,4.45,"trim")     # keystone
    s.box(-1.45,-1.2,-12.6,-12.4,0.35,3.6,"trim")
    s.box(1.2,1.45,-12.6,-12.4,0.35,3.6,"trim")
    # Sign-band lettering ticks on the terra-cotta panel.
    for i in range(19):
        if i%6==5: continue
        u=2.0-i*0.22
        s.box(u-0.055,u+0.055,-12.72,-12.6,4.36,4.62,"accent")
    # 1949 addition: lighter-brick reading via pale piers between the
    # boarded bands + boarding divisions, east/north/west elevations.
    for u in range(-8,9,2):
        s.box(u-0.24,u+0.24,17.9,18.14,3.55,6.15,"trim")
    for h in (4.05,4.6,5.3):
        s.box(-8.6,8.6,18.0,18.14,h,h+0.08,"accent")
    for sgn in (-1,1):
        u=sgn*9.7
        for v in (9.5,11.5,13.5,15.5):
            s.box(min(u,u+sgn*0.24),max(u,u+sgn*0.24),v-0.24,v+0.24,3.55,6.15,"trim")
        for h in (4.05,4.6,5.3):
            s.box(min(u,u+sgn*0.16),max(u,u+sgn*0.16),8.5,16.5,h,h+0.08,"accent")
        # pale lighter-brick wainscot strip under the band
        s.box(min(u,u+sgn*0.14),max(u,u+sgn*0.14),7.2,17.8,2.7,3.55,"trim")
    s.box(-9.5,9.5,17.92,18.08,2.7,3.55,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1-1/2 story + raised basement; eave 5.4 m, pavilion gable 8.6 m estimated from photos (footprint height 4.92 m); stage-5 roof mass lowered (gable 7.7 m, hip 7.15 m); pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

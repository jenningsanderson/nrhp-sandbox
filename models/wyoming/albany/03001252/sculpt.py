#!/usr/bin/env python3
"""Lincoln School, 209 S. Cedar St., Laramie (03001252). Section 7 + Photos read/viewed 2026-12-30: one-story buff-brick school in 3 phases (1924 west N-S bar, 1939 east addition via narrow connector, 1953 NW addition), irregular T plan, low-hipped green-tile roofs with flat decks, 1939 intersecting gable over SE pavilion, large 5x nine-over-nine window banks E/W, blind brick panels, label molding + lunette at SE entrance, paired connector doors N/S, SW recessed entry, 2 chimneys. Match: named 'Lincoln Community Center' footprint 59b14554 v3, 7.3 m from NRHP point, T outline matches Section 7. footprintProblem none. No generator, no photo textures. Pending judge. Stage 5 (judge fix): steeper/narrower phase hips, projecting SE pavilion with visible gable face, five-unit nine-over-nine banks with light mullions, framed recessed blind brick panels; pending re-judge."""
FOOTPRINTS=[
 {'gersId': '59b14554-fade-47ac-8b38-3ec3ec18610a', 'version': 3, 'outline': [[-105.6005271, 41.3121955], [-105.6006457, 41.3122029], [-105.6006955, 41.3117465], [-105.6005759, 41.3117392], [-105.600571, 41.3117838], [-105.6004534, 41.3117766], [-105.6004451, 41.3118535], [-105.6004069, 41.3118511], [-105.6004083, 41.3118386], [-105.6002849, 41.311831], [-105.6002857, 41.3118235], [-105.6001391, 41.3118144], [-105.6001259, 41.3119355], [-105.600111, 41.3119346], [-105.6001043, 41.3119967], [-105.6002669, 41.3120067], [-105.6002687, 41.3119908], [-105.600392, 41.3119984], [-105.6003933, 41.3119861], [-105.6004316, 41.3119885], [-105.6004023, 41.3122564], [-105.6005012, 41.3122625], [-105.6005115, 41.3121688], [-105.6005299, 41.3121699], [-105.6005271, 41.3121955]]},
]
import math, sys
from pathlib import Path
REF="03001252"; NAME="Lincoln School"
GERS="59b14554-fade-47ac-8b38-3ec3ec18610a"
ANG=0; EAVE=4.4; TOTAL=6.4
WALL=[0.78,0.66,0.47,1]; ROOF=[0.25,0.42,0.35,1]; ACCENT=[0.22,0.2,0.18,1]; TEXTURE="brick"
ANCHOR=(-105.60039488333332, 41.311964645833335)
WKB="0103000000010000001900000026b737096f665ac0ac3aab05f6a74440ea7ea9fa70665ac0b29bbe43f6a74440aed689cb71665ac03c122f4fe7a744400251e6d56f665ac0cb70f211e7a7444044fb58c16f665ac018361488e8a7444069f118d46d665ac03c54ae4be8a74440c8e248b16d665ac052d2c3d0eaa74440bcf20f116d665ac05edca1bceaa74440ce2fef166d665ac0b250c653eaa7444017725b116b665ac082700514eaa744406a70b6146b665ac0e84f1bd5e9a7444042e3d3ad68665ac00036c588e9a74440e27e767668665ac00f7ba180eda7444012bef73768665ac0d4be1479eda7444018acdd1b68665ac0df7a0382efa74440c317dcc56a665ac00251e6d5efa74440ffd368cd6a665ac091538550efa74440ec3191d26c665ac0c1334690efa74440330f05d86c665ac03e271829efa74440095fa9786d665ac0321d3a3defa744405dbcc4fd6c665ac0bdfb8804f8a744405ccd959c6e665ac034a2b437f8a74440cd57c9c76e665ac0716ab125f5a744404a31f6146f665ac0d6a5eb2ef5a7444026b737096f665ac0ac3aab05f6a74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local m: west bar x -25..-3, y -25..27; NW jog x -11..-1, y 23..33;
# connector+east stem x -1..24, y -17..5. SE pavilion x 11..24.
def build(stage=3):
    fix=stage>=5  # stage-5 judge fix; stages 1-3 unchanged
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(PTS,0,EAVE,mat="wall")
    if fix:
        # Judge: hips merged into flat slabs, SE gable invisible. Each phase
        # gets a tighter, steeper hip (photo slope ~30 deg, narrow flat deck
        # read as short ridge); SE pavilion projects south as a real volume
        # carrying a visible brick gable face above the entrance/lunette.
        s.box(12.5,23,-17.6,-15.6,0,EAVE,"wall")            # projecting SE pavilion
        s.roof_hip(-25,-9.5,-25,23,EAVE,6.8,6,over=0.45)  # 1924 west bar
        s.roof_hip(-11,0,5,33,EAVE,6.5,4,over=0.4)     # 1953 NW addition
        s.roof_hip(-1.5,24,-16.5,4.8,EAVE,6.8,5.5,over=0.45) # 1939 east addition
        s.roof_gable(12.5,23,-17.6,1.5,EAVE,7.15,axis="v",over=0.4)  # SE gable, face at y=-17.6
        s.roof_gable(-3,9,-15,4,4.0,5.5,axis="u",over=0.3)   # narrow connector, steeper
        s.roof_hip(-14,-1,-21,5,EAVE,6.4,4.5,over=0.4)         # 1924 east classroom wing, intersecting hip (covers footprint east of west bar)
    else:
        s.roof_hip(-25,-3,-25,27,EAVE,6.0,7,over=0.4)          # 1924 west bar, low hip flat deck
        s.roof_hip(-11,-1,22,33,EAVE,5.7,3.5,over=0.35)        # 1953 NW addition
        s.roof_hip(-2,24,-17,5,EAVE,6.1,6,over=0.4)            # 1939 east addition
        s.roof_gable(11,24,-17,3,EAVE,TOTAL,axis="v",over=0.35) # SE intersecting gable pavilion
        s.roof_gable(-3,9,-15,4,4.0,5.0,axis="u",over=0.3)     # narrow connector
    if stage<2: return s
    W=((-25,22),(-25,-22)); E=((24,-16),(24,4))
    SS=((0,-16),(22,-16)); NN=((22,4),(0,4))
    def bank(seg,t,w=6.5):
        # Five tall nine-over-nine units (Section 7/photo): wide brick piers
        # between units, light mullions giving 3x3 lites in each sash.
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); uw=w/5-0.24
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,t,w+0.3,[(-.5,3.78),(.5,3.78),(.5,3.92),(-.5,3.92)],"trim",0.09)  # header
        s.B.poly(a,b,t,w+0.3,[(-.5,1.0),(.5,1.0),(.5,1.14),(-.5,1.14)],"trim",0.09)    # lug sill
        for k in range(5):
            tt=t+(k-2)*(w/5)/L
            s.win(seg,tt,uw,1.2,3.7,"rect")
            for du in (-uw/6,uw/6):
                s.B.poly(a,b,tt+du/L,0.045,[(-.5,1.2),(.5,1.2),(.5,3.7),(-.5,3.7)],"trim",0.095)
            for hh in (1.62,2.03,2.87,3.28):
                s.B.poly(a,b,tt,uw,[(-.5,hh),(.5,hh),(.5,hh+0.045),(-.5,hh+0.045)],"trim",0.095)
    if fix:
        for t in (0.15,0.38,0.62,0.85): bank(W,t)                   # west five-unit banks
        for t in (0.25,0.55): bank(SS,t,6.0)                        # 1939 south banks
        for t in (0.3,0.65): bank(NN,t,6.0)
        bank(E,0.5,5.5)                                             # east bank
        SE=((12.5,-17.6),(23,-17.6))                                # on projecting pavilion face
    else:
        for t in (0.15,0.38,0.62,0.85): s.win(W,t,6.5,1.2,3.7,"rect")   # west window banks
        for t in (0.25,0.55): s.win(SS,t,6.0,1.2,3.7,"rect")            # 1939 south banks
        for t in (0.3,0.65): s.win(NN,t,6.0,1.2,3.7,"rect")
        s.win(E,0.5,3.0,1.2,3.7,"rect")
        SE=((11,-17),(24,-17))
    s.win(SE,0.5,2.2,0.2,3.0,"door")                                # SE main entrance
    s.win(SE,0.5,2.4,3.5,4.3,"arch")                                # lunette above
    s.win(((0,-15),(8,-15)),0.5,2.0,0.2,3.1,"door")                 # connector S paired doors
    s.win(((8,4),(0,4)),0.5,2.0,0.2,3.1,"door")                     # connector N paired doors
    s.win(((-20,-25),(-12,-25)),0.5,2.0,0.2,3.1,"door")             # SW recessed entry
    s.win(((-25,-6),(-25,2)),0.5,1.4,0.6,2.8,"door")                # west loading-dock door
    if fix: bank(((-11,33),(-1,33)),0.5,5.5)                        # 1953 north bank
    else:
        for t in (0.2,0.5,0.8): s.win(((-11,33),(-1,33)),t,2.4,1.2,3.6,"rect")
    if stage<3: return s
    if fix:
        def blind(seg,t,w=3.6):
            # Recessed blind brick panel (photo): cream header/sill frame,
            # buff-brick panel field (wall texture carries colour) divided
            # by proud brick piers -- not a glazed/trim window.
            L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
            a,b=s.T(*seg[0]),s.T(*seg[1])
            s.B.poly(a,b,t,w+0.36,[(-.5,0.92),(.5,0.92),(.5,3.98),(-.5,3.98)],"trim",0.055)
            s.B.poly(a,b,t,w,[(-.5,1.08),(.5,1.08),(.5,3.82),(-.5,3.82)],"wall",0.075)
            for du in (-w/6,w/6):
                s.B.poly(a,b,t+du/L,0.3,[(-.5,1.08),(.5,1.08),(.5,3.82),(-.5,3.82)],"wall",0.11)
            s.B.poly(a,b,t,w+0.44,[(-.5,0.9),(.5,0.9),(.5,1.04),(-.5,1.04)],"trim",0.1)
            s.B.poly(a,b,t,w+0.44,[(-.5,3.82),(.5,3.82),(.5,3.98),(-.5,3.98)],"trim",0.1)
            for du in (-w/2,w/2):
                s.B.poly(a,b,t+du/L,0.2,[(-.5,1.0),(.5,1.0),(.5,3.9),(-.5,3.9)],"trim",0.1)
        for t in (0.27,0.5,0.73): blind(W,t)                        # west blind panels between banks
        blind(((-25,-24.6),(-15,-24.9)),0.5,4.2)                    # 1924 south blind panel
        s.band(-25,-9.5,-25,23,4.05,4.4,mat="trim",off=0.08)       # cornice, phase-fitted
        s.band(-1.5,24,-16.5,4.8,4.05,4.4,mat="trim",off=0.08)
        s.band(12.5,23,-17.6,-15.6,4.05,4.4,mat="trim",off=0.08)    # pavilion cornice
        s.box(12.2,23.3,-17.9,-17.45,3.15,3.45,"trim")              # SE label molding on pavilion
        s.chimney(-14,8,6.0,7.7,w=0.9,mat="wall")                   # 1924 deck chimney
        s.chimney(4,1,5.9,7.4,w=0.8,mat="wall")                     # 1939 salient chimney
        s.box(-26.6,-25,-7.5,0.5,0,0.9,"trim")                      # west loading dock
        s.steps(((15,-17.6),(20,-17.6)),0.5,w=3.0,top=0.45,n=3)
        return s
    for t in (0.27,0.5,0.73): s.win(W,t,3.2,1.0,3.9,"rect",mat="trim")  # blind brick panels
    s.band(-25,-3,-25,27,4.05,4.4,mat="trim",off=0.08)              # cornice band west
    s.band(-2,24,-17,5,4.05,4.4,mat="trim",off=0.08)
    s.box(10.6,24.4,-17.45,-16.9,3.15,3.45,"trim")                  # SE label molding
    s.chimney(-14,8,5.4,7.2,w=0.9,mat="wall")                       # 1924 deck chimney
    s.chimney(4,1,5.2,6.9,w=0.8,mat="wall")                         # 1939 salient chimney
    s.box(-26.6,-25,-7.5,0.5,0,0.9,"trim")                          # west loading dock
    s.steps(((15,-17),(20,-17)),0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave from Overture height 4.33 m / 12 ft ceilings; roof photo-estimated; pending judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    # Stage 3 retained exactly as judged: write it as candidate, copy to
    # rounds/stage-3, then overwrite candidate with stage 5 below.
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'none',
                "heldReason":'pending independent judge'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    SPEC.total=7.15  # stage-5 SE gable ridge (stages 1-3 keep 6.4)
    SPEC.height_note+=" Stage 5 judge fix: steeper phase hips, projecting SE pavilion/gable, five-unit nine-over-nine banks, recessed blind brick panels; pending re-judge."
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'none',
                "heldReason":'stage-5 judge fix pending independent re-judge (stage-3 mean 3.40)'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

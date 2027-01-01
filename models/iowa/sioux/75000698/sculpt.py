#!/usr/bin/env python3
"""Zwemer Hall, Northwestern College, 101 7th St. SW Orange City (75000698).
1894 Romanesque Revival, George Pass Sr: 68x72 ft, tower 90 ft hexagonal with tiers of windows, large Roman arch over main entrance/steps, flat buttresses blending into large roof gables, varied windows, NW circular extension like medieval tower with round wall/roof; Mankato rock, pressed brick, Mankato cream stone trim. Photo: 3 stories+basement, entry arch, tower right-of-center with belfry arches+pyramidal cap, round turret right, gable left with round-arch window. IDENTITY: index top candidate ba482972 is 'Vogel Welcome Center' (wrong building, 14.9m from stale NRHP point); correct footprint is candidate 85d9236d named 'Zwemer Hall' 161m S - modelled on that. footprintProblem: outline 25.6x25.8m/543m2 vs 68x72ft/454m2, includes additions/merged mass; curve on S edge taken as round extension, front modelled S; coordinator must fix index GERS.
Stage-5 fix (2026-12-31, held pending re-judge): historic 68x72ft block separated from lower west/SE additions (outline L/notches honoured, merged wing removed), true hexagonal tower prism w/ 3-face belfry tiers, Mankato rock/cream materials (stone basement, floor bands, quoins, lighter wall); orientation/index gates unchanged, still HELD.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '85d9236d-d78e-4a66-a630-1561587334ec', 'version': 2, 'outline': [[-96.0581144, 42.9980758], [-96.0583381, 42.9980759], [-96.0583699, 42.9980757], [-96.0583961, 42.9980691], [-96.0584075, 42.9980522], [-96.0584075, 42.9980345], [-96.058394, 42.9980208], [-96.0583699, 42.9980149], [-96.0583699, 42.9979757], [-96.0584262, 42.9979757], [-96.0584264, 42.9978996], [-96.0583216, 42.9978992], [-96.0583216, 42.9978835], [-96.0583163, 42.9978678], [-96.0583028, 42.9978521], [-96.0582733, 42.9978423], [-96.0582385, 42.9978443], [-96.058217, 42.997856], [-96.0581661, 42.997856], [-96.0581661, 42.9978776], [-96.0581124, 42.9978776], [-96.0581144, 42.9980758]]},
]
import math, sys
from pathlib import Path
REF="75000698"; NAME="Zwemer Hall, Northwestern College"; GERS="85d9236d-d78e-4a66-a630-1561587334ec"
ANG=0; EAVE=11.0; TOTAL=27.4
WALL=[0.57, 0.39, 0.3, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.36, 0.46, 0.54, 1]; TEXTURE="stone"  # Mankato rock/cream
ANCHOR=(-96.05830741, 42.99794887)
WKB="010300000001000000160000004edb7525b80358c0ebf6a3f2c07f454017e7b9cfbb0358c080b67af3c07f454088e41a55bc0358c05637cdf1c07f4540b1edfec2bc0358c0f7d26fbac07f4540d595cff2bc0358c0b559ab2cc07f4540d595cff2bc0358c0cee33098bf7f4540171230babc0358c0275d4425bf7f454088e41a55bc0358c0da35c6f3be7f454088e41a55bc0358c0f2d9f0aabd7f4540b18e3e41bd0358c0f2d9f0aabd7f4540464e1542bd0358c08258912cbb7f4540a029858abb0358c02f5a3629bb7f4540a029858abb0358c0e8db82a5ba7f4540b8544a74bb0358c0a15dcf21ba7f4540fad0aa3bbb0358c05adf1b9eb97f4540b86eefbfba0358c06088e64bb97f45408f37f92dba0358c00080ad5cb97f45408fc4cbd3b90358c0060fd3beb97f4540184f4efeb80358c0060fd3beb97f4540184f4efeb80358c09bb40474ba7f45407e5f121db80358c09bb40474ba7f45404edb7525b80358c0ebf6a3f2c07f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Historic block = 68x72 ft exactly: u -5.1..15.7 (20.8m) x v -7.9..14.0 (21.9m).
    # West + south masses in outline are additions: modelled lower/separate, not merged wing.
    s.walls(-5.1,15.7,-7.9,14.0,0,EAVE); s.roof_hip(-5.1,15.7,-7.9,14.0,EAVE,15.6,6.0,over=0.35)
    s.walls(-9.7,-5.1,-5.4,7.3,0,8.6); s.roof_hip(-9.7,-5.1,-5.4,7.3,8.6,10.6,1.6,over=0.25)  # west addition, lower
    s.box(7.4,11.5,-10.3,-7.9,0,5.8,mat='wall'); s.roof_hip(7.4,11.5,-10.3,-7.9,5.8,7.0,1.2,over=0.2)  # SE addition step, subordinate
    s.win(((11.5,-10.3),(7.4,-10.3)),0.5,1.3,1.6,4.4,kind='arch')
    s.cyl(3,-7.8,4.6,0,EAVE,mat='wall',seg=24); s.cone(3,-7.8,5.0,EAVE,14.6,mat='roof',seg=24)  # circular extension, round roof
    # hexagonal tower 90 ft: true hex prism (was square box), belfry arches on 3 south faces
    s.cyl(8.8,-7.6,2.35,0,23.2,mat='wall',seg=6); s.cone(8.8,-7.6,2.85,23.2,27.4,mat='roof',seg=6)
    s.cyl(8.8,-7.6,2.55,19.6,20.05,mat='trim',seg=6); s.cyl(8.8,-7.6,2.5,10.55,11.0,mat='trim',seg=6)
    S=((15.7,-7.9),(-5.1,-7.9)); N=((-5.1,14.0),(15.7,14.0)); W=((-5.1,14.0),(-5.1,-7.9)); E=((15.7,-7.9),(15.7,14.0))
    # Roman-arch entry west of turret (orientation gate unresolved: front kept south, see README)
    s.win(S,0.88,3.0,0.6,5.2,kind='arch'); s.win(S,0.88,1.9,0.6,3.6,kind='door'); s.steps(S,0.88,w=3.4,top=0.6,n=3)
    for t in (0.06,):  # south bay clear of entry/turret/tower/addition
        s.win(S,t,1.35,1.4,4.2,kind='arch'); s.win(S,t,1.35,5.4,8.2,kind='arch'); s.win(S,t,1.2,8.8,10.5,kind='arch')
    for seg in (N,E):
        for t in (0.12,0.3,0.48,0.66,0.84):
            s.win(seg,t,1.3,1.4,4.2,kind='arch'); s.win(seg,t,1.3,5.4,8.2,kind='arch'); s.win(seg,t,1.15,8.8,10.5,kind='arch')
    AW=((-9.7,7.3),(-9.7,-5.4)); AS=((-5.1,-5.4),(-9.7,-5.4))
    for t in (0.25,0.55,0.85):
        s.win(AW,t,1.2,1.4,4.0,kind='arch'); s.win(AW,t,1.2,5.2,7.8,kind='arch')
    s.win(AS,0.5,1.2,1.4,4.0,kind='arch'); s.win(AS,0.5,1.2,5.2,7.8,kind='arch')
    for h0,h1 in [(6,8.6),(11,13.6),(16,18.6),(20.2,22.6)]:
        for _a in (210,270,330):
            import math as _m; _r=_m.radians(_a); _u,_v=8.8+2.35*_m.cos(_r),-7.6+2.35*_m.sin(_r)
            _seg=((_u+0.85*_m.sin(_r),_v-0.85*_m.cos(_r)),(_u-0.85*_m.sin(_r),_v+0.85*_m.cos(_r)))
            s.win(_seg,0.5,1.15,h0,h1,kind='arch')  # tower tiers/belfry, 3 faces
    for _a in (200,245,290,335):
        import math as _m; _r=_m.radians(_a); _u,_v=3+4.6*_m.cos(_r),-7.8+4.6*_m.sin(_r)
        _seg=((_u+1.1*_m.sin(_r),_v-1.1*_m.cos(_r)),(_u-1.1*_m.sin(_r),_v+1.1*_m.cos(_r)))
        s.win(_seg,0.5,1.2,1.6,4.2,kind='arch'); s.win(_seg,0.5,1.2,5.6,8.4,kind='arch')
    s.dormer(-3.4,-7.9,'S',EAVE-0.4,w=3.2,h=2.6,depth=2.2)  # large front gable
    # Mankato cream trim: stone basement, floor bands, cornice, corner quoins
    s.band(-5.1,15.7,-7.9,14.0,0,1.6,mat='trim',off=0.13)
    s.band(-5.1,15.7,-7.9,14.0,4.7,5.05,mat='trim',off=0.1); s.band(-5.1,15.7,-7.9,14.0,8.45,8.75,mat='trim',off=0.1)
    s.band(-5.1,15.7,-7.9,14.0,10.55,11.0,mat='trim',off=0.13)
    s.band(-9.7,-5.1,-5.4,7.3,0,1.2,mat='trim',off=0.1); s.band(-9.7,-5.1,-5.4,7.3,8.25,8.6,mat='trim',off=0.1)
    for cu,cv in [(-5.1,-7.9),(15.7,-7.9),(-5.1,14.0),(15.7,14.0)]:
        for _h in (1.8,3.6,5.4,7.2,9.0):
            s.box(cu-0.32,cu+0.32,cv-0.32,cv+0.32,_h,_h+0.8,mat='trim')  # quoins
    for u in (-5.1,12.6,15.7): s.box(u-0.4,u+0.4,-8.25,-7.6,0,EAVE,mat='wall')  # flat buttresses
    s.cyl(8.8,-7.6,0.07,27.2,29.0,mat='trim',seg=6)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"held pending re-judge (stage-5 fix); footprintProblem evidence in README; anchor unverified"}))

#!/usr/bin/env python3
"""Divide Sheep Camp, NE of Baggs, Baggs (84003635).
Evidence read/seen: NPS nomination Section 7 + site plan + Photos fetched to shared Wyoming NPS cache 2026-12-30 (Main Cabin 1924, Bunkhouse 1914, Springhouse, Generator Shed). COMPLEX PARTIAL: main cabin modelled only; bunkhouse, 9-ft-square log spring house and 4x8 ft generator shed NOT modelled. Cabin: one-story corner-notched round-log structure with finished attic, about 25x40 ft including frame screened-in front porch, concrete foundation at south end / rock supports at north end, unusual multi-paned handmade horizontal sliding windows; photo shows steep-gabled south block, lower north wing, screened porch at far end, herringbone attic gable with two small windows.
Match: only candidate ddd770cf v4 (Microsoft ML, 3.5 m from NRHP point, 83.0 m2, height 3.41 m, score 36.5), rectangle 10.0x8.2 m; assigned to main cabin by size (documented 7.6x12.2 m incl. porch) and NE-SW long axis vs bunkhouse east-end door / springhouse and generator-shed dimensions -- identity provisional, ML outline wider/shorter than documented cabin. footprintProblem: one-of-several. Local frame u NE along cabin long axis (60.8 deg, south end u=-5, porch u>3.1), v NW width; origin = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); rounds/stage-1..3.gltf retained untouched (build(1..3) still reproduces them). Stage 5 (judge fix): geometric round-log coursing with chink lines and corner-notch log ends (black corner posts removed), weathered grey-brown logs, small squarish multi-pane horizontal sliders, herringbone attic gable, plan stretched toward the documented 25x40 ft proportions within/against the ML footprint (anchor/FOOTPRINTS unchanged), screened porch as open screen framing; bunkhouse/spring house/generator shed still unmodelled, identity provisional (one-of-several kept explicit). No generic generator, no photo textures (clapboard texture carries log colour), no Mapillary. Stage-5 pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'ddd770cf-5a37-48ac-8761-03862ff1168b', 'version': 4, 'outline': [[-107.289156, 41.115112], [-107.289242, 41.115147], [-107.2893, 41.115068], [-107.289214, 41.115032], [-107.289156, 41.115112]]}]
import sys
from pathlib import Path
REF="84003635"; NAME="Divide Sheep Camp"
GERS="ddd770cf-5a37-48ac-8761-03862ff1168b"
ANG=60.8; EAVE=2.9; TOTAL=6.3
WALL=[0.45, 0.33, 0.22, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.2, 0.16, 0.12, 1]
# Stage-5 palette: weathered grey-brown logs (texture carries the colour),
# grey-brown roof, dark brown chink/door accent; trim post-edited in
# __main__ to concrete/screen grey-brown.
WALL5=[0.58, 0.5, 0.4, 1]; ROOF5=[0.4, 0.37, 0.33, 1]; ACCENT5=[0.3, 0.24, 0.18, 1]
TRIM5=[0.74, 0.7, 0.62, 1]
TEXTURE="clapboard"
ANCHOR=(-107.2892280, 41.1150898)
WKB="010300000001000000050000004ddc2a8881d25ac047b071fdbb8e44404ca8e0f082d25ac0c39d0b23bd8e4440e6ae25e483d25ac07768588cba8e4440e7e26f7b82d25ac02aff5a5eb98e44404ddc2a8881d25ac047b071fdbb8e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Plan: stage 5 stretches toward the documented 25x40 ft (7.6x12.2 m
    # incl. porch) proportions -- 10.7 m long x 7.3 m wide vs the ML
    # footprint's 10.0x8.2 m -- within/against that footprint; anchor and
    # FOOTPRINTS unchanged. Stages 1-3 keep the original dimensions.
    U0,UM,UP,UE=(-5.35,-0.4,3.35,5.35) if fix else (-5.0,-0.4,3.1,5.0)
    VS,VW,VP=(3.65,3.45,3.3) if fix else (3.9,3.7,3.5)
    # Stage 1 massing: steep-gabled south log block, lower north wing,
    # screened front porch at the north end.
    s.prism([(U0,-VS),(UM,-VS),(UM,VS),(U0,VS)],0,EAVE,mat="wall")
    s.roof_gable(U0,UM,-VS,VS,EAVE,5.7,axis="u",over=0.4)
    s.prism([(UM,-VW),(UP,-VW),(UP,VW),(UM,VW)],0,2.55,mat="wall")
    s.roof_gable(UM,UP,-VW,VW,2.55,3.7,axis="u",over=0.35)
    s.box(UP,UE,-VP,VP,0,0.35,"trim")
    if not fix:
        s.walls(UP,UE,-VP,VP,0.35,2.35,mat="accent",sides="NES")
    s.roof_gable(UP,UE,-VP,VP,2.35,3.0,axis="u",over=0.3)
    if stage<2: return s
    # Stage 2 openings/features: wide horizontal sliding windows, attic
    # gable windows, doors, porch posts, stovepipe.
    def SE(u,v,w,h0,h1,k="rect"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,k)
    def NW(u,v,w,h0,h1,k="rect"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,k)
    def NE(u,v,w,h0,h1,k="rect"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,k)
    def SW(u,v,w,h0,h1,k="rect"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,k)
    if fix:
        # Stage 5: small squarish multi-pane horizontal sliders, small
        # attic-gable windows.
        for v in (-1.15,1.15): SW(U0,v,0.95,1.25,2.0)
        for v in (-1.0,1.0): SW(U0,v,0.55,3.7,4.6)
        for u in (-4.0,-1.9): SE(u,-VS,0.95,1.25,2.0)
        SE(0.8,-VW,0.85,1.2,1.95)
        SE(2.5,-VW,1.0,0.35,1.9,"door")
        NW(-3.6,VS,0.9,1.25,2.0)
        for u in (0.7,2.4): NW(u,VW,0.85,1.2,1.95)
    else:
        for v in (-1.2,1.0): SW(U0,v,1.7,1.15,2.05)
        for v in (-1.0,1.0): SW(U0,v,0.65,3.6,4.7)
        for u in (-3.6,-1.7): SE(u,-VS,1.7,1.15,2.05)
        SE(0.7,-VW,1.5,1.1,2.0)
        SE(2.35,-VW,1.0,0.35,1.9,"door")
        for u in (-3.2,0.6,2.2): NW(u,VS if u<0 else VW,1.5,1.1,2.0)
    NE(UE,0,1.05,0.35,1.85,"door")
    for u,v in ((UE,-VP),(UE,VP),(UE,0),(UP,-VP),(UP,VP)):
        s.column(u,v,0.35,2.4,r=0.09,mat="trim")
    s.cyl(-2.5,0,0.14,5.2,6.3,mat="accent",seg=8)
    s.steps(((UE,0.9),(UE,-0.9)),0.5,w=1.6,top=0.35,n=2)
    if stage<3: return s
    # Stage 3 materials/refinement: concrete foundation (south block),
    # rock supports (north), corner-notch log ends, eave trim, porch
    # screen framing.
    s.band(U0,UM,-VS,VS,0,0.45,mat="trim",off=0.1)
    for u in ((0.4,2.9,4.9) if fix else (0.2,2.6,4.6)):
        for v in (-(VP-0.1),VP-0.1): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,0.4,"trim")
    if not fix:
        for u,v in ((U0,-VS),(U0,VS),(UM,-VS),(UM,VS),(UP,-VW),(UP,VW)):
            s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,2.55,"accent")
    s.band(U0,UM,-VS,VS,2.68,EAVE,mat="trim",off=0.1)
    s.band(UM,UP,-VW,VW,2.36,2.55,mat="trim",off=0.1)
    if not fix:
        for v in (-2.35,-1.18,1.18,2.35):
            s.box(UE-0.08,UE+0.08,v-0.07,v+0.07,0.35,2.35,"trim")
        for u in (3.75,4.4):
            s.box(u-0.07,u+0.07,-VP-0.08,-VP+0.08,0.35,2.35,"trim")
            s.box(u-0.07,u+0.07,VP-0.08,VP+0.08,0.35,2.35,"trim")
        s.box(UP,UE,-VP-0.08,-VP+0.08,1.28,1.42,"trim")
        s.box(UE-0.08,UE+0.08,-VP,VP,1.28,1.42,"trim")
        return s
    # ---- Stage 5 judge fixes -------------------------------------------
    # Round-log coursing: dark chink/shadow line at every course on the
    # south block and north wing, weathered grey-brown logs between.
    log_faces=[((U0,-VS),(UM,-VS)),((UM,VS),(U0,VS)),((U0,VS),(U0,-VS)),
               ((UM,-VW),(UP,-VW)),((UP,VW),(UM,VW))]
    h=0.52
    while h<2.75:
        for p,q in log_faces: s.seg(p,q,h,h+0.055,mat="accent",off=0.04)
        h+=0.27
    # Corner-notch log ends aligned to the courses, alternating direction,
    # replacing the black corner posts.
    for u,v in ((U0,-VS),(U0,VS),(UM,-VS),(UM,VS),(UP,-VW),(UP,VW)):
        for i in range(9):
            hh=0.3+i*0.27
            if i%2==0:
                s.box(u-0.26,u+0.2,v-0.14,v+0.14,hh,hh+0.21,"wall")
            else:
                s.box(u-0.14,u+0.14,v-0.26,v+0.2,hh,hh+0.21,"wall")
    # Herringbone attic-gable siding on the south block (chevron strokes
    # behind the small attic windows).
    def stroke(x0,h0,x1,h1,mat="accent",th=0.1):
        import math as _mm
        du,dh=x1-x0,h1-h0; L=_mm.hypot(du,dh) or 1
        pu,ph=-dh/L*th/2,du/L*th/2
        o=[(x0+pu,h0+ph),(x1+pu,h1+ph),(x1-pu,h1-ph),(x0-pu,h0-ph)]
        s.B.poly(s.T(U0,-1.0),s.T(U0,1.0),0.5,1.0,o,mat,0.02)
    stroke(0,2.95,0,5.55)
    for hc,hw in ((3.3,3.2),(3.9,2.45),(4.5,1.7),(5.05,0.95)):
        stroke(0,hc+0.34,-hw,hc-0.2); stroke(0,hc+0.34,hw,hc-0.2)
        stroke(-hw*0.55,hc+0.05,-hw,hc-0.2); stroke(hw*0.55,hc+0.05,hw,hc-0.2)
    # Slider muntins: extra verticals dividing each small window into
    # three handmade panes.
    for u in (-4.0,-1.9):
        for du in (-0.16,0.16):
            s.box(u+du-0.025,u+du+0.025,-VS-0.3,-VS-0.16,1.25,2.0,"trim")
    for du in (-0.14,0.14):
        s.box(0.8+du-0.025,0.8+du+0.025,-VW-0.3,-VW-0.16,1.2,1.95,"trim")
        s.box(-3.6+du-0.025,-3.6+du+0.025,VS+0.16,VS+0.3,1.25,2.0,"trim")
    for v in (-1.15,1.15):
        for dv in (-0.16,0.16):
            s.box(U0-0.3,U0-0.16,v+dv-0.025,v+dv+0.025,1.25,2.0,"trim")
    # Screened porch as open screen framing: posts, top/mid/bottom rails
    # and fine mullions on three sides, no solid walls (door gap at NE).
    for h0,h1 in ((0.35,0.5),(1.3,1.43),(2.2,2.35)):
        s.box(UE-0.07,UE+0.07,-VP,VP,h0,h1,"trim")
        s.box(UP,UE,-VP-0.07,-VP+0.07,h0,h1,"trim")
        s.box(UP,UE,VP-0.07,VP+0.07,h0,h1,"trim")
    v=-VP+0.45
    while v<VP-0.2:
        if abs(v)>0.65:
            s.box(UE-0.035,UE+0.035,v-0.035,v+0.035,0.35,2.35,"trim")
        v+=0.45
    u=UP+0.45
    while u<UE-0.2:
        s.box(u-0.035,u+0.035,-VP-0.035,-VP+0.035,0.35,2.35,"trim")
        s.box(u-0.035,u+0.035,VP-0.035,VP+0.035,0.35,2.35,"trim")
        u+=0.45
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Main cabin 1 story + finished attic; eave 2.9 m, steep ridge 5.7 m, stovepipe 6.3 m estimated from photo (footprint height 3.41 m).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE,TOTAL,
 "Main cabin 1 story + finished attic; eave 2.9 m, steep ridge 5.7 m, stovepipe 6.3 m estimated from photo (footprint height 3.41 m). Stage-5 fix: log coursing/notches, herringbone gable, small sliders, screen framing; identity provisional, other structures unmodelled (one-of-several).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import json, shutil
    # Stages 1-3 retained untouched; candidate is the stage-5 fix.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-pending-rejudge; one-of-several, identity provisional, bunkhouse/spring house/generator shed unmodelled"}))
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for _m in d["materials"]:
        if _m["name"]=="trim":
            _m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM5
    p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
    print("trim",TRIM5,"bytes",p.stat().st_size)

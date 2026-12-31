#!/usr/bin/env python3
"""Wyoming State Capitol, 24th St and Capitol Ave, Cheyenne (73001935).
Evidence read/seen: NPS nomination Section 7 + continuation sheets and
Photos (construction view, 1888 south front, 1910 south front) fetched
to shared Wyoming NPS cache 2026-12-31. Three-and-a-half-story French
Renaissance grey Rawlins sandstone capitol, about 300 ft long x 83-112
ft wide, roof about 60 ft, gold-leafed dome and pinnacle 146 ft; broad
south portico with two groups of four Corinthian columns, triangular
pediment and chimney stack above, lesser north/west entrances, pillars
and pilasters with Corinthian capitals, triangular pediments, arched
attic windows below the cornice, low-hipped low-vaulted roof (not a
mansard), hexagonal skylight cupolas with flagstaffs on each wing,
storeyed double-columned lantern, balustrades, string courses, crowning
decorative cornice, rectangular French plate-glass windows. Grounds,
statues, Liberty Bell replica and plaza are site features, not modelled.
Match: top candidate 51a89435 v2 named "Wyoming State Capitol"
(point-in-footprint, polygon-overlap 1.00, name-sim 1.00, 2690.8 m2);
uv outline 96.1 x 35.1 m vs documented 91.4 x 25.3-34.1 m, H-plan with
recessed centre and projecting end wings/porticos tracking the outline.
footprintProblem: none. Local frame u NE along the long axis (ANG 26.3,
Cheyenne grid), v NW; south front at low v, dome centre u=2.7; origin =
footprint ring vertex-mean, never NRHP point. Stages 1 massing, 2
openings/features, 3 materials/refinement; candidate == stage 3. Gold
dome/lantern use the accent material, windows the dark roof material.
No generic generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '51a89435-1bcf-4e90-9337-3d743f90923d', 'version': 2, 'outline': [[-104.8206118, 41.1402858], [-104.8207993, 41.1402156], [-104.8207451, 41.1401334], [-104.8207707, 41.1401238], [-104.8207637, 41.1401143], [-104.8207415, 41.1400797], [-104.8207169, 41.1400434], [-104.8207087, 41.14003], [-104.8206872, 41.140038], [-104.8206345, 41.1399582], [-104.8204414, 41.1400305], [-104.8204544, 41.1400503], [-104.8203252, 41.1400986], [-104.8203375, 41.1401172], [-104.8202606, 41.140146], [-104.820244, 41.1401522], [-104.8202262, 41.1401253], [-104.8201408, 41.1401573], [-104.8200728, 41.1401828], [-104.8200908, 41.14021], [-104.8199968, 41.1402452], [-104.8199844, 41.1402265], [-104.8198607, 41.1402728], [-104.8198478, 41.1402532], [-104.8196557, 41.1403251], [-104.8197095, 41.1404066], [-104.8196826, 41.1404167], [-104.8197456, 41.1405122], [-104.8197699, 41.1405031], [-104.8198211, 41.1405807], [-104.820008, 41.1405107], [-104.8199945, 41.1404902], [-104.8201223, 41.1404423], [-104.8201115, 41.1404259], [-104.8201503, 41.1404114], [-104.8201595, 41.140408], [-104.8202054, 41.1403908], [-104.8202339, 41.1404339], [-104.8202516, 41.1404272], [-104.8202659, 41.1404488], [-104.8203228, 41.1404275], [-104.820325, 41.1404267], [-104.8203888, 41.1404028], [-104.8203746, 41.1403813], [-104.820393, 41.1403744], [-104.8203648, 41.1403317], [-104.8203751, 41.1403278], [-104.8204566, 41.1402973], [-104.8204666, 41.1403125], [-104.8205972, 41.1402637], [-104.8206118, 41.1402858]]}]
import math, sys
from pathlib import Path
REF="73001935"
NAME='Wyoming State Capitol'
GERS="51a89435-1bcf-4e90-9337-3d743f90923d"
ANG=26.3; EAVE=14.5; TOTAL=44.5
WALL=[0.96, 0.94, 0.89, 1]; ROOF=[0.42, 0.43, 0.45, 1]; ACCENT=[0.85, 0.66, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-104.8202683, 41.1402794)
WKB="010300000001000000330000008ced5ae784345ac0ee8b95e2f49144401a85c9f987345ac0cb31b495f29144408bb6741687345ac0e50929e4ef914440f680d48187345ac01432a193ef9144409d4f786487345ac0d919f043ef914440143e5b0787345ac0b02ab121ee91444091312da086345ac0a5822ff1ec914440bb82c87d86345ac0bd3ac780ec914440bb0f9b2386345ac03f19e3c3ec91444009de904685345ac04de77926ea9144403552a51c82345ac0a5f8f884ec914440fff62b5382345ac0c225112bed9144406b85443580345ac0929b3cc0ee914440ac8bdb6880345ac0b5cd435cef914440a1cc50267f345ac02655db4df091444060afb0e07e345ac032bbdd81f0914440a11408967e345ac0cd6b36a0ef9144406187d62f7d345ac0d8e5a5acf0914440b515a0127c345ac019bb8e82f191444008701f5e7c345ac03d49ba66f2914440c7b4dbd37a345ac0e3b5018ef3914440bb4ed99f7a345ac02ac423f1f2914440a571039978345ac059428875f4914440a52ce86278345ac065941dd1f3914440b85e2e3d75345ac06aa7412cf69144401daed51e76345ac03f92edd7f89144406a0602ae75345ac0f827a72cf99144408ec23fb676345ac032d8c34dfc914440b1af2b1c77345ac049be6d01fc9144408744ebf277345ac07279628cfe914440569dd5027b345ac0799e2e41fc914440981936ca7a345ac04a343795fb914440194e3ee27c345ac0cdbc6603fa914440b4e4f1b47c345ac07401d479f99144407e13af577d345ac0277e3100f99144403d80457e7d345ac0630cace3f89144402b40ca3e7e345ac063546353f891444084e453b67e345ac0f7dfefbcf9914440781f91007f345ac003bcbb84f991444089a18b3c7f345ac09861ed39fa914440718a332b80345ac0c2fa3f87f9914440d6c56d3480345ac01bfe8980f99144404d80064081345ac027220db8f8914440055e770481345ac0283cb203f89144408237a45181345ac00a99d0c9f791444088b25cdb80345ac0c90b9f63f6914440fa3c900681345ac01ddce742f69144406432665c82345ac0ca9b0d43f5914440769d578682345ac0295c8fc2f59144401b4c1eaa84345ac071283229f49144408ced5ae784345ac0ee8b95e2f4914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def winS(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind,mat)
def winN(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind,mat)
def winW(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind,mat)
def winE(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind,mat)
def block(s,u0,u1,v0,v1,h,mat="wall"): s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat=mat)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented about 300 ft long, roof about 60 ft, dome pinnacle 146 ft (44.5 m); eave 14.5 m, low hip top 17.6 m estimated from photos; gold dome in accent material (see README).')

C=2.7
WEST=(-45.3,-25.3,-18.1,13.5); EAST=(30.5,48.3,-18.3,13.1)
CENT=(-25.3,30.5,-13.5,8.7); EPAV=(48.3,50.7,-8.3,3.5)
SPORT=(-4.5,9.9,-16.9,-13.5); NPORT=(-3.0,8.5,8.7,16.7)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(C,-1.0)
    # Stage 1: H-plan massing -- end wings, recessed centre, porticos,
    # low-hipped roofs, drum/colonnade/gold dome/lantern/pinnacle.
    for (u0,u1,v0,v1) in (WEST,EAST,CENT,EPAV):
        block(s,u0,u1,v0,v1,EAVE)
        s.roof_hip(u0,u1,v0,v1,EAVE,17.6,7.0,over=0.45)
    for (u0,u1,v0,v1) in (SPORT,NPORT):
        if stage>=5:
            # Projecting portico volume, open between columns: side
            # cheeks, entablature and a legible triangular pediment
            # facing outward (south portico per 1888/1910 photos).
            s.box(u0,u0+0.9,v0,v1,0,12.7,"wall"); s.box(u1-0.9,u1,v0,v1,0,12.7,"wall")
            s.box(u0-0.35,u1+0.35,v0-0.35,v1,12.7,13.9,"trim")
            s.roof_gable(u0,u1,v0,v1,13.9,17.3,axis="v",over=0.4,gable="trim")
        else:
            block(s,u0,u1,v0,v1,13.8)
            s.roof_gable(u0,u1,v0,v1,13.8,16.6,axis="v",over=0.35)
    # Wing pediment blocks on the south front + chimney stacks.
    for u in (-35.3,39.4):
        s.box(u-5.5,u+5.5,-18.6,-17.4,EAVE,16.2,"wall")
        s.roof_gable(u-5.5,u+5.5,-18.6,-17.4,16.2,18.4,axis="v",over=0.25)
        s.chimney(u,-2.0,16.5,20.4 if stage>=5 else 20.0,w=2.0 if stage>=5 else 1.5,mat="wall")
    s.chimney(C,3.5,16.5,19.6,w=1.6,mat="wall")
    # Hexagonal skylight cupolas with flagstaffs, one per wing.
    for u in (-35.3,39.4):
        r=2.9 if stage>=5 else 2.3
        s.cyl(u,-2.0,r,17.2,20.0 if stage>=5 else 19.6,mat="wall",seg=6)
        s.cone(u,-2.0,r+0.45,20.0 if stage>=5 else 19.6,22.6 if stage>=5 else 21.6,mat="roof",seg=6)
        s.cyl(u,-2.0,0.09,22.6 if stage>=5 else 21.6,25.8 if stage>=5 else 24.6,mat="trim",seg=6)
    # Dome: square base, drum, colonnade ring, gold dome, lantern.
    if stage>=5:
        # Taller tiered assembly: drum, arched colonnade storey,
        # less bulbous gold dome, storeyed lantern, pinnacle (146 ft).
        s.box(C-8.8,C+8.8,-9.3,8.3,15.8,18.4,"wall")
        s.cyl(C,-0.5,7.5,18.4,24.6,mat="wall",seg=24)
        s.cyl(C,-0.5,7.9,24.6,25.2,mat="trim",seg=24)
        s.cyl(C,-0.5,6.6,25.2,30.4,mat="trim",seg=24)
        s.cyl(C,-0.5,7.0,30.4,31.0,mat="trim",seg=24)
        x,y=s.T(C,-0.5)
        s.B.g.sphere("accent",[x,31.6,-y],6.7,y_scale=1.28,segments=28,rings=14)
        s.cyl(C,-0.5,1.95,39.2,42.0,mat="trim",seg=16)
        s.cone(C,-0.5,2.35,42.0,44.0,mat="accent",seg=16)
        s.cyl(C,-0.5,0.09,44.0,TOTAL,mat="accent",seg=6)
    else:
        s.box(C-8.6,C+8.6,-9.1,8.1,15.8,18.2,"wall")
        s.cyl(C,-0.5,7.6,18.2,23.6,mat="wall",seg=24)
        s.cyl(C,-0.5,6.9,23.6,29.2,mat="trim",seg=24)
        x,y=s.T(C,-0.5)
        s.B.g.sphere("accent",[x,30.4,-y],7.1,y_scale=1.18,segments=28,rings=14)
        s.cyl(C,-0.5,2.15,37.6,40.6,mat="trim",seg=16)
        s.cone(C,-0.5,2.5,40.6,43.4,mat="accent",seg=16)
        s.cyl(C,-0.5,0.09,43.4,TOTAL,mat="accent",seg=6)
    if stage<2: return s
    # Stage 2: portico columns (two groups of four), entrances, windows.
    if stage>=5:
        # Two groups of four Corinthian columns, centre gap, with
        # bases/capitals, standing proud of the recessed centre wall.
        for du in (-6.0,-4.4,-2.8,-1.2,1.2,2.8,4.4,6.0):
            u=C+du
            s.box(u-0.62,u+0.62,-17.15,-15.95,0.9,1.5,"trim")
            s.column(u,-16.55,1.5,12.1,r=0.55,mat="trim")
            s.box(u-0.66,u+0.66,-17.2,-15.9,12.1,12.75,"trim")
        for du in (-4.6,-2.3,0.0,2.3,4.6):
            s.column(C+du,16.35,1.2,12.7,r=0.5,mat="trim")
            s.box(C+du-0.6,C+du+0.6,15.8,16.9,12.1,12.75,"trim")
    else:
        for u in (-3.4,-1.6,0.2,2.0,3.6,5.4,7.2,9.0):
            s.column(u,-16.55,1.2,13.2,r=0.42,mat="trim")
    if stage<5:
        for u in (-1.8,0.2,2.2,4.2,6.2):
            s.column(u,16.35,1.2,13.2,r=0.38,mat="trim")
    winS(s,C,-13.5,3.6 if stage>=5 else 3.4,0.9,6.6 if stage>=5 else 6.4,"arch","roof")
    s.steps(((C-4.2,-17.3),(C+4.2,-17.3)),0.5,w=9.0 if stage>=5 else 7.0,top=1.1,n=5)
    winN(s,2.7,8.7,3.0,1.0,6.0,"arch","roof")
    s.steps(((5.7,16.9),(-0.3,16.9)),0.5,w=6.0,top=1.1,n=5)
    winW(s,-45.3,-2.0,3.0,1.0,6.0,"arch","roof")
    s.steps(((-45.5,1.0),(-45.5,-5.0)),0.5,w=5.0,top=1.1,n=5)
    winE(s,50.7,-2.4,2.6,1.0,5.6,"arch","roof")
    # Large arched window over the south portico (1910 photo).
    winS(s,C,-13.5,5.4 if stage>=5 else 4.6,7.2 if stage>=5 else 7.4,13.1 if stage>=5 else 12.8,"arch","roof")
    if stage>=5:  # mullions in the great arched window
        for du in (-1.8,0.0,1.8):
            s.box(C+du-0.14,C+du+0.14,-13.72,-13.45,7.2,12.4,"trim")
    winN(s,2.7,8.7,4.2,7.4,12.6,"arch","roof")
    rows=[(1.2,3.4,"rect"),(4.6,7.6,"rect"),(8.6,11.6,"rect"),(12.4,14.2,"arch")]
    def facade(us,v,fn,skip=()):
        for u in us:
            if any(abs(u-k)<3.4 for k in skip): continue
            for h0,h1,kind in rows: fn(s,u,v,1.25,h0,h1,kind,"roof")
    if stage>=5:
        # Regular bays only on walls that exist (stage 3 double-placed
        # rows across wings+centre): wings at v=-18.1/13.3, recessed
        # centre at v=-13.5/8.7, one consistent rhythm throughout.
        facade([-43,-39,-35,-31,-27],-18.1,winS)
        facade([34,38,42,46],-18.3,winS)
        facade([-21,-17,-13,-9,14,18,22,26],-13.5,winS)
        facade([-43,-39,-35,-31,-27,34,38,42,46],13.3,winN)
        facade([-21,-17,-13,-9,-5,14,18,22,26],8.7,winN)
    else:
        facade([u for u in range(-43,49,4)],-18.2,winS,skip=(C,-35,39))
        facade([u for u in range(-22,29,4)],-13.5,winS,skip=(C,))
        facade([u for u in range(-43,49,4)],13.3,winN,skip=(2.7,))
        facade([u for u in range(-22,29,4)],8.7,winN,skip=(2.7,))
    for v in (-14,-9,4,9):
        for h0,h1,kind in rows: winW(s,-45.3,v,1.25,h0,h1,kind,"roof")
    for v in (-14,-9,4,9):
        for h0,h1,kind in rows: winE(s,48.3,v,1.25,h0,h1,kind,"roof")
    # Drum and colonnade openings.
    for k in range(12):
        a=math.radians(30*k); u=C+7.65*math.cos(a); v=-0.5+7.65*math.sin(a)
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,20.0 if stage>=5 else 19.6,23.4 if stage>=5 else 22.6,"roof")
        u=C+6.95*math.cos(a+0.26); v=-0.5+6.95*math.sin(a+0.26)
        s.box(u-0.4,u+0.4,v-0.4,v+0.4,26.0 if stage>=5 else 24.6,29.8 if stage>=5 else 28.4,"roof")
    if stage<3: return s
    # Stage 3: string courses, crowning cornice, pilasters, balustrades.
    for (u0,u1,v0,v1) in (WEST,EAST,CENT,EPAV):
        s.band(u0,u1,v0,v1,0,1.0,mat="trim",off=0.14)
        for h in (3.9,8.1,11.9): s.band(u0,u1,v0,v1,h,h+0.32,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,EAVE-0.65,EAVE,mat="trim",off=0.34)
        s.brackets(((u1,v0-0.25),(u0,v0-0.25)),EAVE-0.6,n=max(5,int((u1-u0)/2.2)))
    for (u0,u1,v0,v1) in (SPORT,NPORT):
        s.band(u0,u1,v0,v1,13.15,13.8,mat="trim",off=0.3)
    if stage>=5:
        for u in (-45,-41,-37,-33,-29,-25,32,36,40,44,48):
            s.box(u-0.3,u+0.3,-18.42,-18.05,1.0,EAVE-0.7,"trim")
        for u in (-23,-19,-15,-11,-7,12,16,20,24,28):
            s.box(u-0.3,u+0.3,-13.72,-13.35,1.0,EAVE-0.7,"trim")
        # Balustrade across the portico entablature + lantern columns.
        s.rail(((C-6.8,-17.15),(C+6.8,-17.15)),13.95,14.75,n=22)
        for k in range(8):
            a=math.radians(45*k)
            s.column(C+2.25*math.cos(a),-0.5+2.25*math.sin(a),39.2,42.0,r=0.22,mat="trim")
    else:
        for u in range(-43,49,4):
            v=-18.25 if (u<-25 or u>30) else -13.55
            s.box(u-0.32,u+0.32,v-0.18,v+0.18,1.0,EAVE-0.7,"trim")
    s.rail(((C-5.6,-16.7),(C+5.6,-16.7)),6.9,7.8,n=16)
    s.rail(((C-6.4,-7.2),(C+6.4,-7.2)),23.4,24.3,n=16)
    return s

if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stage-5 fix candidate only; judged rounds/stage-1..3 not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
    print("candidate.gltf == rounds/stage-5.gltf")

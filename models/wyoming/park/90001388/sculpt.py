#!/usr/bin/env python3
"""First National Bank of Meeteetse, 1033 Park Ave., Meeteetse (90001388).
Evidence read/seen: NPS nomination Section 7 + Photos (1984/85: front/side
view NE at south front + west side, streetscape, rear/side view SE), fetched
to shared Wyoming NPS cache 2026-12-30. 1901 two-story Late Victorian
commercial bank on NE corner of Park and Warren, corner entry on canted
facade, running-bond red brick, poured concrete foundation, brick parapet
above flat gravel/tar roof, decorative projecting-brick pilasters flanking
entry and at SE corner. Fenestration 1-over-1 double-hung, sandstone lug
sills, segmental soldier-course arches: west elevation six windows in
vertical/horizontal symmetry plus single entry at north end (paneled door,
stained-glass small lights, screen door, transom); south second story and
canted facade paired windows with continuous lug sills; south first story
large fixed pane with rounded half-circle stained-glass top outlined in
soldier/rowlock brick. Main entry double paneled doors with transom, raised
'BANK' letters below paired windows, '1901' above under soldier arch. East
elevation solid brick, no openings (adjacent building razed 1989); north
alley elevation with enclosed wooden stair to second story. Match:
wyoming-matches.json candidates all score 0, nearest 292 m (NRHP point
~1.2 km SE of the building, apparently corrupt); searching local Overture
extract overture-wy-00039.json found named 'First National Bank Museum'
footprint at the published 1033 Park Ave. position (44.157044,-108.872421),
pentagon with canted entry corner, rotated ~40 deg to cardinal as built.
Local frame u SE / v NE; origin = footprint ring vertex-mean, never the
NRHP point. No arguments; writes rounds/stage-1..3.gltf and
candidate.gltf byte-identical to stage 3. Brick texture carries the red
wall colour (no near-white texture wash). No generic generator, no photo
textures, no Mapillary. Pending judge."""
FOOTPRINTS=[
 {'gersId': '018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3', 'version': 2, 'outline': [[-108.872349, 44.1570463], [-108.8724579, 44.1571146], [-108.8725248, 44.1570597], [-108.8724333, 44.1570049], [-108.8724062, 44.1570057], [-108.872349, 44.1570463]]},
]
import math, sys
from pathlib import Path
REF="90001388"; NAME="First National Bank of Meeteetse"
GERS="018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3"
ANG=-50; EAVE=7.9; TOTAL=8.3
WALL=[0.50,0.24,0.17,1]; ROOF=[0.32,0.30,0.28,1]; ACCENT=[0.17,0.19,0.22,1]; TEXTURE="brick"
TRIM=[0.78,0.70,0.56,1]  # sandstone lug sills / panels
ANCHOR=(-108.8724342,44.1570462)
WKB="01030000000100000006000000b16ce690d4375bc0993ad9171a144640c2e8a859d6375bc0b05cca541c144640bb3c4272d7375bc0818241881a1446403fdc7af2d5375bc0e7678fbc18144640f874d080d5375bc08e6445c318144640b16ce690d4375bc0993ad9171a144640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint pentagon local metres: NE corner (4.37,5.22), NW (-7.01,3.41),
# SW (-5.79,-4.58), cant south (3.54,-2.88), cant east (4.87,-1.16).
NE,NW,SW,CS,CE=(4.37,5.22),(-7.01,3.41),(-5.79,-4.58),(3.54,-2.88),(4.87,-1.16)
EAST=(NE,CE)        # solid brick, no openings
SOUTH=(CE,CS)       # arched window + paired second story (segment CE->CS)
CANT=(CS,SW)        # placeholder replaced below
WEST=(SW,CS)        # six windows + north-end entry (t SW->cant)
# Canted entry facade is the short CS-CE edge; south facade is CE-NE lower
# part in plan terms, so openings are placed on explicit sub-segments:
CANTF=(CS,CE); SOUTHF=((4.87,-1.16),(4.55,2.2)); EASTF=((4.55,2.2),NE)
# Geographic mapping (audit 2026-12-30): west elevation = long SW side
# SW->CS (six windows + entry at its NW/SW end); south front = short SE
# side CE->NE lower part; east elevation = long NE side NW->NE, solid
# brick no openings; north/alley = short NW side SW->NW.
NORTH=(SW,NW); WESTF=(SW,CS); EASTBLANK=(NW,NE)

def build(stage=3):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: two-story brick pentagon, parapet, flat roof cap,
    # enclosed north stair block.
    s.prism([NE,NW,SW,CS,CE],0,EAVE,mat="wall",cap="roof")
    s.box(-7.6,-5.9,0.2,3.0,0,3.4,"wall")              # enclosed stair, north
    s.roof_shed_u(-7.6,-5.9,0.2,3.0,4.3,3.4,over=0.12)
    if stage<2: return s
    # Stage 2 openings/features. Canted entry: double doors + transom,
    # paired second-story windows above.
    s.win(CANTF,0.5,1.7,0.15,2.75,"door")
    s.win(CANTF,0.5,1.7,2.75,3.25,"rect")              # transom (boarded)
    for t in (0.32,0.68): s.win(CANTF,t,0.85,4.6,6.7,"rect")
    # South facade: large arched fixed window first story, paired above.
    s.win(SOUTHF,0.42,1.9,0.9,3.3,"rect")
    s.win(SOUTHF,0.42,1.9,3.3,4.25,"arch")             # half-circle top
    for t in (0.3,0.56): s.win(SOUTHF,t,0.85,4.6,6.7,"rect")
    # West elevation: six 1-over-1 windows (3+3) + entry at north end.
    # WESTF runs SW(north end)->CS(cant); entry near SW end, windows SE of it.
    for t in (0.38,0.64,0.88):
        s.win(WESTF,t,1.05,1.25,3.35,"rect")
        s.win(WESTF,t,1.05,4.6,6.7,"rect")
    s.win(WESTF,0.1,1.0,0.15,2.6,"door")
    s.win(WESTF,0.1,1.0,2.6,3.1,"rect")                # transom
    # North alley elevation: two small second-story windows (photo rear).
    for t in (0.35,0.7): s.win(NORTH,t,0.95,4.7,6.6,"rect")
    s.win(NORTH,0.55,0.95,1.4,3.2,"rect")
    # East elevation (NW->NE long side): solid brick, no openings.
    if stage<3: return s
    # Stage 3 materials: parapet cap band, corbelled cornice ticks,
    # pilasters, BANK/1901 panels (unlettered), lug sills, soldier arches.
    ring=[NE,NW,SW,CS,CE]
    for i in range(len(ring)):
        a,b=ring[i],ring[(i+1)%len(ring)]
        s.seg(a,b,7.55,7.95,mat="wall",off=0.14)       # parapet cap
        s.seg(a,b,7.05,7.3,mat="trim",off=0.09)        # cornice band
        s.seg(a,b,0,0.55,mat="trim",off=0.06)          # concrete foundation
    # Pilasters flanking canted entry + at SE corner (projecting brick).
    for seg,t in ((CANTF,0.04),(CANTF,0.96),(SOUTHF,0.04)):
        a,b=seg; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,7.55,"wall")
    # BANK panel below paired windows, 1901 panel above, on cant.
    s.seg((3.85,-2.55),(4.62,-1.55),3.55,4.15,mat="trim",off=0.1)
    s.seg((3.95,-2.42),(4.52,-1.68),6.95,7.5,mat="trim",off=0.1)
    # Continuous lug sills under paired windows, cant + south.
    s.seg((3.8,-2.62),(4.68,-1.48),4.42,4.6,mat="trim",off=0.12)
    s.seg((4.82,-0.7),(4.68,1.1),4.42,4.6,mat="trim",off=0.12)
    # Soldier-arch ticks over west windows both floors.
    for t in (0.38,0.64,0.88):
        a,b=WESTF; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        for z in (3.42,6.77):
            s.box(u-0.68,u+0.68,v-0.68,v+0.68,z,z+0.22,"wall")
    # Corbel ticks under cornice on cant + south + west.
    for seg in (CANTF,SOUTHF,WESTF):
        a,b=seg; n=max(3,int(math.hypot(b[0]-a[0],b[1]-a[1])/0.85))
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.16,u+0.16,v-0.16,v+0.16,6.72,7.05,"wall")
    return s

FONT={"B":["##.","#.#","##.","#.#","##."],"A":[".#.","#.#","###","#.#","#.#"],
 "N":["#.#","###","###","#.#","#.#"],"K":["#.#","#.#","##.","#.#","#.#"],
 "1":[".#.","##.",".#.",".#.","###"],"9":["###","#.#","###","..#","###"],
 "0":["###","#.#","#.#","#.#","###"]}
def build5():
    # Stage 5 (judge fix): corbelled BRICK cornice/parapet (no pale band),
    # raised BANK/1901 lettering, true 1-over-1 sash, flush soldier
    # arches, warmer brick (SPEC mutated in __main__ for stage 5 only),
    # thin concrete foundation, amber stained glass, tucked wood stair.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    ring=[NE,NW,SW,CS,CE]
    def at(seg,t):
        a,b=seg; return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    def sub(seg,t,half):
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
        return (at(seg,t-half/L),at(seg,t+half/L))
    def win11(seg,t,w,h0,h1,sill=True,arch=True):
        # 1-over-1: glass, dark meeting rail + frame, sandstone lug sill,
        # flush soldier-course arch (brick strip + dark joint ticks).
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",0.07)
        zm=(h0+h1)/2
        s.B.poly(a,b,t,w,[(-.5,zm-.04),(.5,zm-.04),(.5,zm+.04),(-.5,zm+.04)],"roof",0.09)
        for zz in (h0,h1-0.07):
            s.B.poly(a,b,t,w,[(-.5,zz),(.5,zz),(.5,zz+.07),(-.5,zz+.07)],"roof",0.09)
        if sill:
            p,q=sub(seg,t,w/2+0.14); s.seg(p,q,h0-0.17,h0-0.02,mat="trim",off=0.045)
        if arch:
            p,q=sub(seg,t,w/2+0.1); s.seg(p,q,h1+0.03,h1+0.3,mat="wall",off=0.05)
            s.seg(p,q,h1+0.28,h1+0.33,mat="roof",off=0.055)
            L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
            for k in range(5):
                tt=t+(k-2)*(w/5)/L
                s.B.poly(a,b,tt,0.03,[(-.5,h1+0.03),(.5,h1+0.03),(.5,h1+0.3),(-.5,h1+0.3)],"roof",0.06)
    def letters(seg,text,tc,z0,hh):
        # Raised stone lettering: 3x5 pixel strokes proud of the brick.
        a,b=s.T(*seg[0]),s.T(*seg[1])
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        pw=hh*0.62/3; step=pw*3.7; total=step*len(text)-pw*0.7
        for i,ch in enumerate(text):
            x0=-total/2+i*step
            for r,row in enumerate(FONT[ch]):
                for c,px in enumerate(row):
                    if px=="#":
                        tt=tc+(x0+c*pw+pw/2)/L; zz=z0+hh-(r+1)*hh/5
                        s.B.poly(a,b,tt,pw*0.82,[(-.5,zz),(.5,zz),(.5,zz+hh/5*0.82),(-.5,zz+hh/5*0.82)],"trim",0.075)
    # Massing: pentagon to flat roof plane 7.55, brick parapet to 8.28
    # clearly above it, thin stone coping, stepped corbelled cornice.
    s.prism(ring,0,7.55,mat="wall",cap="roof")
    for i in range(len(ring)):
        p,q=ring[i],ring[(i+1)%len(ring)]
        s.seg(p,q,0,0.35,mat="roof",off=0.03)          # thin concrete foundation
        s.seg(p,q,6.8,7.05,mat="wall",off=0.03)        # corbel steps (brick)
        s.seg(p,q,7.05,7.3,mat="wall",off=0.06)
        s.seg(p,q,7.3,7.55,mat="wall",off=0.09)
        s.seg(p,q,7.55,8.28,mat="wall",off=0.02)       # raised brick parapet
        s.seg(p,q,8.28,8.4,mat="trim",off=0.055)       # stone coping
        a,b=s.T(*p),s.T(*q); L=math.hypot(q[0]-p[0],q[1]-p[1])
        n=max(3,int(L/0.42))
        for k in range(n):                             # corbel dentils (brick)
            s.B.poly(a,b,(k+0.5)/n,0.2,[(-.5,6.5),(.5,6.5),(.5,6.8),(-.5,6.8)],"wall",0.05)
    # Projecting-brick pilasters flanking cant + SE corner, stepped caps.
    for seg,t in ((CANTF,0.03),(CANTF,0.97),(SOUTHF,0.03)):
        u,v=at(seg,t)
        s.box(u-0.27,u+0.27,v-0.27,v+0.27,0,6.5,"wall")
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,6.5,6.8,"wall")
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,0.4,"wall")
    # Canted entry: double doors, amber stained transom, BANK below the
    # paired 1-over-1 windows (continuous lug sill), 1901 above them.
    s.win(CANTF,0.5,1.7,0.15,2.75,"door")
    a,b=s.T(*CANTF[0]),s.T(*CANTF[1])
    s.B.poly(a,b,0.5,1.7,[(-.5,2.8),(.5,2.8),(.5,3.28),(-.5,3.28)],"trim",0.07)
    for k in (-1,0,1):
        s.B.poly(a,b,0.5+k*0.19,0.05,[(-.5,2.8),(.5,2.8),(.5,3.28),(-.5,3.28)],"roof",0.09)
    p,q=sub(CANTF,0.5,0.95); s.seg(p,q,3.42,4.22,mat="wall",off=0.03)
    letters(CANTF,"BANK",0.5,3.55,0.54)
    for t in (0.32,0.68): win11(CANTF,t,0.72,4.55,6.3,sill=False,arch=False)
    p,q=sub(CANTF,0.5,0.95); s.seg(p,q,4.38,4.53,mat="trim",off=0.05)
    letters(CANTF,"1901",0.5,6.4,0.4)
    # South: large fixed pane, amber half-circle stained top w/ radial
    # divisions + soldier/rowlock outline, paired 1-over-1 over the arch.
    s.B.poly(s.T(*SOUTHF[0]),s.T(*SOUTHF[1]),0.42,1.9,
             [(-.5,0.9),(.5,0.9),(.5,3.3),(-.5,3.3)],"accent",0.07)
    p,q=sub(SOUTHF,0.42,1.09); s.seg(p,q,0.73,0.88,mat="trim",off=0.045)
    s.win(SOUTHF,0.42,1.9,3.3,4.25,"arch",mat="trim")  # stained half-circle
    for t in (0.3,0.54): win11(SOUTHF,t,0.8,4.55,6.35,sill=False)
    p,q=sub(SOUTHF,0.42,0.95); s.seg(p,q,4.38,4.53,mat="trim",off=0.05)
    # West: six 1-over-1 (3+3) + north-end entry, amber stained lights.
    for t in (0.38,0.64,0.88):
        win11(WESTF,t,1.05,1.25,3.35); win11(WESTF,t,1.05,4.6,6.7)
    s.win(WESTF,0.1,1.0,0.15,2.6,"door")
    s.B.poly(s.T(*WESTF[0]),s.T(*WESTF[1]),0.1,1.0,
             [(-.5,2.65),(.5,2.65),(.5,3.1),(-.5,3.1)],"trim",0.07)
    # North alley windows; east elevation solid brick (no openings).
    for t in (0.35,0.7): win11(NORTH,t,0.95,4.7,6.6)
    win11(NORTH,0.55,0.95,1.4,3.2)
    # Enclosed wooden stair tucked against alley elevation (wood tones =
    # trim material), shed roof, door + small window on outer face.
    s.box(-7.35,-6.15,-0.6,2.7,0,3.3,"trim")
    s.roof_shed_u(-7.35,-6.15,-0.6,2.7,4.15,3.3,over=0.12)
    s.win(((-7.35,-0.6),(-7.35,2.7)),0.25,0.95,0.1,2.3,"door")
    s.win(((-7.35,-0.6),(-7.35,2.7)),0.72,0.8,1.6,2.7,"rect")
    for v in (-0.2,0.7,1.6,2.5):                      # board joints
        s.box(-7.42,-7.35,v-0.03,v+0.03,0,3.3,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: parapet 7.9 m, cap 8.3 m (Overture height 5.25 m reads low for two stories); canted-corner pentagon footprint.")
if __name__=="__main__":
    import json, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2,3,5):
        if st==5:  # warmer/lighter brick + raised parapet, stage 5 only
            SPEC.wall=[0.70,0.40,0.28,1]; SPEC.total=8.4
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"stage":st,"footprintProblem":"none",
                    "heldReason":("stage 5 judge fix: corbelled brick cornice/parapet, BANK/1901 lettering, 1-over-1 sash" if st==5 else "stage 1-3 sculpt; pending independent judge")}))
        p=HERE/"rounds"/f"stage-{st}.gltf"; d=json.loads(p.read_text())
        for m in d["materials"]:
            if m["name"]=="trim":
                m["pbrMetallicRoughness"]["baseColorFactor"]=(
                    [0.72,0.62,0.47,1] if st==5 else TRIM)
        p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(HERE/"rounds"/"stage-5.gltf",HERE/"candidate.gltf")

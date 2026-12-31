#!/usr/bin/env python3
"""United States Post Office and Court House (Joseph C. O'Mahoney Federal
Center), 2120 Capitol Ave., Cheyenne (100001052).
Evidence: NPS nomination Section 7 + embedded Photos 1-7 viewed
2026-12-31 (east/front + tower south face, plaza, north, NW corner, west,
SW corner, south). New Formalism, completed 1965: L composition of a
two-story main block (approx 182x280 ft) and an eight-story office tower
at its north end, with an approx 40x50 ft entry projection at the tower's
southeast corner and an east front plaza (site, not modelled). Flat roofs,
red granite base, lighter red precast panels first story, tan concrete
tile solar screen (15-in diamond tiles) spanning the main block second
story on all elevations with vertical windows behind, aluminium/glass
entry vestibules east and in the L angle, narrow recessed first-story
windows; tower differentiated: flat tan precast panel east/west faces
with two recessed vertical window strips with aluminium grills, egg-crate
protruding aggregate frames with recessed windows in clusters on north
and south faces stories 2/3-8, panel cap row; penthouses with tan
corrugated siding on main block and tower, tower chimney and antenna.
Match: top candidate named for the Federal Center, point-in-footprint,
polygon-overlap 1.00; footprintProblem: none (checked). Frame u NE /
v NW (ANG 26); east/front is u-max, tower at v-max (north), main block
v-min (south). Origin = footprint ring vertex-mean, never NRHP point.
Stage 1 massing, 2 openings, 3 materials; candidate = stage 3. No
generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '0a587476-e10f-4606-b1d6-4aed35c9ef9c', 'version': 3, 'outline': [[-104.8193745, 41.1377181], [-104.819452, 41.1376891], [-104.8190528, 41.137078], [-104.8189999, 41.1369956], [-104.8185379, 41.1371746], [-104.8187359, 41.1374792], [-104.8189062, 41.1377395], [-104.8187723, 41.1377899], [-104.8188526, 41.1379135], [-104.8193745, 41.1377181]]}]
REF="100001052"; NAME="United States Post Office and Court House"
GERS="0a587476-e10f-4606-b1d6-4aed35c9ef9c"
ANG=26; EAVE=30.0; TOTAL=32.5
WALL=[0.64, 0.40, 0.34, 1]; ROOF=[0.40, 0.28, 0.20, 1]; ACCENT=[0.16, 0.20, 0.24, 1]
TEXTURE="ashlar"
HEIGHT_NOTE="Two-story main block 9.6 m; eight-story tower 30.0 m estimated from documented panel rows (9 ft + 12 ft 8 in rows, stories 2-8) over the first story; penthouses to 32.5 m, antenna excluded. Footprint height 12.99 m understates the tower."
ANCHOR=(-104.8189649, 41.1375086)
WKB="0103000000010000000a000000492bbea170345ac09cc827bfa09144401329cde671345ac002c2e2cb9f9144409f6c6f5c6b345ac024809bc58b914440587b8e7e6a345ac013d962128991444056c2c9ec62345ac0c36bf2ef8e914440e9a3422b66345ac0acf01deb9891444077df8cf568345ac007efab72a1914440bad7eec366345ac00c1c7519a3914440a74fbc1468345ac0a5164a26a7914440492bbea170345ac09cc827bfa0914440"

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def frange(a,b,st):
    x=a
    while x<b: yield x; x+=st
def Wv(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u+w/2,v),(u-w/2,v)) if out>0 else ((u-w/2,v),(u+w/2,v))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def Wu(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u,v+w/2),(u,v-w/2)) if out>0 else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)

MAIN=(-27.5,15.8,-49.7,10.0); TOWER=(-27.5,28.1,10.0,35.9); ENTRY=(15.8,28.1,20.8,35.9)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: two-story main block, eight-story tower at north end,
    # entry projection is the tower's SE footprint corner (modelled as
    # the tower block's east bay), flat roofs, penthouses.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,9.6,mat="wall",cap="roof")
    s.prism([(TOWER[0],TOWER[2]),(15.8,TOWER[2]),(15.8,20.8),(28.1,20.8),(28.1,35.9),(TOWER[0],35.9)],0,30.0,mat="wall",cap="roof")
    s.box(-14,2,-34,-14,9.6,12.0,"trim")
    s.box(-10,8,16,30,30.0,32.5,"trim")
    s.chimney(12,27,30.0,33.0,w=1.2,mat="wall")
    if stage<2: return s
    # Stage 2: tan solar screen band wrapping main-block second story,
    # windows behind it; narrow first-story windows; entry vestibules.
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],4.9,9.6,mat="trim",off=0.16)
    for v in frange(-46,8,3.2): Wu(s,MAIN[1]+0.16,v,0.9,5.6,8.9,out=1)
    for v in frange(-46,8,3.2): Wu(s,MAIN[0]-0.16,v,0.9,5.6,8.9,out=-1)
    for u in frange(-24,14,3.2): Wv(s,u,MAIN[2]-0.16,0.9,5.6,8.9,out=-1)
    for v in frange(-44,-24,3.4): Wu(s,MAIN[1],v,0.8,1.4,4.2,out=1)
    for u in frange(-24,2,3.4): Wv(s,u,MAIN[2],0.8,1.4,4.2,out=-1)
    for v in frange(-40,4,5.5): Wu(s,MAIN[0],v,1.6,1.2,4.0,out=-1)
    for v in (-36,-8):
        s.box(15.8,17.6,v-3.2,v+3.2,0,4.6,"accent")
        Wu(s,17.6,v,3.6,0.2,3.8,out=1,kind="door")
    s.box(17.0,24.0,17.8,20.8,0,4.6,"accent")
    Wv(s,20.5,17.8,3.6,0.2,3.8,out=-1,kind="door")
    # Tower: tan panel cladding above first story, egg-crate windows
    # north (v-max) and south (v=10, above main roof) faces.
    s.band(TOWER[0],15.8,10.0,35.9,4.9,30.0,mat="trim",off=0.1)
    s.band(15.8,28.1,20.8,35.9,4.9,30.0,mat="trim",off=0.1)
    for i in range(7):
        h=6.2+i*3.55
        for u in frange(-24,26,3.6):
            if u<15 or True: Wv(s,u,35.9+0.1,1.5,h,h+2.2,out=1)
        if h>10:
            for u in frange(-24,14,3.6): Wv(s,u,10.0-0.1,1.5,h,h+2.2,out=-1)
    # East/west tower panel faces: two recessed vertical window strips.
    for v in (26.5,30.5): Wu(s,28.1+0.1,v,1.1,6.0,28.5,out=1)
    for v in (20.5,25.5): Wu(s,-27.5-0.1,v,1.1,10.0,28.5,out=-1)
    for v in frange(-2,8,3.4): Wu(s,15.8,v,2.6,0.4,4.4,out=1)
    # Tower east face south of the entry bay, over the plaza: tan panel
    # cladding with egg-crate window rows (Photo 1).
    s.box(15.8,15.95,10.0,20.8,4.9,30.0,"trim")
    for i in range(7):
        h=6.2+i*3.55
        for v in (12.2,15.4,18.6): Wu(s,15.95,v,1.5,h,h+2.2,out=1)
    if stage<3: return s
    # Stage 3: red granite base band, solar-screen diamond grid strips,
    # tower panel grid lines and cap row, antenna.
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,1.1,mat="roof",off=0.08)
    s.band(TOWER[0],28.1,10.0,35.9,0,1.1,mat="roof",off=0.08)
    for v in [x*1.6 for x in range(-30,7)]:
        s.box(15.92,16.02,v-0.06,v+0.06,4.9,9.6,"accent")
    for h in (6.1,7.3,8.5):
        s.box(15.92,16.02,-49.7,10.0,h,h+0.12,"accent")
    for i in range(8):
        h=4.9+i*3.55
        s.band(TOWER[0],28.1,20.8,35.9,h,h+0.14,mat="accent",off=0.14)
    s.band(TOWER[0],28.1,20.8,35.9,28.6,30.0,mat="trim",off=0.22)
    s.column(-1,23,32.5,38.0,r=0.09,mat="accent")
    if stage<5: return s
    # Stage 5 fix (judge 3.2): the surface system. Deep brown (ROOF)
    # perforated solar screen over the FULL second story on every
    # main-block elevation, pale tile grid on it, windows only as
    # narrow dark slits faintly in front of/behind the screen.
    s.box(15.8,16.5,-49.7,10.0,4.65,9.75,"roof")          # east
    s.box(-28.15,-27.5,-49.7,10.0,4.65,9.75,"roof")        # west
    s.box(-27.5,15.8,-50.35,-49.7,4.65,9.75,"roof")        # south
    s.box(-27.5,-2.0,10.0,10.65,4.65,9.75,"roof")          # north, west part
    for v in frange(-49.7,10.0,1.65):
        s.box(16.5,16.6,v-0.045,v+0.045,4.65,9.75,"trim")
        s.box(-28.25,-28.15,v-0.045,v+0.045,4.65,9.75,"trim")
    for u in frange(-27.5,15.8,1.65):
        s.box(u-0.045,u+0.045,-50.45,-50.35,4.65,9.75,"trim")
    for h in (5.85,7.05,8.25):
        s.box(16.5,16.6,-49.7,10.0,h,h+0.1,"trim")
        s.box(-28.25,-28.15,-49.7,10.0,h,h+0.1,"trim")
        s.box(-27.5,15.8,-50.45,-50.35,h,h+0.1,"trim")
    for v in frange(-46,8,3.3):                            # faint slits
        s.box(16.52,16.64,v-0.35,v+0.35,5.55,8.9,"accent")
        s.box(-28.27,-28.15,v-0.35,v+0.35,5.55,8.9,"accent")
    for u in frange(-24,14,3.3):
        s.box(u-0.35,u+0.35,-50.47,-50.35,5.55,8.9,"accent")
    # First story distinct: lighter red precast (WALL) over a deep red
    # granite base, narrow recessed windows in a regular rhythm.
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,1.25,mat="roof",off=0.2)
    s.band(TOWER[0],28.1,10.0,35.9,0,1.25,mat="roof",off=0.2)
    for v in frange(-46,8,3.3):
        s.box(15.82,16.05,v-0.4,v+0.4,1.5,4.25,"accent")
        s.box(-27.73,-27.5,v-0.4,v+0.4,1.5,4.25,"accent")
    for u in frange(-24,14,3.3):
        s.box(u-0.4,u+0.4,-49.93,-49.7,1.5,4.25,"accent")
    # Tower east/west: flat tan precast panels (trim) full height
    # above the first story, panel grid, two recessed vertical
    # window strips on each face.
    s.box(28.1,28.75,20.8,35.9,4.65,30.0,"trim")            # east entry bay
    s.box(15.8,16.5,10.0,20.8,4.65,30.0,"trim")           # east, south part
    s.box(-28.15,-27.5,10.0,35.9,4.65,30.0,"trim")         # west
    for i in range(8):
        h=4.65+i*3.55
        s.box(28.75,28.85,20.8,35.9,h,h+0.12,"accent")
        s.box(16.5,16.6,10.0,20.8,h,h+0.12,"accent")
        s.box(-28.25,-28.15,10.0,35.9,h,h+0.12,"accent")
    for v in frange(22.5,35.9,3.8):
        s.box(28.75,28.85,v-0.05,v+0.05,4.65,30.0,"accent")
    for v in frange(12.0,35.9,3.8):
        s.box(-28.25,-28.15,v-0.05,v+0.05,4.65,30.0,"accent")
    for v in (25.8,30.6):
        s.box(28.73,28.92,v-0.55,v+0.55,5.8,28.6,"accent")
    for v in (13.6,17.6):
        s.box(16.48,16.67,v-0.55,v+0.55,5.8,28.6,"accent")
    for v in (19.8,24.6):
        s.box(-28.32,-28.13,v-0.55,v+0.55,5.8,28.6,"accent")
    # Tower north/south: egg-crate framed window clusters spread
    # across the full face in regular rows over tan panel backing.
    s.box(-27.5,28.1,35.9,36.6,4.65,30.0,"trim")          # north
    s.box(-27.5,15.8,9.3,10.0,9.6,30.0,"trim")            # south, over main roof
    for i in range(7):
        h=6.1+i*3.55
        for u in frange(-24.5,26.5,3.65):
            s.box(u-0.95,u+0.95,36.58,36.82,h-0.25,h+2.45,"trim")
            s.box(u-0.72,u+0.72,36.8,36.94,h,h+2.2,"accent")
        if h>10:
            for u in frange(-24.5,14.5,3.65):
                s.box(u-0.95,u+0.95,9.06,9.32,h-0.25,h+2.45,"trim")
                s.box(u-0.72,u+0.72,8.94,9.08,h,h+2.2,"accent")
    # Entry vestibules re-checked vs Photo 1: glazed boxes with pale
    # canopy slabs on the east front and in the L angle.
    for v in (-36,-8):
        s.box(15.8,17.9,v-3.4,v+3.4,0,4.7,"accent")
        s.box(17.88,18.05,v-1.9,v+1.9,0.1,3.9,"trim")
        s.box(15.7,18.6,v-4.0,v+4.0,4.6,4.95,"trim")
    s.box(16.8,24.2,17.5,20.8,0,4.7,"accent")
    s.box(18.6,22.4,17.32,17.52,0.1,3.9,"trim")
    s.box(16.5,24.6,16.9,20.9,4.6,4.95,"trim")
    # Penthouse caps in the deep screen brown.
    s.box(-14.2,2.2,-34.2,-13.8,11.85,12.15,"roof")
    s.box(-10.2,8.2,15.8,30.2,32.35,32.65,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

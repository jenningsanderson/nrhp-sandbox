#!/usr/bin/env python3
"""Baxter Ranch Headquarters Buildings, 912-922 E. 18th St / 1808-1920
Morrie Ave, Cheyenne (79002610), 2 contributing buildings: log cabin
residence and log barn north of it, both c.1885, moved to Cheyenne
c.1904 log by log.
Evidence read/seen: NPS nomination Section 7 + continuation sheet +
Photos fetched to shared Wyoming NPS cache 2026-12-31 (main log building
looking NW, west along 18th St from its porch, barn at 1808 Morrie Ave
looking W and along its south side, interiors). Cabin: two-story log
structure facing south, French Colonial influence, high-hipped roof
with projecting gables, surrounding galleries/piazzas -- ten-foot veranda
along the east and south street sides under the main roof, two bedrooms
extending into the veranda roof as large hipped gables; dimensions incl.
1904 clapboard rear additions approx 81x58 ft; 9-inch logs, brown paint,
white outside trim, black screens, hipped roof of cedar shingles painted
black; square sliding-sash 8-pane windows in the log portion, rectangular
4-lite in additions; stone basement walls. Barn: rectangular two-story
log building north of the cabin facing east, 32x52 ft incl. attached
covered porch and rear shed addition, Swedish gambrel roof, black roof
shingles, green shingles on east/west second-story faces, white trim,
rectangular sliding-sash two-lite windows.
Match: wyoming-matches.json candidates 1 and 2 both named "Baxter Ranch
Headquarters Buildings": cabin d8e95e24 v2 (369.9 m2, height 5.32 m,
score 61.8, 3.2 m, name-sim 1.00), outline 25.2x18.2 m vs documented
81x58 ft (24.7x17.7 m); barn 07a5ace0 v1 (89.0 m2, score 52.1, 12.9 m,
name-sim 1.00) immediately north as described, outline 14.4x6.2 m vs
documented 32x52 ft (9.8x15.8 m) incl. porch/shed -- outline is the log
core only, narrower/shorter than the documented overall dimensions;
modelled to the outline with the east porch added, footprintProblem
recorded in README. Both footprints in FOOTPRINTS.
Local frame u ENE along 18th St grid (26.5 deg), v NW to rear; cabin
south front v<0, east/Morrie side u>0; barn at v 24.4..30.6. Origin =
cabin footprint ring vertex-mean, never NRHP point. Stages 1 massing,
2 openings/features, 3 materials, 5 fix round (documented barn porch +
rear shed modelled explicitly around the core outline to the documented
32x52 ft overall extent, shed placement inferred/no footprint claimed;
green gambrel ends; large hipped bedroom gables; stronger veranda;
clapboard additions distinguished from log core);
candidate.gltf == rounds/stage-5.gltf.
No generic generator, no photo textures, no Mapillary. Pending judge,
publishable false."""
FOOTPRINTS=[{'gersId': 'd8e95e24-50f1-4857-b8d1-f1be17e3b8ce', 'version': 2, 'outline': [[-104.8055949, 41.1388709], [-104.8058081, 41.1387873], [-104.8057419, 41.1386916], [-104.8056318, 41.1387347], [-104.8055976, 41.1386853], [-104.8054448, 41.1387452], [-104.8055244, 41.1388604], [-104.8055742, 41.1388409], [-104.8055949, 41.1388709]]}, {'gersId': '07a5ace0-8856-4b9b-9b09-c49b25b7a89d', 'version': 1, 'outline': [[-104.8057225, 41.1390454], [-104.8058741, 41.1389888], [-104.8058425, 41.1389394], [-104.805687, 41.1389949], [-104.8057225, 41.1390454]]}]
import sys
from pathlib import Path
REF="79002610"; NAME="Baxter Ranch Headquarters Buildings"
GERS="d8e95e24-50f1-4857-b8d1-f1be17e3b8ce"
ANG=26.5; EAVE=6.0; TOTAL=9.4
WALL=[0.42,0.30,0.20,1]; ROOF=[0.16,0.15,0.14,1]; ACCENT=[0.12,0.26,0.17,1]  # stage 5: green barn end shingles
TEXTURE="clapboard"
ANCHOR=(-104.8056147, 41.138777)
WKB="01030000000100000009000000c354e9dd8e335ac0dcee8a85c69144408516235c92335ac0d14c41c8c39144401561794691335ac06e1d77a5c09144408767ae788f335ac002a9030fc29144401c6f3ce98e335ac0cdf79d70c0914440eeae58688c335ac00e3d1867c2914440528836b68d335ac0d05a762dc691444016e016878e335ac0716ce289c5914440c354e9dd8e335ac0dcee8a85c6914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
CAB=(-3.2,8.2,-6.2,5.0)       # log cabin core inside the veranda outline
ADD=(-14.0,-3.2,-3.6,8.3)     # 1904 clapboard rear/west additions
BARN=(-9.1,5.3,24.4,30.6)     # log barn core footprint 07a5ace0

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: cabin log core + additions, wraparound veranda
    # decks/roofs, high hip roofs with projecting bedroom gables; barn
    # with Swedish gambrel roof and east covered porch.
    s.B.c=s.T(0,0)
    s.prism([(CAB[0],CAB[2]),(CAB[1],CAB[2]),(CAB[1],CAB[3]),(CAB[0],CAB[3])],
            0,EAVE,mat="wall")
    s.prism([(ADD[0],ADD[2]),(ADD[1],ADD[2]),(ADD[1],ADD[3]),(ADD[0],ADD[3])],
            0,5.6,mat="wall")
    s.roof_hip(CAB[0],CAB[1],CAB[2],CAB[3],EAVE,TOTAL,4.6,over=0.4)
    s.roof_hip(ADD[0],ADD[1],ADD[2],ADD[3],5.6,8.4,4.2,over=0.35)
    # Veranda decks (south + east, to the outline) and shed roofs.
    s.box(CAB[0],11.2,-9.7,CAB[2],0,0.5,"trim")
    s.box(CAB[1],11.2,CAB[2],CAB[3],0,0.5,"trim")
    s.roof_shed_v(CAB[0],11.2,-9.9,-6.0,3.15,4.05,over=0.15)
    s.roof_shed_u(8.0,11.4,CAB[2],CAB[3],4.05,3.15,over=0.15)
    # Projecting bedroom gables into the veranda roof, south and east.
    # Stage 5: large hipped gables with a real ridge (east one no
    # longer reads as a conical turret), matching each other.
    from manual_lib import P as _P5
    def hip_gable(u0,u1,v0,v1,axis):
        s.box(u0,u1,v0,v1,3.9,6.7,"wall")
        e=6.7; r=8.75; o=0.28
        if axis=="v":  # ridge along v, hip at south end
            um=(u0+u1)/2
            s.B.roof_quad("roof",(s.T(u1+o,v0-o),e),(s.T(u1+o,v1+o),e),(s.T(um,v1-0.2),r),(s.T(um,v0+0.85),r))
            s.B.roof_quad("roof",(s.T(u0-o,v1+o),e),(s.T(u0-o,v0-o),e),(s.T(um,v0+0.85),r),(s.T(um,v1-0.2),r))
            s.B.g.triangle("roof",_P5(s.T(u0-o,v0-o),e),_P5(s.T(u1+o,v0-o),e),_P5(s.T(um,v0+0.85),r))
        else:  # ridge along u, hip at east end
            vm=(v0+v1)/2
            s.B.roof_quad("roof",(s.T(u0-o,v0-o),e),(s.T(u1+o,v0-o),e),(s.T(u1-0.85,vm),r),(s.T(u0+0.2,vm),r))
            s.B.roof_quad("roof",(s.T(u1+o,v1+o),e),(s.T(u0-o,v1+o),e),(s.T(u0+0.2,vm),r),(s.T(u1-0.85,vm),r))
            s.B.g.triangle("roof",_P5(s.T(u1+o,v1+o),e),_P5(s.T(u1+o,v0-o),e),_P5(s.T(u1-0.85,vm),r))
    hip_gable(4.3,7.7,-7.7,-4.9,"v")
    hip_gable(6.9,9.9,-0.1,3.3,"u")
    # Barn log core + Swedish gambrel (steep lower, shallow upper slopes,
    # green-shingled east/west upper end walls abstracted in accent).
    s.B.c=s.T(-1.9,27.5)
    s.prism([(BARN[0],BARN[2]),(BARN[1],BARN[2]),(BARN[1],BARN[3]),(BARN[0],BARN[3])],
            0,3.4,mat="wall")
    from manual_lib import P
    # gambrel profile points (v,h): eave, break, ridge
    prof=[(24.1,3.4),(25.7,6.2),(27.5,7.8),(29.3,6.2),(30.9,3.4)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(BARN[0]-0.3,v0),h0),(s.T(BARN[1]+0.3,v0),h0),
                      (s.T(BARN[1]+0.3,v1),h1),(s.T(BARN[0]-0.3,v1),h1))
    for u in (BARN[0],BARN[1]):  # gambrel end walls
        pts=[(24.4,3.4),(25.7,6.2),(27.5,7.8),(29.3,6.2),(30.6,3.4)]
        for (v0,h0),(v1,h1) in zip(pts,pts[1:]):
            s.B.g.triangle("accent",P(s.T(u,27.5),3.4),P(s.T(u,v0),h0),P(s.T(u,v1),h1))
    # Attached covered porch on the east (Morrie Ave) end.
    s.box(BARN[1],7.1,25.0,30.0,0,0.45,"trim")
    s.roof_shed_u(BARN[1]-0.1,7.3,24.9,30.1,3.5,3.0,over=0.12)
    # Stage 5: documented rear shed addition (kitchens/pantries)
    # modelled explicitly on the north/rear side -- south-side photo
    # shows no shed there -- bringing overall width from the 6.2 m
    # core outline to ~9.7 m, the documented 32 ft; with the east
    # porch overall length is ~16.2 m vs documented 52 ft (15.8 m).
    # Shed placement is inferred from the documented overall dims;
    # no footprint/GERS is claimed for it and the core is not stretched.
    s.prism([(-8.6,30.6),(4.8,30.6),(4.8,34.1),(-8.6,34.1)],0,2.9,mat="wall")
    s.roof_shed_v(-8.6,4.8,30.4,34.3,3.55,2.9,over=0.15)
    if stage<2: return s
    # Stage 2 openings/features.
    def winS(u,v,w,h0,h1,kind="rect"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    def winN(u,v,w,h0,h1,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def winE(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def winW(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    s.B.c=s.T(0,0)
    # Cabin south/east log faces behind the veranda: square sash windows,
    # doors onto the veranda; bedroom-gable windows above the porch roof.
    for u in (-1.8,0.8,3.2):  # square 8-pane sash, regular rhythm
        winS(u,CAB[2],1.2,1.3,2.5); winS(u,CAB[2],1.2,4.5,5.7)
    s.win(((6.5,CAB[2]),(5.4,CAB[2])),0.5,1.05,0.55,2.75,"door")
    winS(6.0,-7.7,1.25,4.6,6.3)
    for v in (-4.4,-1.6,4.0):
        winE(CAB[1],v,1.2,1.3,2.5); winE(CAB[1],v,1.2,4.5,5.7)
    s.win(((CAB[1],2.15),(CAB[1],1.05)),0.5,1.05,0.55,2.75,"door")
    winE(9.9,1.6,1.25,4.6,6.3)
    # Veranda columns along south and east edges.
    for u in (-2.9,0.5,3.9,7.3,10.9):
        s.column(u,-9.45,0.5,3.15,r=0.17,mat="trim")
    for v in (-5.9,-2.5,0.9,4.7):
        s.column(10.95,v,0.5,3.15,r=0.17,mat="trim")
    # Additions: rectangular 4-lite windows west/north/south, rear door.
    for v in (-1.5,1.8,5.2):
        winW(ADD[0],v,1.05,1.2,2.8); winW(ADD[0],v,1.05,3.9,5.2)
    for u in (-12.2,-9.4,-6.6,-4.4):
        winN(u,ADD[3],1.05,1.2,2.8); winN(u,ADD[3],1.05,3.9,5.2)
    for u in (-12.0,-9.2,-6.4):
        winS(u,ADD[2],1.05,1.2,2.8); winS(u,ADD[2],1.05,3.9,5.2)
    s.win(((-4.9,ADD[3]),(-6.0,ADD[3])),0.5,1.0,0.3,2.6,"door")
    # Barn: east face door + upper windows, south/north sash windows,
    # small south dormer (south-side photo), porch posts.
    s.B.c=s.T(-1.9,27.5)
    s.win(((BARN[1],28.2),(BARN[1],27.1)),0.5,1.05,0.5,2.7,"door")
    winE(BARN[1],26.0,1.0,1.2,2.7); winE(BARN[1],29.2,1.0,1.2,2.7)
    winE(BARN[1],26.3,0.95,4.3,5.9); winE(BARN[1],28.7,0.95,4.3,5.9)
    winW(BARN[0],26.3,0.95,4.3,5.9); winW(BARN[0],28.7,0.95,4.3,5.9)
    for u in (-7.2,-4.4,-1.6,1.2,3.8):
        winS(u,BARN[2],1.05,1.15,2.75); winN(u,BARN[3],1.05,1.15,2.75)
    s.dormer(-2.5,25.15,"S",4.55,w=1.15,h=1.35,depth=1.5)
    for v in (25.3,27.5,29.7):
        s.column(6.9,v,0.45,3.0,r=0.14,mat="trim")
    # rear shed openings (two-lite sash rhythm, north + east end)
    for u in (-6.8,-3.8,-0.8,2.2):
        winN(u,34.1,0.95,1.15,2.45)
    winE(4.8,32.35,0.95,1.15,2.45)
    s.win(((4.8,31.3),(4.8,30.7)),0.5,0.55,0.1,2.3,"door")
    if stage<3: return s
    # Stage 3 materials/refinement: log coursing, stone foundations,
    # white corner trim, veranda rail/steps, chimneys.
    s.B.c=s.T(0,0)
    # log core: stone basement + log coursing
    s.band(CAB[0],CAB[1],CAB[2],CAB[3],0,0.75,mat="trim",off=0.12)  # stone basement
    for k in range(2,12):
        hh=0.5*k
        if hh<EAVE-0.3:
            s.band(CAB[0],CAB[1],CAB[2],CAB[3],hh,hh+0.06,mat="trim",off=0.035)
    s.band(CAB[0],CAB[1],CAB[2],CAB[3],EAVE-0.35,EAVE,mat="trim",off=0.16)
    # Stage 5: 1904 clapboard additions read pale/fine-coursed against
    # the brown log core (west/north/south faces; east joins the cabin)
    for p,q in [((ADD[0],ADD[3]),(ADD[1],ADD[3])),((ADD[1],ADD[2]),(ADD[0],ADD[2])),
                ((ADD[0],ADD[2]),(ADD[0],ADD[3]))]:
        s.seg(p,q,0.75,5.6,mat="trim",off=0.04)
    s.band(ADD[0],ADD[1],ADD[2],ADD[3],0,0.75,mat="trim",off=0.12)
    for k in range(3,18):
        hh=0.32*k
        if hh<5.3:
            s.band(ADD[0],ADD[1],ADD[2],ADD[3],hh,hh+0.045,mat="wall",off=0.04)
    s.band(ADD[0],ADD[1],ADD[2],ADD[3],5.25,5.6,mat="trim",off=0.16)
    # veranda beams + skirting (stage 5 strengthening)
    s.box(CAB[0]-0.1,11.25,-9.72,-9.28,2.92,3.18,"trim")
    s.box(10.72,11.18,CAB[2]-0.1,CAB[3]+0.1,2.92,3.18,"trim")
    s.box(CAB[0],11.2,-9.78,-9.62,0,0.5,"wall")
    s.box(11.04,11.2,CAB[2],CAB[3],0,0.5,"wall")
    # log cornering suggestion at cabin corners
    for u,v in [(CAB[0],CAB[2]),(CAB[1],CAB[2]),(CAB[1],CAB[3])]:
        for k in range(6):
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.85+0.85*k,1.25+0.85*k,"wall")
    for u,v in [(CAB[0],CAB[2]),(CAB[1],CAB[2]),(CAB[1],CAB[3]),
                (ADD[0],ADD[2]),(ADD[0],ADD[3])]:
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0.75,5.6,"trim")
    s.rail(((10.9,-9.45),(-2.9,-9.45)),0.5,1.45,n=18)
    s.rail(((10.95,4.7),(10.95,-5.9)),0.5,1.45,n=14)
    s.steps(((6.7,-9.7),(5.2,-9.7)),0.5,w=1.8,top=0.5,n=2)
    s.chimney(2.0,0.5,8.2,10.1,w=0.95,mat="wall")
    s.chimney(-8.5,2.5,7.4,9.1,w=0.85,mat="wall")
    s.B.c=s.T(-1.9,27.5)
    s.band(BARN[0],BARN[1],BARN[2],BARN[3],0,0.7,mat="trim",off=0.12)  # stone basement
    s.band(-8.6,4.8,30.6,34.1,0,0.6,mat="trim",off=0.1)
    for k in range(2,6):
        s.band(-8.6,4.8,30.6,34.1,0.5*k,0.5*k+0.06,mat="trim",off=0.035)
    for k in range(2,7):
        s.band(BARN[0],BARN[1],BARN[2],BARN[3],0.5*k,0.5*k+0.06,mat="trim",off=0.035)
    s.band(BARN[0],BARN[1],BARN[2],BARN[3],3.1,3.4,mat="trim",off=0.15)
    for u in (BARN[0],BARN[1]):
        for v in (BARN[2],BARN[3]):
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,0.7,3.4,"trim")
    s.chimney(3.6,27.5,7.0,8.9,w=0.8,mat="wall")
    s.steps(((7.1,28.3),(7.1,26.9)),0.5,w=1.7,top=0.45,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Cabin documented approx 81x58 ft incl. additions, outline 25.2x18.2 m; eave 6.0 m, hip ridge 9.4 m from photos; barn documented 32x52 ft incl. porch/shed, outline core 14.4x6.2 m with documented porch+rear shed modelled to ~32x52 ft overall (shed placement inferred, no footprint claimed), gambrel ridge 7.8 m; stage-5 fix, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

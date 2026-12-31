#!/usr/bin/env python3
"""North Casper Clubhouse, 1002 E. L St., Casper (94000043).
Evidence read/seen: NPS nomination Section 7 + Photos (1993: south front,
east side, north rear, west side), in shared Wyoming NPS cache.
1938-39 National Youth Administration one-story rammed-earth Pueblo
Revival clubhouse, main block 39 ft N-S x 50 ft 9 in E-W (11.9x15.5 m),
two-foot rammed-earth walls in white painted stucco, concrete foundation
extending as low water table, no basement, flat roof covered with red
clay tile. Enclosed flat-roofed south vestibule 10x24 ft (3.0x7.3 m),
lower roofline, bathrooms either side of entry, recessed plaque panel
west of entrance (NYA 1938) and matching bulletin-board panel east.
North kitchen addition 11 ft 4 in x 22 ft 9 in, cement-block NW storage
addition filling L (stuccoed white), both roofs slightly lower. South
heavy wood plank door, diamond window, strap hinges, concrete stoop/steps,
metal railing, welded-rod handicapped ramp west; kitchen door in east
elevation. 12-light metal-sash windows, concrete sills, recessed openings
extending below sills to water table and above equally; two 9-light
windows north kitchen. Gable-roofed kitchen chimney with red tile roof and
arched opening like a small belltower; two boxed rain gutters north.
MATCH: top candidate Overture-named, point-in-footprint, 16.9x16.3 m
envelope decomposing into main block + south vestibule strip + north
kitchen/storage strip with NE quadrant open, as described. Origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf + rounds/stage-N. No generator, no textures, no Mapillary.
Pending-judge."""
FOOTPRINTS=[{'gersId': '2c715474-0ab8-4b8a-8b01-2533f69b0faa', 'version': 2, 'outline': [[-106.3121876, 42.8620095], [-106.3123383, 42.862005], [-106.3123302, 42.8618617], [-106.3121314, 42.8618677], [-106.3121375, 42.8619761], [-106.3121857, 42.8619746], [-106.3121876, 42.8620095]]}]
import sys
from pathlib import Path
REF="94000043"; NAME="North Casper Clubhouse"
GERS="2c715474-0ab8-4b8a-8b01-2533f69b0faa"
ANG=0; EAVE=4.6; TOTAL=5.0
WALL=[0.92,0.90,0.85,1]; ROOF=[0.55,0.24,0.15,1]; ACCENT=[0.22,0.16,0.11,1]; TEXTURE="stucco"
ANCHOR=(-106.3122185, 42.8619491)
WKB="01030000000100000007000000df0db3e1fa935ac0b0abc953566e454072f2c759fd935ac087fe092e566e454067a3ce37fd935ac06596f37b516e454080c3faf5f9935ac0477d48ae516e4540bc96900ffa935ac081b79b3b556e4540d9f1bad9fa935ac0c97d062f556e4540df0db3e1fa935ac0b0abc953566e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main x[-9.4,6.9] y[-6.5,2.9]; vestibule south strip; kitchen/storage north.
MX0,MX1,MY0,MY1=-9.4,6.9,-6.5,2.9
VX0,VX1,VY0=-4.8,2.5,-9.5
NX1,NY1=2.5,6.4
SOUTH=((VX0,VY0),(VX1,VY0)); WEST=((MX0,MY1),(MX0,MY0)); EAST=((MX1,MY0),(MX1,MY1)); NORTH=((NX1,NY1),(MX0,NY1))

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1: main hall, lower south vestibule, lower north kitchen/storage.
    s.box(MX0,MX1,MY0,MY1,0,EAVE,"wall")
    s.box(VX0,VX1,VY0,MY0,0,3.9,"wall")
    s.box(MX0,NX1,MY1,NY1,0,4.1,"wall")
    s.box(MX0,MX1,MY0,MY1,EAVE-0.12,EAVE+0.12,"trim")      # red clay tile flat roof
    s.box(VX0,VX1,VY0,MY0,3.78,4.0,"trim")
    s.box(MX0,NX1,MY1,NY1,3.98,4.2,"trim")
    # Belltower-like kitchen chimney.
    s.box(-1.6,-0.4,4.2,5.4,4.1,6.3,"wall")
    s.roof_gable(-1.7,-0.3,4.1,5.5,6.3,7.0,axis="u",over=0.05,mat="roof",gable="wall")
    if stage<2: return s
    # Stage 2: plank door + diamond, stoop/ramp, windows, kitchen door.
    s.win(SOUTH,0.5,1.25,0.25,2.75,"door")
    s.steps(((VX0+2.2,VY0-1.5),(VX1-2.2,VY0-1.5)),0.5,w=2.0,top=0.28,n=2)
    s.box(VX0-2.2,VX0+0.6,VY0-0.7,VY0+0.3,0,0.28,"trim")   # handicapped ramp slab W
    for t in (0.16,0.84):                                  # vestibule recessed panels
        s.win(SOUTH,t,1.15,1.15,2.65,"rect",mat="trim")
    for y in (-3.4,0.2):                                   # west 12-light windows
        s.win(((MX0,y-0.75),(MX0,y+0.75)),0.5,1.25,1.0,3.5,"rect")
    s.win(EAST,0.35,1.25,1.0,3.5,"rect")
    s.win(((MX1,1.2),(MX1,2.8)),0.5,1.0,0.2,2.5,"door")    # kitchen east door
    for x in (-6.8,-3.2):                                  # north 9-light kitchen windows
        s.win(((x-0.7,NY1),(x+0.7,NY1)),0.5,1.15,1.25,3.3,"rect")
    s.win(((0.4,NY1),(1.8,NY1)),0.5,1.15,1.0,3.4,"rect")   # rear window (photo)
    s.win(((-8.6,MY0),(-7.2,MY0)),0.5,1.0,1.2,3.4,"rect")  # south wing windows (front photo)
    s.win(((4.2,MY0),(5.6,MY0)),0.5,1.0,1.2,3.4,"rect")
    s.win(((-1.55,4.15),(-0.45,4.15)),0.5,0.75,4.9,6.15,"arch")  # chimney arch opening
    if stage<3: return s
    # Stage 3: water table, tile coping, sign panel, sills, gutters.
    s.prism([(MX0,MY0),(MX1,MY0),(MX1,MY1),(MX0,MY1)],0,0.42,mat="trim")
    s.prism([(VX0,VY0),(VX1,VY0),(VX1,MY0),(VX0,MY0)],0,0.42,mat="trim")
    s.prism([(MX0,MY1),(NX1,MY1),(NX1,NY1),(MX0,NY1)],0,0.42,mat="trim")
    s.band(MX0,MX1,MY0,MY1,EAVE+0.05,TOTAL,mat="roof",off=0.14)   # red tile coping
    s.band(VX0,VX1,VY0,MY0,3.95,4.18,mat="roof",off=0.12)
    s.band(MX0,NX1,MY1,NY1,4.15,4.38,mat="roof",off=0.12)
    s.box(-3.1,0.8,VY0-0.22,VY0-0.02,2.95,3.75,"trim")     # NORTH CASPER CLUBHOUSE panel, unlettered
    for x in (-6.8,-3.2):                                  # boxed north gutters
        s.box(x-0.35,x+0.35,NY1,NY1+0.35,2.6,3.9,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: main parapet 4.6 m, tile coping 5.0 m, vestibule 3.9 m, north additions 4.1 m, chimney 7.0 m.")

# ---- Stage 5 fix round (judge 2.60 HELD): DOCUMENTED proportions restored
# (main 15.5x11.9, vestibule 7.3x3.0, kitchen 6.93x3.45 + NW storage L;
# N-S stack 18.35 m vs 16.3 m footprint envelope = wrong-shape, hall NOT
# compressed), red clay tile roof FIELD, white stucco, sign on main
# parapet, 12-light windows, diamond door, attached stoop/ramp.
# South front aligned to footprint south edge; north additions extend
# beyond the wrong-shape polygon. Stages 1-3 untouched.
import math as _math
def _quad(s,seg,t,w,h0,h1,mat,off=0.09):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def _grid(s,seg,t,w,h0,h1,cols,rows,glass="accent",bar="trim"):
    L=_math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
    _quad(s,seg,t,w+0.16,h0-0.07,h1+0.07,bar,0.06)
    _quad(s,seg,t,w,h0,h1,glass,0.085)
    for k in range(1,cols):
        _quad(s,seg,t+(k/cols-0.5)*w/L,0.05,h0,h1,bar,0.105)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows
        _quad(s,seg,t,w,hh-0.028,hh+0.028,bar,0.105)
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    mx0,mx1,my0,my1=-9.1,6.4,-6.6,5.3          # main 15.5 x 11.9 documented
    vx0,vx1,vy0=-5.0,2.3,-9.6                  # vestibule 7.3 x 3.0
    kx0,ny1=-0.53,8.75                         # kitchen 6.93 wide, N strip 3.45
    s.box(mx0,mx1,my0,my1,0,EAVE,"wall")
    s.box(vx0,vx1,vy0,my0,0,3.9,"wall")
    s.box(mx0,mx1,my1,ny1,0,4.1,"wall")        # kitchen E + NW storage L
    # Red clay tile roof FIELD (not pale slab + coping) at three rooflines.
    s.box(mx0-0.08,mx1+0.08,my0-0.08,my1+0.08,EAVE-0.1,EAVE+0.14,"roof")
    s.box(vx0-0.08,vx1+0.08,vy0-0.08,my0,3.8,4.02,"roof")
    s.box(mx0-0.08,mx1+0.08,my1,ny1+0.08,4.0,4.24,"roof")
    s.band(mx0,mx1,my0,my1,EAVE+0.02,TOTAL,mat="roof",off=0.13)
    s.band(vx0,vx1,vy0,my0,3.95,4.18,mat="roof",off=0.11)
    s.band(mx0,mx1,my1,ny1,4.16,4.4,mat="roof",off=0.11)
    # Belltower kitchen chimney, enlarged, arched openings, red tile gable.
    s.box(1.9,3.5,6.1,7.7,4.1,6.45,"wall")
    s.roof_gable(1.8,3.6,6.0,7.8,6.45,7.15,axis="u",over=0.06,mat="roof",gable="wall")
    s.win(((2.05,6.1),(3.35,6.1)),0.5,0.85,5.0,6.3,"arch")
    s.win(((2.05,7.7),(3.35,7.7)),0.5,0.85,5.0,6.3,"arch")
    south=((vx0,vy0),(vx1,vy0)); dcx=(vx0+vx1)/2
    # Light-painted plank door, diamond window, three strap hinges.
    _quad(s,south,0.5,1.42,0.18,2.84,"accent",0.06)
    _quad(s,south,0.5,1.28,0.25,2.78,"trim",0.085)
    for du in (-0.32,0.0,0.32):
        _quad(s,south,0.5+du/(vx1-vx0),0.045,0.25,2.78,"accent",0.105)
    s.B.poly(s.T(*south[0]),s.T(*south[1]),0.5,0.52,[(0,2.32),(.5,1.92),(0,1.52),(-.5,1.92)],"accent",0.12)
    for hh in (0.62,1.42,2.5):
        _quad(s,south,0.5-0.42/(vx1-vx0),0.72,hh-0.05,hh+0.05,"accent",0.12)
    # Recessed plaque (W) / bulletin (E) panels with contrasting insets.
    for t in (0.17,0.83):
        _quad(s,south,t,1.3,1.05,2.75,"accent",0.05)
        _quad(s,south,t,1.08,1.2,2.6,"trim",0.075)
        for hh in (1.55,1.9,2.25):
            _quad(s,south,t,0.8,hh-0.03,hh+0.03,"accent",0.1)
    # Sign on MAIN south parapet above vestibule, unlettered rows.
    s.box(dcx-2.85,dcx+2.85,my0-0.24,my0-0.02,4.0,4.64,"trim")
    fseg=((dcx-2.85,my0-0.24),(dcx+2.85,my0-0.24))
    _quad(s,fseg,0.5,5.45,4.06,4.58,"accent",0.04)
    _quad(s,fseg,0.5,5.15,4.12,4.52,"trim",0.07)
    for hh in (4.24,4.4):
        _quad(s,fseg,0.5,3.4,hh-0.025,hh+0.025,"accent",0.1)
    # Attached stoop/steps + railings; welded-rod ramp west, attached.
    s.box(dcx-1.15,dcx+1.15,vy0-1.25,vy0,0,0.3,"trim")
    s.box(dcx-1.3,dcx+1.3,vy0-1.65,vy0-1.25,0,0.15,"trim")
    for xx in (dcx-1.1,dcx+1.1):
        s.box(xx-0.035,xx+0.035,vy0-1.6,vy0-0.05,0.82,0.9,"accent")
        for yy in (vy0-1.55,vy0-0.85,vy0-0.15):
            s.box(xx-0.03,xx+0.03,yy-0.03,yy+0.03,0.15,0.86,"accent")
    s.B.roof_quad("trim",(s.T(vx0-2.6,vy0-1.15),0.02),(s.T(dcx-1.15,vy0-1.15),0.3),
                  (s.T(dcx-1.15,vy0-0.15),0.3),(s.T(vx0-2.6,vy0-0.15),0.02))
    s.box(vx0-2.6,dcx-1.15,vy0-1.18,vy0-1.1,0.55,0.63,"accent")  # ramp rail (level approx)
    for xx in (vx0-2.5,vx0-1.2,dcx-1.3):
        s.box(xx-0.03,xx+0.03,vy0-1.17,vy0-1.11,0.05,0.6,"accent")
    # 12-light windows in recesses running sill->water table and above.
    def win12(seg,t):
        _quad(s,seg,t,1.5,0.45,3.88,"trim",0.04)          # recessed opening
        _grid(s,seg,t,1.2,1.05,3.5,3,4)                   # 12 lights
        _quad(s,seg,t,1.45,0.92,1.05,"trim",0.11)         # concrete sill
    win12(((mx0,-3.2),(mx0,-1.7)),0.5); win12(((mx0,0.6),(mx0,2.1)),0.5)
    win12(((mx1,-3.2),(mx1,-1.7)),0.5)
    win12(((mx0+0.9,my0),(mx0+2.4,my0)),0.5)              # south wings
    win12(((mx1-2.4,my0),(mx1-0.9,my0)),0.5)
    # Kitchen east door (one-light) + north 9-light windows + rear window.
    _quad(s,((mx1,6.2),(mx1,7.6)),0.5,1.1,0.15,2.5,"accent",0.06)
    _quad(s,((mx1,6.2),(mx1,7.6)),0.5,0.95,0.2,2.42,"trim",0.085)
    _grid(s,((mx1,6.2),(mx1,7.6)),0.5,0.6,1.55,2.2,1,1)
    for cx in (1.2,4.4):
        _quad(s,((cx-0.75,ny1),(cx+0.75,ny1)),0.5,1.42,0.5,3.7,"trim",0.04)
        _grid(s,((cx-0.75,ny1),(cx+0.75,ny1)),0.5,1.15,1.15,3.35,3,3)  # 9 lights
    win12(((-6.6,ny1),(-5.1,ny1)),0.5)
    # Water table + boxed north gutters with downspouts.
    s.band(mx0,mx1,my0,my1,0,0.42,mat="trim",off=0.1)
    s.band(vx0,vx1,vy0,my0,0,0.42,mat="trim",off=0.1)
    s.band(mx0,mx1,my1,ny1,0,0.42,mat="trim",off=0.1)
    for xx in (0.1,5.6):
        s.box(xx-0.16,xx+0.16,ny1,ny1+0.32,3.55,4.05,"trim")
        s.box(xx-0.05,xx+0.05,ny1+0.08,ny1+0.2,0.4,3.6,"accent")
    return s
SPEC5=ModelSpec(REF,NAME,GERS,[1.0,0.99,0.95,1],[0.58,0.25,0.15,1],[0.18,0.14,0.10,1],TEXTURE,EAVE,TOTAL,
 "Stage-5 fix: documented 15.5x11.9 m hall + 7.3x3.0 vestibule + north additions; footprint wrong-shape, hall not compressed.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build5().B.g,HERE,"candidate",stage=5,
        wall_color_from_stage=5,wall_color=[1,1,1,1],
        extras={"held":True,"heldReason":"stage-5 fix of judge 2.60 HELD; documented proportions restored, footprint wrong-shape; pending re-judge","footprintProblem":"wrong-shape"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

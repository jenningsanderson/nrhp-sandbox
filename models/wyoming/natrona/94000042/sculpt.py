#!/usr/bin/env python3
"""Casper Motor Company--Natrona Motor Company, 230 W. Yellowstone Hwy.
(94000042). Evidence read/seen: NPS nomination Section 7 + Photos (1993:
south front, north rear+east side, west side, north rear+west side,
interiors), in shared Wyoming NPS cache. 1918 Mission/Spanish Colonial
Revival auto showroom/garage, documented 100 ft E-W x 114 ft N-S
(30.5x34.7 m), two-story brick on concrete foundation/full basement
(exposed north, lot slopes down north), flat built-up roof, central
skylight covered, flat-roofed wash bay at NE corner. South facade five
segments separated by prominent brick columns through projecting cornice,
white terra-cotta caps, larger end columns with geometric terra-cotta and
triangular caps; two segments large wooden overhead garage doors, others
glass display windows with two sets of 12-light clerestories, central
segment largest with two entrances/boarded transoms, third entrance east
segment, brick kickplates, projecting concrete water table, facade painted
white except kickplates/column tops, boxed projecting cornice with red
clay tile roof, recessed signboard band. East/west long elevations stepped
parapet, five pairs of 20-light metal-sash windows under steps (NE last
step one window); north rear same windows, exposed basement, wooden
overhead garage door, loading dock+door, covered/blocked bays; west
basement bays blocked, remainder covered by adjacent retail.
MATCH: top candidate is Overture-named for this building but a merged
polygon (58.8 m south frontage x 43 m deep, 2475 m2 vs documented
1059 m2) containing the documented block at its east end plus the smaller
paint store/retail to the southwest and NE wash-bay depth; modelled as
documented 30.5x34.7 m block + NE wash bay inside it, neighbour not
modelled. Local u along south facade (26.5 deg), v inward; origin =
merged footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf + rounds/stage-N. No generator, no textures, no Mapillary.
Pending-judge."""
FOOTPRINTS=[{'gersId': '160ff10e-879b-48b9-8ace-bbd759a84b99', 'version': 2, 'outline': [[-106.3273029, 42.8485319], [-106.3275407, 42.8488798], [-106.3278882, 42.8487521], [-106.3278733, 42.8487303], [-106.328171, 42.8486209], [-106.327948, 42.8482948], [-106.3273029, 42.8485319]]}]
import sys
from pathlib import Path
REF="94000042"; NAME="Casper Motor Company--Natrona Motor Company"
GERS="160ff10e-879b-48b9-8ace-bbd759a84b99"
ANG=26.5; EAVE=7.0; TOTAL=8.1
WALL=[0.86,0.83,0.77,1]; ROOF=[0.38,0.37,0.36,1]; ACCENT=[0.36,0.17,0.12,1]; TEXTURE="brick"
ANCHOR=(-106.3277873, 42.848635)
WKB="01030000000100000007000000b4d8dc87f2945ac06e0e7cb19c6c4540f9a6446df6945ac0159ee117a86c4540a3efc91efc945ac0a6f4a7e8a36c4540d22e4be0fb945ac0e8cfc831a36c4540b81ff0c000955ac0de19129c9f6c454079b29b19fd945ac0f5ae8bec946c4540b4d8dc87f2945ac06e0e7cb19c6c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
X0,X1,Y0,Y1=-0.2,30.3,-27.8,6.9
SOUTH=((X0,Y0),(X1,Y0)); EAST=((X1,Y0),(X1,Y1)); NORTH=((X1,Y1),(X0,Y1)); WEST=((X0,Y1),(X0,Y0))

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1: documented block, NE wash bay, flat roof, stepped side parapets.
    s.box(X0,X1,Y0,Y1,0,EAVE,"wall")
    s.box(17.5,X1,Y1,14.6,0,4.6,"wall")                    # NE wash bay
    s.box(17.5,X1,Y1,14.6,4.6,4.85,"roof")
    s.box(X0,X1,Y0,Y1,EAVE-0.15,EAVE+0.1,"roof")           # flat built-up roof
    s.box(12.5,17.5,Y0+4,Y1-4,EAVE+0.05,EAVE+0.45,"roof")  # covered central skylight
    for i in range(5):                                     # stepped parapets E/W
        y=Y0+2+i*6.6; h=7.9-i*0.18
        s.box(X1-0.25,X1+0.15,y,y+6.6,EAVE,h,"wall")
        s.box(X0-0.15,X0+0.25,y,y+6.6,EAVE,h,"wall")
    s.box(X0,X1,Y1-0.2,Y1+0.15,EAVE,7.5,"wall")            # north parapet
    if stage<2: return s
    # Stage 2 south: display / garage / centre entries / garage / display.
    for t in (0.10,0.50,0.90):
        s.win(SOUTH,t,4.2,0.75,3.5,"rect")                 # display windows
        s.win(SOUTH,t,4.2,3.65,4.55,"rect")                # 12-light clerestories
    for t in (0.30,0.70):
        s.win(SOUTH,t,4.4,0.1,4.1,"rect",mat="trim")       # wooden overhead doors
    s.win(SOUTH,0.455,1.3,0.1,3.1,"door"); s.win(SOUTH,0.545,1.3,0.1,3.1,"door")
    s.win(SOUTH,0.86,1.15,0.1,3.0,"door")                  # later east entrance
    # East/west: five pairs of tall 20-light windows under parapet steps.
    for i in range(5):
        t=0.12+i*0.19
        s.win(EAST,t,2.6,2.2,6.4,"rect")
        if i<4: s.win(WEST,1-t,2.6,2.2,6.4,"rect")         # west partly covered
    s.win(((X1,Y1),(X1,14.6)),0.5,2.4,1.4,3.8,"rect")      # wash-bay window
    # North rear: upper windows, basement garage/loading/blocked bays.
    for t in (0.14,0.32,0.50,0.68,0.86):
        s.win(NORTH,t,2.5,3.4,6.5,"rect")
    s.win(NORTH,0.22,3.6,0.1,2.9,"rect",mat="trim")        # basement overhead door
    s.win(NORTH,0.58,1.3,0.9,3.0,"door")
    s.box(15.5,19.5,Y1, Y1+1.6,0,0.9,"trim")               # loading dock
    for t in (0.40,0.78):
        s.win(NORTH,t,2.2,0.6,2.6,"rect",mat="trim")       # blocked bays
    s.chimney(4.0,2.0,EAVE,9.3,w=0.8,mat="wall")           # rear chimney (photos)
    if stage<3: return s
    # Stage 3: columns+caps, tile cornice, signboard, water table, kickplates.
    for i,u in enumerate((X0,6.0,12.0,18.1,24.2,X1)):
        w=0.55 if i in (0,5) else 0.38
        s.box(u-w,u+w,Y0-0.35,Y0+0.1,0,TOTAL-0.25,"accent")  # dark-red brick columns
        s.box(u-w-0.12,u+w+0.12,Y0-0.45,Y0+0.15,TOTAL-0.25,TOTAL,"trim")  # terra-cotta caps
    s.roof_shed_v(X0,X1,Y0-0.9,Y0+0.5,7.35,7.95,over=0.05,mat="accent")  # red tile cornice
    s.box(X0,X1,Y0-0.28,Y0-0.05,4.95,5.55,"trim")        # recessed signboard, unlettered
    s.box(X0,X1,Y0-0.22,Y0+0.05,0.55,0.8,"trim")           # concrete water table
    s.box(X0,X1,Y0-0.12,Y0+0.02,0,0.55,"accent")           # brick kickplates
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,0.4,mat="trim")  # concrete foundation
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: parapet/cornice 7.0 m, column caps 8.1 m; plan documented 100x114 ft inside merged footprint.")

# ---- Stage 5 fix round (judge 2.40 HELD): white-painted facade with dark
# brick only above cornice + kickplates, non-overlapping entrances/display,
# paired side windows with light grids, triangular terra-cotta caps,
# smaller NE wash bay, exposed north basement. Stages 1-3 untouched.
import math as _math
from manual_lib import P as _P
def _quad(s,seg,t,w,h0,h1,mat,off=0.09):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def _grid(s,seg,t,w,h0,h1,cols,rows,glass="accent",bar="trim"):
    L=_math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
    _quad(s,seg,t,w+0.16,h0-0.07,h1+0.07,bar,0.06)
    _quad(s,seg,t,w,h0,h1,glass,0.085)
    for k in range(1,cols):
        _quad(s,seg,t+(k/cols-0.5)*w/L,0.055,h0,h1,bar,0.105)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows
        _quad(s,seg,t,w,hh-0.03,hh+0.03,bar,0.105)
def _door(s,seg,t,w,h0,h1,mat="accent"):
    _quad(s,seg,t,w+0.16,h0-0.04,h1+0.07,"trim",0.06)
    _quad(s,seg,t,w,h0,h1,mat,0.085)
    _quad(s,seg,t,0.06,h0,h1,"trim",0.105)
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.box(X0,X1,Y0,Y1,0,EAVE,"wall")                       # white-painted block
    s.box(21.5,X1,Y1,12.4,0,4.2,"wall")                    # NE wash bay, reduced
    s.box(21.5,X1,Y1,12.4,4.2,4.45,"accent")
    s.box(X0+0.2,X1-0.2,Y0+0.2,Y1-0.2,EAVE-0.12,EAVE+0.08,"trim")  # flat built-up roof
    s.box(12.5,17.5,Y0+4,Y1-4,EAVE+0.05,EAVE+0.45,"accent") # covered skylight
    for i in range(5):                                     # stepped parapets, down to N
        y=Y0+2+i*6.6; h=7.9-i*0.18
        s.box(X1-0.25,X1+0.15,y,y+6.6,EAVE,h,"wall"); s.box(X1-0.3,X1+0.2,y,y+6.6,h,h+0.12,"trim")
        s.box(X0-0.15,X0+0.25,y,y+6.6,EAVE,h,"wall"); s.box(X0-0.2,X0+0.3,y,y+6.6,h,h+0.12,"trim")
    s.box(X0,X1,Y1-0.2,Y1+0.15,EAVE,7.5,"wall")
    # Exposed north basement (slope): concrete level below grade at rear.
    s.box(X0,X1,Y1-0.05,Y1+0.28,-2.6,0.25,"trim")
    # South openings, five non-overlapping segments.
    def seg_u(u): return (u-X0)/(X1-X0)
    for cu in (2.9,15.05):                                 # display + 12-light clerestories
        _grid(s,SOUTH,seg_u(cu),3.4 if cu<10 else 2.6,0.85,3.4,4,3)
        for du in (-0.95,0.95):
            _grid(s,SOUTH,seg_u(cu+du),1.7,3.62,4.5,4,3)
    _grid(s,SOUTH,seg_u(26.3),3.2,0.85,3.4,4,3)           # east display
    for du in (-0.95,0.95):
        _grid(s,SOUTH,seg_u(26.3+du),1.7,3.62,4.5,4,3)
    for cu in (9.0,21.15):                                 # overhead doors, panelled
        _quad(s,SOUTH,seg_u(cu),4.35,0.08,4.38,"accent",0.06)
        _quad(s,SOUTH,seg_u(cu),4.2,0.15,4.3,"trim",0.085)
        for hh in (1.15,2.15,3.15):
            _quad(s,SOUTH,seg_u(cu),4.2,hh-0.045,hh+0.045,"accent",0.105)
        for du in (-1.05,0.0,1.05):
            _quad(s,SOUTH,seg_u(cu+du),0.07,0.15,3.65,"accent",0.105)
        _grid(s,SOUTH,seg_u(cu),3.6,3.72,4.22,6,1)        # glazed top row
    for cu in (12.85,17.25,29.15):                         # entrances clear of display
        _door(s,SOUTH,seg_u(cu),1.15,0.1,3.05)
        _quad(s,SOUTH,seg_u(cu),1.15,3.18,3.92,"trim",0.085)   # boarded transom
        _quad(s,SOUTH,seg_u(cu),1.15,3.5,3.58,"accent",0.105)
    # East/west five PAIRS of tall metal-sash windows (single at short NE step).
    for i in range(5):
        y=Y0+5.3+i*6.6; t=(y-Y0)/(Y1-Y0); dt=0.78/(Y1-Y0)
        if i<4:
            _grid(s,EAST,t-dt,1.15,2.0,6.3,3,4); _grid(s,EAST,t+dt,1.15,2.0,6.3,3,4)
        else:
            _grid(s,EAST,t,1.25,2.0,6.3,3,4)
        if i>=1:                                           # west partly covered S
            _grid(s,WEST,1-t+dt,1.15,2.0,6.3,3,4); _grid(s,WEST,1-t-dt,1.15,2.0,6.3,3,4)
    _grid(s,((X1,Y1),(X1,12.4)),0.5,2.2,1.3,3.7,3,3)      # wash-bay window
    # North rear windows + basement overhead/loading/blocked bays.
    for cu in (3.5,9.0,15.0,21.0,27.0):
        _grid(s,NORTH,seg_u(cu),2.3,3.6,6.4,3,4)
    _quad(s,NORTH,seg_u(6.0),3.7,-2.45,-0.25,"accent",0.32)
    _quad(s,NORTH,seg_u(6.0),3.5,-2.35,-0.35,"trim",0.35)
    for hh in (-1.85,-1.2):
        _quad(s,NORTH,seg_u(6.0),3.5,hh-0.04,hh+0.04,"accent",0.38)
    _door(s,NORTH,seg_u(17.0),1.25,-1.55,0.55)            # loading door
    s.box(14.8,19.2,Y1,Y1+1.7,-2.6,-1.55,"trim")           # loading dock
    for cu in (11.5,23.5):
        _quad(s,NORTH,seg_u(cu),2.2,-2.2,-0.45,"accent",0.34)  # blocked bays
    s.chimney(4.0,2.0,EAVE,9.3,w=0.8,mat="wall")
    # Columns: white shafts below cornice, dark brick only above it.
    for i,u in enumerate((X0,6.0,12.0,18.1,24.2,X1)):
        end=i in (0,5); w=0.85 if end else 0.45
        s.box(u-w,u+w,Y0-0.55,Y0+0.05,0,6.55,"wall")
        s.box(u-w,u+w,Y0-0.55,Y0+0.05,6.55,7.78,"accent")
        apex=8.38 if end else 8.08                         # triangular terra-cotta cap
        for vv in (Y0-0.62,Y0+0.12):
            s.B.g.triangle("trim",_P(s.T(u-w-0.14,vv),7.78),_P(s.T(u+w+0.14,vv),7.78),_P(s.T(u,vv),apex))
        s.B.roof_quad("trim",(s.T(u-w-0.14,Y0-0.62),7.78),(s.T(u,Y0-0.62),apex),(s.T(u,Y0+0.12),apex),(s.T(u-w-0.14,Y0+0.12),7.78))
        s.B.roof_quad("trim",(s.T(u,Y0-0.62),apex),(s.T(u+w+0.14,Y0-0.62),7.78),(s.T(u+w+0.14,Y0+0.12),7.78),(s.T(u,Y0+0.12),apex))
        if end:                                            # geometric terra-cotta panel
            fseg=((u-1.0,Y0-0.55),(u+1.0,Y0-0.55))
            _quad(s,fseg,0.5,0.95,5.55,6.42,"accent",0.06)
            s.B.poly(s.T(*fseg[0]),s.T(*fseg[1]),0.5,0.62,[(0,6.34),(.5,5.98),(0,5.63),(-.5,5.98)],"trim",0.09)
        else:                                              # twin bracket recesses
            fseg=((u-1.0,Y0-0.55),(u+1.0,Y0-0.55))
            _quad(s,fseg,0.41,0.2,6.08,6.48,"accent",0.06)
            _quad(s,fseg,0.59,0.2,6.08,6.48,"accent",0.06)
    # Boxed projecting cornice: thin red-tile slope + pale fascia.
    s.roof_shed_v(X0,X1,Y0-0.78,Y0+0.42,6.82,7.38,over=0.03,mat="roof")
    s.box(X0,X1,Y0-0.82,Y0-0.68,6.48,6.84,"trim")
    # Recessed signboard band, contrasting, unlettered panels per segment.
    s.box(X0+0.25,X1-0.25,Y0-0.30,Y0-0.06,5.5,6.28,"accent")
    for cu in (2.9,9.0,15.05,21.15,27.25):
        _quad(s,SOUTH,seg_u(cu),4.3,5.66,6.12,"trim",0.34)
    s.box(X0,X1,Y0-0.24,Y0+0.02,0.62,0.85,"trim")          # concrete water table
    s.box(X0,X1,Y0-0.14,Y0+0.02,0,0.62,"accent")           # dark brick kickplates
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,0.4,mat="trim")
    return s
SPEC5=ModelSpec(REF,NAME,GERS,[0.95,0.93,0.88,1],[0.56,0.24,0.15,1],[0.30,0.16,0.11,1],TEXTURE,EAVE,8.38,
 "Stage-5 fix: white-painted facade, dark brick above cornice/kickplates only; plan documented 100x114 ft inside too-big merged footprint.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Texture carries the wall colour; factor white so glTF texture*factor
    # and texture-only renderers agree (no washout/double-darkening).
    print(write_model(SPEC5,build5().B.g,HERE,"candidate",stage=5,
        wall_color_from_stage=5,wall_color=[1,1,1,1],
        extras={"held":True,"heldReason":"stage-5 fix of judge 2.40 HELD; too-big merged footprint, documented block modelled inside; pending re-judge","footprintProblem":"too-big"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

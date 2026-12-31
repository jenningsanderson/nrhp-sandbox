#!/usr/bin/env python3
"""Holy Name Catholic School, 121 S Connor St, Sheridan (13000212).

Stage 5 fix round (HELD stage 3, mean 2.40, wrong-shape/complex-partial).
Evidence (NPS Text Sec.7 + photos in Text PDF viewed, incl. west facade,
SW corner, south elevation, annex west/north elevations; Photos PDF not
digitized): 1914 two-story red-brick school 75 ft EW x 60 ft NS, raised
basement, sandstone sill course, dark-brick quoin motifs, hip-on-clipped-
gable asphalt roof (gable axis NS, hip to west front, clipped gables
N/S, exposed rafter tails/knee braces), west three-bay facade with 1983
one-story full-width entry addition ~16 ft deep (hip roof, central door
with sidelights, seven steps), parapet with corner piers, central gable
and concrete cross, paired segmental-arched second-story window, small
paired windows in N/S facade bays, large 1-over-1 windows in triples
(two groups of three per floor) on N/S classroom elevations with
decorative headers, single stair-section windows, east emergency doors
with fire escapes, large brick chimney on east roof slope. 1952 annex:
two-story International-style, 109 ft NS x 138 ft EW, flat roof, west
six-bay facade (central 3-bay entry with white concrete enframement,
flanked 1 bay south / 2 bays north, large 6/9-light windows, narrow
spandrel bays, aluminum cross), north ribbon windows, south concrete-
panel first story with ribbon above, east chimney/fire escape.

Match/footprintProblem: 1914 footprint 97be2a52 v1 rectangle 16.6x31.6 m
at NW block corner (Connor/Works) is dimensionally wrong both axes
(NS ~13 m longer than documented 60 ft facade, EW ~6 m shorter than
75 ft depth; southern extension over parking unmodelled). Stage 5 models
the documented 60-ft facade width in the northern portion and the full
16-ft entry addition; depth remains footprint-limited and flagged.
1952 annex stage-5 identification: candidate 88e6201e v2 (named Holy
Name Catholic Church, merged annex+1975 church) outline south/west edges
anchor a rectangle lon -106.952626..-106.952100 (41.5 m = 136 ft) by
lat 44.796804..44.797104 (33.2 m = 109 ft) matching the documented
138x109 ft annex; the curved NE protrusion beyond that rectangle is the
1975 church (published location 44.797036,-106.952319 inside it) and is
NOT modelled. The annex rectangle is therefore defensibly separable and
is modelled as the second contributing building, ~73 m south of the
1914 school across the driveway/play area. Anchor = 1914 footprint ring
vertex-mean. No arguments; builds stage 5 exactly. No photo textures."""
FOOTPRINTS=[{'gersId':'97be2a52-eeff-406d-9d9d-00250b4ccb8c','version':1,'outline':[[-106.9525457,44.7980498],[-106.9525457,44.7977643],[-106.9523357,44.7977643],[-106.9523357,44.7980498],[-106.9525457,44.7980498]]},{'gersId':'88e6201e-d6cc-4c79-9b64-9cf3327d176c','version':2,'outline':[[-106.9520505,44.7968247],[-106.9520465,44.7969018],[-106.9520214,44.7969305],[-106.9520085,44.7969631],[-106.9520088,44.7969969],[-106.9520223,44.7970293],[-106.9520478,44.7970579],[-106.9520974,44.7971083],[-106.9521551,44.7971073],[-106.9521551,44.797133],[-106.952257,44.797134],[-106.952257,44.7971035],[-106.9523227,44.7971026],[-106.9523442,44.7970826],[-106.9524649,44.7970807],[-106.9524904,44.7971121],[-106.9526298,44.7971131],[-106.9526231,44.7970436],[-106.9526513,44.7970331],[-106.9526567,44.7969522],[-106.9526298,44.7969284],[-106.9526258,44.7968085],[-106.9520867,44.7968038],[-106.9520505,44.7968247]],'modelledPortion':'1952 annex rectangle lon -106.952626..-106.952100, lat 44.796804..44.797104; NE church protrusion unmodelled'}]
import sys
from pathlib import Path
REF="13000212"; NAME="Holy Name Catholic School"; GERS="97be2a52-eeff-406d-9d9d-00250b4ccb8c"
EAVE=8.4; TOTAL=12.4
WALL=[0.62,0.32,0.23,1]; ROOF=[0.42,0.33,0.26,1]; ACCENT=[0.30,0.20,0.16,1]; TEXTURE="brick"
ANCHOR=(-106.9524407,44.79790705)
WKB="01030000000100000005000000825c3d82f6bc5ac028caef7e26664640825c3d82f6bc5ac04a35fd231d6646400d946f11f3bc5ac04a35fd231d6646400d946f11f3bc5ac028caef7e26664640825c3d82f6bc5ac028caef7e26664640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# 1914 footprint u -8.3..8.3, v -15.8..15.8. Building v -2.4..15.7
# (18.1 m = 59 ft facade), entry addition u -8.2..-3.4 (16 ft), main
# block u -3.4..8.2 (footprint-limited depth). Annex local rect
# u -14.6..26.9, v -121.9..-88.8 (41.5x33.1 m).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,6.6)
    # --- 1914 school massing + hip-on-clipped-gable roof (custom facets).
    s.walls(-3.4,8.2,-2.4,15.7,0,8.4)                    # main block
    s.walls(-8.2,-3.4,-2.4,15.7,0,3.4)                   # 1983 entry addition
    s.roof_hip(-8.2,-3.4,-2.4,15.7,3.4,5.5,2.1,over=0.3)
    s.box(-8.25,8.25,-2.45,15.75,0,0.55,"trim")          # raised basement, inset
    A,B=(1.8,2.0,11.2),(1.8,11.3,11.2)                   # NS ridge ends
    def quad(pts,mat="roof"):
        s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts],u=3,v=2)
    def tri(pts,mat="roof"):
        s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    quad([(-3.7,-2.7,8.4),(-3.7,16.0,8.4),B,A])          # west hip slope
    quad([(8.5,16.0,8.4),(8.5,-2.7,8.4),A,B])            # east slope
    quad([(-3.7,16.0,8.4),(8.5,16.0,8.4),(5.2,15.7,9.6),(-0.8,15.7,9.6)])   # N clip hip
    quad([(8.5,-2.7,8.4),(-3.7,-2.7,8.4),(-0.8,-2.4,9.6),(5.2,-2.4,9.6)])   # S clip hip
    quad([(-0.8,15.7,9.6),(5.2,15.7,9.6),B,A])           # N clipped-gable slope
    quad([(5.2,-2.4,9.6),(-0.8,-2.4,9.6),A,B])           # S clipped-gable slope
    quad([(-0.8,15.7,8.4),(5.2,15.7,8.4),(5.2,15.7,9.6),(-0.8,15.7,9.6)],"wall")
    quad([(5.2,-2.4,8.4),(-0.8,-2.4,8.4),(-0.8,-2.4,9.6),(5.2,-2.4,9.6)],"wall")
    # Knee braces under N/S clipped-gable eaves (photo: four per end).
    for u in (-0.2,1.5,3.2,4.9):
        s.box(u-0.09,u+0.09,15.65,16.05,7.75,8.4,"trim")
        s.box(u-0.09,u+0.09,-2.75,-2.35,7.75,8.4,"trim")
    # Sill course + eave band; flush dark-brick quoins (accent, not trim).
    s.band(-3.4,8.2,-2.4,15.7,1.6,1.85,mat="trim",off=0.06)
    s.band(-3.4,8.2,-2.4,15.7,8.1,8.4,mat="trim",off=0.06)
    for u,v in ((-3.4,-2.4),(8.2,-2.4),(-3.4,15.7),(8.2,15.7),(-8.2,-2.4),(-8.2,15.7)):
        top=8.4 if u>-8 else 3.4
        for i in range(5):
            h=0.7+i*1.55
            if h+0.6<=top: s.box(u-0.24,u+0.24,v-0.24,v+0.24,h,h+0.6,"accent")
    # West facade: parapet + central gable + cross + frieze, paired
    # segmental-arched window, small paired windows in side bays.
    s.box(-3.72,-3.32,3.4,9.9,8.4,9.45,"wall")
    s.box(-3.72,-3.32,5.3,8.0,9.45,10.25,"wall")
    for v in (3.4,9.35): s.box(-3.78,-3.26,v,v+0.55,9.45,9.95,"wall")
    s.box(-3.78,-3.68,3.4,9.9,8.95,9.2,"accent")         # decorative frieze
    s.box(-3.66,-3.38,6.5,6.8,10.25,11.5,"trim")         # concrete cross
    s.box(-3.66,-3.38,6.05,7.25,10.95,11.22,"trim")
    s.win(((-3.4,15.7),(-3.4,-2.4)),0.5,2.3,5.7,8.15,"arch")
    for vc in (1.1,12.2):
        for dv in (-0.62,0.62):
            s.win(((-3.4,vc+dv-0.8),(-3.4,vc+dv+0.8)),0.5,0.78,6.05,7.55)
    # Entry addition west: central door + sidelights, paired windows, steps.
    s.win(((-8.2,15.7),(-8.2,-2.4)),0.5,1.35,0.55,3.05,"door")
    for dv in (-1.05,1.05):
        s.win(((-8.2,6.65+dv-0.5),(-8.2,6.65+dv+0.5)),0.5,0.45,0.7,2.9)
    for vc in (0.6,12.7):
        for dv in (-0.65,0.65):
            s.win(((-8.2,vc+dv-0.8),(-8.2,vc+dv+0.8)),0.5,0.95,1.35,2.85)
    s.steps(((-8.2,15.7),(-8.2,-2.4)),0.5,w=2.8,top=0.85,n=6)
    s.win(((-8.2,-2.4),(-3.4,-2.4)),0.5,1.5,1.5,2.7)    # S sliding window
    # N/S elevations: stair single + two triples per floor, headers, sills,
    # basement casements. Regular subdivided 1-over-1 units.
    for v,sgn in ((15.7,1),(-2.4,-1)):
        seg=lambda a,b: ((a,v),(b,v))
        for h0,h1 in ((1.95,4.25),(5.35,7.65)):
            s.win(seg(-2.2,-0.4),0.5,1.0,h0,h1)          # stair-section single
            for gc in (2.7,6.3):                          # triple groups
                for du in (-1.05,0,1.05):
                    s.win(seg(gc+du-0.62,gc+du+0.62),0.5,0.88,h0,h1)
                s.box(gc-1.65,gc+1.65,v-0.06,v+0.06,h1+0.08,h1+0.42,"accent")
                s.box(gc-1.65,gc+1.65,v-0.05,v+0.05,h0-0.16,h0-0.02,"trim")
        for u in (1.7,3.7,5.3,7.3):
            s.win(seg(u-0.55,u+0.55),0.5,0.8,0.62,1.25)
    # South basement-egress shed (text; north shed would overshoot outline).
    s.walls(-1.2,1.4,-3.35,-2.4,0,2.1)
    s.roof_shed_v(-1.2,1.4,-3.35,-2.4,2.0,2.45,over=0.15)
    s.win(((-1.2,-3.35),(-1.2,-2.4)),0.5,0.95,0.25,1.95,"door")
    # East rear: emergency doors, fire-escape platforms/rails/stairs, chimney.
    for vc in (5.1,8.2):
        s.win(((8.2,vc-0.8),(8.2,vc+0.8)),0.5,1.05,0.9,3.15,"door")
        s.win(((8.2,vc-0.8),(8.2,vc+0.8)),0.5,1.05,4.55,6.8,"door")
    for h,vd in ((3.15,-1),(6.8,1)):                      # 1st esc S, 2nd esc N
        s.box(8.2,9.05,3.9,9.4,h,h+0.14,"accent")
        s.rail(((9.02,3.9),(9.02,9.4)),h+0.14,h+1.0,n=11)
        for i in range(6):                                # descending stair run
            vv=3.9-i*0.55 if vd<0 else 9.4+i*0.55
            s.box(8.35,9.0,min(vv,vv+0.55*vd),max(vv,vv+0.55*vd),
                  h-(i+1)*h/6,h-i*h/6,"accent")
    s.chimney(6.7,6.65,9.6,12.4,1.15,"wall")
    # --- 1952 annex (modelled rectangle inside 88e6201e; church excluded).
    s.B.c=s.T(6.1,-105.3)                                 # outward() centre
    s.walls(-14.6,26.9,-121.9,-88.8,0,7.8)
    s.box(-14.55,26.85,-121.85,-88.85,7.8,8.15,"accent")  # flat roof/parapet (dark membrane)
    s.box(-14.58,26.88,-121.88,-88.82,0,0.5,"trim")      # low foundation, inset
    s.band(-14.6,26.9,-121.9,-88.8,7.35,7.62,mat="accent",off=0.05)  # soldier cornice
    # West six-bay facade, north to south.
    def wwin(vc,w,h0,h1): s.win(((-14.6,vc-2.2),(-14.6,vc+2.2)),0.5,w,h0,h1)
    wwin(-91.6,3.3,1.15,3.45); wwin(-91.6,3.3,4.65,6.95)  # north 9-light bay
    wwin(-97.1,1.15,4.65,6.95)                            # narrow spandrel bay
    s.box(-14.72,-14.58,-97.55,-96.65,1.15,7.35,"accent")
    for vc in (-102.6,-113.6):                            # central flanking bays
        wwin(vc,3.3,1.15,3.45); wwin(vc,3.3,4.65,6.95)
    wwin(-108.1,3.3,4.65,6.95)                            # above entry
    wwin(-119.1,1.15,4.65,6.95); wwin(-119.1,1.15,1.15,3.45)  # south narrow bay
    s.box(-14.72,-14.58,-119.55,-118.65,1.15,7.35,"accent")
    s.box(-14.78,-14.62,-100.6,-100.35,5.5,6.6,"trim")   # aluminum cross
    s.box(-14.78,-14.62,-100.85,-100.1,5.95,6.18,"trim")
    # Entry: white concrete enframement, doors, stoop steps.
    s.box(-15.05,-14.55,-111.3,-104.9,0,4.35,"trim")
    for dv in (-1.9,0,1.9):
        s.win(((-15.05,-108.1+dv-0.8),(-15.05,-108.1+dv+0.8)),0.5,1.25,0.35,3.15,"door")
    s.steps(((-15.05,-104.9),(-15.05,-111.3)),0.5,w=5.6,top=0.55,n=3)
    # North elevation: ribbon second floor, large first-floor windows, door.
    for i in range(8):
        u=-10.5+i*4.85
        s.win(((u-1.9,-88.8),(u+1.9,-88.8)),0.5,3.55,4.75,6.95)
        if i<7: s.win(((u-1.55,-88.8),(u+1.55,-88.8)),0.5,2.9,1.15,3.45)
    s.win(((24.2,-88.8),(25.8,-88.8)),0.5,1.25,0.35,2.9,"door")
    # South elevation: concrete-panel first story, ribbon above, end doors.
    s.box(-14.4,26.7,-122.02,-121.88,0.5,3.7,"trim")
    for i in range(5):
        u=-6.0+i*7.2
        s.win(((u-3.2,-121.9),(u+3.2,-121.9)),0.5,6.1,4.75,6.95)
        s.win(((u-2.6,-121.9),(u+2.6,-121.9)),0.5,4.9,1.5,3.2,mat="trim")
    for u in (-11.8,24.0):
        s.win(((u-0.8,-122.02),(u+0.8,-122.02)),0.5,1.15,0.35,2.95,"door")
    # East elevation: tall chimney, fire-escape door, sparse windows.
    s.box(26.85,27.75,-106.6,-104.6,0,10.6,"wall")
    s.band(26.85,27.75,-106.6,-104.6,9.7,10.0,mat="trim",off=0.05)
    s.win(((26.9,-96.5),(26.9,-94.7)),0.5,1.15,2.2,4.4,"door")
    s.win(((26.9,-96.5),(26.9,-94.7)),0.5,1.5,5.2,6.9)
    for vc in (-113.5,-118.5):
        s.win(((26.9,vc-1.2),(26.9,vc+1.2)),0.5,1.9,1.15,3.45)
        s.win(((26.9,vc-1.2),(26.9,vc+1.2)),0.5,1.9,4.65,6.95)
    s.B.c=s.T(0,6.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Red/striated brick, brown asphalt hip-on-clipped-gable (1914) and flat annex roof, sandstone/concrete trim, dark-brick quoins, dark windows. 1914 eave 8.4 m ridge 11.2 m cross 11.5 m chimney 12.4 m; annex 7.8 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage3 mean 2.40; stage5 PENDING-REJUDGE; 1914 footprint wrong-shape, 1952 annex modelled in separable rectangle of 88e6201e; see README"}))

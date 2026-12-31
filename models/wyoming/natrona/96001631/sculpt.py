#!/usr/bin/env python3
"""Church of Saint Anthony, 604 S. Center St., Casper (96001631).
Evidence read/seen: NPS nomination Section 7 + Photos (1996: east front,
front+south side, south side, north side detail, rear+south, west rear+
north, interiors), in shared Wyoming NPS cache. 1919-20 Romanesque
Revival, brick (red/charcoal stretcher) + marble, tile roof, concrete
foundation/full basement, NW corner S. Center/E. Seventh. East facade:
narrow two-story gabled narthex, steep roof ridge carried through nave/
apse west, lower shed-roofed wings either side, nave taller/wider beyond
narthex north, square bell tower south of narthex interrupting nave roof
and rising above all. Main entrance between brick pilasters (header-bond
pattern, lamp fixtures), twin-leaf one-light oak doors in marble
pedimented semicircular arched entry, fluted composite columns, tiled
roof, circular marble relief of St Anthony/Child in arch, cement steps
either side fronted by stepped marble-capped brick wall, stained-glass
rose window above, pilasters to arched corbel table + dentilled metal
cornice, cross on narthex peak; wings repeat pilasters/corbel/cornice,
single narrow elongated arched stained-glass window each (south wing
bricked twin recess). Tower SE corner: twin narrow elongated round-arched
stained-glass windows south+east from nave eave to belfry base, shorter
matching south below eave, recessed panels/corner pilasters, open round
arch each belfry side with iron balconet, terra-cotta belt course,
dentilled cornice, tiled pyramidal roof, white cross. North/south nave:
round-arched stained-glass windows in recessed panels between pilasters
under arched corbel tables (five south), NE narthex addition three narrow
arch windows north, shed tile roof, basement entrance NE; side-gabled
transept ridge slightly below nave, gable ends recessed panel/two arch
windows/circular window/corbel/dentilled cornice/white cross; massive
brick chimneys in apse-transept ells beyond ridges; south transept arch
entrance with stepped wall, mansard addition arch entrance east end.
West: two-story apse gable, recessed panel/pilasters/corbel, triangular
brick pattern, dentilled cornice, white cross; one-story mansard-roofed
addition behind altar with round-arch windows, dentilled cornice, tile
roof, north entrance stoop/steps/railing. Rectory/grotto/Pieta excluded.
MATCH: top candidate Overture-named, 42.1x22.1 m envelope; outline is a
merged polygon (nave/transept/tower/narthex wings + west mansard addition
+ north-west lower block beyond described apse), masses modelled
separately inside it, NW block as lower addition. Origin = merged ring
vertex-mean, never NRHP point. No arguments; writes candidate.gltf +
rounds/stage-N. No generator, no textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[{'gersId': 'f3d65d3e-0f26-44af-8576-e222fc92f352', 'version': 2, 'outline': [[-106.3253493, 42.8439096], [-106.3253494, 42.8439507], [-106.3254227, 42.8439506], [-106.3254228, 42.843987], [-106.3256189, 42.8439869], [-106.3256189, 42.8440087], [-106.3258615, 42.8440085], [-106.3258613, 42.843826], [-106.3257225, 42.8438261], [-106.3257225, 42.843809], [-106.3256319, 42.8438091], [-106.3256297, 42.84383], [-106.3256286, 42.8438406], [-106.3254172, 42.8438408], [-106.3254171, 42.8438093], [-106.3253456, 42.8438094], [-106.3253467, 42.8438636], [-106.3253493, 42.8439096]]}]
import sys
from pathlib import Path
REF="96001631"; NAME="Church of Saint Anthony"
GERS="f3d65d3e-0f26-44af-8576-e222fc92f352"
ANG=0; EAVE=8.0; TOTAL=21.0
WALL=[0.42,0.20,0.14,1]; ROOF=[0.30,0.22,0.18,1]; ACCENT=[0.13,0.18,0.28,1]; TEXTURE="brick"
ANCHOR=(-106.325551, 42.8438862)
WKB="01030000000100000012000000b2d1de85d2945ac0e663d23a056c45407c314a86d2945ac0d9f79793066c45401178bbb9d3945ac04438c192066c4540dbd726bad3945ac0e49f19c4076c4540689da7f0d6945ac04fe042c3076c4540689da7f0d6945ac00e05227a086c4540a26131eada945ac0e4857478086c45400da25ae9da945ac0dbc1887d026c454091442fa3d8945ac070815f7e026c454091442fa3d8945ac00589edee016c454033422e27d7945ac09a48c4ef016c4540cd06f41dd7945ac01cb1169f026c45401be95619d7945ac0bd0402f8026c454094e3a9a2d3945ac0e783aff9026c4540c9833ea2d3945ac0c3c771f1016c454071f95976d2945ac0588748f2016c45402317f77ad2945ac07524f2b8036c4540b2d1de85d2945ac0e663d23a056c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Nave x[-14,10.9] y[-5,7.1] axis y=1.05; narthex east; tower SE; transept W.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing.
    s.box(-14,10.9,-5,7.1,0,EAVE,"wall")                   # nave
    s.roof_gable(-14,10.9,-5,7.1,EAVE,12.4,axis="u",over=0.25,mat="roof",gable="wall")
    s.box(10.9,16.6,-1.6,5.6,0,8.6,"wall")                 # narthex
    s.roof_gable(10.9,16.6,-1.6,5.6,8.6,13.0,axis="u",over=0.25,mat="roof",gable="wall")
    s.box(10.5,16.5,5.6,11.1,0,5.8,"wall")                 # north shed wing
    s.roof_shed_v(10.5,16.5,5.6,11.1,7.0,5.8,over=0.2,mat="roof")
    s.box(10.9,16.7,-8.5,-1.6,0,17.2,"wall")               # bell tower
    s.pyramid(13.8,-5.05,3.1,3.65,17.2,20.6,mat="roof")    # tiled pyramidal cap
    s.box(-14,-6.4,-8.5,11.1,0,7.6,"wall")                 # transept
    s.roof_gable(-14,-6.4,-8.5,11.1,7.6,11.6,axis="v",over=0.25,mat="roof",gable="wall")
    s.box(-25.3,-14,-6.6,8.0,0,5.2,"wall")                 # west apse/mansard addition
    s.roof_hip(-25.3,-14,-6.6,8.0,5.2,7.4,2.2,over=0.2,mat="roof")
    s.box(-25.3,-5.5,8.0,13.5,0,4.8,"wall")                # NW lower merged block
    s.box(-25.3,-5.5,8.0,13.5,4.8,5.05,"roof")
    s.chimney(-15.2,-7.2,5,13.2,w=1.4,mat="wall")          # ell chimneys
    s.chimney(-15.2,9.2,5,13.2,w=1.4,mat="wall")
    if stage<2: return s
    # Stage 2 east front: entry, rose, wing windows, tower twins, belfry.
    E=((16.6,-1.6),(16.6,5.6))
    s.win(E,0.5,2.2,0.7,3.9,"arch",mat="trim")             # marble arched entry
    s.win(E,0.5,1.7,0.7,3.3,"door")
    s.win(E,0.5,2.6,5.4,8.4,"disc")                        # rose window
    s.steps(((18.2,0.2),(18.2,3.8)),0.5,w=3.0,top=0.7,n=4)
    s.win(((16.5,6.2),(16.5,10.6)),0.5,0.95,1.6,4.6,"arch")  # north wing window
    for y in (-7.2,-3.9):                                  # tower east twins
        s.win(((16.7,y-0.55),(16.7,y+0.55)),0.5,0.85,8.2,14.6,"arch")
    for x in (12.2,15.4):                                  # tower south twins + shorter
        s.win(((x-0.55,-8.5),(x+0.55,-8.5)),0.5,0.85,8.2,14.6,"arch")
        s.win(((x-0.55,-8.5),(x+0.55,-8.5)),0.5,0.85,3.2,6.8,"arch")
    s.win(((16.7,-6.1),(16.7,-4.0)),0.5,1.6,14.9,17.0,"arch")  # belfry E
    s.win(((12.7,-8.5),(14.9,-8.5)),0.5,1.6,14.9,17.0,"arch")  # belfry S
    s.win(((12.7,-1.6),(14.9,-1.6)),0.5,1.6,14.9,17.0,"arch")  # belfry N
    # Nave five arch windows south, five north (east of transept).
    for x in (-3.5,0.5,4.5,8.0):
        s.win(((x-0.6,-5),(x+0.6,-5)),0.5,1.0,2.4,6.6,"arch")
        s.win(((x-0.6,7.1),(x+0.6,7.1)),0.5,1.0,2.4,6.6,"arch")
    s.win(((-5.6,-5),(-4.4,-5)),0.5,1.0,2.4,6.6,"arch")
    # Transept gable ends: two arch + circular.
    for yy in (-8.5,11.1):
        for x in (-11.6,-8.8):
            s.win(((x-0.6,yy),(x+0.6,yy)),0.5,1.0,2.4,6.2,"arch")
        s.win(((-11.2,yy),(-9.2,yy)),0.5,1.7,7.4,9.4,"disc")
    s.win(((-7.2,-8.5),(-6.0,-8.5)),0.5,1.05,0.5,3.4,"arch",mat="trim")  # S transept entry
    # North wing three arch windows; west addition arch series; entries.
    for x in (11.8,13.8,15.6):
        s.win(((x-0.45,11.1),(x+0.45,11.1)),0.5,0.8,1.6,4.4,"arch")
    for y in (-4.5,-1.5,1.5,4.5):
        s.win(((-25.3,y-0.55),(-25.3,y+0.55)),0.5,0.95,1.4,4.2,"arch")
    s.win(((-20,8.0),(-18.8,8.0)),0.5,1.05,0.3,2.8,"arch",mat="trim")  # addition N entry approx
    s.win(((-14.6,-6.6),(-13.4,-6.6)),0.5,1.05,0.3,2.8,"arch",mat="trim")  # addition S entry
    if stage<3: return s
    # Stage 3: corbel/cornice bands, pilasters, belt course, crosses, base.
    s.band(-14,10.9,-5,7.1,7.35,EAVE,mat="trim",off=0.16)  # corbel table/cornice nave
    s.band(10.9,16.6,-1.6,5.6,7.95,8.6,mat="trim",off=0.16)
    s.band(-14,-6.4,-8.5,11.1,6.95,7.6,mat="trim",off=0.16)
    s.band(10.9,16.7,-8.5,-1.6,14.55,14.95,mat="trim",off=0.18)  # terra-cotta belt
    s.band(10.9,16.7,-8.5,-1.6,16.75,17.2,mat="trim",off=0.22)   # tower cornice
    s.band(-25.3,-14,-6.6,8.0,4.7,5.2,mat="trim",off=0.14)
    for y in (-1.9,5.9):                                   # facade pilasters
        s.box(16.35,16.85,y-0.35,y+0.35,0,8.6,"wall")
    for x in (-5.5,-1.5,2.5,6.2,9.8):                      # nave pilasters S/N
        s.box(x-0.32,x+0.32,-5.3,-4.95,0,EAVE,"wall")
        s.box(x-0.32,x+0.32,7.05,7.4,0,EAVE,"wall")
    s.prism([(-14,-5),(10.9,-5),(10.9,7.1),(-14,7.1)],0,0.65,mat="trim")  # concrete base
    s.box(16.6,17.5,0.0,4.0,0,0.65,"trim")                 # stepped entry wall base
    for (cx,cy,cz) in ((16.4,2.0,13.0),(13.8,-5.05,20.6),(-10.2,-8.3,11.6),(-10.2,10.9,11.6),(-24.8,0.7,7.4)):
        s.box(cx-0.07,cx+0.07,cy-0.07,cy+0.07,cz,cz+1.0,"trim")   # crosses
        s.box(cx-0.34,cx+0.34,cy-0.07,cy+0.07,cz+0.58,cz+0.72,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: nave eave 8.0 m ridge 12.4 m, narthex ridge 13.0 m, tower cornice 17.2 m cap/cross 21.0 m.")

# ---- Stage 5 fix round (judge 2.70 HELD). Material washout diagnosed:
# stage-3 wrote a near-white texture (texture_from_stage) with the red
# brick only in baseColorFactor; texture-only renderers showed pale
# taupe. Stage 5: brick texture itself is red/charcoal and factor is
# white, so texture*factor (glTF) and texture-only renders agree.
# Plus marble pedimented entry, corbel-table rhythm, belfry balconets,
# rose tracery, south wing bricked recess, true mansard west addition,
# invented NW block REMOVED (no Section 7 counterpart). Stages 1-3 kept.
import math as _math
from manual_lib import P as _P
def _quad(s,seg,t,w,h0,h1,mat,off=0.09):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def _corbels_x(s,x0,x1,y,h,side):   # arched corbel rhythm + dentils, S/N faces
    n=max(3,int((x1-x0)/0.85))
    for i in range(n):
        cx=x0+(x1-x0)*(i+0.5)/n
        s.box(cx-0.17,cx+0.17,y-0.2*side,y+0.05*side,h,h+0.42,"trim")
        s.box(cx-0.1,cx+0.1,y-0.24*side,y+0.02*side,h+0.5,h+0.72,"trim")
    s.box(x0,x1,y-0.26*side,y+0.04*side,h+0.72,h+0.92,"trim")  # dentilled cornice
def _corbels_y(s,y0,y1,x,h,side):   # E/W faces
    n=max(3,int((y1-y0)/0.85))
    for i in range(n):
        cy=y0+(y1-y0)*(i+0.5)/n
        s.box(x-0.05*side,x+0.2*side,cy-0.17,cy+0.17,h,h+0.42,"trim")
        s.box(x-0.02*side,x+0.24*side,cy-0.1,cy+0.1,h+0.5,h+0.72,"trim")
    s.box(x-0.04*side,x+0.26*side,y0,y1,h+0.72,h+0.92,"trim")
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.box(-14,10.9,-5,7.1,0,EAVE,"wall")                   # nave
    s.roof_gable(-14,10.9,-5,7.1,EAVE,12.4,axis="u",over=0.25,mat="roof",gable="wall")
    s.box(10.9,16.6,-1.6,5.6,0,8.6,"wall")                 # narthex
    s.roof_gable(10.9,16.6,-1.6,5.6,8.6,13.0,axis="u",over=0.25,mat="roof",gable="wall")
    s.box(10.5,16.5,5.6,11.1,0,5.8,"wall")                 # north shed wing
    s.roof_shed_v(10.5,16.5,5.6,11.1,7.0,5.8,over=0.2,mat="roof")
    s.box(12.5,16.6,-4.6,-1.6,0,5.0,"wall")                # south narthex wing
    s.roof_shed_v(12.5,16.6,-4.6,-1.6,5.0,6.1,over=0.15,mat="roof")
    s.box(10.9,16.7,-8.5,-1.6,0,17.2,"wall")               # bell tower
    s.pyramid(13.8,-5.05,2.55,2.95,17.2,20.9,mat="roof")   # narrower, raised cap
    s.box(-14,-6.4,-8.5,11.1,0,7.6,"wall")                 # transept
    s.roof_gable(-14,-6.4,-8.5,11.1,7.6,11.6,axis="v",over=0.25,mat="roof",gable="wall")
    s.box(-18.5,-14,-5,7.1,0,7.6,"wall")                   # apse block
    s.roof_gable(-18.5,-14,-5,7.1,7.6,11.8,axis="u",over=0.2,mat="roof",gable="wall")
    s.box(-25.3,-18.5,-4.2,6.2,0,4.6,"wall")               # 1-story mansard addition
    s.B.mansard_rect(-25.5,-18.3,-4.4,6.4,4.6,6.3,1.7,mat="roof")
    # NW invented block removed entirely (too-big merged footprint).
    s.chimney(-15.2,-7.2,5,13.2,w=1.15,mat="wall")         # brick ell chimneys
    s.chimney(-15.2,9.2,5,13.2,w=1.15,mat="wall")
    E=((16.6,-1.6),(16.6,5.6))
    # Marble pedimented entry: porch, columns, twin oak doors, relief.
    s.box(16.6,17.45,0.15,3.85,0,4.35,"trim")
    s.roof_shed_u(16.5,17.6,0.0,4.0,4.35,4.95,over=0.08,mat="roof")  # tiled pediment roof
    s.B.g.triangle("trim",_P(s.T(17.45,0.15),4.35),_P(s.T(17.45,3.85),4.35),_P(s.T(17.45,2.0),5.55))
    for yy in (0.45,3.55):
        s.column(17.32,yy,0.65,4.25,r=0.17,mat="trim")     # fluted columns (plain)
    eseg=((17.45,0.15),(17.45,3.85))
    _quad(s,eseg,0.5,2.5,0.55,4.05,"accent",0.05)          # arched recess shadow
    for t in (0.36,0.64):                                  # twin oak leaves
        _quad(s,eseg,t,0.92,0.6,3.15,"roof",0.09)
        _quad(s,eseg,t,0.6,2.25,2.95,"accent",0.12)        # one-light glazing
    s.win(eseg,0.5,1.9,3.2,4.15,"arch")                    # arched transom
    s.B.disc(s.T(17.45,0.15),s.T(17.45,3.85),0.5,0.95,4.72,"trim",0.1,ring=False,seg=18)
    s.B.disc(s.T(17.45,0.15),s.T(17.45,3.85),0.5,0.55,4.72,"accent",0.14,seg=14)  # relief
    s.steps(((18.35,0.3),(18.35,3.7)),0.5,w=3.0,top=0.65,n=4)
    for yy0,yy1 in ((-0.55,0.15),(3.85,4.55)):             # stepped marble-capped walls
        for i in range(3):
            s.box(16.6+i*0.55,17.15+i*0.55,yy0,yy1,0,1.25-i*0.32,"wall")
            s.box(16.55+i*0.55,17.2+i*0.55,yy0-0.05,yy1+0.05,1.25-i*0.32,1.4-i*0.32,"trim")
    for yy in (-1.15,5.15):                                # lamp fixtures
        s.box(16.6,16.95,yy-0.09,yy+0.09,3.1,3.28,"accent")
        s.cyl(16.85,yy,0.14,3.28,3.62,mat="trim",seg=8)
    # Rose window: ring + tracery spokes + hub.
    s.win(E,0.5,2.6,5.5,8.5,"disc")
    for k in range(8):
        a=_math.pi*k/4; dy,dz=_math.cos(a)*1.18,_math.sin(a)*1.18
        py,pz=-_math.sin(a)*0.045,_math.cos(a)*0.045
        s.B.poly(s.T(*E[0]),s.T(*E[1]),0.5,1.0,
                 [(-dy-py,7.0-dz-pz),(dy-py,7.0+dz-pz),(dy+py,7.0+dz+pz),(-dy+py,7.0-dz+pz)],"trim",0.13)
    s.B.disc(s.T(*E[0]),s.T(*E[1]),0.5,0.62,7.0,"trim",0.15,seg=14)
    s.B.disc(s.T(*E[0]),s.T(*E[1]),0.5,0.34,7.0,"accent",0.18,seg=12)
    # Wing windows: north elongated; south bricked-in twin recess.
    s.win(((16.5,6.2),(16.5,10.6)),0.5,0.95,1.6,4.6,"arch")
    sw=((16.6,-4.6),(16.6,-1.6))
    _quad(s,sw,0.5,1.7,1.3,4.5,"trim",0.05)
    _quad(s,sw,0.5,1.45,1.45,4.35,"wall",0.08)             # bricked recess
    for t in (0.36,0.64):
        s.win(sw,t,0.5,1.9,3.9,"arch")
    # Tower twins shortened to eave->belfry span, recessed panels, pilasters.
    for y in (-7.2,-3.9):
        _quad(s,((16.7,y-0.75),(16.7,y+0.75)),0.5,1.25,8.3,14.1,"trim",0.04)
        s.win(((16.7,y-0.55),(16.7,y+0.55)),0.5,0.85,8.6,13.8,"arch")
    for x in (12.2,15.4):
        _quad(s,((x-0.75,-8.5),(x+0.75,-8.5)),0.5,1.25,8.3,14.1,"trim",0.04)
        s.win(((x-0.55,-8.5),(x+0.55,-8.5)),0.5,0.85,8.6,13.8,"arch")
        s.win(((x-0.55,-8.5),(x+0.55,-8.5)),0.5,0.85,3.2,6.6,"arch")
    for (px,py) in ((11.15,-8.25),(16.45,-8.25),(16.45,-1.85),(11.15,-1.85)):
        s.box(px-0.34,px+0.34,py-0.34,py+0.34,0,14.6,"wall")   # corner pilasters
        s.box(px-0.42,px+0.42,py-0.42,py+0.42,14.6,14.95,"trim")
    # Open belfry arches + iron balconets, all four sides.
    def belfry(seg):
        s.win(seg,0.5,1.7,14.95,17.0,"arch")
        for hh in (15.18,15.5):
            _quad(s,seg,0.5,1.55,hh-0.035,hh+0.035,"trim",0.16)
        L=_math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for du in (-0.6,-0.3,0.0,0.3,0.6):
            _quad(s,seg,0.5+du/L,0.05,14.98,15.52,"trim",0.16)
    belfry(((16.7,-6.15),(16.7,-3.95))); belfry(((12.65,-8.5),(14.95,-8.5)))
    belfry(((12.65,-1.6),(14.95,-1.6)));  belfry(((10.9,-6.15),(10.9,-3.95)))
    s.band(10.9,16.7,-8.5,-1.6,14.55,14.95,mat="roof",off=0.18)   # terra-cotta belt
    _corbels_x(s,10.9,16.7,-8.5,16.28,1); _corbels_y(s,-8.5,-1.6,16.7,16.28,1)
    # Nave windows in recessed panels between legible pilasters.
    for x in (-5.0,-1.5,2.0,5.5,8.8):
        for yy,side in ((-5,1),(7.1,-1)):
            _quad(s,((x-0.8,yy),(x+0.8,yy)),0.5,1.35,2.1,6.95,"trim",0.04)
            s.win(((x-0.6,yy),(x+0.6,yy)),0.5,1.0,2.4,6.6,"arch")
    for x in (-6.7,-3.25,0.25,3.75,7.15,10.3):
        s.box(x-0.34,x+0.34,-5.36,-4.94,0,7.1,"wall"); s.box(x-0.42,x+0.42,-5.4,-4.9,7.1,7.38,"trim")
        s.box(x-0.34,x+0.34,7.04,7.46,0,7.1,"wall");  s.box(x-0.42,x+0.42,7.0,7.5,7.1,7.38,"trim")
    _corbels_x(s,-14,10.9,-5,7.08,1); _corbels_x(s,-14,10.9,7.1,7.08,-1)
    _corbels_y(s,-1.6,5.6,16.6,7.68,1)                     # narthex front
    for y in (-1.9,5.9):                                   # facade pilasters
        s.box(16.3,16.9,y-0.38,y+0.38,0,7.68,"wall")
        s.box(16.24,16.96,y-0.46,y+0.46,7.68,7.98,"trim")
    for yy in (-8.5,11.1):                                 # transept gable ends
        for x in (-11.6,-8.8):
            _quad(s,((x-0.8,yy),(x+0.8,yy)),0.5,1.35,2.1,6.55,"trim",0.04)
            s.win(((x-0.6,yy),(x+0.6,yy)),0.5,1.0,2.4,6.2,"arch")
        s.win(((-11.2,yy),(-9.2,yy)),0.5,1.7,7.4,9.4,"disc")
        _corbels_x(s,-14,-6.4,yy,6.68,1 if yy<0 else -1)
    s.win(((-7.2,-8.5),(-6.0,-8.5)),0.5,1.05,0.5,3.4,"arch",mat="trim")
    for x in (11.8,13.8,15.6):                             # NE wing three arches
        s.win(((x-0.45,11.1),(x+0.45,11.1)),0.5,0.8,1.6,4.4,"arch")
    _corbels_x(s,10.5,16.5,11.1,4.88,-1)
    for y in (-2.8,-0.2,2.4,5.0):                          # mansard addition arches
        s.win(((-25.3,y-0.55),(-25.3,y+0.55)),0.5,0.95,1.3,3.9,"arch")
    _corbels_y(s,-4.2,6.2,-25.3,3.68,-1)
    _quad(s,((-18.5,-1.2),(-18.5,3.4)),0.5,2.6,1.2,6.6,"trim",0.04)  # apse recess
    _quad(s,((-18.5,-1.2),(-18.5,3.4)),0.5,2.3,1.45,6.35,"wall",0.08)
    s.B.poly(s.T(-18.5,-1.2),s.T(-18.5,3.4),0.5,1.7,[(0,6.1),(.5,4.6),(0,3.1),(-.5,4.6)],"trim",0.12)  # triangular brick pattern
    s.win(((-20.6,6.2),(-19.4,6.2)),0.5,1.05,0.3,2.8,"arch",mat="trim")
    s.win(((-14.6,-4.2),(-13.4,-4.2)),0.5,1.05,0.3,2.8,"arch",mat="trim")
    s.prism([(-14,-5),(10.9,-5),(10.9,7.1),(-14,7.1)],0,0.65,mat="trim")
    for (cx,cy,cz) in ((16.4,2.0,13.0),(13.8,-5.05,20.9),(-10.2,-8.3,11.6),(-10.2,10.9,11.6),(-18.3,1.05,11.8)):
        s.box(cx-0.07,cx+0.07,cy-0.07,cy+0.07,cz,cz+1.0,"trim")
        s.box(cx-0.34,cx+0.34,cy-0.07,cy+0.07,cz+0.58,cz+0.72,"trim")
    return s
SPEC5=ModelSpec(REF,NAME,GERS,[0.46,0.215,0.15,1],[0.25,0.19,0.17,1],[0.13,0.18,0.28,1],TEXTURE,EAVE,21.9,
 "Stage-5 fix: red/charcoal brick texture with white factor (washout fixed), marble entry, corbels/balconets/rose tracery, NW block removed; footprint too-big.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build5().B.g,HERE,"candidate",stage=5,
        wall_color_from_stage=5,wall_color=[1,1,1,1],
        extras={"held":True,"heldReason":"stage-5 fix of judge 2.70 HELD; NW block removed, footprint too-big merged polygon; pending re-judge","footprintProblem":"too-big"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

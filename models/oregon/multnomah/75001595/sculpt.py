# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7aa36adb-07b3-466d-a48e-c8b07ec51583','version':3,
  'outline':[[-122.6759715,45.5285567],[-122.6760601,45.5286281],[-122.6760422,45.5286398],[-122.6763658,45.5289024],[-122.6763244,45.5289259],[-122.6762962,45.5289419],[-122.6765301,45.5291362],[-122.6764957,45.5291559],[-122.6764566,45.5291782],[-122.6764405,45.5291874],[-122.6763971,45.5292122],[-122.6763695,45.529228],[-122.6763279,45.5292518],[-122.6763098,45.5292621],[-122.6762902,45.5292733],[-122.6763689,45.5293368],[-122.6764437,45.5293994],[-122.6764612,45.5293895],[-122.6764796,45.529379],[-122.6765212,45.5293554],[-122.6765485,45.5293398],[-122.676592,45.5293151],[-122.6766084,45.5293058],[-122.6766489,45.5292827],[-122.6766822,45.5292638],[-122.6769775,45.5295091],[-122.6771578,45.5294044],[-122.6772161,45.5294576],[-122.6772444,45.5294428],[-122.6773873,45.5295664],[-122.677562,45.5294634],[-122.6774223,45.5293455],[-122.677488,45.5293067],[-122.6774687,45.5292857],[-122.6774889,45.5292748],[-122.6772449,45.5290795],[-122.6771631,45.5290234],[-122.6771535,45.5290153],[-122.6771442,45.5290075],[-122.6771163,45.5289954],[-122.6771104,45.5289805],[-122.6771058,45.5289492],[-122.6770845,45.5289214],[-122.6770496,45.5289015],[-122.6770064,45.5288925],[-122.6769617,45.5288957],[-122.676922,45.5289107],[-122.6768936,45.5288866],[-122.6768677,45.5289015],[-122.6768543,45.5289093],[-122.6768402,45.5289175],[-122.6767938,45.5289444],[-122.6767802,45.5289523],[-122.6767661,45.5289604],[-122.6766372,45.5288509],[-122.6765727,45.528888],[-122.6764895,45.5288178],[-122.6764729,45.5288038],[-122.6765326,45.5287691],[-122.6765188,45.5287574],[-122.6764373,45.5286881],[-122.6764256,45.5286949],[-122.6763554,45.5286335],[-122.6763375,45.5286181],[-122.6763485,45.5286109],[-122.6763572,45.528602],[-122.6763627,45.5285922],[-122.6763649,45.5285816],[-122.6763638,45.5285712],[-122.6763593,45.5285609],[-122.6763518,45.5285517],[-122.6763414,45.5285438],[-122.6763287,45.5285378],[-122.6763146,45.528534],[-122.6762998,45.5285324],[-122.6762845,45.5285332],[-122.67627,45.5285364],[-122.6762568,45.5285417],[-122.6761654,45.5284601],[-122.6761263,45.5284822],[-122.6761173,45.5284742],[-122.6759715,45.5285567]]},
]
footprints.use(FOOTPRINTS, name='Union Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="75001595"; AZ=55
# Text: 1892-94 modified Romanesque/Queen Anne, asymmetrical hip-roofed blocks
# 1-3 storeys along diagonal longitudinal axis, 3 perpendicular wings, largest
# apsidal waiting-room wing, 496ft long 65-135ft wide, clock tower 150ft,
# red brick, stuccoed aggregate panels, string courses/quoins, red terra-cotta
# Roman tile roof, two tall chimneys, cast-iron porch columns.
# Photos: long low red-brick hip roofs w/ dormers, tall square clock tower with
# pyramidal cap + UNION STATION sign stage, tall brick chimney, apse wing.
b=B(REF, wall=(0.62,0.36,0.26), roof=(0.40,0.21,0.15), trim=(0.78,0.70,0.60), accent=(0.35,0.22,0.18))
b.colors["brick"]=(0.52,0.28,0.20)
b.walls(8.6,mat="wall")
band(b,3.6,3.95,"trim",0.10); band(b,7.9,8.6,"trim",0.14)
# hip roof over footprint along NW-SE diagonal axis
ax=[0.72,-0.69]; n=math.hypot(*ax); ax=[ax[0]/n,ax[1]/n]
b.gable_roof(8.6,12.5,mat="roof",axis=ax,hip=True)
# arched openings on long edges
for idx in (2,5,24,34,53,80):
    a,c=b.edges()[idx]; L=math.hypot(c[0]-a[0],c[1]-a[1])
    panels(b,idx,max(3,int(L//6)),0.5,3.4,w=1.5,arch=True)
    panels(b,idx,max(3,int(L//6)),4.6,7.4,w=1.3,arch=True)
# dormers along SE roof slope approx
for k in range(6):
    x=-38+k*13; y=30-k*12.5
    b.box("wall",x,y,9.4,11.4,2.4,1.9,yaw=-0.77)
    b.box("glass",x+0.8,y-0.8,9.9,11.0,1.1,0.14,yaw=-0.77)
    cone(b,x,y,1.8,11.4,12.4,mat="roof",n=4,phase=0.0)
# apsidal waiting wing: half-round end at SE curved footprint pts ~(25,-42)
prism(b,25,-42,5.6,0,8.6,mat="wall",n=14)
cone(b,25,-42,6.1,8.6,11.6,mat="roof",n=14)
for ang in (-0.6,0,0.6):
    b.box("glass",25+5.7*math.sin(ang+0.8),-42-5.7*math.cos(ang+0.8),1.0,5.5,1.4,0.14,yaw=ang)
# clock tower near apse/front, 150ft=45.7m total
tx,ty=-4,-4
# INDEP REVIEW FIX: render2 sign stage was an oversize dark box + 10m pyramid;
# photos show slim shaft, small UNION STATION sign stage, clock below it,
# shallow pyramidal cap + finial to 150ft.
b.box("wall",tx,ty,0,34.0,7.0,7.0,yaw=-0.77)
for h in (10,20,28.5,33.2):
    b.box("trim",tx,ty,h,h+0.7,7.5,7.5,yaw=-0.77)
for h in (6,14,22):
    b.box("glass",tx+2.55,ty-2.55,h,h+3.2,1.2,0.16,yaw=-0.77)
    b.box("glass",tx-2.55,ty-2.55,h,h+3.2,0.16,1.2,yaw=-0.77)
b.box("accent",tx,ty,34.0,37.2,7.6,7.6,yaw=-0.77)       # sign stage
for dx,dy,sx,sy in [(2.75,-2.75,2.6,0.18),(-2.75,2.75,2.6,0.18),(2.75,2.75,0.18,2.6),(-2.75,-2.75,0.18,2.6)]:
    b.box("trim",tx+dx,ty+dy,34.7,36.6,sx,sy,yaw=-0.77)  # clock/sign faces
cone(b,tx,ty,5.6,37.2,43.6,mat="roof",n=4,phase=-0.77+math.pi/4)
b.box("accent",tx,ty,43.4,45.7,0.35,0.35)               # finial to 150ft
# two tall chimneys (text/photos)
for x,y in [(-42,44),(26,-30)]:
    b.box("brick",x,y,8.0,23.0,2.6,2.6,yaw=-0.77)
    b.box("trim",x,y,22.2,23.0,3.1,3.1,yaw=-0.77)
# porch canopy along front long edge 34
b.porch(34,width_frac=0.75,h=4.0,depth=3.2)
finish(b,8.6,45.7,
 ["Text: hip-roofed asymmetrical 1-3st blocks diagonal axis, apsidal waiting wing, 496ft, tower 150ft, red brick+stucco panels, red terra-cotta Roman tile, two tall chimneys, cast-iron porch",
  "Photos viewed: long hip roofs/dormers, square clock tower pyramidal cap sign stage, tall chimney, apse"],
 ["Footprint is whole station complex incl sheds/platform edges; uniform 8.6m walls + single hip roof simplify varying 1-3st blocks; tower sited at front/apse end from photos, exact footprint bay not separable in polygon",
  "Overture heightM12.5 = main roof approx; tower 45.7 from text 150ft"],
 az=AZ,height_note="Tower 150ft text=45.7m; main eave8.6 ridge12.5 vs Overture12.5")

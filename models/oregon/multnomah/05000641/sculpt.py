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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'76dcd35b-5e25-4be3-8ff8-8edeeeeeebb5','version':2,
  'outline':[[-122.666014,45.515743],[-122.6665463,45.5157452],[-122.6665473,45.51563],[-122.666175,45.5156284],[-122.6661759,45.515523],[-122.6663021,45.5155236],[-122.6663031,45.515408],[-122.6661762,45.5154075],[-122.6661767,45.5153435],[-122.6662287,45.5153438],[-122.6662291,45.5153082],[-122.6665489,45.5153096],[-122.66655,45.5151897],[-122.6660188,45.5151875],[-122.666014,45.515743]]},
]
footprints.use(FOOTPRINTS, name='Auto Freight Transport Building of Oregon and Washington')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="05000641"; AZ=215
# Evidence: 4-story reinforced-concrete Commercial Style, U footprint 200x134ft,
# courtyard cut into west side; flat roof low parapet raised at corner bays,
# 1-story decorative penthouse centred east elevation w/ false-buttress walls,
# 12-light window, iron balcony, oval cartouches; continuous 1st-floor loading
# bays (roll-up doors), upper large steel industrial windows (44 lights);
# 5-story elevator tower centre of courtyard (now clock) w/ 1-story glass
# pavilion in front; stair tower SE corner of U, 2-story 1-bay projecting
# office block NE corner. Photos: dark concrete, pale industrial sash grids,
# darker corner bays, courtyard tower+clock, loading doors.
# NOTE contributing service station across Water Ave is NOT in this footprint.
b=B(REF, wall=(0.46,0.44,0.42), roof=(0.30,0.29,0.28), trim=(0.62,0.60,0.57), accent=(0.32,0.31,0.30))
b.colors["glass"]=(0.55,0.65,0.70)
t=T(b,b.cx,b.cy,0)  # x -20.7..21.2 (E), y -28.9..32.7 (N); courtyard opens west, spine x=8.5
b.walls(15.0)                                  # footprint-rooted U block, 4 stories
band(b,14.55,15.35,"trim",0.18)                # raised parapet
# roof slabs over U wings+spine (centroid fan fails on U plan)
t.slab(0,26.2,42.5,13.2,15.12,"roof"); t.slab(0,-22.2,42.5,13.6,15.12,"roof"); t.slab(14.8,2,13.0,35.5,15.12,"roof")
for h in (4.3,7.9,11.5): band(b,h,h+0.28,"accent",0.07)  # floor bands
# raised corner bays (darker, parapet raised - text/photo)
for cx,cy in [(19.6,31.1),(-19.1,31.1),(19.6,-27.3),(-19.1,-27.3)]:
    t.box(cx,cy,0,15.7,3.2,3.2,"accent")
# upper industrial windows: 3 floors on every substantial edge
for idx,(a,c) in enumerate(b.edges()):
    L=math.hypot(c[0]-a[0],c[1]-a[1])
    if L<7: continue
    cnt=max(2,int(L//4.4))
    for h0 in (5.0,8.6,12.2):
        panels(b,idx,cnt,h0,h0+2.55,w=3.0)
# independent review: steel sash mullion grid (photo 44-light windows, not blank panels)
for idx,(a,c) in enumerate(b.edges()):
    L=math.hypot(c[0]-a[0],c[1]-a[1])
    if L<7: continue
    n,_=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0]); cnt=max(2,int(L//4.4))
    for k in range(cnt):
        tt=(k+1)/(cnt+1); x=a[0]+(c[0]-a[0])*tt+n[0]*0.20; y=a[1]+(c[1]-a[1])*tt+n[1]*0.20
        for h0 in (5.0,8.6,12.2):
            for dx in (-1.0,0.0,1.0):
                b.box("accent",x+dx*math.cos(yaw),y+dx*math.sin(yaw),h0,h0+2.55,0.09,0.09,yaw=yaw)
            for dh in (0.85,1.7):
                b.box("accent",x,y,h0+dh,h0+dh+0.09,3.0,0.09,yaw=yaw)
# ground loading bays: exterior + courtyard edges
for idx in (0,1,2,6,10,11,12,13):
    a,c=b.edges()[idx]; L=math.hypot(c[0]-a[0],c[1]-a[1])
    panels(b,idx,max(2,int(L//4.6)),0.15,3.7,w=3.1,mat="accent")
# east penthouse centred (y~2) + false buttress walls + window/balcony/cartouches
t.box(19.8,1.9,15.0,18.3,3.2,7.5,"wall"); t.box(19.8,1.9,18.3,18.6,3.7,8.1,"trim")
for dy in (-5.6,5.6): t.box(19.8,1.9+dy,15.0,17.2,2.6,0.55,"accent")
t.panel(21.45,1.9,1,0,15.7,17.9,1.5,"glass")
t.box(21.85,1.9,15.35,15.55,0.8,2.6,"accent")  # iron balcony slab
for dy in (-2.7,2.7): H.prism(b,*t.pt(21.5,1.9+dy),0.55,16.2,17.3,mat="trim",n=10)
# 5-story elevator tower in courtyard centre + clock + glass pavilion (west)
t.box(4.5,1.8,0,18.9,8.0,9.5,"accent"); t.box(4.5,1.8,18.9,19.25,8.6,10.1,"trim")
t.panel(0.45,1.8,-1,0,5.2,17.6,1.6,"glass")    # tower window strip
# clock disc on west face (octagon fan in YZ plane)
cx,cy=t.pt(0.35,1.8); cen=[cx,17.6,-cy]
for i in range(8):
    a1,a2=2*math.pi*i/8,2*math.pi*(i+1)/8
    b.tri("trim",cen,[cx,17.6+1.15*math.sin(a1),-(cy+1.15*math.cos(a1))],[cx,17.6+1.15*math.sin(a2),-(cy+1.15*math.cos(a2))])
t.box(-2.6,1.8,0,3.7,5.6,9.0,"accent"); t.slab(-2.6,1.8,6.2,9.6,3.95,"roof")
for dy in (-2.8,0,2.8): t.panel(-5.45,1.8+dy,-1,0,0.4,3.3,2.3,"glass")  # glass pavilion front
# stair tower SE corner of U + NE 2-story projecting office block (overlays)
t.box(8.6,-13.2,0,16.1,3.4,4.6,"accent")
for h in (3,6.5,10,13.5): t.panel(6.85,-13.2,-1,0,h,h+1.3,0.75,"glass")
t.box(-20.9,23.8,0,8.2,2.2,7.0,"wall")
for h in (1.2,5.0): t.panel(-22.05,23.8,-1,0,h,h+2.4,2.6,"glass")
# courtyard loading docks projecting (raised sidewalks)
for cy in (13.5,-9.5): t.box(6.9,cy,0,1.05,3.2,11.0,"stone")
finish(b,15.0,19.25,
 ["Text: 4-story reinforced-concrete U-plan 200x134ft, courtyard west; flat roof low parapet raised at corners; east 1-story penthouse w/ false buttresses, 12-light window, iron balcony, oval cartouches; continuous loading bays 1st floor; large steel industrial windows upper floors; 5-story courtyard elevator tower (clock) + 1-story glass pavilion; SE-U stair tower; NE 2-story projecting office block",
  "Photos viewed: dark concrete, pale industrial sash grids 3 upper floors, darker corner bays, courtyard tower+clock+pavilion, roll-up loading doors",
  "Contributing service station across Water Ave is a separate building not in this GERS footprint - not modelled here"],
 ["Window light subdivisions simplified to large industrial panels; concrete colour from B&W photos (dark); pavilion/tower exact plan from footprint bump in courtyard spine"],
 az=AZ,height_note="Overture heightM 6.23 contradicts 4 stories in text/photos - overridden; eave 15.0 (4x~3.7m), elevator tower 19.25 (5 stories)")

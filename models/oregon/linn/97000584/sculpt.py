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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'0cffc622-f781-4bce-b244-2b718095332c','version':2,
  'outline':[[-122.91021,44.539031],[-122.910203,44.538631],[-122.910062,44.538633],[-122.910069,44.539032],[-122.91021,44.539031]]},
]
footprints.use(FOOTPRINTS, name='Lebanon Southern Pacific Railroad Depot')
from _oregon_helpers import T
from _oregon_finish import finish
REF="97000584"; AZ=-65
# Evidence: Text Sec.7 read + Photos viewed (NW/NE, N, E, S, W elevations).
# 1908 SP Plan 23 combination depot, 25x135 ft, 1 story wood frame, rectangular,
# Colonial yellow drop siding, light-brown trim, dark reddish-brown vertical
# skirt on east freight side, standing-seam metal gable roof with pent roofs
# on N/S ends, wide bracketed eaves, rectangular 5-window bay on west (track)
# side, 7 freight doors (3E/1S/3W), 3 pedestrian doors, 13 tall 6/6 windows,
# short brick chimney at roof centre. Footprint 11.7x44.3m vs walls 7.6x41.1m:
# footprint evidently includes wide eaves/platform, so walls are inset to the
# text dimensions and the roof spans to near the footprint edge.
# Independent review render3: main eave overhang was pent-width (1.75m) so pent
# roofs read as detached wings (photos #3/#5: pent wider than main eave, gable
# above it); roof moss-green per SHPO uniform scheme; platform ends at middle
# west freight door per Text Sec.7 current condition, not near the bay.
b=B(REF, wall=(0.85,0.72,0.42), roof=(0.36,0.42,0.33), trim=(0.62,0.48,0.34),
    accent=(0.40,0.22,0.16))
b.colors.update({"skirt":(0.42,0.20,0.15),"freight":(0.58,0.44,0.25),
                 "brick":(0.55,0.30,0.22),"timber":(0.45,0.34,0.22)})
# u=north, v=west; centre of footprint
t=T(b,1.15,-4.45,90)
SU,SV=41.1,7.6; EAVE,RIDGE=3.9,6.35
# segmented walls/roof: single 41m quads break the painter-sort render;
# open quads (no box top caps poking through the roof)
def seg_walls(su,sv,h0,h1,mat,n=12):
    for k in range(n):
        u0,u1=-su/2+k*su/n,-su/2+(k+1)*su/n
        for sgn in (1,-1):
            b.quad(mat,t.P(u0,sgn*sv/2,h0),t.P(u1,sgn*sv/2,h0),t.P(u1,sgn*sv/2,h1),t.P(u0,sgn*sv/2,h1))
    for sgn in (1,-1):
        b.quad(mat,t.P(sgn*su/2,-sv/2,h0),t.P(sgn*su/2,sv/2,h0),t.P(sgn*su/2,sv/2,h1),t.P(sgn*su/2,-sv/2,h1))
seg_walls(SU,SV,0,0.55,"skirt")
seg_walls(SU,SV,0.5,EAVE,"wall")
# east (-v) dark vertical skirt over freight (south) portion, per text
t.box( -10.5,-SV/2-0.04,0.1,1.15,20.0,0.10,"skirt")
seg_walls(SU+0.15,SV+0.15,EAVE-0.28,EAVE,"trim")   # frieze
# segmented gable roof, ridge along u, eaves to footprint width
for k in range(12):
    u0=-SU/2-0.95+k*(SU+1.9)/12; u1=-SU/2-0.95+(k+1)*(SU+1.9)/12
    for sgn in (1,-1):
        b.quad("roof",t.P(u0,sgn*(SV/2+0.95),EAVE),t.P(u1,sgn*(SV/2+0.95),EAVE),
               t.P(u1,0,RIDGE),t.P(u0,0,RIDGE))
for sgn in (1,-1):  # gable infill at wall ends
    b.tri("wall",t.P(sgn*SU/2,-SV/2,EAVE),t.P(sgn*SU/2,SV/2,EAVE),t.P(sgn*SU/2,0,RIDGE))
# pent roofs at N/S ends: shallow slabs sloping down beyond the gables
for sgn in (1,-1):
    u0,u1=sgn*(SU/2-0.2),sgn*(SU/2+1.55)
    b.quad("roof",t.P(u0,-SV/2-1.55,EAVE+0.28),t.P(u0,SV/2+1.55,EAVE+0.28),
           t.P(u1,SV/2+1.55,EAVE-0.28),t.P(u1,-SV/2-1.55,EAVE-0.28))
    t.box(sgn*(SU/2+1.55),0,EAVE-0.48,EAVE-0.25,0.12,SV+3.1,"trim")  # fascia
# eave brackets, regularly spaced both long sides (text/photos)
for k in range(11):
    u=-SU/2+2.0+k*3.7
    for sgn in (1,-1):
        t.box(u,sgn*(SV/2+0.38),EAVE-0.80,EAVE-0.05,0.12,0.80,"trim")
# west/track face (+v): bay window near north end, main door, 3 freight doors S
t.box(13.5,SV/2+0.45,0.45,3.35,4.6,0.95,"wall")          # rectangular bay
t.box(13.5,SV/2+0.55,3.35,3.55,5.0,1.25,"roof")
for du in (-1.5,0,1.5):
    t.panel(13.5+du,SV/2+0.93,0,1,1.05,2.95,w=1.05)
t.panel(13.5-2.32,SV/2+0.45,-1,0,1.05,2.95,w=0.75)
t.panel(13.5+2.32,SV/2+0.45,1,0,1.05,2.95,w=0.75)
t.panel(17.8,SV/2,0,1,0.05,2.75,w=1.05,mat="door")       # main entrance W
t.panel(8.6,SV/2,0,1,1.0,2.95,w=1.1)                     # waiting/office window
for u in (-3.5,-10.5,-17.0):                             # 3 W freight doors
    t.panel(u,SV/2,0,1,0.45,3.05,w=2.3,mat="freight")
    t.panel(u,SV/2,0,1,3.12,3.55,w=2.3)                  # 7-light transom
# east/road face (-v): 2 pedestrian doors + tall windows N, 3 freight doors S
t.panel(17.8,-SV/2,0,-1,0.05,2.75,w=1.05,mat="door")
t.panel(14.6,-SV/2,0,-1,0.05,2.75,w=1.05,mat="door")
t.panel(11.2,-SV/2,0,-1,1.0,2.95,w=1.1)
t.panel(7.8,-SV/2,0,-1,1.0,2.95,w=1.1)
t.panel(18.9,-SV/2,0,-1,2.2,2.95,w=0.7)                  # small bath window
t.panel(4.2,-SV/2,0,-1,2.75,3.45,w=0.8)                  # records-room window
for u in (-3.5,-10.5,-17.0):
    t.panel(u,-SV/2,0,-1,0.45,3.05,w=2.3,mat="freight")
# north end: 2 tall windows; south end: freight door + gable window
t.row("+u",0,0,SU,SV,2,1.0,2.95,w=1.1)
t.panel(-SU/2,0,-1,0,0.45,3.05,w=1.9,mat="freight")
t.panel(-SU/2,0,-1,0,4.55,5.15,w=1.1)
# short brick chimney near roof centre (text; upper courses missing in 1997)
p=t.pt(2.0,0); b.box("brick",p[0],p[1],RIDGE-0.7,RIDGE+0.85,0.65,0.65)
# timber loading platform along west freight side + south ramp (text/photos)
t.box(-15.2,SV/2+1.05,0.0,0.85,11.6,1.25,"timber")  # ends at middle W freight door
t.box(-SU/2-0.9,0.6,0.0,0.8,1.8,4.6,"timber")
finish(b,EAVE,RIDGE+0.85,
 ["Text Sec.7: 1908 SP Plan 23 combination depot 25x135ft, 1-story wood frame, Colonial yellow drop siding/light-brown trim, dark reddish east skirt, standing-seam metal gable roof + N/S pent roofs, wide bracketed eaves, 5-window west bay, 7 freight doors (3E/1S/3W), 3 pedestrian doors, tall 6/6 windows, short brick chimney, timber loading ramp/platform",
  "Photos viewed: long low depot along tracks, pent-roofed gable ends, wide eaves, freight doors on south half, bay on track side"],
 ["Footprint 11.7x44.3m is wider/longer than 7.6x41.1m walls in text: treated as eaves/platform extent, walls inset to text dims, roof spans footprint; exact bay/freight-door spacing from text counts + photos, not measured",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 3.9m from photos/1-story text (Overture heightM 3.98); ridge 6.35m from gable pitch in end-elevation photos; chimney top 7.2m")

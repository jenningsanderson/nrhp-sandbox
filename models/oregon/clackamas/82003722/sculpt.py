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
from _oregon_builder import B, record
from _oregon_helpers import T
from _oregon_tranche1_helpers import cone
from _oregon_finish import finish
REF="82003722"; AZ=35
# Evidence: Text Item 7 read + Photos viewed (1918?, early-1930s, 1981 front/
# east, 1981 rear/south addition). Rural Gothic wood-frame church 1892-94,
# main volume 26x40ft shiplap, steep gable, 4 triangular-arch windows/side
# (enlarged 1965 coloured glass), square louvered belfry with 4 gables +
# patterned-shingle spire + cross at north gable, 1965 25x17ft board-and-batten
# narthex north (5 slit windows, canopied side entrance, same roof pitch,
# lower), 1929 south altar/sacristy addition (blind sides, 2 end windows,
# brick end chimney east of centre, lower same-pitch gable), concrete foundation.
# FOOTPRINT WRONG: queue polygon 661m2 is an L merging the church's north lobe
# (12.7x24m) with a large east-west south block (parsonage/other buildings in
# photos/text). Church modelled only, at text dimensions, centred in the north
# lobe, oriented north; HELD for rematch.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.30,0.28,0.27), trim=(0.96,0.95,0.92),
    accent=(0.35,0.30,0.26))
b.colors.update({"batten":(0.88,0.86,0.80),"brick":(0.50,0.34,0.28),
                 "conc":(0.62,0.62,0.60),"glass":(0.30,0.38,0.42)})
# u=north, v=west; origin at centre of church in north lobe of footprint
t=T(b,4.45,9.3,90)
W=7.9
# segments along u: south addition [-10.9,-6.4], main [-6.4,5.8], narthex [5.8,11.0]
def volume(cu,su,sv,eave,ridge,mat="wall"):
    t.walls(cu,0,su,sv,0.7,mat="conc")
    t.walls(cu,0,su,sv,eave,0.65,mat=mat)
    for k in range(6):  # segmented roof quads (painter-sort render)
        u0,u1=cu-su/2-0.12+k*(su+0.24)/6,cu-su/2-0.12+(k+1)*(su+0.24)/6  # small gable overhang; junction flaps removed
        for sgn in (1,-1):
            b.quad("roof",t.P(u0,sgn*(sv/2+0.35),eave),t.P(u1,sgn*(sv/2+0.35),eave),
                   t.P(u1,0,ridge),t.P(u0,0,ridge))
    for sgn in (1,-1):
        b.tri(mat,t.P(cu+sgn*su/2,-sv/2,eave),t.P(cu+sgn*su/2,sv/2,eave),t.P(cu+sgn*su/2,0,ridge))
# Independent review render3: additions were near main-roof height (photos
# #3/#4 show narthex/south eaves+ridges well below main); side windows read
# rectangular, not triangular-arch; cross floated above spire in render2.
volume(-8.65,4.5,W,3.1,6.0)                    # 1929 south addition
volume(-0.3,12.2,W,4.3,7.7)                    # 1892-94 main volume
volume(8.4,5.2,7.6,2.85,5.9,mat="batten")     # 1965 narthex
# main side windows: 4 tall triangular-arch each side (text/photos)
for sgn in (1,-1):
    for u in (-4.6,-1.9,0.8,3.5):
        t.panel(u,sgn*W/2,0,sgn,1.05,3.0,w=0.85)
        b.tri("trim",t.P(u-0.55,sgn*(W/2+0.06),3.0),t.P(u+0.55,sgn*(W/2+0.06),3.0),t.P(u,sgn*(W/2+0.06),3.62))
        b.tri("glass",t.P(u-0.43,sgn*(W/2+0.10),3.02),t.P(u+0.43,sgn*(W/2+0.10),3.02),t.P(u,sgn*(W/2+0.10),3.52))
# south addition: blind sides, 2 straight windows in south end wall
t.row("-u",-8.65,0,4.5,W,2,1.3,2.9,w=0.9)
# narthex: 5 slit windows across north face, canopied side entrance (east=-v)
for v in (-2.6,-1.3,0,1.3,2.6):
    t.panel(11.0,v,1,0,1.3,2.55,w=0.42)
t.panel(9.6,-3.8,0,-1,0.05,2.3,w=1.1,mat="door")
t.box(9.6,-4.35,2.38,2.55,2.0,1.15,"accent")   # metal canopy
t.panel(7.2,-3.8,0,-1,1.25,2.45,w=0.8)
t.panel(7.2,3.8,0,1,1.25,2.45,w=0.8)
# brick outside-end chimney, east of centre at south addition (text/photo)
p=t.pt(-10.2,-1.6); b.box("brick",p[0],p[1],0,6.75,0.55,0.55)
# belfry at north gable of main volume (u=5.8): board-batten base, belt
# cornice, louvered stage with arched openings, 4 gables, shingled spire, cross
bu=5.9
t.box(bu,0,5.2,7.6,2.1,2.1,"batten")
t.box(bu,0,7.6,7.85,2.45,2.45,"trim")
t.box(bu,0,7.85,10.1,1.95,1.95,"wall")
for nu,nv,cu,cv in [(1,0,bu+0.98,0),(-1,0,bu-0.98,0),(0,1,bu,0.98),(0,-1,bu,-0.98)]:
    t.panel(cu,cv,nu,nv,8.25,9.85,w=0.85,arch=True,mat="accent")
t.box(bu,0,10.1,10.35,2.5,2.5,"trim")
for nu,nv in [(1,0),(-1,0),(0,1),(0,-1)]:      # four small gables
    if nu: b.tri("roof",t.P(bu+nu*1.25,-1.25,10.35),t.P(bu+nu*1.25,1.25,10.35),t.P(bu+nu*0.55,0,11.15))
    else:  b.tri("roof",t.P(bu-1.25,nv*1.25,10.35),t.P(bu+1.25,nv*1.25,10.35),t.P(bu,nv*0.55,11.15))
p=t.pt(bu,0); cone(b,p[0],p[1],1.55,10.35,13.6,mat="roof",n=4,phase=math.pi/4)
t.box(bu,0,13.15,14.45,0.20,0.20,"accent")     # cross, seated into spire
t.box(bu,0,13.95,14.13,0.80,0.18,"accent")
t.box(bu,0,13.95,14.13,0.18,0.80,"accent")
finish(b,4.3,14.45,
 ["Text Item 7: Rural Gothic shiplap church, main 26x40ft steep gable, 4 triangular-arch windows/side, square louvered belfry with 4 gables + patterned-shingle spire + cross at north gable, 1965 25x17ft board-and-batten narthex (5 slit windows, canopied side entrance), 1929 south addition (blind sides, 2 end windows, brick end chimney), concrete foundation",
  "Photos viewed: white church, dark steep roofs, tall side windows, prominent belfry/spire, lower narthex and south addition, parsonage separate to west"],
 ["HELD: queue footprint 661m2 merges church north lobe with a large east-west south block (parsonage/other); church modelled at text dims centred in north lobe only, south block not modelled - needs rematch to a church-only footprint",
  "South addition length (~4.5m) inferred from footprint lobe length minus text main+narthex; belfry/spire heights from photo proportions",
  "Render1->2 iteration recorded in REVIEW.md"],
 held=True,
 held_reason="Footprint merges church with parsonage/other south block (661m2 vs ~170m2 church); modelled church only in north lobe, needs rematch",
 mismatch={"footprintAreaM2":661,"textChurchAreaM2":170,
           "note":"L-shaped polygon: north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings, not modelled"},
 az=AZ,height_note="Main eave 4.3m/ridge 7.7m from photo proportions vs 26ft width in text; spire+cross top 14.45m from photos (Overture heightM 3.23 is not the church)")

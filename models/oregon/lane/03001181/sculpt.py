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
 {'gersId':'f31bdac0-dff6-4904-8f54-5a41d98dfa0a','version':2,
  'outline':[[-123.097458,44.045259],[-123.097206,44.045263],[-123.097209,44.045396],[-123.09733,44.045394],[-123.097329,44.045373],[-123.097461,44.045371],[-123.097458,44.045259]]},
]
footprints.use(FOOTPRINTS, name='Ball, Abraham and Phoebe, House')
from _oregon_helpers import panels, band, T
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="03001181"; AZ=55
# Evidence: 1912 John Hunzicker Craftsman bungalow, 1.5 story, square plan,
# stuccoed concrete foundation, light clapboard lower / dark shingle upper
# (alternating reveal), shallow side-gable roof, irregular gable dormers on
# east+west slopes, wrap-around porch entire east + part north, closed rail,
# square piers grouped 2s/3s, brackets, small projecting gable over entry
# steps east, broad verge boards/eaves, casement + 6/1 windows, brick chimney.
# Footprint notch NW = porch wraps E+NE only; main block inset W of porch.
# Garage (2nd contributing) NW of house is outside this footprint - not modelled.
b=B(REF,wall=(0.83,0.79,0.69),roof=(0.36,0.32,0.28),trim=(0.92,0.90,0.84),accent=(0.34,0.26,0.20))
b.colors["brick"]=(0.55,0.30,0.22); b.colors["stone"]=(0.72,0.70,0.64)
# main block within footprint: x -8.7..8.4, y -7.6..4.6 (porch E strip + N-E strip)
main=[[-8.7,-7.6],[8.4,-7.6],[8.4,4.6],[-8.7,4.6]]
b.walls(0.7,mat="stone",pts=[[-8.85,-7.75],[8.55,-7.75],[8.55,4.75],[-8.85,4.75]])
b.walls(3.35,0.6,mat="wall",pts=main)                    # light clapboard
b.walls(4.45,3.35,mat="accent",pts=[[-8.78,-7.68],[8.48,-7.68],[8.48,4.68],[-8.78,4.68]])  # dark shingle upper
# side-gable roof ridge N-S, broad eaves, shingle gable ends
H.gable_prism(b,-0.15,-1.5,17.6,12.9,4.45,8.05,axis="y",over=0.75,gable_mat="accent")
# dormers irregular on east (2) and west (2) slopes
H.dormer(b,5.9,-4.2,4.95,w=3.4,d=2.4,h=1.75,yaw=-math.pi/2,mat="accent")  # INDEP iter3 large dormer
H.dormer(b,5.9,1.8,4.95,w=2.8,d=2.4,h=1.6,yaw=-math.pi/2,mat="accent")
H.dormer(b,-6.1,-2.8,4.95,w=3.0,d=2.4,h=1.65,yaw=math.pi/2,mat="accent")
H.dormer(b,-6.1,2.4,5.1,w=2.4,d=2.4,h=1.5,yaw=math.pi/2,mat="accent")
# wrap porch: east strip x8.4..11.4 full, north strip y4.6..7.1 x1.6..11.4
b.box("roof",9.9,-1.5,3.55,3.85,3.6,15.4)               # east porch roof slab
b.box("roof",6.5,5.85,3.55,3.85,10.4,3.1)               # north porch roof slab
b.box("wall",11.25,-1.5,0,0.95,0.25,14.7)               # closed rail east
b.box("wall",6.5,6.95,0,0.95,9.7,0.25)                  # closed rail north
b.box("trim",11.25,-1.5,0.95,1.08,0.38,14.7); b.box("trim",6.5,6.95,0.95,1.08,9.7,0.38)  # rail caps
for y in (-7.2,-4.4,-1.6,1.2,4.0,6.7):                  # grouped square piers east
    for dy in (-0.30,0.30): b.box("trim",11.15,y+dy,0.9,3.55,0.42,0.42)  # INDEP thicker piers
    b.box("trim",11.15,y,0,0.95,0.55,1.15)
for x in (2.2,5.0,7.8,10.6):
    for dx in (-0.30,0.30): b.box("trim",x+dx,6.85,0.9,3.55,0.42,0.42)
    b.box("trim",x,6.85,0,0.95,1.15,0.55)
# projecting entry gable over east steps (centre-east, photo 1/4)
H.gable_prism(b,10.2,-1.5,4.8,5.6,3.85,5.55,axis="x",over=0.45,gable_mat="accent")  # INDEP wider entry gable (photo4)
for yy in (-3.3,0.3): b.box("trim",11.9,yy,0,3.85,0.4,0.4)
b.box("stone",11.9,-1.5,0,0.35,1.6,2.6)                 # entry steps block
# windows/door on main block via local frame
t=T(b,-0.15,-1.5,0)
t.row("+u",0,0,17.1,12.2,4,1.15,2.95,w=1.25,doors=(1,))  # east: door + casements (behind porch)
t.row("-u",0,0,17.1,12.2,4,1.15,2.95,w=1.15)             # west
t.row("+v",0,0,17.1,12.2,4,1.15,2.95,w=1.15)             # north
t.row("-v",0,0,17.1,12.2,5,1.15,2.95,w=1.15)             # south
t.row("+v",0,0,17.1,12.2,3,3.65,4.25,w=0.9)              # upper shingle band small windows
t.row("-v",0,0,17.1,12.2,3,3.65,4.25,w=0.9)
# brick chimneys (photo: tall south-slope + smaller ridge)
b.box("brick",-3.2,-5.2,5.6,8.55,0.65,0.65); b.box("brick",1.8,2.6,6.8,8.35,0.55,0.55)
# INDEP iter3: broad white verge boards on N/S gable ends (photos 1-3)
for _y in (-8.15,5.15):
    b.quad("trim",[-9.35,4.35,-_y],[-0.15,8.15,-_y],[0.05,8.15,-_y],[-9.15,4.35,-_y])
    b.quad("trim",[0.05,8.15,-_y],[-0.15,8.15,-_y],[9.05,4.35,-_y],[9.25,4.35,-_y])
# eave brackets under gable ends
for x in range(-8,9,2):
    b.box("accent",x,-7.95,3.9,4.45,0.18,0.7); b.box("accent",x,4.95,3.9,4.45,0.18,0.7)
finish(b,4.45,8.55,
 ["Text: 1912 Craftsman 1.5-story, light clapboard lower/dark shingle upper, side-gable shallow roof, irregular dormers E+W slopes, wrap porch east+part north closed rail grouped square piers, projecting entry gable east, broad eaves/verge, casement+6/1 windows",
  "Photos viewed: front/side/porch detail/garage/interior; dark upper shingles, porch piers+brackets, entry gable, brick chimneys"],
 ["Render1: roof read too shallow/long, dormers/chimney oversized, porch piers too white - steepened ridge, shrank dormers/chimneys/piers, view to east front. Footprint includes porch: main block inset west of east porch strip and south of north porch strip, rooted in footprint notch; garage is separate contributing building outside footprint, not modelled",
  "Text says fronts west yet porch/entrance east - followed porch-east text+photos; dormer exact positions irregular per text, approximated from photos"],
 az=AZ,height_note="Overture 6.13m below photo ridge/chimney; total 8.35m chimney, ridge 7.55m from 1.5-story proportions")

import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="00000460"; AZ=35
# Text+photos viewed: 1911 vernacular wood-frame, 12x20ft, wood piers/boulders,
# gable wood-shingle roof, horizontal shiplap, 4/4 sash each wall, triangular
# knee braces, exposed rafter ends, two 4-panel doors, small deck porch.
# HELD: queue footprint 522m2/27x36m is the modern office complex, ~24x the
# 22m2 building. Modelled at TRUE text dimensions, not on merged footprint.
b=B(REF,wall=(0.93,0.91,0.85),roof=(0.25,0.22,0.19),trim=(0.55,0.52,0.48),accent=(0.45,0.42,0.38)); b.colors["door"]=(0.48,0.50,0.47)  # indep: grey-green door/trim per photo, not dark brown
cx,cy=b.cx,b.cy; sx,sy=6.1,3.66  # 20x12 ft
b.box("wall",cx,cy,0.35,2.95,sx,sy)
gable_prism(b,cx,cy,sx,sy,2.95,4.35,axis="x",over=0.28)
for dx in (-2.6,-0.9,0.9,2.6):
    for dy in (-1.45,1.45): b.box("stone",cx+dx,cy+dy,0,0.38,0.42,0.42)  # indep: smaller piers tucked under walls
# front (south long wall): 4/4 window + 4-panel door + deck porch (photo)
b.box("trim",cx-1.7,cy-sy/2-0.06,1.25,2.45,0.85,0.14); b.box("glass",cx-1.7,cy-sy/2-0.13,1.38,2.32,0.65,0.14); b.box("trim",cx-1.7,cy-sy/2-0.16,1.80,1.88,0.68,0.06)  # 4/4 sash rail
b.box("trim",cx+0.9,cy-sy/2-0.06,0.35,2.55,1.05,0.14); b.box("door",cx+0.9,cy-sy/2-0.13,0.4,2.45,0.88,0.14)
b.box("accent",cx+0.9,cy-sy/2-0.45,0.20,0.38,1.7,0.95); b.box("accent",cx+0.9,cy-sy/2-1.05,0.02,0.20,1.5,0.45)  # indep: smaller deck+step
# gable end (east): window + second door; west/north windows
b.box("trim",cx+sx/2+0.06,cy-0.8,1.25,2.45,0.14,0.8); b.box("glass",cx+sx/2+0.13,cy-0.8,1.38,2.32,0.14,0.62); b.box("door",cx+sx/2+0.08,cy+0.95,0.4,2.45,0.14,0.88)
b.box("glass",cx-sx/2-0.08,cy,1.2,2.5,0.14,0.85); b.box("glass",cx-0.6,cy+sy/2+0.08,1.2,2.5,0.85,0.14)
# corner boards + knee braces at gable peaks/eaves (text/photo)
for dx in (-sx/2,sx/2):
    for dy in (-sy/2,sy/2): b.box("trim",cx+dx*0.98,cy+dy*0.98,0.35,2.95,0.16,0.16)
for k in range(9):  # indep: exposed rafter tails under south eave (photo)
    b.box("trim",cx-2.7+k*0.68,cy-sy/2-0.10,2.80,2.92,0.10,0.28)
for sgn in (-1,1):  # triangular knee braces at gable peaks (text/photo), approx diagonal struts
    b.box("trim",cx+sgn*(sx/2+0.18),cy,3.55,4.05,0.14,0.14)
    b.box("trim",cx+sgn*(sx/2+0.10),cy-0.55,3.30,3.85,0.12,0.12); b.box("trim",cx+sgn*(sx/2+0.10),cy+0.55,3.30,3.85,0.12,0.12)
finish(b,2.95,4.35,
 ["Text: 1911 simple vernacular wood-frame 12x20ft, wood piers/native boulders, gable wood-shingle roof, horizontal shiplap, 4/4 double-hung sash each wall, triangular knee braces, exposed rafter ends, two 4-panel doors, deck porch added 1997",
  "Photos viewed: white shiplap cabin, dark shingle gable, grey trim, front window+door with deck, gable-end window+door, boulders at base"],
 ["HELD oversize/merged footprint; orientation/position within footprint not asserted. Knee braces simplified to peak posts."],
 held=True,held_reason="Footprint oversize/merged: 522m2, 27.2x36.5m (modern Star office complex) vs nomination building 12x20ft=22m2; rematch to the small building's own footprint before publishing as sited. Model sculpted at true text dimensions at footprint centroid.",
 mismatch="footprint ~24x building area",
 az=AZ,height_note="Height estimated from photo proportions; Overture heightM 4.71 close to modelled ridge 4.35")

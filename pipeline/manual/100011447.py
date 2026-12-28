import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B
from _oregon_helpers import T
from _oregon_finish import finish
REF="100011447";AZ=62
# SUBSTITUTE Oregon OPRD/Restore Oregon: Belluschi 1944-48, 1st 2500sf,
# flat roof deep eaves, ribbon windows east, cedar/timber, stone fireplace,
# trellis entry, hillside views. Footprint 422m2 >> original 232m2 and
# includes later addition/teahouse, so HELD for rematch/split.
b=B(REF,wall=(0.62,0.48,0.34),roof=(0.34,0.32,0.30),trim=(0.82,0.74,0.62),accent=(0.42,0.38,0.34))
b.colors.update({"glass":(0.42,0.55,0.58),"stone":(0.55,0.52,0.47),"cedar":(0.55,0.42,0.29)})
t=T(b,-2.6,0.8,18)
t.walls(0,0,19,12,3.35,mat="cedar")
t.slab(0,0,21.2,14.2,3.75,mat="roof",thick=0.32)
t.walls(11.5,-2,7,9,3.0,mat="wall");t.slab(11.5,-2,8.2,10.2,3.35,mat="roof",thick=0.28)
for x in (-7,-3.5,0,3.5,7):t.panel(x,-6,0,-1,0.75,2.95,w=2.7)
for y in (-3.5,0,3.5):t.panel(9.5,y,1,0,0.75,2.95,w=2.5)
for x in (-6,-2,2,6):t.panel(x,6,0,1,1.15,2.75,w=2.2)
t.panel(-9.5,0,-1,0,0.05,2.8,w=1.5,mat="door")
for y in (-2.2,0,2.2):t.box(-11.2,y,0,3.2,0.18,0.18,"accent")
t.slab(-11.2,0,2.6,5.6,3.35,mat="accent",thick=0.14)
t.box(1.5,0,3.4,5.2,1.5,1.1,"stone")
finish(b,3.75,5.2,["SUBSTITUTE OPRD/Restore Oregon descriptions: Belluschi flat roof deep eaves, ribbon windows, cedar/timber, stone fireplace, trellis entry, original 2500 sq ft"],["HELD: 422m2 footprint far exceeds original house and merges later addition/teahouse; modelled main+addition massing only","Render1->2 iteration in REVIEW.md"],held=True,held_reason="Footprint 422 m2 merges original 232 m2 Burkes-Belluschi House with later addition/teahouse; needs split/rematch",mismatch="area 422 vs original ~232 m2",az=AZ,height_note="1 story flat roof 3.75m; Overture 3.3m")

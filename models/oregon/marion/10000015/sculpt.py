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
 {'gersId':'c67a5a53-2750-4017-8ecd-1494510a64d8','version':2,
  'outline':[[-123.0282941,44.9324342],[-123.0283146,44.9324338],[-123.0283105,44.9323449],[-123.0283056,44.932238],[-123.0282794,44.9322386],[-123.0282762,44.9321692],[-123.0281655,44.9321718],[-123.0281688,44.9322438],[-123.0281374,44.9322445],[-123.0281396,44.9322931],[-123.0281106,44.9322938],[-123.028113,44.9323463],[-123.0281155,44.9324009],[-123.0281451,44.9324003],[-123.0281469,44.932439],[-123.0281869,44.9324381],[-123.0281902,44.9325082],[-123.0282974,44.9325057],[-123.0282941,44.9324342]]},
]
footprints.use(FOOTPRINTS, name='Salem Southern Pacific Railroad Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="10000015"; AZ=-60
# Evidence: nomination TEXT read; Photos PDF is .bad/not digitized in cache --
# SUBSTITUTE photo viewed instead (Great American Stations/ODOT west facade),
# labelled, NOT nomination-photo-reviewed. 1917-18 Beaux Arts buff brick,
# cream precast trim; 3 flat-roofed volumes: central pavilion 70x39ft ~25ft,
# wings 25x26ft ~15ft; west porch recess, 4 Ionic columns, 3 Roman arches,
# balustrade parapet segments, stepped frieze/cornice; east engaged columns +
# marquise canopy on rods; wings plainer, high band windows on outer ends.
b=B(REF, wall=(0.76,0.64,0.47), roof=(0.35,0.33,0.30), trim=(0.93,0.90,0.82), accent=(0.30,0.32,0.34))
b.colors["glass"]=(0.62,0.54,0.36); b.colors["stone"]=(0.45,0.43,0.40)
b.walls(4.6)                                    # footprint-rooted wings+central base
band(b,0.0,0.5,"stone",0.06)
b.box("wall",0.0,-0.2,4.6,7.6,15.6,21.2)        # central pavilion rises above wings
b.box("roof",0.0,-15.4,4.5,4.78,12.5,8.6); b.box("roof",-2.4,14.0,4.5,4.78,10.5,8.2)  # wing flat roofs only (render1 footprint fan cut central)
band(b,4.35,4.75,"trim",0.12)                   # wing cornice
# central cornice + parapet + balustrade (west/east, text+substitute photo)
for sx in (-7.95,7.95): b.box("trim",sx,-0.2,7.15,7.7,0.45,21.6)
for sy in (-10.9,10.5): b.box("trim",0.0,sy,7.15,7.7,16.2,0.45)  # cornice strips, no top fan
b.box("roof",0.0,-0.2,7.6,7.85,15.4,21.0)  # central flat roof slab (render1 open top/diagonal fan)
for sx in (-7.95,7.95):
    for cy in (-6.5,0.0,6.5):
        b.box("trim",sx,cy-0.2,7.7,8.25,0.25,4.6)   # open balustrade segments
# West main facade: 3 Roman arches, 4 Ionic columns, recessed porch
for cy in (-5.4,-0.2,5.0):  # indep: porch bays inset, flanking blocks remain at ends (text)
    b.box("trim",-7.95,cy,0.7,6.1,0.22,3.1)
    b.box("glass",-8.05,cy,0.95,5.85,0.22,2.6)
    b.box("trim",-8.08,cy,5.85,6.45,0.22,2.2)       # arch head
b.box("door",-8.12,-0.2,0.05,3.1,0.22,1.9)          # paired entry doors, centre bay
for cy in (-9.4,9.0):  # indep: flanking-block tripartite window + oculus (text)
    b.box("trim",-7.95,cy,0.95,4.55,0.22,2.3); b.box("glass",-8.05,cy,1.15,4.35,0.22,1.9)
    b.box("trim",-7.95,cy,5.15,6.05,0.22,0.95); b.box("glass",-8.05,cy,5.30,5.90,0.22,0.65)
for cy in (-8.0,-2.8,2.4,7.6):
    prism(b,-8.35,cy,0.42,0.5,6.6,mat="trim",n=10)  # Ionic columns
    b.box("trim",-8.35,cy,6.6,6.95,1.05,1.05)       # capitals
# East track facade: same arches, engaged columns, marquise canopy
for cy in (-5.4,-0.2,5.0):  # indep: match west porch bay spacing
    b.box("trim",7.95,cy,0.7,6.1,0.22,3.1); b.box("glass",8.05,cy,0.95,5.85,0.22,2.6)
    b.box("trim",8.08,cy,5.85,6.45,0.22,2.2)
b.box("accent",9.1,-0.2,3.75,3.95,2.6,19.0)         # deep marquise canopy
for cy in (-8,-2.7,2.7,8): b.box("accent",10.2,cy,3.95,6.4,0.07,0.07)  # suspension rods
# Wings: large window + cargo door south, large+small north, high end bands
panels(b,4,2,1.0,3.4,w=1.6,doors=(1,)); panels(b,6,2,1.0,3.4,w=1.6,doors=(0,))
panels(b,17,2,1.2,3.4,w=1.4); panels(b,15,1,1.2,3.4,w=1.4)
panels(b,5,3,3.0,4.0,w=0.8); panels(b,16,3,3.0,4.0,w=0.8)  # high band, outer ends
finish(b,7.6,8.25,
 ["Nomination text read: buff brick Beaux Arts, cream precast trim; central pavilion 70x39ft ~25ft flanked by 25x26ft ~15ft wings, flat roofs; west recessed porch, 4 Ionic columns, 3 Roman arches, balustrade parapet, stepped frieze; east engaged columns + rod-suspended marquise; plainer wings, high end windows",
  "SUBSTITUTE photo viewed (nomination Photos PDF .bad/not digitized; NOT nomination-photo-reviewed): Great American Stations/ODOT west facade -- buff brick, white columns/trim, 3 huge arches, balustrade parapet"],
 ["REA Depot (1889 Queen Anne baggage remnant, 2nd contributing building) is a separate building south of station and is NOT in this GERS footprint -- not modelled here",
  "Footprint wider than text central 39ft (porch/canopy included); central block rooted to footprint width"],
 az=AZ,height_note="Text heights: central ~25ft=7.6m, wings ~15ft=4.6m; Overture 5.6m is blended mean",
 materials=[{"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf"},
  {"kind":"substitutePhoto","url":"https://www.greatamericanstations.org/stations/salem-or-slm/","note":"nomination Photos PDF .bad/not digitized; substitute ODOT west-facade photo viewed, labelled"}])

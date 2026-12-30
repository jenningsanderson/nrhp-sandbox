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
 {'gersId':'fbfbdd27-8848-45f3-89fa-9f08f543cb5b','version':2,
  'outline':[[-122.6524861,45.5190341],[-122.6524867,45.5189018],[-122.6524565,45.5189018],[-122.652457,45.518791],[-122.6524451,45.518791],[-122.6524454,45.518715],[-122.6518145,45.5187134],[-122.6518141,45.5187933],[-122.6517969,45.5187933],[-122.6517952,45.5191389],[-122.6518117,45.519139],[-122.6518113,45.5192215],[-122.6524436,45.5192231],[-122.652444,45.5191429],[-122.6524569,45.5191429],[-122.6524574,45.5190341],[-122.6524861,45.5190341]]},
]
footprints.use(FOOTPRINTS, name='Washington High School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="15000779"; AZ=215
# INDEPENDENT REVIEW: nomination Text read (Sec.7) + Text-appendix
# photos pp.55-59 viewed; Photos.pdf NOT digitized (placeholder page,
# labelled). 4-story red brick + glazed terracotta, brick belt courses
# atop 1st/2nd stories, terracotta bands + 3ft parapet, projecting
# centre bays, W portico: vestibule + 2nd casements + FOUR Ionic
# columns 3rd-4th + name entablature, S ventilation tower, E twin
# 1-story vestibules, flat roof w/ gabled auditorium roof-well.
b=B(REF, wall=(0.58,0.30,0.24), roof=(0.36,0.34,0.33), trim=(0.82,0.74,0.62), accent=(0.48,0.26,0.21))
b.walls(3.9,0,"accent")            # ground floor, darker brick
b.walls(15.2,3.9,"wall")           # upper 3 floors, footprint-rooted
band(b,3.75,4.15,"accent",0.16)    # brick belt course atop 1st story
band(b,7.45,7.85,"accent",0.16)    # brick belt course atop 2nd story
band(b,11.15,11.4,"trim",0.13)     # terracotta band
band(b,14.55,15.45,"trim",0.22)    # crowning cornice/parapet cap
b.quad("roof",[-17.5,15.45,28.3],[33.5,15.45,28.3],[33.5,15.45,-27.8],[-17.5,15.45,-27.8])
# grouped tall windows, 4 floors, long N/S + E facades, stepped W
floors=[(0.9,3.3),(5.0,7.9),(8.7,11.6),(12.2,14.3)]
for idx,count in ((11,13),(5,13),(8,10),(0,3),(2,3),(14,3)):
    for h0,h1 in floors: panels(b,idx,count,h0,h1,w=1.25)
# engaged pilaster strips + terra-cotta relief panels, north/south
for x in range(-12,31,7):
    b.box("accent",x,27.85,4.15,14.55,0.7,0.18)
    b.box("accent",x,-28.55,4.15,14.55,0.7,0.18)
    b.box("trim",x+3.5,27.88,13.0,14.2,1.8,0.14)
    b.box("trim",x+3.5,-28.58,13.0,14.2,1.8,0.14)
# monumental west portico: vestibule, 2nd casements, FOUR Ionic columns
# rising 3rd-4th stories, name entablature + elevated parapet (Sec.7)
b.box("wall",-18.6,0.0,0,12.4,3.2,13.0)
b.box("trim",-19.4,0.0,3.8,4.45,1.6,14.2)   # vestibule frieze (quotes)
b.box("trim",-19.4,0.0,11.2,12.7,1.6,14.2)  # name entablature
b.box("wall",-19.2,0.0,12.7,13.7,1.2,12.6)  # elevated brick parapet
b.box("trim",-19.2,0.0,13.7,14.0,1.35,13.0)
for y in (-4.8,-1.6,1.6,4.8):
    prism(b,-20.15,y,0.46,7.85,11.2,mat="trim",n=10)  # four Ionic columns
for y in (-3.6,0,3.6):
    b.box("door",-20.28,y,0,3.7,0.2,1.7,yaw=math.pi/2)
    b.box("glass",-20.3,y,5.0,7.4,0.16,1.5,yaw=math.pi/2)   # 2nd casements
    b.box("glass",-20.3,y,8.2,10.9,0.16,1.5,yaw=math.pi/2)  # between columns
for i in range(3): b.box("trim",-20.9-i*0.6,0,0,0.42-i*0.12,0.65,11.0)
# south ventilation tower, centre of S facade (solid 1-2, grates 3, window 4)
b.box("wall",7.8,-28.9,0,15.2,6.4,1.6)
b.box("glass",7.8,-29.78,8.7,11.4,2.2,0.16)
b.box("glass",7.8,-29.78,12.2,14.3,2.2,0.16)
for dx in (-3.0,3.0): b.box("accent",7.8+dx,-29.75,4.15,14.55,0.65,0.18)
# east twin one-story entry vestibules w/ entablatures
for y in (-15.5,14.5):
    b.box("wall",34.6,y,0,3.9,1.8,6.4)
    b.box("trim",34.6,y,3.9,4.55,2.1,7.0)
    b.box("door",35.55,y,0,3.4,0.18,1.8,yaw=math.pi/2)
# roof: gabled auditorium roof-well (set back) + elevator/stair overruns
gable_prism(b,8,0,20,13,15.45,17.4,axis="x",gable_mat="accent")
b.box("accent",-13,-24,15.45,17.0,4.5,4.5)   # SW elevator overrun
b.box("accent",29,-24,15.45,16.8,4.5,4.5)    # SE stair enclosure
b.box("accent",29,23,15.45,16.8,4.5,4.5)     # NE stair enclosure
MATS=[{"kind":"nominationText","cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"independent review: read Sec.7; appendix photos pp.55-59 viewed"},
 {"kind":"nominationPhotos","cache":f"conflation/oregon/cache/{REF}-Photos.pdf","status":"NOT DIGITIZED: 1-page placeholder ('PDF not yet digitized'); labelled substitute = Text-appendix photos"}]
finish(b,15.45,17.4,
 ["Nomination Sec.7: 4-story red brick + glazed terracotta, brick belt courses atop 1st/2nd, terracotta bands+3ft parapet, projecting centre bays, W vestibule+2nd casements+four Ionic columns 3rd-4th+name entablature, S ventilation tower, E twin vestibules, gabled auditorium roof-well",
  "Text-appendix photos pp.55-59 viewed: W/S/N/E elevations, grouped 12-over-1 windows, blank brick ends on W/E, portico columns"],
 ["Quote/relief panels simplified to terracotta plaques; ganged-window grouping approximated by even bays",
  "Roof terrace/HVAC/skylights not modelled; overruns simplified"],
 materials=MATS,held=False,az=AZ,
 height_note="Overture heightM 12.52 vs 4 tall stories; parapet 15.45 estimated from photo proportions")

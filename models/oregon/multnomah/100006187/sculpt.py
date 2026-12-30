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
 {'gersId':'8e32cf38-bbe4-4891-bee9-f7236f236301','version':1,
  'outline':[[-122.6637112,45.5589589],[-122.6637107,45.5590389],[-122.6638175,45.5590392],[-122.6638175,45.5590292],[-122.6641047,45.5590301],[-122.6641053,45.5589301],[-122.6640649,45.5589299],[-122.664066,45.5587582],[-122.6637242,45.5587572],[-122.663723,45.5589589],[-122.6637112,45.5589589]]},
]
footprints.use(FOOTPRINTS, name='Mallory Avenue Christian Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100006187"; AZ=115
# NOMINATION cache .bad; substitute = Oregon SHPO-hosted nomination PDF text
# READ via web fetch (Section 7). Photos NOT viewed. 1949 early-postwar modern
# church (1925 basement): square plan, 7ft daylight concrete foundation,
# multi-tone brown brick primary elevations, Trim-Set metal windows w/ colored
# glass, N-S gable + east cross gable (12-7 pitch), 3-story NE corner tower
# w/ low hipped roof + copper spire/ball, main entry in tower, north sanctuary
# gable w/ 3x5 two-story colored-glass grouping, east hyphens/tower-parlor-
# chapel, south/west stucco covered aluminum siding.
b=B(REF, wall=(0.52,0.36,0.26), roof=(0.30,0.29,0.28), trim=(0.78,0.72,0.62), accent=(0.35,0.55,0.48))
b.colors["concrete"]=(0.66,0.64,0.60); b.colors["siding"]=(0.72,0.70,0.66)
b.colors["blue"]=(0.15,0.25,0.55); b.colors["yellow"]=(0.85,0.68,0.30)
b.walls(2.1,0,"concrete")          # daylight basement foundation
b.walls(9.2,2.05,"wall")           # brick body (footprint-rooted)
# south/west secondary elevations: aluminum siding overlay
a,c=b.edges()[7]; b.box("siding",(a[0]+c[0])/2,(a[1]+c[1])/2-0.08,2.1,9.0,26.4,0.16)
a,c=b.edges()[6]; b.box("siding",a[0]-0.08,(a[1]+c[1])/2,2.1,8.6,0.16,18.8)
# roofs: main N-S gable, east cross gable, NW west gable extension
gable_prism(b,-5.5,-5.0,17.0,25.0,9.2,12.8,axis="y",over=0.35)
gable_prism(b,7.5,-5.0,9.0,13.0,9.0,11.9,axis="x",over=0.35)
gable_prism(b,-13.5,4.5,9.0,10.0,8.8,11.2,axis="x",over=0.3)
# NE corner tower: brick, hipped roof, copper spire + ball
b.box("wall",8.1,6.0,0,11.6,8.4,8.8)
hip_prism(b,8.1,6.0,8.6,9.0,11.6,12.7,over=0.25)
cone(b,8.1,6.0,0.85,12.55,15.9,mat="accent",n=12)  # INDEP: slender round copper spire (was 4-sided pyramid swamping hip roof)
prism(b,8.1,6.0,0.30,15.9,16.35,mat="accent",n=8)  # ball
# tower entry (north) + transom; tower windows N & E, 3 levels x3 + attic squares
b.box("door",8.1,10.48,0.05,2.9,2.6,0.2); b.box("glass",8.1,10.5,3.0,4.3,2.6,0.18)
for h0 in (4.8,7.0,9.2):
    for dx in (-1.6,0,1.6):
        b.box("glass",8.1+dx,10.48,h0,h0+1.7,0.85,0.16)
        b.box("glass",12.38,6.0+dx,h0,h0+1.7,0.16,0.85)
for dx in (-1.6,0,1.6):
    b.box("glass",8.1+dx,10.48,11.0,11.5,0.6,0.16); b.box("glass",12.38,6.0+dx,11.0,11.5,0.16,0.6)
# north sanctuary gable front + 3x5 colored-glass grouping + basement windows
b.tri("wall",[-9.5,9.2,-9.55],[1.5,9.2,-9.55],[-4.0,13.0,-9.55])
for r in range(5):
    for k,dx in enumerate((-1.5,0,1.5)):
        # INDEP: text - each window cobalt stripes flanking yellow centre
        b.box("blue",-4.0+dx-0.42,9.62,3.1+r*1.25,4.15+r*1.25,0.28,0.16)
        b.box("yellow",-4.0+dx,9.62,3.1+r*1.25,4.15+r*1.25,0.56,0.16)
        b.box("blue",-4.0+dx+0.42,9.62,3.1+r*1.25,4.15+r*1.25,0.28,0.16)
for dx in (-3.2,-1.6,0,1.6,3.2): b.box("glass",-4.0+dx,9.62,0.7,1.8,0.9,0.16)
for sx in (-8.6,0.6):  # slit windows + secondary doors flanking
    b.box("glass",sx,9.62,6.2,8.2,0.5,0.16); b.box("door",sx,9.62,0.05,2.4,1.2,0.18)
panels(b,3,2,3.2,5.0,w=1.0)  # NW extension north pairs (approx)
# east parlor gable grouping 5x2 + basement; chapel pairs; hyphen windows
for h0 in (3.4,6.2):
    for k in range(5): b.box("glass",11.48,-9.0+k*1.55,h0,h0+1.9,0.16,1.1)
for k in range(5): b.box("glass",11.48,-9.0+k*1.55,0.7,1.8,0.16,0.9)
for h0 in (3.4,6.2):
    for wy in (-16.5,-14.8): b.box("glass",11.48,wy,h0,h0+1.9,0.16,1.0)
    for wy in (-1.5,0.2): b.box("glass",11.48,wy,h0,h0+1.7,0.16,0.95)
b.box("door",11.48,-0.6,0.05,2.3,0.18,1.2)
# west clerestory + south single window; chimney SW
for wy in (-12,-7,-2): b.box("glass",-15.55,wy,6.4,8.2,0.16,1.6)
b.box("glass",4.0,-20.85,5.6,6.6,2.4,0.16)
b.box("concrete",-13.5,-18.5,9.0,12.3,1.0,1.0)
MATS=[{"kind":"substituteNominationText","note":"Cache PDFs .bad/not digitized; Oregon SHPO-hosted nomination PDF, Section 7 read via web fetch; photos NOT viewed","url":"http://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100006187.pdf"},
 {"kind":"nrhpAsset","url":record(REF)["nrhpUrl"]}]
finish(b,9.2,16.35,
 ["SUBSTITUTE nomination text (SHPO-hosted PDF, S7 read; cache .bad, photos not viewed): 1949 two-story modern church on 1925 basement, square plan, 7ft concrete daylight foundation, multi-tone brown brick primary elevations, Trim-Set metal windows with colored glass, N-S gable + east cross gable 12-7 pitch, three-story corner tower with low hipped roof and copper spire/ball, entry in tower, north sanctuary gable with 3-across x5-tall colored-glass grouping over 5 basement windows, east hyphens between tower/center gable/chapel, south/west stucco covered by aluminum siding"],
 ["Nomination photos NOT viewed (cache not digitized) - proportions from text + footprint + Overture height only; roof intersections simplified; solar panels/blade sign omitted",
  "Render1: SE view hid north sanctuary gable/tower entry and main roof swamped east cross-gable; render2 NE azimuth, main gable narrowed"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 14.2 (2 floors) approx main ridge/tower roof; spire top 16.35 estimated from text massing, eave 9.2 = foundation 2.1 + two stories")

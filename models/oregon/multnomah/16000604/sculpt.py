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
 {'gersId':'3632e11d-f2b4-4a44-b8d6-07f1271cfe67','version':3,
  'outline':[[-122.6677854,45.5459974],[-122.667845,45.5459974],[-122.6678449,45.5459554],[-122.6678369,45.5459554],[-122.6678369,45.5459345],[-122.6678721,45.5459344],[-122.6678721,45.5458892],[-122.6678377,45.5458893],[-122.6678377,45.5458707],[-122.6678448,45.5458707],[-122.6678448,45.5458285],[-122.6677842,45.5458285],[-122.6677842,45.5458365],[-122.6677178,45.5458365],[-122.6677178,45.545842],[-122.6676218,45.5458419],[-122.6676219,45.5458345],[-122.6675584,45.5458344],[-122.6675586,45.5457352],[-122.667394,45.5457351],[-122.6673934,45.545986],[-122.6676137,45.5459862],[-122.6676137,45.5459814],[-122.6677231,45.5459814],[-122.6677231,45.5459877],[-122.6677854,45.5459877],[-122.6677854,45.5459974]]},
]
footprints.use(FOOTPRINTS, name='Vancouver Avenue First Baptist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="16000604"; AZ=215
# INDEPENDENT REVIEW: nomination Text read (Sec.7) + appendix photos
# pp.119-125 viewed; Photos.pdf not digitized (.bad = "Unknown Asset"
# placeholder, labelled). Blond brick + ochre corrugated upper, shaped
# (stepped) gable parapets W/N/S, differing SMALL green-patina spires,
# large white cross, Povey lancets, 1958 east gable-on-hip addition,
# parsonage SW (not in this polygon), 1973 SE office truncated hip.
# Footprint merges church+1958 addition+office -> HELD.
b=B(REF, wall=(0.72,0.52,0.36), roof=(0.30,0.30,0.29), trim=(0.92,0.90,0.84), accent=(0.84,0.68,0.44))
b.colors["spire"]=(0.24,0.42,0.38); b.colors["siding"]=(0.80,0.68,0.50)
b.colors["awning"]=(0.62,0.16,0.14); b.colors["glass"]=(0.35,0.42,0.45)
def win(x,y,yaw,h0,h1,w=1.1,arch=True):
    b.box("trim",x,y,h0-0.08,h1+0.08,w+0.22,0.14,yaw=yaw)
    b.box("glass",x,y,h0,h1,w,0.18,yaw=yaw)
    if arch: b.box("glass",x,y,h1,h1+0.55,w*0.55,0.18,yaw=yaw)
# church mass (west, ~24x17.3m rooted in footprint west block)
b.walls(7.0,0,"wall",rect(1.0,1.15,24,17.3))
gable_prism(b,1.0,1.15,24,17.3,7.0,12.2,axis="x",gable_mat="accent")
# shaped (stepped) west gable parapet, ochre, + large white cross
for (yy,hh) in ((-4.6,9.6),(-2.8,10.8),(-1.0,11.9),(1.15,12.7),(3.3,11.9),(5.1,10.8),(6.9,9.6)):
    b.box("accent",-11.05,yy,7.0,hh,0.35,1.9)
b.box("trim",-11.35,1.15,7.4,11.9,0.18,0.38,yaw=math.pi/2)
b.box("trim",-11.35,1.15,10.2,10.6,0.18,2.0,yaw=math.pi/2)
# shaped cross-gable parapets N/S at original church centre (x~0)
for yy in (9.85,-7.55):
    for (xx,hh) in ((-3.2,9.4),(-1.6,10.6),(0.0,11.6),(1.6,10.6),(3.2,9.4)):
        b.box("accent",xx,yy,7.0,hh,1.7,0.35)
    win(0.0,yy+(0.25 if yy>0 else -0.25),0,2.2,7.6,1.7)  # large Povey lancet
# twin west towers, tan upper, steep spires
for y,top in ((-5.2,12.5),(7.5,13.4)):  # south spire smaller (Sec.7)
    b.box("wall",-10.2,y,0,7.6,3.6,3.6)
    b.box("accent",-10.2,y,7.6,10.9,3.4,3.4)
    cone(b,-10.2,y,2.45,10.9,top,mat="spire",n=4,phase=math.pi/4)
    win(-12.05,y,math.pi/2,1.2,4.6,1.05)   # lower Povey lancet
    win(-12.05,y,math.pi/2,5.4,7.2,0.9,arch=False)  # paired upper sash
# pointed stained-glass: south + north long walls, west front
for x in (-6.5,-3.8,3.8,6.5):  # 3-part Povey flankers of cross gable
    win(x,-7.58,0,1.8,6.2,1.15); win(x,9.88,0,1.8,6.2,1.15)
for x in (-7,-4,-1,2): win(x,9.88,0,0.7,2.2,0.85,arch=False)  # N ground row
b.box("awning",10.5,10.35,2.5,2.85,2.2,1.1)  # red awning, NE elevator door
for y in (-1.5,3.8): win(-11.08,y,math.pi/2,1.8,6.0,1.3)
# raised west entry + exterior stair (photo)
b.box("door",-11.1,1.15,2.2,5.2,0.2,1.8,yaw=math.pi/2)
for i in range(5): b.box("wall",-12.0-i*0.55,1.15,0,2.2-i*0.44,0.6,3.0)
# east block split per Sec.7: 1958 addition N (brick, shallow gable-on-hip)
b.walls(6.4,0,"wall",rect(19.6,1.4,12.8,15.8))
hip_prism(b,19.6,1.4,12.8,15.8,6.4,8.6,ridge_frac=0.35)
for x in (16,20,24): win(x,9.42,0,1.8,6.0,1.0)       # tall 5-part N windows
for y in (-3,1,5): win(26.08,y,math.pi/2,1.6,4.6,0.95,arch=False)
b.box("roof",25.2,8.2,0,7.6,2.2,2.6)                  # dark NE elevator enclosure
# 1973 office S (29x40ft, tan siding, truncated hip, 1 story raised)
b.walls(3.9,0,"siding",rect(19.6,-13.0,12.8,11.0))
hip_prism(b,19.6,-13.0,12.8,11.0,3.9,5.6,ridge_frac=0.45)
for y in (-16,-13,-10): win(26.08,y,math.pi/2,1.5,3.1,1.5,arch=False)
for x in (16.5,22.5): win(x,-18.58,0,1.5,3.1,1.5,arch=False)
b.box("awning",26.35,-6.5,2.6,2.95,1.1,2.2)
MATS=[{"kind":"nominationText","cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"independent review: read Sec.7; appendix photos pp.119-125 viewed"},
 {"kind":"nominationPhotos","cache":f"conflation/oregon/cache/{REF}-Photos.pdf.bad","status":"NOT DIGITIZED: cache file is 'Unknown Asset' placeholder PNG; labelled substitute = Text-appendix photos"},
 {"kind":"substitutePhotoViewed","url":"https://www.abcoregon.org/photos/Vancouver_Avenue_First_Baptist_Church_2_-_Portland_Oregon.jpg","note":"sculptor substitute"}]
finish(b,7.0,13.4,
 ["Nomination Sec.7: blond oversized brick + ochre corrugated upper, shaped gable parapets W/N/S, differing small green-patina spires (S smaller), large white cross, Povey lancets, raised W entry stair",
  "Text-appendix photos pp.119-125 viewed: west front + parsonage, north cross-gable + 1958 addition + NE elevator, east rear hip addition + SE office"],
 ["HELD: footprint merges church + 1958 east addition + 1973 SE office in one polygon; parsonage (SW) is not in this polygon and is not massed",
  "South elevation partly obscured in sources; spire/parapet heights estimated from appendix photos"],
 materials=MATS,held=True,held_reason="merged footprint: church + parsonage + 1973 annex in one Overture polygon",
 mismatch="footprint bbox 37x29m/741m2 vs church documented 26x18m; east block is annex/parsonage",az=AZ,
 height_note="Overture heightM 6.08 is eave-scale; ridge 12.2, parapet 12.7, spires 12.5/13.4 estimated from nomination appendix photos")

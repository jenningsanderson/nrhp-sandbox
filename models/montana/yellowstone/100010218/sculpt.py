#!/usr/bin/env python3
"""MANUAL bespoke: Crystal Ice & Fuel Company (100010218), 19 N 22nd St
Billings, listed 2024-04-15. NPS Text/Photos PDFs return 'Unknown Asset'
PNG (not digitized) - verified 2026-12-17. Evidence: 2025 Wikimedia Commons
front photo (Jon Roanhaus, CC BY-SA 4.0) viewed + listing notices (century-
old ice/coal building). Photo: 1-story buff/yellow brick, rusticated stone
base, 3-bay front, centre double door with transom flanked by large
storefront windows with transom bands, dark-brown brick soldier lintels,
recessed dark-brick rectangular panels + vertical square motifs in parapet
zone, stepped/gabled centre parapet with dark coping, brick pilasters.
Footprint OSM polygon 43m long diagonal strip: short NE edge (12.4m) taken
as street front (matches 3-bay photo width), long body extending SW as
ice/coal warehouse volume, flat roof behind parapet. Side/rear fenestration
unseen - sparse small windows + rear loading door inferred, flagged.
Heights by photo: wall 4.6, front parapet 5.4 (manifest area-default 5.0)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'23e39828-5d43-4596-b16c-78ed8c62486a','version':1,
  'outline':[[-108.4975373,45.7856441],[-108.4976276,45.7857364],[-108.4979681,45.7855743],[-108.4980228,45.7855483],[-108.4980637,45.7855902],[-108.4981252,45.7855609],[-108.4979939,45.7854268],[-108.4975373,45.7856441]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100010218", "23e39828-5d43-4596-b16c-78ed8c62486a"
WALLH, PARAPET = 4.6, 5.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    n = len(pts)
    for i in range(n):
        a, c = pts[i], pts[(i+1)%n]
        B.wall(a,c,WALLH)
        B.strip(a,c,0,0.85,"accent",0.06)          # stone base (dark)
        B.strip(a,c,WALLH-0.25,WALLH,"wall",0.1)   # corbel band
    # flat roof cap (fan)
    cx = sum(p[0] for p in pts)/n; cy = sum(p[1] for p in pts)/n
    for i in range(n):
        g.triangle("roof",P([cx,cy],WALLH-0.05),P(pts[i],WALLH-0.05),P(pts[(i+1)%n],WALLH-0.05))
    # front = NE short edge pts[0]->pts[1]
    f = (pts[0], pts[1])
    def sub(t0,t1):
        return ([f[0][0]+(f[1][0]-f[0][0])*t0, f[0][1]+(f[1][1]-f[0][1])*t0],
                [f[0][0]+(f[1][0]-f[0][0])*t1, f[0][1]+(f[1][1]-f[0][1])*t1])
    # stepped parapet: corners + centre gable step higher
    for t0,t1,h in [(0,0.14,5.15),(0.14,0.36,4.95),(0.36,0.64,PARAPET),(0.64,0.86,4.95),(0.86,1.0,5.15)]:
        a,c = sub(t0,t1); B.wall(a,c,h,"wall",WALLH-0.05,0.02)
        B.strip(a,c,h-0.16,h,"accent",0.07)        # dark coping
    # pilasters
    for t in (0.045,0.36,0.64,0.955):
        B.rect(f[0],f[1],t,0.75,0.85,4.95,mat="wall",trim=False,mullions=0)
        # dark vertical motif on pilaster (photo)
        B.poly(f[0],f[1],t,0.34,[(-.5,4.35),(.5,4.35),(.5,4.75),(-.5,4.75)],"accent",0.09)
        B.poly(f[0],f[1],t,0.12,[(-.5,3.7),(.5,3.7),(.5,4.35),(-.5,4.35)],"accent",0.09)
    # recessed dark-brick panels in parapet zone (outline only)
    for t,w in [(0.25,2.5),(0.5,2.7),(0.75,2.5)]:
        B.poly(f[0],f[1],t,w,[(-.5,4.08),(.5,4.08),(.5,4.18),(-.5,4.18)],"accent",0.09)
        B.poly(f[0],f[1],t,w,[(-.5,4.70),(.5,4.70),(.5,4.80),(-.5,4.80)],"accent",0.09)
        for dt in (-w/2/12.38, w/2/12.38):
            B.poly(f[0],f[1],t+dt,0.1,[(-.5,4.08),(.5,4.08),(.5,4.80),(-.5,4.80)],"accent",0.09)
    # storefront windows + transoms, soldier lintels
    for t in (0.25,0.75):
        B.rect(f[0],f[1],t,3.2,0.95,3.05,mullions=1)
        B.rect(f[0],f[1],t,3.2,3.15,3.85,mullions=3)
        B.rect(f[0],f[1],t,3.3,3.82,4.02,mat="accent",trim=False,mullions=0)
    # centre double door + transom
    B.door(f[0],f[1],0.5,w=1.9,h0=0.12,h1=2.85,double=True,transom=False)
    B.rect(f[0],f[1],0.5,2.2,3.0,3.78,mullions=3)
    B.rect(f[0],f[1],0.5,2.4,3.82,4.02,mat="accent",trim=False,mullions=0)
    B.steps(f[0],f[1],0.5,w=2.4,top=0.14,n=1)
    # long side walls: sparse small industrial windows (INFERRED, unseen)
    for i in (1,6):  # NW long edge pts1->pts2 ; SE long edge pts6->pts0
        a,c = pts[i], pts[(i+1)%n]
        for t in (0.18,0.38,0.58,0.78):
            B.rect(a,c,t,1.1,2.2,3.6,mullions=1)
    # rear loading door (inferred) on SW short-ish edge pts5->pts6
    B.door(pts[5],pts[6],0.5,w=2.6,h0=0.1,h1=3.2,double=True,transom=False)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Crystal Ice & Fuel Company",GERS,B,
      [0.80,0.63,0.40,1],[0.35,0.33,0.31,1],[0.30,0.20,0.16,1],WALLH,PARAPET,
      "Manual bespoke. NPS PDFs Unknown Asset (not digitized); 2025 Commons front photo viewed. Buff brick 1-story, stone base, 3-bay storefront, dark-brick parapet panels/motifs, stepped centre parapet 5.4m wall 4.6m by photo. OSM 43m strip footprint used, NE short edge as front; side/rear fenestration inferred flagged. No generator, no photo textures.",
      texture="brick")

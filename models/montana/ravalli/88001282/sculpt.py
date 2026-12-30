#!/usr/bin/env python3
"""MANUAL bespoke: Gill, Sherman, House (88001282), Hamilton, 605 N 3rd.
Read S7 + Photos p.1. c.1907 one-story cut-stone (bluish-gray volcanic ash
block) modified four-square, truncated hip roof (asphalt, metal flashing),
prominent angle bay addressing 3rd St (east) with own gable, full eave
return, clapboard gable, diamond vent, scroll brackets; low front porch on
columns; windows flattened keystone arches, 1/1, concrete sills; frieze
board + moulded fascia; very narrow gable dormer south; lean-to carport
south on 4x4 posts, corrugated metal roof; metal stove chimney on hip.
Footprint 15.9x12.7m includes carport+porch+bay; model fills it with
main block west, bay/porch east, carport south. Overture eave 4.5/total
6.71: eave kept-ish 3.9 wall + truncated hip top 6.1 by photo.
Local x east (front), y north; translated (1.0,0.8).
"""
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'63af0443-3d4e-471e-a070-86d5387a13ce','version':2,
  'outline':[[-114.159772,46.2526487],[-114.1597627,46.2525728],[-114.1596837,46.2525774],[-114.1596798,46.2525459],[-114.1595925,46.252551],[-114.1595963,46.252582],[-114.1595774,46.2525831],[-114.1595812,46.252614],[-114.1595652,46.2526149],[-114.1595709,46.2526606],[-114.159772,46.2526487]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "88001282", "63af0443-3d4e-471e-a070-86d5387a13ce"
EAVE, TOP = 3.9, 6.1

def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def walls(x0,x1,y0,y1,h0,h1,mat="wall"):
        ref=[(x0+x1)/2,(y0+y1)/2]
        for a,b in [([x0,y0],[x1,y0]),([x1,y0],[x1,y1]),([x1,y1],[x0,y1]),([x0,y1],[x0,y0])]:
            B.wall(a,b,h1,mat,h0,0.0,ref)
        return ref
    # main stone block x[-5.5,3.5] y[-4,4]
    refM=walls(-5.5,3.5,-4,4,0,EAVE)
    for a,b in [([-5.5,-4],[3.5,-4]),([3.5,-4],[3.5,4]),([3.5,4],[-5.5,4]),([-5.5,4],[-5.5,-4])]:
        B.strip(a,b,EAVE-0.32,EAVE-0.08,"trim",0.09,refM)  # frieze board
        B.strip(a,b,EAVE-0.08,EAVE+0.06,"trim",0.16,refM)  # moulded fascia
    # truncated hip: slopes to flat top rect, metal flashing cap edge
    x0,x1,y0,y1=-5.85,3.85,-4.35,4.35
    tx0,tx1,ty0,ty1=-3.4,1.6,-1.9,1.9
    for a,b,c,d in [(([x0,y0],EAVE),([x1,y0],EAVE),([tx1,ty0],TOP),([tx0,ty0],TOP)),
                    (([x1,y1],EAVE),([x0,y1],EAVE),([tx0,ty1],TOP),([tx1,ty1],TOP)),
                    (([x1,y0],EAVE),([x1,y1],EAVE),([tx1,ty1],TOP),([tx1,ty0],TOP)),
                    (([x0,y1],EAVE),([x0,y0],EAVE),([tx0,ty0],TOP),([tx0,ty1],TOP))]:
        g.quad("roof",P(a[0],a[1]),P(b[0],b[1]),P(c[0],c[1]),P(d[0],d[1]),u=4,v=2)
    B.box_at([(tx0+tx1)/2,0],(tx1-tx0,0.14,ty1-ty0),TOP+0.03,"roof")
    # metal stove chimney pipe on upper hip
    B.column([-0.6,0.8],0.09,TOP-0.4,TOP+0.85,seg=10)
    B.box_at([-0.6,0.8],(0.34,0.1,0.34),TOP+0.9,"trim")
    # --- angle bay east, north half: stone projection, gable to street
    refB=walls(3.5,4.85,0.7,4.0,0,3.55)
    g.triangle("trim",P([4.85,0.7],3.55),P([4.85,4.0],3.55),P([4.85,2.35],5.4))  # clapboard gable
    # diamond vent
    B.poly_on_face([4.85,0.7],[4.85,4.0],0.5,0.55,
                   [(0,4.62),(0.5,4.32),(0,4.02),(-0.5,4.32)],"accent",0.09,refB)
    g.quad("roof",P([5.15,0.35],3.62),P([5.15,2.35],5.22),P([2.6,2.35],5.22),P([2.6,0.35],3.62),u=3,v=1)
    g.quad("roof",P([5.15,2.35],5.22),P([5.15,4.35],3.62),P([2.6,4.35],3.62),P([2.6,2.35],5.22),u=3,v=1)
    for yy in (0.85,3.85):  # scroll brackets under bay gable eaves
        B.box_at([4.95,yy],(0.16,0.55,0.16),3.25,"trim")
        B.box_at([4.8,yy],(0.42,0.14,0.14),3.5,"trim")
    for t in (0.28,0.72):  # bay front windows, keystone arches
        B.arch([4.85,0.7],[4.85,4.0],t,0.9,1.15,2.8,ref=refB)
    B.arch([3.5,4.0],[4.85,4.0],0.5,0.8,1.0,2.85,ref=refB)   # bay north side
    B.arch([4.85,0.7],[3.5,0.7],0.5,0.8,1.0,2.85,ref=refB)   # bay south side
    # --- front porch east, south half, low on columns, extends to carport
    B.box_at([4.35,-1.65],(1.7,0.3,4.7),0.15,"trim")
    g.quad("roof",P([5.45,-4.15],2.85),P([5.45,0.85],2.85),P([3.4,0.85],3.45),P([3.4,-4.15],3.45),u=3,v=1)
    g.triangle("roof",P([5.45,-4.15],2.85),P([3.4,-4.15],3.45),P([3.4,-4.15],2.85))
    for yy in (-3.85,-1.65,0.55):
        B.column([5.15,yy],0.11,0.3,2.85,seg=10)
    east=([3.5,-4],[3.5,0.7])
    B.door(east[0],east[1],0.72,w=0.98,h0=0.3,h1=2.55,ref=refM,transom_h=0.3)
    B.arch(east[0],east[1],0.28,0.95,1.0,2.9,ref=refM)
    B.steps(east[0],east[1],0.72,w=1.5,top=0.3,nsteps=2,ref=refM)
    # side/rear windows keystone arches
    for t in (0.25,0.6):  # north
        B.arch([-5.5,4],[3.5,4],t,0.9,1.0,2.9,ref=refM)
    for t in (0.3,0.7):   # west rear
        B.arch([-5.5,4],[-5.5,-4],t,0.9,1.0,2.9,ref=refM)
    B.arch([-5.5,-4],[0.5,-4],0.35,0.9,1.0,2.9,ref=refM)  # south, beside carport
    # --- very narrow gable dormer projecting south
    walls(-3.1,-2.1,-4.45,-2.6,3.6,5.0)
    g.triangle("trim",P([-3.1,-4.45],5.0),P([-2.1,-4.45],5.0),P([-2.6,-4.45],5.62))
    g.quad("roof",P([-3.3,-4.7],4.95),P([-2.6,-4.7],5.75),P([-2.6,-2.2],5.75),P([-3.3,-2.2],4.95),u=1,v=1)
    g.quad("roof",P([-2.6,-4.7],5.75),P([-1.9,-4.7],4.95),P([-1.9,-2.2],4.95),P([-2.6,-2.2],5.75),u=1,v=1)
    B.window([-3.1,-4.45],[-2.1,-4.45],0.5,0.55,3.85,4.85,ref=[-2.6,-3.5])
    # --- lean-to carport south on 4x4 posts, corrugated roof
    g.quad("roof",P([-4.6,-7.6],2.55),P([5.45,-7.6],2.55),P([5.45,-3.9],3.3),P([-4.6,-3.9],3.3),u=5,v=2)
    for x in (-4.3,-1.2,1.9,5.15):
        B.box_at([x,-7.35],(0.14,2.55,0.14),1.27,"trim")
    B.box_at([5.15,-5.6],(0.14,2.9,0.14),1.45,"trim")
    for bucket in g.materials.values():
        v=bucket["positions"]
        for i in range(0,len(v),3):
            v[i]+=1.0; v[i+2]-=0.8
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("stone"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Gill, Sherman, House","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.58,0.62,0.66,1],"roofColor":[0.30,0.29,0.28,1],"accentColor":[0.16,0.19,0.22,1],
      "eaveHeightM":EAVE,"totalHeightM":7.0,
      "heightNote":"Manual from S7+photo p.1; stone eave 3.9/truncated-hip top 6.1/stove pipe 7.0 (Overture 4.5/6.71 approx). Footprint incl. carport/porch/bay."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()

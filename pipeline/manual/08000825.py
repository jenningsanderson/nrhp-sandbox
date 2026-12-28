#!/usr/bin/env python3
"""MANUAL bespoke model: Charles A. Broadwater House (08000825), Helena, 1890.
Read Section 7 (.cache-nrhp-text/08000825.txt incl. continuation pp.1-3).
Photos PDF is the NPS not-yet-digitized placeholder (viewed p.1) - NO usable
photo; sculpted from text only and labeled as such. NOT generic generator.
Evidence: 2.5-story Shingle Style, oriented N-S, faces east to Williams St,
steep wood-shingle gable (gable ends N/S: south gable-end casement), sandstone
foundation/wide wood watertable, irregular plan; ground novelty siding +
sandstone NE corner/left facade, wide belt course, 2nd story slightly flared
octagon shingles no corner boards; corniced partially-returned eaves, wide
fascia/beveled soffits; dormer right (north) of facade w/ conical roof,
squarebutt shingles, 6-light fixed window; south wall dormer gabled/octagon;
3 small circle stained-glass windows central facade, heavy lug surrounds;
central gable vestibule (enclosed, pediment scrollwork, novelty siding,
sandstone lower, granite-riser steps, double paneled doors 2 lights each),
window north of entry; north cutaway porch enclosed (sandstone lower, granite
lintel, casement + rounded 4-light fanlight); freestanding facade sandstone
chimney left (south) of vestibule + north-elevation sandstone chimney;
rounded sandstone bay, rounded mansard wood-shingle roof, 3 bowed 2-light
fixed w/ stained headers; 2 small round-arch stained windows flanking
fireplace; south picture window + gable casement; north cellar vestibule west
end (sandstone, shingle gable); rear (west) turret south of roof, conical
wood-shingle roof, octagon shingles, 2-light fixed, floral tin finial; rear
north wall dormer + connecting shed dormer (2 casements); rear recessed porch
4 bays sandstone pilasters/lower walls, 3 infilled novelty + 3-light
casements, French doors south-of-center w/ sidelights, granite/sandstone
steps. Garage/well house/fence excluded (separate/noncontributing).
FOOTPRINT: Overture/OSM rectangle 6.96x14.48m - simplified vs irregular plan;
vestibule/bay/turret/porch projections built per text beyond rectangle
(FLAGGED). Heights: ML 5.44m ~below eave; eave 6.1/ridge 10.0 by 2.5-story
steep-gable proportion (generic total 10.19 similar). x=east,y=north.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_common import Builder, footprint, ROOT
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "08000825", "4a4a2978-94bc-4095-adf1-865b14eef1ae"
pts, _ = footprint(GERS); B = Builder(pts)
EAVE, RIDGE, BELT = 6.1, 10.0, 3.15
def gl(x, y, h): return [x, h, -y]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])
class F:
    def __init__(self, a, b, ref): self.a, self.b, self.ref = list(a), list(b), tuple(ref); self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.95, h0=1.15, h1=2.65, mullions=1):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mullions=mullions, ref=self.ref)
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def disc(self, s, d, hc, mat="accent"):
        B.disc(self.a, self.b, s/self.L, d+0.22, hc, "trim", 0.06, ref=self.ref)
        B.disc(self.a, self.b, s/self.L, d, hc, mat, 0.09, ref=self.ref)
    def arch(self, s, w=0.55, h0=1.5, h1=2.6): B.arch(self.a, self.b, s/self.L, w, h0, h1, ref=self.ref)
def box(x0, x1, y0, y1, h1, mat="wall", h0=0.0):
    c = ((x0+x1)/2, (y0+y1)/2); cs = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for i in range(4): B.wall(list(cs[i]), list(cs[(i+1)%4]), h1, mat, h0, 0.0, c)
def build():
    # main mass: novelty-siding ground, flared shingle upper, belt, watertable
    box(-3.48, 3.48, -7.24, 7.24, BELT)
    box(-3.66, 3.66, -7.42, 7.42, EAVE, h0=BELT)
    for a, b, r in [((3.48,-7.24),(3.48,7.24),(0,0)), ((-3.48,7.24),(-3.48,-7.24),(0,0)),
                    ((-3.48,7.24),(3.48,7.24),(0,0)), ((3.48,-7.24),(-3.48,-7.24),(0,0))]:
        f = F(a, b, r); f.strip(0, 0.55, "trim", 0.06); f.strip(0.55, 0.72, "trim", 0.12)
    for a, b in [((3.66,-7.42),(3.66,7.42)), ((-3.66,7.42),(-3.66,-7.42)),
                 ((-3.66,7.42),(3.66,7.42)), ((3.66,-7.42),(-3.66,-7.42))]:
        f = F(a, b, (0,0)); f.strip(BELT-0.14, BELT+0.10, "trim", 0.10); f.strip(EAVE-0.30, EAVE, "trim", 0.14)
    # steep gable roof, ridge N-S; gable ends + partial returns
    quad("roof", [(4.05,-7.75,EAVE),(0,-7.75,RIDGE),(0,7.75,RIDGE),(4.05,7.75,EAVE)])
    quad("roof", [(-4.05,7.75,EAVE),(0,7.75,RIDGE),(0,-7.75,RIDGE),(-4.05,-7.75,EAVE)])
    tri("wall", [(-3.66,7.42,EAVE),(3.66,7.42,EAVE),(0,7.42,RIDGE)])
    tri("wall", [(3.66,-7.42,EAVE),(-3.66,-7.42,EAVE),(0,-7.42,RIDGE)])
    # EAST facade (s from south): sandstone bay S, chimney, vestibule, window N
    east = F((3.48,-7.24),(3.48,7.24),(0,0)); eastU = F((3.66,-7.42),(3.66,7.42),(0,0))
    east.rect(1.15, 2.3, 0.55, BELT, "trim", 0.05)          # sandstone lower S
    east.rect(13.55, 1.9, 0.55, BELT, "trim", 0.05)         # sandstone NE corner
    # rounded bay south: cylinder + rounded mansard (tapered cylinder)
    B.g.cylinder("trim", [3.55, 0.45, 4.55], 1.32, 2.55, segments=18)   # plan y=-4.55
    B.g.cylinder("roof", [3.55, 3.0, 4.55], 1.48, 0.75, segments=18, radius_top=0.92)
    for ang in (-0.65, 0, 0.65):  # 3 bowed windows on bay
        cx, cy = 3.55+1.34*math.cos(ang), -4.55+1.34*math.sin(ang)
        a = [cx-1.34*math.sin(ang)*0.42, cy+1.34*math.cos(ang)*0.42]
        b = [cx+1.34*math.sin(ang)*0.42, cy-1.34*math.cos(ang)*0.42]
        # orient segment tangent; ref inside bay
        B.window(a, b, 0.5, 0.72, 1.25, 2.72, mullions=1, ref=(3.55,-4.55))
        B.rect(a, b, 0.5, 0.72, 2.45, 2.72, "accent", 0.10, (3.55,-4.55))  # stained header
    # freestanding sandstone chimney south of vestibule + round-arch windows
    B.box_at([3.95,-2.75], [0.72,10.3,0.72], 5.15, mat="trim")
    B.box_at([3.95,-2.75], [0.95,0.22,0.95], 10.4, mat="trim")
    east.arch(4.35); east.arch(6.15)
    east.rect(4.35, 0.6, 0.45, 1.05, "accent", 0.06)        # cellar opening, boarded
    # central vestibule projecting east
    box(3.48, 5.05, -1.15, 1.15, 3.35)
    vf = F((5.05,-1.15),(5.05,1.15),(4.2,0)); vf.strip(0,1.05,"trim",0.05)
    quad("roof", [(5.35,-1.45,3.35),(5.35,0,4.65),(3.35,0,4.65),(3.35,-1.45,3.35)])
    quad("roof", [(3.35,1.45,3.35),(3.35,0,4.65),(5.35,0,4.65),(5.35,1.45,3.35)])
    tri("wall", [(5.05,-1.15,3.35),(5.05,1.15,3.35),(5.05,0,4.65)])
    vf.disc(1.15, 0.5, 3.95, "trim")                        # scrollwork insert (simplified)
    B.door(vf.a, vf.b, 0.5, w=1.55, h0=0.55, h1=2.75, ref=vf.ref)
    vf.rect(1.15, 1.3, 2.05, 2.62, "accent", 0.10)          # door lights
    B.steps(vf.a, vf.b, 0.5, w=2.0, top=0.55, nsteps=3, ref=vf.ref)
    for sgn in (-1,1):
        vs = F((3.48,sgn*1.15),(5.05,sgn*1.15),(4.2,0)); vs.strip(0,1.05,"trim",0.05); vs.win(0.8,0.65,1.5,2.5)
    east.win(9.35, 1.0, 1.2, 2.7)                           # window north of entry
    east.win(12.9, 0.95, 1.2, 2.7, mullions=0)
    # upper east: 3 circle stained windows central + casements
    for s in (6.35, 7.24, 8.13): eastU.disc(s, 0.58, 5.62)
    eastU.win(2.2, 0.9, 4.0, 5.55, mullions=1); eastU.win(11.6, 0.9, 4.0, 5.55, mullions=1)
    eastU.win(13.7, 0.85, 4.0, 5.55, mullions=0)
    # conical-roof dormer north of facade (right) on east slope
    B.g.cylinder("wall", [2.85, 5.45, -4.85], 1.0, 2.0, segments=14)  # y=+4.85
    B.g.cone("roof", [2.85, 7.45, -4.85], 1.28, 1.6, segments=14)
    df = F((3.82,4.1),(3.82,5.6),(2.85,4.85)); df.win(0.75,0.85,5.9,7.15,mullions=2)
    # NORTH elevation: chimney, enclosed cutaway porch NE, cellar vestibule W
    north = F((-3.48,7.24),(3.48,7.24),(0,0)); northU = F((-3.66,7.42),(3.66,7.42),(0,0))
    B.box_at([-1.55,7.62], [0.95,10.35,0.8], 5.18, mat="trim")
    B.box_at([-1.55,7.62], [1.18,0.22,1.0], 10.42, mat="trim")
    north.rect(6.15, 1.7, 0.55, 1.35, "trim", 0.07)         # porch sandstone lower
    north.win(6.15, 1.25, 1.55, 2.75, mullions=1)
    B.arch(north.a, north.b, 6.15/north.L, 1.25, 2.78, 3.35, ref=north.ref)  # fanlight
    north.win(3.55, 0.9, 1.2, 2.7, mullions=0)
    northU.win(2.0, 0.9, 4.0, 5.55); northU.win(5.3, 0.9, 4.0, 5.55)
    northU.disc(3.66, 0.55, 7.6)                            # gable circle (inferred)
    box(-3.3, -1.9, 7.24, 8.35, 2.35, mat="trim")           # cellar vestibule
    quad("roof", [(-3.5,8.55,2.35),(-2.6,8.55,3.25),(-2.6,7.1,3.25),(-3.5,7.1,2.35)])
    quad("roof", [(-1.7,7.1,2.35),(-2.6,7.1,3.25),(-2.6,8.55,3.25),(-1.7,8.55,2.35)])
    tri("wall", [(-3.3,8.35,2.35),(-1.9,8.35,2.35),(-2.6,8.35,3.25)])
    cf = F((-3.3,8.35),(-1.9,8.35),(-2.6,7.6)); cf.rect(0.7,0.85,0.25,1.95,"accent",0.07)
    # SOUTH elevation: picture window, wall dormer w/ casement
    south = F((3.48,-7.24),(-3.48,-7.24),(0,0)); southU = F((3.66,-7.42),(-3.66,-7.42),(0,0))
    south.win(3.48, 1.9, 1.05, 2.75, mullions=0)
    south.win(1.15, 0.85, 1.2, 2.65); south.win(5.85, 0.85, 1.2, 2.65)
    box(-1.05, 1.05, -8.05, -7.05, 7.55, h0=5.2)            # south wall dormer
    quad("roof", [(1.3,-8.3,7.55),(0,-8.3,8.55),(0,-6.9,8.55),(1.3,-6.9,7.55)])
    quad("roof", [(-1.3,-6.9,7.55),(0,-6.9,8.55),(0,-8.3,8.55),(-1.3,-8.3,7.55)])
    tri("wall", [(1.05,-8.05,7.55),(-1.05,-8.05,7.55),(0,-8.05,8.55)])
    sf = F((1.05,-8.05),(-1.05,-8.05),(0,-7.4)); sf.win(1.05,0.95,5.75,7.15,mullions=1)
    southU.win(1.3, 0.85, 4.0, 5.45); southU.win(6.0, 0.85, 4.0, 5.45)
    # WEST rear: recessed porch 4 bays, French doors, turret, dormers
    west = F((-3.48,7.24),(-3.48,-7.24),(0,0)); westU = F((-3.66,7.42),(-3.66,-7.42),(0,0))
    quad("roof", [(-4.75,-7.3,3.25),(-3.55,-7.3,4.35),(-3.55,7.3,4.35),(-4.75,7.3,3.25)])  # roof extended over porch
    for i in range(5):  # sandstone pilasters delineating 4 bays (s from north)
        west.rect(1.9+i*2.75, 0.34, 0.35, 3.25, "trim", 0.16)
    for s in (3.28, 6.03, 11.53):  # 3 infilled bays: novelty + 3-light casement
        west.rect(s, 2.3, 0.35, 1.05, "trim", 0.07); west.rect(s, 2.3, 1.05, 3.25, "wall", 0.04); west.win(s, 1.55, 1.55, 2.85, mullions=2)
    west.rect(8.78, 2.3, 0.35, 1.25, "trim", 0.07)
    B.door(west.a, west.b, 8.78/west.L, w=1.5, h0=0.45, h1=2.8, ref=west.ref)  # French doors
    west.rect(8.78, 1.35, 0.65, 2.6, "accent", 0.10)
    west.win(7.75, 0.45, 0.65, 2.6, mullions=0); west.win(9.81, 0.45, 0.65, 2.6, mullions=0)  # sidelights
    B.steps(west.a, west.b, 8.78/west.L, w=2.1, top=0.45, nsteps=3, ref=west.ref)
    west.win(13.85, 0.9, 1.2, 2.7, mullions=1)              # extreme north rear casement
    westU.win(2.0, 0.9, 4.0, 5.55); westU.win(12.6, 0.9, 4.0, 5.55)
    # turret south of rear roof + finial
    B.g.cylinder("wall", [-2.75, 5.9, 5.55], 1.05, 2.9, segments=16)  # y=-5.55
    B.g.cone("roof", [-2.75, 8.8, 5.55], 1.32, 1.85, segments=16)
    B.g.cone("accent", [-2.75, 10.55, 5.55], 0.16, 0.55, segments=8)
    tf = F((-3.78,-6.15),(-3.78,-4.95),(-2.75,-5.55)); tf.win(0.6,0.7,6.7,7.9,mullions=1)
    # rear north wall dormer + shed dormer between
    box(-3.55, -2.15, 4.15, 6.05, 7.7, h0=5.6)
    quad("roof", [(-3.8,6.3,7.7),(-3.8,5.1,8.6),(-2.0,5.1,8.6),(-2.0,6.3,7.7)])
    quad("roof", [(-2.0,3.9,7.7),(-2.0,5.1,8.6),(-3.8,5.1,8.6),(-3.8,3.9,7.7)])
    tri("wall", [(-3.55,6.05,7.7),(-3.55,4.15,7.7),(-3.55,5.1,8.6)])
    wf = F((-3.55,6.05),(-3.55,4.15),(-2.8,5.1)); wf.win(0.95,0.9,6.05,7.25,mullions=1)
    quad("roof", [(-3.95,-3.6,6.55),(-2.35,-3.6,7.85),(-2.35,3.9,7.85),(-3.95,3.9,6.55)])  # shed dormer roof
    sf2 = F((-3.85,3.9),(-3.85,-3.6),(-2.8,0)); sf2.rect(3.75,7.5,5.55,6.6,"wall",0.02)
    sf2.win(2.2,1.1,5.65,6.6,mullions=1); sf2.win(5.3,1.1,5.65,6.6,mullions=1)
    return B
def main():
    model = {"slug": REF, "name": "Broadwater, Charles A., House", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP Photos PDF not digitized (placeholder) - text only", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.50,0.42,0.33,1], "roofColor": [0.33,0.28,0.23,1], "accentColor": [0.17,0.30,0.32,1],
             "eaveHeightM": EAVE, "totalHeightM": 11.1,
             "heightNote": "Manual text-only model (Photos PDF placeholder, no usable photo); eave 6.1m ridge 10.0m turret finial 11.1m by 2.5-story steep-gable proportion; Overture ML 5.44m below eave. Footprint rectangle simplified vs irregular plan - projections per text flagged."}
    bm.facade_texture = plain_texture("clapboard"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()

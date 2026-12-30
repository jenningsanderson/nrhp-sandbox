#!/usr/bin/env python3
"""MANUAL bespoke: Kent Dairy Round Barn (95000381), Red Lodge, 1939-41.
Read nomination text + Photos pp.1,3,5,7 (east/north/south/west facades),
captions pp.2,4,6,8, historic pp.19,21,23,25. Evidence: true round 2-story
red brick barn, inside diameter 60ft, walls 16ft high 13in thick, 25 square
windows 1st floor + 12 2nd at regular intervals, original gambrel 3-pitch
roof replaced 1967-68 by lower conical asphalt roof (modelled, as in 1993
photos), total height approx 33ft, smaller replacement cupola, entrances
E/N/S(milkhouse) 1st floor and SE/NE/W 2nd floor, exterior stairs + roof
overhang at SE upper entrance, enclosed east entrance 8x10ft, milkhouse
one-story rectangular 37x24ft + 13ft addition south, 8ft brick walls, shed
roof. Footprint (OSM) is circle + east entry + SSW milkhouse wing; barn
centre/radius fitted to footprint arc (diameter ~20.2m vs text ~18.9m
outside - flagged). Heights from text override manifest (eave 4.88m,
total ~10.1m incl cupola vs manifest 11.98m area-default).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'83365781-ed6c-4f02-85c4-fd843525c60f','version':1,
  'outline':[[-109.2419806,45.2193859],[-109.241953,45.219364],[-109.242015,45.2192489],[-109.241915,45.2192221],[-109.2418478,45.2193469],[-109.2417919,45.2193625],[-109.241756,45.2193954],[-109.2417098,45.2193892],[-109.241702,45.2194184],[-109.2417512,45.2194249],[-109.2417599,45.2194615],[-109.2417881,45.2194964],[-109.2418521,45.2195172],[-109.2418976,45.2195202],[-109.2419358,45.2195113],[-109.241976,45.2194945],[-109.2419967,45.2194727],[-109.2420116,45.2194452],[-109.2420033,45.2194133],[-109.2419806,45.2193859]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95000381", "83365781-ed6c-4f02-85c4-fd843525c60f"
C = (0.4, 3.4); R = 10.1; EAVE = 4.88; TOTAL = 10.1

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # round brick wall + eave ring
    g.cylinder("wall", [C[0], 0, -C[1]], R, EAVE, segments=56)
    g.cylinder("trim", [C[0], EAVE-0.22, -C[1]], R+0.16, 0.22, segments=56)
    g.cylinder("trim", [C[0], 0, -C[1]], R+0.08, 0.35, segments=56)  # concrete base
    def tangent(deg, half=0.85):
        a = math.radians(deg)
        cx, cy = C[0]+R*math.cos(a), C[1]+R*math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)
        return [cx-tx*half, cy-ty*half], [cx+tx*half, cy+ty*half]
    # 25 lower square windows, skipping E entry(0), N door(90), SE stair(-50), milkhouse(-95..-125)
    for i in range(25):
        deg = i*360/25 + 7
        d = ((deg+180) % 360)-180
        if abs(d) < 11 or abs(d-90) < 11 or abs(d+50) < 10 or -128 < d < -88:
            continue
        a, bb = tangent(deg)
        B.rect(a, bb, 0.5, 0.95, 1.55, 2.5, mullions=1)
    # 12 upper square windows, skipping SE upper door
    for i in range(12):
        deg = i*30 + 15
        d = ((deg+180) % 360)-180
        if abs(d+45) < 14:
            continue
        a, bb = tangent(deg, 0.65)
        B.rect(a, bb, 0.5, 0.72, 3.75, 4.45, mullions=1)
    # low conical replacement roof (1967-68) + small cupola
    g.cylinder("roof", [C[0], EAVE, -C[1]], R+0.38, 3.85, segments=56, radius_top=1.05)
    g.cylinder("accent", [C[0], EAVE+3.8, -C[1]], 0.92, 0.85, segments=8)
    for i in range(8):  # cupola windows
        a, bb = tangent(i*45, 0.3)
        # place on cupola: shrink tangent segment to cupola radius
        aa = math.radians(i*45)
        cx, cy = C[0]+0.94*math.cos(aa), C[1]+0.94*math.sin(aa)
        tx, ty = -math.sin(aa), math.cos(aa)
        B.rect([cx-tx*0.3, cy-ty*0.3], [cx+tx*0.3, cy+ty*0.3], 0.5, 0.38, EAVE+3.95, EAVE+4.5, mullions=0)
    g.cone("roof", [C[0], EAVE+4.6, -C[1]], 1.18, 0.62, segments=8)
    # east enclosed entry vestibule 8x10ft, white front, gambrel-ish gable (photo p.1)
    ex0, ex1, ey0, ey1, eh = 9.6, 13.9, -0.85, 3.65, 2.9
    for seg in [([ex1,ey0],[ex1,ey1]), ([ex1,ey1],[ex0,ey1]), ([ex0,ey0],[ex1,ey0])]:
        B.wall(seg[0], seg[1], eh, "trim", 0, 0)
    B.door([ex1,ey0],[ex1,ey1], 0.5, w=1.05, h0=0.12, h1=2.25, transom=False)
    B.rect([ex1,ey0],[ex1,ey1], 0.5, 2.6, 2.42, 2.78, mat="trim", trim=False, mullions=0)  # sign band
    # gambrel gable front + roof slopes back to barn
    g.quad("roof", P([ex0,ey0-0.25],eh), P([ex1+0.25,ey0-0.25],eh),
           P([ex1+0.25,(ey0+ey1)/2],eh+0.95), P([ex0,(ey0+ey1)/2],eh+0.95), u=2, v=1)
    g.quad("roof", P([ex1+0.25,ey1+0.25],eh), P([ex0,ey1+0.25],eh),
           P([ex0,(ey0+ey1)/2],eh+0.95), P([ex1+0.25,(ey0+ey1)/2],eh+0.95), u=2, v=1)
    g.triangle("trim", P([ex1,ey0],eh), P([ex1,ey1],eh), P([ex1,(ey0+ey1)/2],eh+0.95))
    # north door with arched canopy (photo p.3)
    a, bb = tangent(90, 1.0)
    B.door(a, bb, 0.5, w=1.1, h0=0.15, h1=2.35, transom=False)
    nc = (C[0], C[1]+R)
    g.box("roof", [nc[0], 2.85, -(nc[1]+0.75)], [2.5, 0.14, 1.7])
    for dx in (-1.05, 1.05):
        B.column(nc[0]+dx, nc[1]+1.35, 0, 2.8, r=0.07)
    B.steps(a, bb, 0.5, w=1.8, top=0.3, n=2)
    # SE upper door, balcony + exterior stair down toward milkhouse (photo p.1)
    a, bb = tangent(-50, 1.0)
    B.door(a, bb, 0.5, w=1.05, h0=2.55, h1=4.6, transom=False)
    ang = math.radians(-50)
    bx, by = C[0]+(R+0.85)*math.cos(ang), C[1]+(R+0.85)*math.sin(ang)
    g.box("trim", [bx, 2.45, -by], [1.9, 0.16, 1.9], yaw=-ang)
    g.box("roof", [bx, 4.85, -by], [2.3, 0.14, 2.3], yaw=-ang)  # roof overhang
    for i in range(9):  # stair descending south-west along wall
        aa = math.radians(-56 - i*3.2)
        sx, sy = C[0]+(R+0.8)*math.cos(aa), C[1]+(R+0.8)*math.sin(aa)
        g.box("trim", [sx, 2.25-i*0.26, -sy], [1.0, 0.13, 0.62], yaw=-aa)
    # milkhouse wing SSW: footprint polygon, 8ft walls, shed roof
    wing = [[-7.19,-0.98], [-9.89,-16.12], [-2.05,-19.08], [3.22,-5.29]]
    for k in range(4):
        seg = (wing[k], wing[(k+1)%4])
        B.wall(seg[0], seg[1], 2.55, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.3, "trim", 0.06)
    # shed roof slab, slight pitch, overhang by scaling about wing centroid
    wc = (sum(p[0] for p in wing)/4, sum(p[1] for p in wing)/4)
    roof_pts = [[wc[0]+(p[0]-wc[0])*1.045, wc[1]+(p[1]-wc[1])*1.045] for p in wing]
    g.quad("roof", P(roof_pts[0],3.15), P(roof_pts[1],2.8), P(roof_pts[2],2.8), P(roof_pts[3],3.15), u=4, v=3)
    east = (wing[3], wing[2]); west = (wing[1], wing[0]); south = (wing[1], wing[2])
    for t in (0.22, 0.45, 0.68, 0.88):
        B.rect(east[0], east[1], t, 1.05, 1.15, 2.1, mullions=1)
    for t in (0.3, 0.55, 0.8):
        B.rect(west[0], west[1], t, 1.05, 1.15, 2.1, mullions=1)
    B.door(south[0], south[1], 0.5, w=1.05, h0=0.12, h1=2.25, transom=False)
    B.rect(south[0], south[1], 0.82, 0.9, 1.2, 2.05, mullions=1)
    # milkhouse chimney (photo p.7)
    g.box("wall", [-4.6, 3.55, 13.8], [0.65, 1.5, 0.65])
    g.box("trim", [-4.6, 4.32, 13.8], [0.82, 0.16, 0.82])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Kent Dairy Round Barn", GERS, B,
        [0.52,0.26,0.20,1], [0.62,0.60,0.56,1], [0.16,0.16,0.17,1], EAVE, TOTAL,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7 viewed. True round red-brick barn, 16ft walls, 25 lower + 12 upper square windows, low conical 1967-68 replacement roof with small cupola (text total ~33ft; manifest 11.98m rejected), east enclosed entry, north canopy door, SE upper door with exterior stair, SSW milkhouse wing with shed roof. No generator, no photo textures.",
        texture="brick")

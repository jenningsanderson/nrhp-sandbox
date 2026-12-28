#!/usr/bin/env python3
# 88000434 Algeria Shrine Temple (Helena Civic Center) -- MANUAL bespoke sculpt,
# Lewis & Clark test group A. Evidence read/viewed: nomination Section 7 +
# Photos (1987, looking SE/NW, south facade). Moorish Revival 1921: facade
# 6 stories, recessed Moorish arch 35x50 ft over five arched double doors,
# square towers flanking entrance, east tower onion dome, west minaret
# 175 ft (53.3 m) elongated onion dome, red brick first floor, buff/earth-tone
# diamond-pattern brick above, barrel-vault auditorium roof total 48 ft,
# rear (north) ten circular leaded windows, 1938-39 fire-station addition
# east/rear with overhead doors, diamond brick matching.
# Footprint-rooted on candidate GERS 0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6
# named "Helena Civic Center" (same building, nomination common name),
# 10.5 m from NRHP point, score 29.0, area ~3590 m2, height 9.11 m.
# South edge (10) is the 25 m front facade; building extends north,
# widening east for auditorium/ballroom + east fire-station addition.
import math, sys
sys.path.insert(0, 'pipeline/manual')
from _lewis_clark_a_builder import B, finish, ROOT
from _oregon_tranche1_helpers import panels, band, prism, cone, rect

REF = '88000434'; GERS = '0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6'
b = B(REF, wall=(0.76, 0.62, 0.45), roof=(0.42, 0.38, 0.34),
      trim=(0.90, 0.82, 0.66), accent=(0.16, 0.20, 0.24))
b.colors['brick'] = (0.55, 0.28, 0.20)   # red brick first floor
b.colors['stone'] = (0.85, 0.78, 0.64)
b.colors['door'] = (0.25, 0.16, 0.10)
b.colors['vault'] = (0.56, 0.52, 0.46)  # JUDGE re-tone: stone read as pale dome in render3

EAVE = 9.1  # Overture height; ballroom/auditorium wall height
b.walls(EAVE, mat='wall')
band(b, 0.0, 3.2, 'brick', 0.06)          # red-brick first floor
band(b, 8.55, 9.15, 'trim', 0.14)         # diamond-pattern parapet band (simplified)
b.flat_roof(EAVE, mat='roof')

# --- raised front block (south strip, foyer/balcony), facade ~6 stories ---
fx0, fx1, fy0, fy1 = -31.6, -6.6, -34.0, -17.8
b.box('wall', (fx0+fx1)/2, (fy0+fy1)/2, 0, 16.4, fx1-fx0, fy1-fy0)
b.box('brick', (fx0+fx1)/2, (fy0+fy1)/2, 0, 3.2, fx1-fx0+0.12, fy1-fy0+0.12)
b.box('trim', (fx0+fx1)/2, (fy0+fy1)/2, 15.7, 16.4, fx1-fx0+0.5, fy1-fy0+0.5)
b.box('roof', (fx0+fx1)/2, (fy0+fy1)/2, 16.4, 16.55, fx1-fx0-0.4, fy1-fy0-0.4)

# --- recessed Moorish arch on south facade: 35 ft wide x 50 ft high ---
def arch_panel(cx, y, w, h, mat, off=0.0, base=0.0):
    # pointed/keel arch outline in x-h plane at fixed y (south face)
    pts = [(-w/2, 0), (w/2, 0), (w/2, h*0.62)]
    for i in range(1, 10):
        t = i/10
        pts.append((w/2*math.cos(math.pi*t/2)**0.8, h*0.62 + h*0.38*math.sin(math.pi*t/2)))
    pts.append((0, h))
    for i in range(9, 0, -1):
        t = i/10
        pts.append((-w/2*math.cos(math.pi*t/2)**0.8, h*0.62 + h*0.38*math.sin(math.pi*t/2)))
    pts.append((-w/2, h*0.62))
    cen = [cx, base+h*0.45, -(y-off)]
    P = [[cx+u, base+hh, -(y-off)] for u, hh in pts]
    for i in range(len(P)):
        b.tri(mat, cen, P[(i+1) % len(P)], P[i])
arch_panel(-19.1, fy0, 11.4, 15.9, 'trim', 0.10)
arch_panel(-19.1, fy0, 10.7, 15.2, 'accent', 0.18)
arch_panel(-19.1, fy0, 9.2, 13.8, 'stone', 0.26)  # JUDGE FIX render3: photo recess interior is LIGHT with dark tracery (was inverted red)
# three blind Islamic arches in upper recess
for dx in (-2.8, 0, 2.8):
    arch_panel(-19.1+dx, fy0, 1.7, 4.2, 'accent', 0.34, base=9.6)  # JUDGE: dark blind-arch tracery on light recess
    arch_panel(-19.1+dx, fy0, 1.15, 3.5, 'stone', 0.40, base=9.85)
# five arched double-door entrances, proud of arch recess (render1: hidden)
for i in range(5):
    dx = -19.1 + (i-2)*2.05
    b.box('trim', dx, fy0-0.42, 0, 3.35, 1.85, 0.22)
    b.box('door', dx, fy0-0.55, 0, 3.1, 1.6, 0.22)
    arch_panel(dx, fy0-0.62, 1.6, 3.9, 'door', 0.0)
# diamond-pattern band across front parapet
for i in range(11):
    b.box('brick', fx0+1.6+i*2.25, fy0-0.18, 14.55, 15.35, 0.85, 0.18, yaw=0.785)

# --- flanking square towers ---
# west tower + minaret (175 ft = 53.3 m total)
wx, wy = -28.6, -32.3  # render1 fix: towers protrude from facade
b.box('wall', wx, wy, 0, 19.4, 6.2, 6.2)
b.box('brick', wx, wy, 0, 3.2, 6.32, 6.32)
b.box('trim', wx, wy, 18.6, 19.4, 6.7, 6.7)
prism(b, wx, wy, 1.55, 19.4, 43.0, mat='stone', n=12)      # white shaft
prism(b, wx, wy, 2.05, 43.0, 44.0, mat='trim', n=12)       # observation platform
cone(b, wx, wy, 1.85, 44.0, 50.5, mat='accent', n=12)      # elongated onion dome
prism(b, wx, wy, 0.55, 50.5, 52.2, mat='accent', n=8)
cone(b, wx, wy, 0.55, 52.2, 53.3, mat='accent', n=8)       # finial (crescent removed)
# east tower + onion dome
ex, ey = -9.6, -32.3
b.box('wall', ex, ey, 0, 18.8, 6.2, 6.2)
b.box('brick', ex, ey, 0, 3.2, 6.32, 6.32)
b.box('trim', ex, ey, 18.1, 18.8, 6.7, 6.7)
prism(b, ex, ey, 2.9, 18.8, 20.4, mat='wall', n=8)  # render1 fix: larger onion dome
prism(b, ex, ey, 3.25, 20.4, 21.6, mat='accent', n=8)
cone(b, ex, ey, 3.25, 21.6, 25.2, mat='accent', n=8)
cone(b, ex, ey, 0.5, 25.2, 26.4, mat='accent', n=8)

# --- barrel-vault auditorium roof (total 48 ft = 14.6 m), axis N-S ---
vx0, vx1, vy0, vy1 = -27.5, 6.5, -17.5, 20.5
for i in range(14):
    t0, t1 = i/14, (i+1)/14
    x0 = vx0 + (vx1-vx0)*t0; x1 = vx0 + (vx1-vx0)*t1
    h0 = EAVE + 5.5*math.sin(math.pi*t0)**0.85
    h1 = EAVE + 5.5*math.sin(math.pi*t1)**0.85
    b.quad('vault', [x0, h0, -vy0], [x1, h1, -vy0], [x1, h1, -vy1], [x0, h0, -vy1])  # JUDGE: vault distinct from flat roof (was invisible, same colour)

# --- openings: sparse (85 windows total), rear circular windows, addition ---
panels(b, 0, 10, 6.2, 7.6, w=1.25, arch=True)    # north rear circular (arched approx)
panels(b, 6, 4, 4.2, 6.4, w=1.1, arch=True)      # west wall
panels(b, 23, 3, 4.2, 6.2, w=1.1, arch=True)     # east addition upper
panels(b, 23, 3, 0.05, 3.4, w=2.6, doors={0, 1, 2})  # fire-station overhead doors
panels(b, 19, 3, 0.05, 3.0, w=1.4, arch=True, doors={1})  # east side entry

# JUDGE FIX render3: stacked tower windows (photo: 3 on east tower, 1 west),
# diamond-pattern brick grid on front upper wall, minaret balcony rail ring.
for zz in (6.5, 10.5, 14.5):
    b.box('accent', ex, ey-3.18, zz, zz+1.6, 0.75, 0.18)
b.box('accent', wx, wy-3.18, 10.5, 12.1, 0.75, 0.18)
for i in range(9):
    for zz in (11.8, 13.4):
        if abs(fx0+2.2+i*2.6 - (-19.1)) < 5.6: continue
        b.box('brick', fx0+2.2+i*2.6, fy0-0.16, zz, zz+0.8, 0.8, 0.16, yaw=0.785)
prism(b, wx, wy, 2.35, 43.9, 44.35, mat='accent', n=12)  # balcony rail
out = ROOT / 'models/montana/lewis_and_clark/models-by-gers' / f'{GERS}.gltf'
finish(b, out, sys.argv[1] if len(sys.argv) > 1 else f'{REF}-render2.png',
       az=float(sys.argv[2]) if len(sys.argv) > 2 else 315)

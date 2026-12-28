#!/usr/bin/env python3
# 80004273 Silver Creek School (College Place / Little Red School), Sierra Rd
# -- MANUAL bespoke sculpt, Lewis & Clark test group A. Evidence read/viewed:
# nomination Section 7 + Photos (1979 front facade, rear view, 1901 class
# photo). Original brick-veneer building 1888, 50x42 ft, kitchen/1-room
# addition 1920s, belfry gone by 1979 (bell retained), entrance into teacher's
# kitchen between cloak rooms. Photos: steep gable-front main block, gabled
# entry vestibule centred on front gable, diamond window in gable, tall
# narrow side windows (4), lower side addition with 3 windows and shallow
# roof, rear chimney, dark red-brown walls, rock foundation.
# Footprint-rooted on candidate GERS fd0040cc-89b5-49c7-bcf9-f1049c358cb9,
# 23.7 m, score 26.6, rectangle 16.8x10.2 m area 171 m2, height 4.18 m.
# Long axis E-W: gable front west (toward I-15 frontage), addition north side
# (left in front photo, right in rear photo). Rectangle merges main+addition;
# 50x42 ft original vs 16.8x10.2 m footprint is a labelled mismatch.
import sys
sys.path.insert(0, 'pipeline/manual')
from _lewis_clark_a_builder import B, finish, ROOT
from _oregon_tranche1_helpers import panels, band, gable_prism, rect, shed

REF = '80004273'; GERS = 'fd0040cc-89b5-49c7-bcf9-f1049c358cb9'
b = B(REF, wall=(0.48, 0.26, 0.20), roof=(0.34, 0.30, 0.28),
      trim=(0.92, 0.90, 0.85), accent=(0.16, 0.20, 0.24))
b.colors['brick'] = (0.52, 0.30, 0.22)
b.colors['stone'] = (0.55, 0.52, 0.48)
b.colors['door'] = (0.88, 0.86, 0.80)

# footprint extent x -6.7..10.1, y -4.1..6.1 (centroid-offset plan coords)
b.walls(2.75, mat='wall')                 # addition-height base over footprint
band(b, 0.0, 0.55, 'stone', 0.08)         # rock foundation

# main block: west gable front, steep roof
mx0, mx1, my0, my1 = -5.4, 10.1, -4.1, 3.3
b.walls(3.65, mat='brick', pts=rect((mx0+mx1)/2, (my0+my1)/2, mx1-mx0, my1-my0))
gable_prism(b, (mx0+mx1)/2, (my0+my1)/2, mx1-mx0, my1-my0, 3.65, 8.05, axis='x')  # render1 fix: steeper roof per photo
# north addition (1920s kitchen/room), shallow shed roof
ax0, ax1, ay0, ay1 = -4.2, 8.6, 3.3, 6.1
b.walls(2.75, mat='wall', pts=rect((ax0+ax1)/2, (ay0+ay1)/2, ax1-ax0, ay1-ay0))
shed(b, (ax0+ax1)/2, (ay0+ay1)/2, ax1-ax0+0.5, ay1-ay0+0.5, 3.45, 2.75, 0, -1)

# entry vestibule centred on west gable front
vx, vy = -6.05, -0.4
b.box('brick', vx, vy, 0, 3.1, 1.5, 3.4)  # JUDGE FIX: vestibule ~1/3 facade width in photo (was 2.6, read as door hood)
gable_prism(b, vx, vy, 1.7, 3.7, 3.1, 4.45, axis='x')
b.box('trim', vx-0.82, vy, 0, 2.45, 0.16, 1.15)
b.box('door', vx-0.92, vy, 0, 2.3, 0.16, 0.95)
b.box('glass', vx-0.92, vy, 1.75, 2.25, 0.18, 0.6)
# diamond gable window above vestibule
for mat, r, off in [('trim', 1.05, 0.10), ('glass', 0.82, 0.18)]:  # JUDGE: diamond ~1/5 gable width in photo
    c = [mx0-off, 5.65, -vy]
    pts = [[mx0-off, 5.65+r, -vy], [mx0-off, 5.65, -(vy+r)],
           [mx0-off, 5.65-r, -vy], [mx0-off, 5.65, -(vy-r)]]
    for i in range(4):
        b.tri(mat, c, pts[i], pts[(i+1) % 4])  # render1 fix: true diamond window
# rear (east) chimney; no belfry (gone by 1979 photo)
b.box('brick', 9.2, -0.4, 6.8, 8.75, 0.75, 0.75)

# openings: south side 4 tall narrow, north addition 3, east rear 2
panels(b, 0, 3, 1.05, 3.15, w=0.8)  # JUDGE: front photo shows 3 tall south windows, not 4
panels(b, 2, 3, 1.0, 2.35, w=0.9)
panels(b, 1, 2, 1.05, 2.9, w=0.85)

# JUDGE DEMOTION to held: footprint 16.8x10.2 m / 171 m2 cannot contain the
# nomination's original 50x42 ft (15.2x12.8 m / 195 m2) block alone, let alone
# the 1920s addition; modelled main width 7.4 m vs 12.8 m nominal. Identity
# plausible (Sierra Rd, addition side) but massing ratio is footprint-forced.
b.held_extras = {'nrhpRef': REF, 'overtureBuildingId': None, 'held': True,
                 'heldReason': 'merged footprint contradicts nomination dimensions (171 m2 total vs 195 m2 original alone); needs latest-Overture/satellite footprint split'}
out = ROOT / 'conflation/lewis-clark-test/held' / f'{REF}.gltf'
finish(b, out, sys.argv[1] if len(sys.argv) > 1 else f'{REF}-render2.png',
       az=float(sys.argv[2]) if len(sys.argv) > 2 else 315)

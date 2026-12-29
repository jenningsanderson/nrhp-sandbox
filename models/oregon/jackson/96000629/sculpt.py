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
from _oregon_builder import B, record, render, ROOT
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as th
from _oregon_finish import finish
REF="96000629"; AZ=105
# Evidence read/viewed: Medford SP depot 1910, 1-story, 3 volumes (central
# 48x64'8", N baggage wing 34'4"x32', S boiler wing 34'4"x29'4"; total plan
# 48x126ft), imposing 6/12 red terra-cotta Spanish/S tile hip roof, eaves ~7ft
# on outriggers/curved brackets/granite corbels; buff pebble-dash stucco panels
# framed by rusticated red brick base/quoins/window surrounds, stark contrast;
# 12/1 double-hung windows main, 8/1 wings; stationmaster projecting bay W
# (track) side; double doors E+W w/ 12-light transoms; 3 sliding freight doors
# w/ 16-light transoms (N wing E+W, S end); brick/stucco chimney S end; twin
# louvered attic vents w/ small hip roofs on ridge. Photos confirm all.
# FOOTPRINT PROBLEM: local (u=SE long axis, v=NE Front St) footprint
# u[-26,28.3]=54.3m long, central u[-16.6,19.5]=36.1m vs text central 19.7m
# and total walls 38.4m (42.7 incl eave ends); widths match walls+eaves
# (wings 14.8=10.5+4.3 eaves, central 17.6~14.6+3). Central length merged/
# oversize -> HELD. Model rooted in footprint outline as roof/eave plan,
# walls inset 2.1m (documented 7ft eaves).
b=B(REF, wall=(0.84,0.76,0.62), roof=(0.58,0.28,0.20), trim=(0.55,0.26,0.20),
    accent=(0.35,0.24,0.18))
b.colors.update({"stucco":(0.86,0.78,0.64),"brick":(0.58,0.30,0.22),
  "tile":(0.53,0.32,0.25),"wood":(0.42,0.32,0.22)})
t=T(b,0,0,-54.9)
# walls inset from eave footprint: central + wings, stucco over brick base
vols=[(1.45,-0.5,36.1,13.4),(-21.25,-0.6,9.5,10.6),(23.85,-0.6,8.9,10.6)]
for cu,cv,su,sv in vols:
    t.walls(cu,cv,su,sv,1.15,0,"brick")        # coursed brick base
    t.walls(cu,cv,su,sv,4.55,1.1,"stucco")     # pebble-dash panels
    for du in (-su/2,su/2):                    # rusticated brick quoins
        for dv in (-sv/2,sv/2):
            t.box(cu+du,cv+dv,0,4.55,0.85,0.85,"brick")
# windows: 12/1 tall main rows E/W, 8/1 wings; brick surrounds via trim
t.row("+v",1.45,6.2,36.1,0,11,1.55,3.95,w=1.05)
t.row("-v",1.45,-7.2,36.1,0,11,1.55,3.95,w=1.05)
for cu in (-21.25,23.85):
    t.row("+v",cu,4.7,9.5,0,3,1.7,3.8,w=0.95)
    t.row("-v",cu,-5.9,9.5,0,3,1.7,3.8,w=0.95)
t.row("+u",28.3,-0.6,0,10.6,2,1.7,3.8,w=0.95,doors=())
# stationmaster bay projecting W (track side, -v), windows 3 faces
t.box(1.45,-7.85,0,4.55,5.2,1.5,"stucco")
t.box(1.45,-7.85,0,1.15,5.3,1.6,"brick")
t.row("-v",1.45,-8.6,5.2,0,3,1.55,3.95,w=1.0)
t.panel(-1.15,-7.85,-1,0,1.55,3.95,w=1.0); t.panel(4.05,-7.85,1,0,1.55,3.95,w=1.0)
# double doors E (2) + W (1 S of bay) w/ transoms; freight doors N wing E/W + S end
for u in (-8.0,11.0):
    t.panel(u,6.2,0,1,0.05,3.15,w=1.95,mat="door")
    t.panel(u,6.2,0,1,3.3,3.95,w=1.95)
t.panel(9.0,-7.2,0,-1,0.05,3.15,w=1.95,mat="door")
t.panel(9.0,-7.2,0,-1,3.3,3.95,w=1.95)
for (cu,cv,nu,nv) in [(-21.25,4.7,0,1),(-21.25,-5.9,0,-1)]:
    t.panel(cu,cv,nu,nv,0.05,3.35,w=2.9,mat="wood")
    t.panel(cu,cv,nu,nv,3.5,4.15,w=2.9)
t.panel(28.3,-0.6,1,0,0.05,3.35,w=2.9,mat="wood")
t.panel(28.3,-0.6,1,0,3.5,4.15,w=2.9)
# Independent review iter3: photos 1/9/11 show THREE stepped hip volumes
# (central wider/higher, wings narrower/lower), not one long roof.
t.hip(-21.25,-0.6,13.5,14.8,4.75,7.45,over=0.25,mat="tile")   # N baggage wing
t.hip(23.85,-0.6,12.9,14.8,4.75,7.45,over=0.25,mat="tile")    # S boiler wing
t.hip(1.45,-0.5,36.6,17.8,4.75,8.55,over=0.25,mat="tile")     # central volume
# eave brackets/outriggers along long sides (photos: curved brackets, corbels)
for k in range(26):
    u=-24.5+51.0*k/25
    for v,sgn in [(6.55,1),(-7.55,-1)]:
        if -17<u<20 and sgn<0: v=-8.55
        if -17<u<20 and sgn>0: v=7.55
        t.box(u,v,3.95,4.75,0.20,0.95,"wood")
        t.box(u,v-sgn*0.55,3.25,3.62,0.42,0.42,"stone")
# chimney S end + twin attic vents on ridge
p=t.pt(25.5,-0.6); b.box("brick",p[0],p[1],6.2,10.0,1.05,1.05,yaw=t.yaw)
b.box("stucco",p[0],p[1],8.55,9.35,1.18,1.18,yaw=t.yaw)
for u in (-7.0,10.0):
    t.box(u,-0.55,8.15,9.15,1.5,1.5,"wood")
    t.pyramid(u,-0.55,2.0,2.0,9.15,9.85,mat="tile")
finish(b,4.75,10.0,
 ["Text: 1910 1-story depot, central 48x64'8in + N baggage/S boiler wings 34'4in wide, 48x126ft plan; 6/12 red terra-cotta S-tile hip roof, 7ft eaves on outriggers/brackets/granite corbels; buff pebble-dash stucco framed by rusticated red brick base/quoins/surrounds; 12/1 + 8/1 double-hung windows; stationmaster bay W; double doors w/ transoms; 3 freight doors; S chimney; twin louvered ridge vents",
  "Photos viewed: dominant tile hip, deep bracketed eaves, dark brick/stucco contrast, freight door S end, MEDFORD sign (not lettered in model)"],
 ["HELD: footprint 54.3m long / central 36.1m vs nomination total 38.4m walls (42.7 incl eaves) / central 19.7m - central volume merged or oversize (platform/adjacent?); widths match walls+7ft eaves. Model rooted in footprint, proportions stretched centrally",
  "Tile coursing, bracket curvature, sash lights simplified",
  "Render1 viewed: roof saturated/dominant, brackets read as hanging signs, walls compressed - AZ105, tile desaturated, brackets shortened for render2"],
 held=True,
 held_reason="Overture footprint central volume 36.1m long vs nomination 19.7m; total 54.3m vs 38.4m walls/42.7m incl eaves - merged/oversize central length, needs rematch or footprint split",
 mismatch="footprint 54.3m long, central 36.1m vs nomination 126ft/38.4m total, central 64'8in/19.7m",
 az=AZ, height_note="Overture heightM 6.84 between eave 4.75 and ridge 8.55 (6/12 pitch over 17.8m central width); chimney top 10.0")

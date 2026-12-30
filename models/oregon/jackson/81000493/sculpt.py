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
 {'gersId':'2c4f2dd9-68f3-4438-a988-3895bb70d311','version':4,
  'outline':[[-122.8768668,42.3236448],[-122.8769393,42.3236064],[-122.8768462,42.3235104],[-122.8769401,42.3234606],[-122.8769264,42.3234466],[-122.8768194,42.3233362],[-122.876558,42.3234747],[-122.8766713,42.3235916],[-122.8766111,42.3236235],[-122.8767116,42.3237271],[-122.8767807,42.3236904],[-122.8768022,42.3237126],[-122.8768883,42.323667],[-122.8768668,42.3236448]]},
]
footprints.use(FOOTPRINTS, name='Medford Carnegie Library')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as th
from _oregon_finish import finish
REF="81000493"; AZ=215
# Evidence read/viewed: Medford Carnegie Library 1911-12, single story on high
# basement, main volume 43x75ft smooth buff brick common bond on poured concrete
# basement (rough plaster); N facade Classical prostyle-in-antis Ionic portico,
# pediment inscribed Public Library/1911, broad concrete stairs, double-leaf
# glass/panel door + leaded transom + sidelights, globe lamps; unenriched wood
# entablature, low gable roof hidden behind geometric parapet balustrade,
# curvilinear parapet behind pediment; large plate double-hung windows grouped,
# granite belt-course sill; side windows high in wall. 1951 rear annex 51x81ft,
# 2-story, flat roof, rough stucco, tripartite metal windows set high, offset SW.
# Footprint in local (u=NE along front, v=NW): main u[-7.5,15.5] v[-5.5,8.8]
# (23.0x14.3m vs 75x43ft), portico proj. u[-0.1,8.5] v[8.8,11.8], annex
# u[-17.1,9.4] v[-21.3,-4.1] (26.5x17.2 vs 81x51ft) - excellent match.
b=B(REF, wall=(0.78,0.66,0.48), roof=(0.52,0.50,0.47), trim=(0.90,0.86,0.78),
    accent=(0.45,0.42,0.38))
b.colors.update({"buff":(0.80,0.68,0.50),"stucco":(0.82,0.78,0.70),
  "conc":(0.66,0.64,0.60),"granite":(0.55,0.55,0.57)})
t=T(b,0,0,36.1)
b.walls(2.3, mat="conc")                       # high basement, footprint-rooted
# main volume + annex upper walls (rects from footprint decomposition)
t.walls(4.0,1.65,23.0,14.3,7.35,2.25,"buff")
t.walls(-3.85,-12.7,26.5,17.2,7.05,2.25,"stucco")
# basement windows: front + sides, large double-hung (text)
t.row("+v",4.0,8.8,23.0,0,7,0.75,1.95,w=1.15)
t.row("+u",15.5,1.65,0,14.3,4,0.75,1.95,w=1.15)
t.row("-u",-7.5,1.65,0,14.3,4,0.75,1.95,w=1.15)
# granite belt-course sill + entablature encircling main volume
for (cu,cv,su,sv) in [(4.0,8.85,23.2,0.25),(4.0,-5.55,23.2,0.25),
                      (15.55,1.65,0.25,14.5),(-7.55,1.65,0.25,14.5)]:
    t.box(cu,cv,3.02,3.22,su,sv,"granite")
    t.box(cu,cv,6.95,7.42,su+0.15,sv+0.15,"trim")
# main-story grouped plate windows: front either side of portico, sides high
for u in (-5.6,-3.2,11.6,14.0):
    t.panel(u,8.8,0,1,3.25,6.35,w=1.55)
for v in (-3.4,0.2,3.8,6.9):
    t.panel(15.5,v,1,0,3.55,6.45,w=1.45)
    t.panel(-7.5,v,1,0,3.55,6.45,w=1.45)
t.row("-v",4.0,-5.5,23.0,0,5,3.55,6.45,w=1.45)
# Independent review iter3: photos 1/3 show TWO Ionic columns in antis
# (not 4) between anta pilasters; pediment is buff brick, not white.
# portico: broad stairs, 2 Ionic columns + antae, entablature, pediment, entry
for i in range(5):
    t.box(4.2,12.55-i*0.32,0,0.42+i*0.42,7.6-i*0.3,0.42,"conc")
t.box(4.2,10.35,2.05,2.35,8.8,3.1,"conc")     # portico floor
for u in (2.35,6.05):
    p=t.pt(u,11.55)
    th.prism(b,p[0],p[1],0.52,2.35,6.85,mat="trim",n=12)
    th.prism(b,p[0],p[1],0.56,6.55,6.95,mat="trim",n=12)   # capital
    th.prism(b,p[0],p[1],0.54,2.35,2.62,mat="trim",n=12)   # base
for u in (0.15,8.25):  # anta pilasters flanking the 2 columns (photos 1/3)
    t.box(u,11.45,2.35,6.85,0.85,0.85,"buff")
    t.box(u,11.45,6.55,6.95,1.0,1.0,"trim")
t.box(4.2,10.35,6.85,7.45,9.3,3.3,"trim")     # portico entablature
# pediment triangle + sloped returns (front v=11.95)
b.tri("buff",t.P(-0.45,11.95,7.45),t.P(8.85,11.95,7.45),t.P(4.2,11.95,9.45))
b.quad("roof",t.P(-0.45,11.95,7.45),t.P(4.2,11.95,9.45),t.P(4.2,8.8,9.45),t.P(-0.45,8.8,7.45))
b.quad("roof",t.P(4.2,11.95,9.45),t.P(8.85,11.95,7.45),t.P(8.85,8.8,7.45),t.P(4.2,8.8,9.45))
# entry: double door, leaded transom, sidelights, globe lamps
t.panel(4.2,8.8,0,1,2.35,5.35,w=1.9,mat="door")
t.panel(4.2,8.8,0,1,5.5,6.25,w=1.9)
t.panel(2.55,8.8,0,1,2.6,5.9,w=0.62); t.panel(5.85,8.8,0,1,2.6,5.9,w=0.62)
for u in (0.2,8.2):
    p=t.pt(u,12.15)
    th.prism(b,p[0],p[1],0.09,0,2.5,mat="accent",n=8)
    th.prism(b,p[0],p[1],0.30,2.5,3.05,mat="trim",n=10)
# low gable roof behind parapet balustrade (front+sides), curvilinear parapet
t.gable(4.0,1.65,21.6,12.9,7.35,8.30,axis="u",over=0.1,gable_mat="buff")
for k in range(34):                            # balusters, front parapet
    t.box(-7.1+22.2*k/33,8.85,7.42,8.02,0.16,0.16,"trim")
t.box(4.0,8.85,8.02,8.18,23.2,0.24,"trim")
for k in range(20):
    v=-5.1+13.5*k/19
    t.box(15.55,v,7.42,8.02,0.16,0.16,"trim"); t.box(-7.55,v,7.42,8.02,0.16,0.16,"trim")
t.box(15.55,1.65,8.02,8.18,0.24,14.5,"trim"); t.box(-7.55,1.65,8.02,8.18,0.24,14.5,"trim")
for k in range(9):                             # curvilinear parapet behind pediment
    u=0.6+7.2*k/8; h=8.25+0.85*math.sin(math.pi*k/8)
    t.box(u,8.55,7.4,h,0.95,0.28,"buff")
# annex: flat roof + parapet, tripartite high windows 2 rows S/W/E
t.slab(-3.85,-12.7,26.9,17.6,7.30,"roof")
for (cu,cv,su,sv) in [(-3.85,-21.35,26.9,0.3),(-17.15,-12.7,0.3,17.6),(9.45,-12.7,0.3,17.6)]:
    t.box(cu,cv,7.05,7.55,su,sv,"stucco")
for row_h in [(3.15,4.45),(5.55,6.75)]:
    for k in range(8): t.box(-15.2+3.25*k,-21.42,row_h[0],row_h[1],1.9,0.20,"glass")
    for k in range(5):
        t.box(-17.22,-19.4+3.35*k,row_h[0],row_h[1],0.20,1.9,"glass")
        t.box(9.52,-19.4+3.35*k,row_h[0],row_h[1],0.20,1.9,"glass")
finish(b,7.42,9.45,
 ["Text: 1911-12 Carnegie library, 1 story on high basement, main 43x75ft buff brick on concrete basement, Ionic prostyle portico N facade, pediment, broad stairs, leaded transom/sidelights, globe lamps, wood entablature, low gable behind geometric parapet balustrade + curvilinear parapet, grouped plate windows w/ granite belt sill, high side windows; 1951 annex 51x81ft 2-story flat-roof stucco, tripartite metal windows, offset SW rear",
  "Photos viewed 1911/1980: 4-column pedimented portico, balustrade parapet, tall grouped windows, plain stucco annex w/ ribbon-like tripartite windows",
  "Footprint decomposition matches text dims: main 23.0x14.3m, portico projection, annex 26.5x17.2m offset SW"],
 ["Pediment inscription, Ionic volutes, balustrade geometric pattern simplified",
  "Annex window rows inferred 2-story rhythm from photos; rear junction simplified",
  "Render1 viewed: columns lost behind pediment, roof slab dark/dominant, annex windows rendered white - columns enlarged/moved out, pediment raised, roof lightened/lowered, annex windows direct dark boxes for render2"],
 az=AZ, height_note="Overture heightM 6.70 approx entablature; eave 7.42, pediment apex 9.05 from 12ft main ceiling + high basement in text/photos")

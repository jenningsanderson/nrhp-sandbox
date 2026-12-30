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
 {'gersId':'33a03860-4407-4c16-81cb-282918a8321d','version':2,
  'outline':[[-121.3180035,44.0558361],[-121.3181908,44.0556676],[-121.3181085,44.0556204],[-121.3181301,44.055601],[-121.3180725,44.055568],[-121.3180465,44.0555914],[-121.3180002,44.0555648],[-121.3179605,44.0556006],[-121.3178696,44.0555484],[-121.317688,44.0557117],[-121.3177733,44.0557607],[-121.3176874,44.0558379],[-121.3177984,44.0559016],[-121.3179228,44.0557898],[-121.3180035,44.0558361]]},
]
footprints.use(FOOTPRINTS, name='Trinity Episcopal Church')
from _oregon_tranche1_helpers import *
from _oregon_helpers import T
from _oregon_finish import finish
REF="93000915"; AZ=65  # render1 viewed NW rear; SE photo viewpoint
# INDEPENDENT REVIEW iter3: cache nomination Text read + Photos viewed (sculptor missed cache). Fixed centred narthex, paired lancets/louver, rectangular cross-wing windows, brick chimneys.
# SUBSTITUTE evidence (no cache Text/Photos; nomination NOT photo-reviewed):
# Oregon Heritage record read (1928/1929, Gothic Revival, horizontal board,
# 1 story, Lawrence/Holford) + Wikimedia 2012 photo viewed: grey weatherboard,
# white trim, brown shingle steep roofs, front gable double lancet + pointed
# louver vent + cross, low narthex w/ central gable + red segmental-arch door
# + lancet sidelights, stone base, paired lancets on nave side, attached
# hall (Brooks/Trinity Hall) w/ rectangular windows + red double doors.
# Footprint is the whole connected church complex (nave+hall+parish wings).
b=B(REF, wall=(0.62,0.64,0.63), roof=(0.36,0.28,0.22), trim=(0.95,0.95,0.93), accent=(0.65,0.08,0.08))
b.colors["stone"]=(0.38,0.34,0.30); b.colors["glass"]=(0.16,0.20,0.30); b.colors["door"]=(0.68,0.07,0.07)
b.walls(1.25, mat="stone")                  # stone base (photo)
b.walls(4.0, 1.2, mat="wall")               # weatherboard complex, footprint-rooted
t=T(b,b.cx,b.cy,45.6)                       # u=NE along nave, v=NW
# sub-volumes rooted in footprint decomposition (uv from queue polygon)
t.walls(17,2,18,12,5.6,1.2,"wall")          # nave
t.walls(4.5,-9.5,23,11,4.4,1.2,"wall")      # SE hall wing
t.walls(-3,10,24,10,4.2,1.2,"wall")         # NW parish/cross wing
t.walls(-12,-1,10,10,3.8,1.2,"wall")        # SW connector/parish house
t.gable(17,2,18,12,5.6,11.8,axis="u",over=0.45)   # steep nave roof
t.gable(4.5,-9.5,23,11,4.4,9.0,axis="u",over=0.4) # hall roof, lower
t.gable(-3,10,24,10,4.2,8.0,axis="u",over=0.4)    # NW wing roof
t.gable(-12,-1,10,10,3.8,6.8,axis="v",over=0.35)  # cross-gable connector
# front (NE) gable: double lancet + louver vent + cross (photo)
t.panel(26,1.25,1,0,4.4,8.9,w=1.05,arch=True)  # indep nomination photo: paired lancets tight at centre
t.panel(26,2.75,1,0,4.4,8.9,w=1.05,arch=True)
t.panel(26,2,1,0,9.3,10.8,w=1.5,mat="trim",arch=True)  # pointed louver vent
p=t.pt(25.6,2); b.box("trim",p[0],p[1],11.6,14.0,0.30,0.30); b.box("trim",p[0],p[1],13.0,13.3,1.7,0.30,yaw=t.yaw+math.pi/2)
# low narthex at front base, red door facing SE + lancet sidelights
# indep nomination photo/text: narthex CENTRED on front gable, shed roof + central gable, door facing NE
t.box(27.2,2,0,3.1,2.6,9.6,"wall"); t.gable(27.2,2,2.6,9.6,3.1,3.55,axis="v",over=0.25)
t.gable(28.2,2,1.8,3.4,3.3,4.5,axis="u",over=0.2)  # central entry gable
t.panel(28.5,2,1,0,0.05,2.8,w=1.7,mat="door",arch=True)
t.panel(28.5,-1.2,1,0,1.0,2.9,w=0.75,arch=True)
t.panel(28.5,5.2,1,0,1.0,2.9,w=0.75,arch=True)
b.colors["brick"]=(0.55,0.25,0.18)
for cu,cv,hh in [(2,10,9.6),(-10,-4,8.2)]: t.box(cu,cv,hh-2.2,hh,0.9,0.9,"brick")  # red clay brick chimneys (text: three)
# nave SE paired lancets; hall SE rectangular windows + red doors; NW windows
t.row("-v",17,2,15,12,4,1.7,4.7,w=1.15,arch=True)
t.row("-v",4.5,-9.5,20,11,5,1.6,3.3,w=1.7,doors=(2,))
t.row("+v",-3,10,20,10,5,1.6,3.4,w=1.5)  # indep photo5: cross-wing rectangular multi-pane, not lancets
t.row("-u",-12,-1,10,10,2,1.6,3.2,w=1.0,arch=True)
MATS=[{"kind":"substituteText","label":"Oregon Heritage Site Record (cache nomination absent; NOT nomination-reviewed)","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=34784"},
 {"kind":"substitutePhoto","label":"Wikimedia Commons 2012 exterior photo viewed","url":"https://upload.wikimedia.org/wikipedia/commons/6/68/Trinity_Episcopal_Church_%28Bend%2C_Oregon%29.jpg"}]
finish(b,5.6,14.0,
 ["Substitute text: 1929 Late Gothic Revival wooden church, horizontal weatherboard, 1 story, Lawrence/Holford",
  "Substitute photo viewed: grey weatherboard/white trim, steep brown shingle roofs, front-gable double lancet+louver+cross, narthex red door, stone base, attached hall with rectangular windows/red doors; footprint modelled as connected complex"],
 ["No cached nomination Text/Photos for 93000915 and NPS not fetched per instruction; substitute sources only, nomination not photo-reviewed",
  "Overture heightM 6.08 contradicted by steep nave roof in photo; ridge 11.8/cross 13.6 estimated from photo proportions",
  "Later hall/parish wings included because footprint is whole complex; wing-by-wing dates not verified from nomination"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 6.08 rejected as eave-only vs photo steep roof; nave eave 5.6 ridge 11.8 estimated")

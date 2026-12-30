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
 {'gersId':'ed50c5a2-11b2-4b6b-8f72-1b3bab8802d5','version':1,
  'outline':[[-122.6773661,45.5211118],[-122.6771722,45.52106],[-122.677028,45.5213252],[-122.6772219,45.521377],[-122.6773661,45.5211118]]},
]
footprints.use(FOOTPRINTS, name='Bank of California Building')
from _oregon_helpers import panels, band
from _oregon_finish import finish
REF="78002306"; AZ=165
# Evidence: 1924 A.E. Doyle Italian Renaissance palazzo, 3-story (2-story
# banking lobby + offices, 3rd under roof), 50x100ft corner Sixth/Stark;
# west facade 5 large arched windows to 28ft, smaller rectangular windows
# centred above ~35ft, marble frieze + bracketed cornice, Cordova tile
# hipped roof, rusticated cast terra-cotta stonework, marble base/frieze,
# bronze portico+pediment in middle west arch, north wall plaster rusticated
# after Guaranty demolition, east party/blind arches. Photos W+S, N+W, entry.
b=B(REF,wall=(0.72,0.64,0.51),roof=(0.48,0.34,0.27),trim=(0.86,0.82,0.72),accent=(0.30,0.24,0.18))
b.colors["stone"]=(0.62,0.55,0.44)
b.walls(12.9,mat="wall")
band(b,0,1.0,"trim",0.12)              # marble base course
for h in [2.2,3.4,4.6,5.8,7.0,8.2,9.4,10.6]:  # rustication joints
    band(b,h,h+0.09,"stone",0.035)
band(b,11.95,12.45,"trim",0.14)        # marble frieze
band(b,12.45,13.15,"trim",0.30)        # bracketed cornice (brackets below)
for idx in range(4):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(int(L//1.6)):
        t=(k+0.5)/int(L//1.6); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        b.box("trim",x+n[0]*0.24,y+n[1]*0.24,11.95,12.5,0.34,0.36,yaw=yaw)
b.gable_roof(13.15,15.7,mat="roof",hip=True)  # Cordova tile hipped roof
# west edge3: 5 tall arches (28ft=8.5m) + small rect above (~35ft sill zone)
panels(b,3,5,1.05,8.15,w=2.0,arch=True)
panels(b,3,5,9.9,11.75,w=1.15)
# south edge0: 3 arches + rect above (photo W+S corner)
panels(b,0,3,1.05,8.15,w=1.9,arch=True)
panels(b,0,3,9.9,11.75,w=1.1)
# north edge2: INDEP iter3 plaster rusticated simulating W/S (text) - photo N+W
# shows arched ground openings + small rect above, not small rect tiers only
panels(b,2,3,1.05,8.15,w=1.9,arch=True)
panels(b,2,3,9.9,11.75,w=1.1)
# east edge1: blind arches echoing west (text interior east blind arches; party wall)
# east party wall left blank (render1 blind panels bled through in painter render)
# INDEP iter3: true arched heads (fan) + transom/mullions over tall panels
for _idx,_cnt,_w in [(3,5,2.0),(0,3,1.9),(2,3,1.9)]:
    _a,_c=b.edges()[_idx]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
    for _k in range(_cnt):
        _t=(_k+1)/(_cnt+1); _x=_a[0]+(_c[0]-_a[0])*_t; _y=_a[1]+(_c[1]-_a[1])*_t
        for _mat,_off,_sc in [("trim",0.20,1.18),("glass",0.26,1.0)]:
            _pts=[]
            for _i in range(9):
                _ang=math.pi*_i/8; _u=math.cos(_ang)*_w/2*_sc; _h=7.55+math.sin(_ang)*_w/2*_sc
                _pts.append([_x+math.cos(_yaw)*_u+_n[0]*_off,_h,-(_y+math.sin(_yaw)*_u+_n[1]*_off)])
            _cen=[_x+_n[0]*_off,7.55,-(_y+_n[1]*_off)]
            for _i in range(8): b.tri(_mat,_cen,_pts[_i],_pts[_i+1])
        b.box("accent",_x+_n[0]*0.24,_y+_n[1]*0.24,4.55,4.72,_w,0.10,yaw=_yaw)  # transom
        b.box("accent",_x+_n[0]*0.24,_y+_n[1]*0.24,1.05,7.55,0.10,0.10,yaw=_yaw)  # centre mullion
band(b,12.95,13.30,"trim",0.42)  # INDEP projecting cornice cap under hip eave
# bronze portico in middle west arch: pediment, columns, gates/door
a,c=b.edges()[3]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2; y=(a[1]+c[1])/2
panels(b,3,1,0.05,4.3,w=1.9,doors=(0,),ts=[0.5])
for sgn in (-1,1):
    dx,dy=math.cos(yaw)*sgn*1.35,math.sin(yaw)*sgn*1.35
    b.box("accent",x+dx+n[0]*0.55,y+dy+n[1]*0.55,0,4.9,0.34,0.34,yaw=yaw)
cs,sn=math.cos(yaw),math.sin(yaw)
p=lambda dx,h,off=0.62:[x+dx*cs+n[0]*off,h,-(y+dx*sn+n[1]*off)]
b.tri("accent",p(-1.85,4.9),p(1.85,4.9),p(0,6.15))
b.box("accent",x+n[0]*0.5,y+n[1]*0.5,4.65,4.95,3.9,0.55,yaw=yaw)  # entablature
finish(b,13.15,15.7,
 ["Text: 1924 Doyle Italian Renaissance palazzo 3-story, west 5 arched windows to 28ft + small rect above ~35ft, marble frieze/bracketed cornice, Cordova tile hip roof, rusticated terra-cotta, marble base, bronze portico in middle west arch, north plaster rusticated, east blind arches",
  "Photos viewed: west+south, north+west, historic west+south, entry detail, lobby interiors"],
 ["Render1: east blind panels bled through, brackets dotty, roof too red - blank party wall, larger brackets, muted/lowered tile hip. South arch count 3 from corner photo (text specifies west 5 only); east blind arches inferred from text party/blind-arch description",
  "Overture heightM 20.8/floors2 inconsistent with text dimensions+photos - not adopted"],
 az=AZ,height_note="Eave 13.15m from text 35ft upper windows+frieze/cornice; ridge 15.7m tile hip from photos; Overture 20.8m rejected as inconsistent")

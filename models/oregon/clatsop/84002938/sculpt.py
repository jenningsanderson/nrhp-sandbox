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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7b8aae45-5c06-46e5-88d7-37ecaa5abb4c','version':1,
  'outline':[[-123.8297049,46.1888908],[-123.8300056,46.1888941],[-123.8300346,46.1889147],[-123.8301072,46.188866],[-123.8300966,46.1888589],[-123.8301024,46.1886009],[-123.8301114,46.1885979],[-123.8301185,46.1885932],[-123.8301232,46.1885871],[-123.8301249,46.1885803],[-123.8301235,46.1885735],[-123.8301191,46.1885673],[-123.8301122,46.1885624],[-123.8301034,46.1885592],[-123.8301059,46.1884496],[-123.8301206,46.1884497],[-123.8301219,46.1883921],[-123.8300428,46.1883912],[-123.8300426,46.1884009],[-123.8297172,46.1883973],[-123.8297142,46.1886568],[-123.8297049,46.1888908]]},
]
footprints.use(FOOTPRINTS, name='Astor Building')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="84002938"; AZ=230
# Evidence: 1924-25 Italian Renaissance 2-story reinforced concrete, stucco;
# free-standing Tuscan colonnade wraps street level (3 elevations) supporting
# 2nd-floor balcony; storefront bays w/ 5-light transoms, recessed entries;
# 2nd band windows between pilasters, frieze w/ laurel wreaths, belt course;
# corner towers project slightly, medium hip roofs (orig red tile); Liberty
# Theater NW corner tower shifted 45deg, flat arch foyer, marquee, 4 pilasters
# 3 bays, arched niches w/ fonts, central Palladian arched window, smaller
# NE/SW corner towers w/ Moorish-arch entries + single framed window above.
# Photos: pale stucco, dark hip tower roofs, colonnade+balcony, LIBERTY marquee.
b=B(REF, wall=(0.84,0.80,0.72), roof=(0.40,0.35,0.31), trim=(0.92,0.89,0.82), accent=(0.62,0.56,0.47))
b.colors["tile"]=(0.36,0.30,0.27)  # photos: dark shingle tower roofs
t=T(b,b.cx,b.cy,0)  # local x -6.5..25.9 (E), y -24..33.8 (N); NW tower at (-1,30)
b.walls(9.0)                                   # footprint-rooted 2-story block
band(b,4.55,4.85,"trim",0.35)                  # balcony/belt course over colonnade
band(b,8.35,9.05,"trim",0.22)                  # frieze + cornice
b.flat_roof(9.05,mat="roof",overhang=0.1)
t.hip(11,2,16,34,9.08,9.38,over=0.1)          # independent review: barely-visible low roof behind parapet, not a dominant hip
# colonnade: Tuscan columns + balcony slab on N(edge0), W(edge4), S(edge18)
for edge in (0,4,13,18):
    a,c=b.edges()[edge]; n,L=b.outward(a,c)
    if L<6: continue
    cnt=max(3,int(L//4.2))
    for k in range(cnt+1):
        tt=k/cnt; x=a[0]+(c[0]-a[0])*tt+n[0]*1.15; y=a[1]+(c[1]-a[1])*tt+n[1]*1.15
        H.prism(b,x,y,0.34,0,4.55,mat="trim",n=10)
        b.box("trim",x,y,4.15,4.55,0.95,0.95)  # capital
    panels(b,edge,cnt,0.4,3.3,w=2.5)           # storefronts
    panels(b,edge,cnt,3.55,4.35,w=2.5,mat="accent")  # transom band
    panels(b,edge,cnt,5.35,7.9,w=1.9)          # 2nd-floor band windows
    # balcony slab
    mx,my=(a[0]+c[0])/2+n[0]*0.62,(a[1]+c[1])/2+n[1]*0.62
    b.box("trim",mx,my,4.5,4.78,L,1.35,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# east (back) windows sparse
panels(b,19,6,5.4,7.8,w=1.4); panels(b,20,5,5.4,7.8,w=1.4)
# corner towers NE + SW (rounded SW in footprint): taller, hip roofs, arched entry, window
for cx,cy in [(24.6,29.6),(-3.9,-21.0)]:  # independent review: SW tower at true SW corner, not mid-west rounded bump
    t.box(cx,cy,0,10.3,5.6,5.6,"wall"); t.box(cx,cy,9.9,10.35,6.1,6.1,"trim")
    t.pyramid(cx,cy,6.4,6.4,10.35,12.9,"tile")
t.panel(24.6,32.5,0,1,0.05,3.4,1.7,"door",arch=True); t.panel(24.6,32.5,0,1,5.6,8.0,1.2,"glass",arch=True)
t.panel(-6.85,-21.0,-1,0,0.05,3.4,1.7,"door",arch=True); t.panel(-6.85,-21.0,-1,0,5.6,8.0,1.2,"glass",arch=True)
# NW Liberty Theater tower, shifted 45deg to face traffic (photo1/4)
cx,cy=t.pt(-0.8,29.5)
b.box("wall",cx,cy,0,11.4,10.5,10.5,yaw=math.radians(45))
b.box("trim",cx,cy,10.9,11.45,11.2,11.2,yaw=math.radians(45))
# hip cap as pyramid rotated 45
apex=[cx,14.1,-cy]
cs=[]
for dx,dy in [(-5.6,-5.6),(5.6,-5.6),(5.6,5.6),(-5.6,5.6)]:
    cs.append([cx+dx*0.707-dy*0.707,cy+dx*0.707+dy*0.707])
for i in range(4): b.tri("tile",b.P(cs[i],11.45),b.P(cs[(i+1)%4],11.45),apex)
# NW face: normal (-.707,.707); face centre offset 5.3
fx,fy=cx-3.75,cy+3.75
def face_panel(off,h0,h1,w,mat="glass",arch=False):
    # off along NE-SW face direction (.707,.707)
    x,y=fx+off*0.707,fy+off*0.707
    b.box("trim",x-0.04,y+0.04,h0-0.1,h1+0.1,w+0.3,0.18,yaw=math.radians(45))
    b.box(mat,x-0.09,y+0.09,h0,h1,w,0.18,yaw=math.radians(45))
    if arch: b.box(mat,x-0.09,y+0.09,h1,h1+0.55,w*0.62,0.18,yaw=math.radians(45))
face_panel(0,6.2,9.6,2.3,"glass",arch=True)        # Palladian centre window
for off in (-3.4,3.4): face_panel(off,6.6,9.2,1.25,"accent",arch=True)  # arched niches/fonts
for off in (-5.0,-1.8,1.8,5.0):                     # 4 pilasters
    x,y=fx+off*0.707,fy+off*0.707; b.box("trim",x-0.06,y+0.06,4.9,10.9,0.65,0.3,yaw=math.radians(45))
face_panel(0,0.05,3.9,4.6,"door",arch=True)         # foyer flat arch entry
# marquee projecting NW + sign band
mx,my=fx-1.15,fy+1.15
b.box("accent",mx,my,4.05,5.55,8.6,2.6,yaw=math.radians(45))
b.box("trim",mx-0.75,my+0.75,4.35,5.3,8.0,0.25,yaw=math.radians(45))
finish(b,9.05,14.1,
 ["Text: 1924-25 Italian Renaissance 2-story reinforced-concrete stucco; Tuscan colonnade wraps 3 street elevations supporting 2nd-floor balcony; storefront bays w/ transoms+recessed entries; 2nd band windows between pilasters, laurel frieze, belt course; corner towers w/ medium hip roofs; NW Liberty tower shifted 45deg, flat-arch foyer, marquee, 4 pilasters/3 bays, arched niches, central Palladian window; NE/SW towers Moorish-arch entries",
  "Photos viewed: pale stucco, dark hip tower roofs, colonnade+balcony along Commercial/12th, LIBERTY marquee, arched tower window flanked by niches"],
 ["Main roof form behind parapet inferred low hip from side photo (text only: red tile replaced by shingles); bay counts from footprint length/photo rhythm; stucco/tile colours inferred (B&W)"],
 az=AZ,height_note="No Overture heightM; 2 tall commercial stories+colonnade from photos, eave 9.05, NW tower hip apex 14.1")

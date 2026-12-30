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
 {'gersId':'2a0b881b-c155-44a6-83be-ef61559e1e0f','version':2,
  'outline':[[-123.0273904,44.937599],[-123.0278567,44.9377162],[-123.0279822,44.9374609],[-123.0277518,44.9374036],[-123.0275166,44.937345],[-123.0273904,44.937599]]},
]
footprints.use(FOOTPRINTS, name='Supreme Court and Library Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100005014"; AZ=-35
# INDEPENDENT REVIEW iter3: cache Text/Photos are .bad placeholders (not digitized); substitute retained labelled. Fixed roof-fan pyramid read, parapet, entry canopy.
# SUBSTITUTE evidence (no cache Text/Photos for this ref; nomination NOT
# photo-reviewed): Oregon Heritage record + Oregon Encyclopedia read;
# Restore Oregon exterior photo viewed. 1914 Beaux Arts, 3 stories+basement/
# attic, white/cream terra cotta, granite foundation, flat roof+parapet,
# symmetrical elevations, engaged Ionic columns, entablature, segmental-
# arched windows, pedimented parapet w/ small arched battlements, eagles
# over N/S inscriptions. Photo: grey granite base, arched ground windows,
# tall 2nd w/ arched hoods at end bays, green spandrels between 2nd/3rd
# at columned centre, square 3rd, dentilled cornice, stepped centre parapet.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.45,0.44,0.42), trim=(0.96,0.94,0.89), accent=(0.35,0.48,0.40))
b.colors["stone"]=(0.52,0.54,0.56); b.colors["glass"]=(0.20,0.16,0.13); b.colors["door"]=(0.35,0.22,0.14)
b.walls(1.05, mat="stone")                 # granite veneer foundation (photo)
b.walls(13.8, 1.0, mat="wall")             # terra cotta block, footprint-rooted
band(b,4.15,4.45,"trim",0.14)              # string course above ground story
band(b,12.85,13.85,"trim",0.22)            # entablature/cornice
band(b,13.85,14.45,"wall",0.12)            # parapet (indep: raise vs roof fan)
b.colors["roof"]=(0.78,0.77,0.74); b.flat_roof(13.95,overhang=-2.2)  # indep: deep inset+near-wall tone so flat roof stops reading as grey pyramid
for idx,(a,c) in enumerate(b.edges()):
    L=math.hypot(c[0]-a[0],c[1]-a[1]); n=max(2,int(L//4.6))
    panels(b,idx,n,1.55,3.75,w=1.55,arch=True)    # segmental-arched ground
    panels(b,idx,n,5.0,8.55,w=1.35)               # tall 2nd
    panels(b,idx,n,9.75,12.35,w=1.25)             # 3rd
# engaged Ionic columns + green spandrels, centre of N (edge0) and S facades
def colonnade(a,c):
    n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.30,0.40,0.50,0.60,0.70):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.28; y=a[1]+(c[1]-a[1])*t+n[1]*0.28
        prism(b,x,y,0.55,4.45,12.85,mat="trim",n=10)
        b.box("trim",x,y,12.55,12.9,1.05,0.8,yaw=yaw)   # capital block
    for t in (0.35,0.45,0.55,0.65):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12
        b.box("accent",x,y,8.65,9.65,1.5,0.16,yaw=yaw)  # green tile spandrel
    # pedimented centre parapet (eagle/inscription zone, simplified)
    mx,my=(a[0]+c[0])/2+n[0]*0.18,(a[1]+c[1])/2+n[1]*0.18
    cs,sn=math.cos(yaw),math.sin(yaw); w=7.0
    p=lambda dx,h:[mx+dx*cs,h,-(my+dx*sn)]
    b.tri("trim",p(-w,14.2),p(w,14.2),p(0,15.55))
    b.box("accent",mx,my,14.2,14.75,2.2,0.3,yaw=yaw)
colonnade(*b.edges()[0])                    # north
colonnade(b.pts[2],b.pts[4])                # south (State St) across split edge
# arched south entry + canopy (photo)
a,c=b.pts[2],b.pts[4]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box("trim",mx+n[0]*0.15,my+n[1]*0.15,0.05,4.15,2.6,0.3,yaw=yaw)
b.box("door",mx+n[0]*0.32,my+n[1]*0.32,0.05,3.55,1.9,0.2,yaw=yaw)
b.box("trim",mx+n[0]*0.35,my+n[1]*0.35,3.55,3.95,2.3,0.25,yaw=yaw)  # indep: arched-entry transom, no projecting canopy in photo
MATS=[{"kind":"substituteText","label":"Oregon Heritage Site Record (cache nomination absent; NOT nomination-reviewed)","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=655967"},
 {"kind":"substituteText","label":"Oregon Encyclopedia","url":"https://www.oregonencyclopedia.org/articles/oregon_supreme_court_building/"},
 {"kind":"substitutePhoto","label":"Restore Oregon exterior photo viewed","url":"https://restoreoregon.org/2023-demuro-award-winner-oregon-supreme-court-rehabilitation-1914-salem/"}]
finish(b,13.85,15.55,
 ["Substitute text: 1914 Beaux Arts 3-story+basement/attic rectilinear block, white terra cotta, granite foundation, flat roof/parapet, engaged Ionic columns, entablature, segmental-arched windows, pedimented parapet",
  "Substitute photo viewed: cream terra cotta, grey base, arched ground/tall 2nd/square 3rd windows, green spandrels at columned centre, dentilled cornice, stepped centre parapet, arched entry"],
 ["No cached nomination Text/Photos for 100005014 and NPS not fetched per instruction; substitute sources only, nomination not photo-reviewed",
  "Eagle/inscription ornament simplified to pedimented parapet block; window counts from photo rhythm, not nomination"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 14.98 adopted approx as parapet/pediment zone; model total 15.55 at centre pediment, eave/cornice 13.85 from 3 stories+basement in substitute text/photo")

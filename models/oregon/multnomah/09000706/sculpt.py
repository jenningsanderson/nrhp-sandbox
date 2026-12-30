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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'0302989b-4bcc-4f5b-ad4c-d07aa3ee69bc','version':2,
  'outline':[[-122.6836435,45.5228529],[-122.6836411,45.5227939],[-122.6832787,45.5227011],[-122.6832539,45.5227141],[-122.6832569,45.5227889],[-122.6832597,45.5228604],[-122.6836435,45.5228529]]},
]
footprints.use(FOOTPRINTS, name='Hotel Alma')
from _oregon_helpers import panels
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF="09000706"; AZ=90  # render1 az125 hid E facade; az90 = photo1 E+S
# Evidence: Text S7 read - 1911 4-story buff-brick Commercial style, flat parapet
# roof, triangular/trapezoidal plan, 3 street facades (12th Ave E, Stark S,
# Burnside N), utilitarian W party wall, tripartite storefronts, sheet-metal
# belt course+cornice, 1/1 wood sash, paneled tripartite bay windows at outside
# bays of floors 2-3, 4th-floor brick panels + cast-stone medallions, low parapet.
# Photos PDF cache is .bad (placeholder PNG, not digitized); nomination photos
# embedded in Text PDF pp.49,51,53,55 VIEWED (E+S, E, N+W party wall/billboard).
# Substitute: Oregon SHPO record (stucco projecting bays, restored storefronts).
b=B(REF, wall=(0.76,0.64,0.46), roof=(0.30,0.28,0.26), trim=(0.88,0.82,0.70), accent=(0.62,0.50,0.36))
b.colors["stucco"]=(0.84,0.76,0.62); b.colors["medal"]=(0.90,0.85,0.74)
b.walls(12.25)                                   # buff brick, footprint-rooted
band(b,3.35,3.68,"trim",0.13)                    # sheet-metal belt course
band(b,9.85,10.05,"accent",0.08)                 # 4th-floor string course
band(b,11.95,12.35,"trim",0.20)                  # cornice
b.walls(13.0,12.35,mat="wall",pts=b._offset(-0.05))  # low parapet (Overture h 13.0)
b.flat_roof(12.30,overhang=-0.1)
# street facades: e1 Stark(S diag), e3+e4 12th(E), e5 Burnside(N); e0 W party blank, e2 SE chamfer
for idx,n in [(1,9),(5,9)]:  # S/N long facades only; E handled below as ONE facade
    panels(b,idx,n,0.45,3.15,w=2.0,mat="glass")          # storefront plate glass
    panels(b,idx,n,4.45,6.35,w=0.95)                     # floor 2
    panels(b,idx,n,7.45,9.35,w=0.95)                     # floor 3
    panels(b,idx,n,10.25,11.75,w=0.85)                   # floor 4
# INDEPENDENT REVIEW fix: E (12th Ave) is ONE 5-bay facade (photo p.51: 2 outside
# bay windows + 3 centre windows floors2-3, 5 windows floor4, entry 2nd bay from
# north). Sculptor split footprint edges e3+e4 into 3+3=6 bays with bays at 1/4,3/4.
_ea,_ec=b.pts[3],b.pts[5]; _en,_eL=b.outward(_ea,_ec); _eyaw=math.atan2(_ec[1]-_ea[1],_ec[0]-_ea[0])
def _epanel(t,h0,h1,w=0.95,mat="glass"):
    x=_ea[0]+(_ec[0]-_ea[0])*t; y=_ea[1]+(_ec[1]-_ea[1])*t
    b.box("trim",x+_en[0]*0.05,y+_en[1]*0.05,h0-0.09,h1+0.09,w+0.22,0.14,yaw=_eyaw)
    b.box(mat,x+_en[0]*0.10,y+_en[1]*0.10,h0,h1,w,0.14,yaw=_eyaw)
for t in (0.14,0.36,0.56,0.90): _epanel(t,0.45,3.15,w=1.9)   # E storefronts
_epanel(0.74,0.05,3.05,w=1.35,mat="door")                    # hotel entry, 2nd from north
for h0,h1 in [(4.45,6.35),(7.45,9.35)]:
    for t in (0.32,0.50,0.68): _epanel(t,h0,h1)              # centre windows flanking bays
for t in (0.12,0.32,0.50,0.68,0.88): _epanel(t,10.25,11.75,w=0.85)  # floor 4, 5 bays
panels(b,2,1,0.05,3.0,w=1.3,doors=(0,))                  # corner entry Stark/12th
# projecting stucco tripartite bays at outside bays, floors 2-3 (text+photo)
for idx in (1,5):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.09,0.91):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.28; y=a[1]+(c[1]-a[1])*t+n[1]*0.28
        b.box("stucco",x,y,4.15,9.65,1.7,0.55,yaw=yaw)
        b.box("glass",x+n[0]*0.30,y+n[1]*0.30,4.55,6.3,0.85,0.10,yaw=yaw)
        b.box("glass",x+n[0]*0.30,y+n[1]*0.30,7.55,9.3,0.85,0.10,yaw=yaw)
for t in (0.12,0.88):  # E outside-bay tripartite bay windows, floors 2-3 (photo)
    x=_ea[0]+(_ec[0]-_ea[0])*t+_en[0]*0.28; y=_ea[1]+(_ec[1]-_ea[1])*t+_en[1]*0.28
    b.box("stucco",x,y,4.15,9.65,1.7,0.55,yaw=_eyaw)
    b.box("glass",x+_en[0]*0.30,y+_en[1]*0.30,4.55,6.3,0.85,0.10,yaw=_eyaw)
    b.box("glass",x+_en[0]*0.30,y+_en[1]*0.30,7.55,9.3,0.85,0.10,yaw=_eyaw)
# 4th-floor brick panels + medallions between/above windows (text)
for idx,n in [(1,9),(5,9)]:
    a,c=b.edges()[idx]; nn,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(n):
        t=(k+1)/(n+1); x=a[0]+(c[0]-a[0])*t+nn[0]*0.07; y=a[1]+(c[1]-a[1])*t+nn[1]*0.07
        b.box("medal",x,y,11.78,12.02,0.42,0.12,yaw=yaw)
# hotel entry marquee over E entry bay t=0.74 (2nd from north, text+photo)
for t in (0.12,0.32,0.50,0.68,0.88):
    x=_ea[0]+(_ec[0]-_ea[0])*t+_en[0]*0.07; y=_ea[1]+(_ec[1]-_ea[1])*t+_en[1]*0.07
    b.box("medal",x,y,11.78,12.02,0.42,0.12,yaw=_eyaw)
mx,my=_ea[0]+(_ec[0]-_ea[0])*0.74+_en[0]*0.8, _ea[1]+(_ec[1]-_ea[1])*0.74+_en[1]*0.8
b.box("accent",mx,my,3.05,3.22,2.4,1.7,yaw=_eyaw)
rec=record(REF)
mats=[{"kind":"nominationText","url":rec["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"Section 7 read; nomination photographs embedded pp.49-55 viewed"},
 {"kind":"nominationPhotos","url":rec["nominationPhotosUrl"],"cache":f"conflation/oregon/cache/{REF}-Photos.pdf.bad","note":"NOT digitized: cache is 150x90 placeholder PNG; not photo-reviewed from this file"},
 {"kind":"substitute","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_siteSummary&resultDisplay=53198","note":"Oregon SHPO record: stucco projecting bays, restored storefronts/canopies (labelled substitute)"},
 {"kind":"nrhpAsset","url":rec["nrhpUrl"]}]
finish(b,12.35,13.0,
 ["Text: 1911 4-story buff-brick Commercial style, flat parapet roof, trapezoidal plan, 3 street facades + W party wall; storefronts, belt course/cornice, 1/1 sash, tripartite bay windows floors 2-3 outside bays, 4th-floor brick panels/medallions",
  "Nomination photos embedded in Text PDF viewed (E+S, E, N+W): light brick, projecting bays, boarded storefronts 2008, blank party wall; Photos PDF itself .bad/not digitized, SHPO substitute labelled"],
 ["Storefront infill/restoration eras simplified to original tripartite plate glass; fire escape and rooftop billboard/signage omitted",
  "Bay-window side lights simplified; window counts from photo rhythm, not surveyed"],
 materials=mats, az=AZ,
 height_note="Overture heightM 13.0 adopted as parapet top; 4 stories from text")

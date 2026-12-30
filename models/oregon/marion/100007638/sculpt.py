# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'0ed20dfe-7cf2-4cbb-a886-f6596565819b','version':2,
  'outline':[[-123.0312404,44.9396712],[-123.0312495,44.9396538],[-123.0309028,44.9395667],[-123.0308663,44.9396396],[-123.0308517,44.939636],[-123.0307928,44.9397543],[-123.0307624,44.9398155],[-123.0307315,44.9398775],[-123.0306762,44.9399887],[-123.0306896,44.9399919],[-123.0306524,44.9400664],[-123.0309424,44.9401389],[-123.0310008,44.9401536],[-123.031038,44.9400791],[-123.0310528,44.9400827],[-123.031229,44.9397307],[-123.031213,44.9397267],[-123.0312214,44.9397087],[-123.0312404,44.9396712]]},
]
footprints.use(FOOTPRINTS, name='State Library of Oregon')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100007638"; AZ=100
# NO cache files for this ref. SUBSTITUTE source (labelled, not NPS cache):
# Oregon SHPO nomination PDF via oregon.gov (same nomination text), read via
# web; nomination PHOTOS NOT VIEWED. Text: 1939 Modernist/Stripped Classical,
# 3 stories+basement, 199.5x103ft, parapet 54ft, penthouse 85x37ft +8ft,
# white marble veneer, granite base, bronze windows/doors, east main entry
# 3 bronze double doors + octagonal transoms + granite steps 20x48ft, paired
# windows 2nd-3rd with bronze sunburst plates, 7 window sets east, 5 south/
# north, round seal + STATE/LIBRARY carving on east top band, flat roof.
b=B(REF,wall=(0.90,0.88,0.83),roof=(0.45,0.44,0.42),trim=(0.78,0.75,0.69),accent=(0.35,0.28,0.20))
b.colors["granite"]=(0.42,0.42,0.44); b.colors["bronze"]=(0.38,0.30,0.20)
b.walls(1.6,mat="granite")          # granite base
b.walls(16.5,1.5)                   # marble block, 54ft to parapet (text)
band(b,15.6,16.7,"trim",0.18)       # slightly recessed parapet / top band
band(b,16.5,16.85,"roof",0.05)
for i in range(len(b.pts)):  # flat roof surface inside parapet
    a,c=b.pts[i],b.pts[(i+1)%len(b.pts)]; b.tri("roof",[b.cx,16.45,-b.cy],b.P(c,16.45),b.P(a,16.45))
# penthouse 85x37ft, set back, +8ft, aligned to footprint long axis
yaw=math.atan2(38.5,-13.9)
_pp=rect(b.cx,b.cy,25.9,11.3,yaw=yaw); b.walls(18.9,16.4,"wall",_pp)
b.box("roof",b.cx,b.cy,18.85,19.05,26.3,11.7,yaw=yaw)  # indep: flat penthouse slab (was sloped wedge)
# paired bronze windows: tall 2nd-3rd tier + 1st tier on long facades
for idx,(a,c) in enumerate(b.edges()):
    L=math.hypot(c[0]-a[0],c[1]-a[1])
    if L<9: continue
    n=max(2,int(L//6))
    panels(b,idx,n,2.8,5.6,w=2.0,mat="glass")  # indep: 1st-floor tier separated
    panels(b,idx,n,7.8,14.4,w=2.0,mat="glass")  # paired 2nd-3rd tier
    panels(b,idx,n,10.7,11.3,w=2.0,mat="bronze")  # sunburst plate BETWEEN 2nd/3rd (text), was at 1st/2nd break
# east main entry (centre of east long facade): 3 bronze doors, steps, seal
ex,ey=17.5,-1.0; eyaw=-0.35
for k in (-3.2,0,3.2):
    cs,sn=math.cos(eyaw),math.sin(eyaw)
    b.box("bronze",ex-k*sn,ey+k*cs,1.5,5.9,0.3,2.5,yaw=eyaw)  # indep: taller glass bronze doors
    b.box("glass",ex-k*sn+0.1,ey+k*cs,6.0,6.9,0.3,1.5,yaw=eyaw)  # octagonal transom approx
b.box("granite",ex+2.6,ey-0.9,0,1.5,6.5,15.5,yaw=eyaw); b.box("granite",ex+4.6,ey-1.6,0,0.75,3.5,16.5,yaw=eyaw)  # indep: wider granite steps/terrace 20x48ft
b.box("trim",ex+0.25,ey,13.9,16.3,0.3,2.7,yaw=eyaw); b.box("bronze",ex+0.42,ey,14.15,16.05,0.3,2.3,yaw=eyaw)  # indep: large round seal approx, centred on top band above doors
finish(b,16.5,19.1,
 ["SUBSTITUTE nomination text (Oregon SHPO PDF via oregon.gov, read via web; no NPS cache for this ref, nomination photos NOT viewed): 1939 Modernist/Stripped Classical, 3 stories+basement 199.5x103ft, parapet 54ft, penthouse 85x37ft +8ft, white marble veneer, granite base, bronze windows/doors, east entry 3 bronze double doors+octagonal transoms+granite steps, paired 2nd-3rd windows with bronze sunburst plates, round seal on east top band, flat ballasted roof"],
 ["Nomination photos not viewed (no cache; substitute text only) - window counts per facade from text (7 east/5 south/5 north sets) approximated by edge length; seal/carving simplified; Overture heightM 11.65 contradicted by text 54ft parapet, text adopted"],
 materials=[{"kind":"substituteNominationText","url":"https://www.oregon.gov/oprd/oh/documents/or_marioncounty_statelibraryoforegon.pdf","note":"Oregon SHPO copy of nomination; NPS cache absent for 100007638, photos not viewed"},
            {"kind":"nrhpAsset","url":"https://npgallery.nps.gov/AssetDetail/NRIS/100007638"}],
 az=AZ,height_note="Text 54ft parapet + 8ft penthouse = 18.9m total; Overture heightM 11.65 rejected as contradicted")

# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000509 Minto Houses, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/81000509-*.pdf).
# Ensemble: 841 John Minto 2st frame vernacular L-plan gable hip front porch; 835 Colonial Bungalow hip; 821 Douglas house; photos ensemble/841 S+E
# Match: ENSEMBLE: old 4be71a67 contains 821 + da5b30ee contains 835 + 868f89dc contains 841, all exact Saginaw addresses; 74248fd4 830 opposite rejected. GERS=821, other GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='81000509'; EAVE=6.0; TOTAL=9.4
NAME='Minto, John and Douglas, Houses'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'4be71a67-b3c1-4545-93d3-ba33db0fbe83','version':2,
  'outline':[[-123.0455998,44.933148],[-123.0455959,44.9332034],[-123.0456231,44.9332043],[-123.0456215,44.9332264],[-123.0457061,44.9332295],[-123.0457077,44.9332074],[-123.0457246,44.933208],[-123.0457281,44.9331591],[-123.0457412,44.9331596],[-123.0457484,44.9330587],[-123.0456623,44.9330556],[-123.0456618,44.9330629],[-123.0456107,44.933061],[-123.045607,44.9331122],[-123.0455829,44.9331113],[-123.0455803,44.9331473],[-123.0455998,44.933148]]},
 {'gersId':'da5b30ee-641c-4137-8c69-366febb53b98','version':2,
  'outline':[[-123.0457495,44.9327737],[-123.0455669,44.932767],[-123.0455648,44.932795],[-123.0455487,44.9327944],[-123.0455459,44.9328325],[-123.045561,44.932833],[-123.0455586,44.9328658],[-123.0457423,44.9328726],[-123.0457495,44.9327737]]},
 {'gersId':'868f89dc-b823-4168-bba6-66ad6c708332','version':2,
  'outline':[[-123.0455524,44.9326172],[-123.0455477,44.9327102],[-123.0458006,44.9327158],[-123.0458038,44.9326329],[-123.045701,44.9326306],[-123.0457017,44.9326152],[-123.0455526,44.9326119],[-123.0455524,44.9326172]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.84,0.80,0.72),roof=(0.37,0.34,0.31),trim=(0.94,0.91,0.85))
# 821 (poly0)
volume(b,5.4,'gable',8.6); panels(b,8,3,0.9,2.7,w=0.95,doors={1}); panels(b,8,3,3.7,5.2,w=0.9); porch_cols(b,8,width_frac=0.7,h=2.9,depth=1.8,ncols=3)
# 835 bungalow (poly1)
b.set_poly(1); volume(b,4.2,'hip',7.0); panels(b,7,3,0.9,2.7,w=0.95,doors={1}); porch_cols(b,7,width_frac=0.8,h=2.9,depth=1.9,ncols=4); dormer(b,b.cx,b.cy,4.8,w=1.6,d=1.3,h=1.0,yaw=3.14)
# 841 John Minto (poly2)
b.set_poly(2); volume(b,6.0,'gable',9.4); panels(b,2,4,0.9,2.8,w=0.95,doors={1}); panels(b,2,4,3.9,5.7,w=0.95); porch_cols(b,2,width_frac=0.75,h=3.0,depth=1.9,ncols=4); b.chimney(3,0,h=10.0)  # JUDGE r1: chimney was floating (absolute coords)
finish(b,'marion')

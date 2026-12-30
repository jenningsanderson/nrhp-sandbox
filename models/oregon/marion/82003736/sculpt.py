# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003736 Queen of Angels Priory, Mount Angel -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003736-*.pdf).
# 4st brick convent main 37x120ft high stuccoed basement, Mansard attic dormers, west front 5 bays each side central hip pavilion, segmental/round-arch sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos west/north/south
# Match: LOBE/complex: old 19541ce6 contains exact 840 S Main 2311m2 articulated main+U wings; main lobe west delineated in polygon, wings modelled lower. 3afd75ad fragment rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='82003736'; EAVE=13.2; TOTAL=21.7 # JUDGE r1: azimuth to west front
NAME='Queen of Angels Priory'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'19541ce6-e8e1-4d81-bc35-2325aa3ef37f','version':1,
  'outline':[[-122.8009194,45.0622107],[-122.8009197,45.0621813],[-122.8008602,45.0621811],[-122.8008606,45.0621386],[-122.8008131,45.0621384],[-122.8008127,45.0621778],[-122.8004041,45.062176],[-122.800403,45.0622993],[-122.8006873,45.0623006],[-122.8006871,45.0623231],[-122.8006063,45.0623228],[-122.8006051,45.0624578],[-122.8006312,45.0624579],[-122.8006305,45.0625354],[-122.8005242,45.0625349],[-122.8005205,45.0629557],[-122.80042,45.0629552],[-122.8004198,45.0629833],[-122.8003431,45.0629829],[-122.8003439,45.0628955],[-122.8002359,45.0628951],[-122.8002341,45.0631078],[-122.8003667,45.0631084],[-122.8003669,45.0630902],[-122.8004223,45.0630904],[-122.8004222,45.063103],[-122.8004901,45.0631033],[-122.8004903,45.0630885],[-122.8005722,45.0630889],[-122.8005721,45.0631108],[-122.8006997,45.0631113],[-122.8007007,45.0629937],[-122.8006756,45.0629936],[-122.8006764,45.0628989],[-122.8006987,45.0628989],[-122.8006999,45.0627661],[-122.8006802,45.062766],[-122.800681,45.0626768],[-122.8007042,45.0626769],[-122.8007055,45.0625369],[-122.8006603,45.0625367],[-122.800661,45.0624602],[-122.800931,45.0624614],[-122.8009323,45.062321],[-122.8009179,45.062321],[-122.8009184,45.0622653],[-122.8009686,45.0622655],[-122.8009691,45.0622109],[-122.8009194,45.0622107]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.58,0.36,0.28),roof=(0.30,0.28,0.27),trim=(0.84,0.78,0.68))
# wings/complex lower volume on full articulated footprint
volume(b,9.0,'flat')
# main block lobe: text-dimension 37x120ft prism rooted on west lobe of polygon
# JUDGE r2: clipped-lobe panels clustered/mansard flat; main prism + west bays instead
_mp=rect(2,12,11.3,36.6); b.set_pts(_mp); volume(b,13.2,'mansard',16.8); band(b,0,1.4,'stone',0.12)
for h0 in (2.0,5.4,8.8,12.0): panels(b,3,11,h0,h0+2.2,w=1.0,arch=(h0>8))
spire(b,2,12,14.5,19.0,r=2.0)
dormer(b,-2,0,14.2,w=1.2,d=1.3,h=1.1,yaw=3.14); dormer(b,-2,24,14.2,w=1.2,d=1.3,h=1.1,yaw=3.14)
finish(b,'marion')

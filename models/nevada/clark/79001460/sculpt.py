#!/usr/bin/env python3
"""Las Vegas Grammar School (330 West Washington Avenue, Las Vegas).
Evidence: Las Vegas Grammar School Branch No.1 (1922, 330 W Washington Ave). NPS Text (additional documentation, OCR garbled) + Photos viewed (side facing east, front facing south, back facing north): one-story stucco/frame Mission Revival, centrally placed curvilinear parapet denoting main entry on south front, low hipped roof, long east side with regular tall classroom windows, arched recessed panels flanking entry, chimney. Later concrete-block portions noted; modelled as 1922 block in footprint.
MATCH: ACCEPT top: score 90.0, point-in-footprint, 579.2 m2, margin 75.3. Footprint long axis N-S matches photo side/front relationship.
Frame u at -89 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001460"; NAME='Las Vegas Grammar School'; GERS="dccc8488-2b0d-4f61-8fe9-dbf1e6c7ea18"
ANG=-89; EAVE=4.0; TOTAL=6.1
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.28, 0.25, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-115.1463395888889, 36.181344466666665)
FOOTPRINTS=[
 {'gersId': 'dccc8488-2b0d-4f61-8fe9-dbf1e6c7ea18', 'version': 2, 'outline': [[-115.1463403, 36.1814634], [-115.1463391, 36.1814117], [-115.1464334, 36.1814102], [-115.1464565, 36.1814099], [-115.1464511, 36.1811739], [-115.1463389, 36.1811757], [-115.1462284, 36.1811772], [-115.1462337, 36.1814132], [-115.1462349, 36.181465], [-115.1463403, 36.1814634]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000008fa5b4a35dc95cc0e23554313a1742401228ac9e5dc95cc04e4ea37f38174240b202322a5fc95cc096140e73381742405872158b5fc95cc0d7d5897038174240a53d6f745fc95cc0c3b1d3b4301742407d68d59d5dc95cc03a2aedc330174240c5ef5cce5bc95cc0f36382d030174240adc497e45bc95cc00788388c381742402a42a0e95bc95cc0302fc03e3a1742408fa5b4a35dc95cc0e23554313a174240",-115.1463395888889,36.181344466666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-13.2,18.8,-10.5,9.8,0,0.45,mat='trim')
    s.walls(-12.8,18.4,-9.8,9.2,0.45,4.0)
    s.roof_hip(-12.8,18.4,-9.8,9.2,4.0,5.6,7.0,over=0.5)
    s.walls(-13.6,-12.8,-3.2,3.2,0.45,4.6,sides='NESW')  # entry block, S front (curvilinear parapet in stage-5 fix)
    W((-12.8,9.2),(18.4,9.2),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.25,1.15,3.4)
    W((-12.8,-9.8),(18.4,-9.8),[0.1,0.28,0.46,0.64,0.82],1.25,1.15,3.4)  # west classroom windows (stage-5: was duplicated on east wall)
    W((-13.6,-3.2),(-13.6,3.2),[0.5],1.7,0.45,3.1,'door')
    W((-12.8,-9.8),(-12.8,9.2),[0.274,0.758],1.6,1.15,3.4,'arch')  # arched panels flanking entry
    W((18.4,-9.8),(18.4,9.2),[0.3,0.7],1.2,1.15,3.4)
    s.chimney(2.0,0,4.6,6.1,0.8)
    s.band(-12.8,18.4,-9.8,9.2,3.7,4.0,mat='trim',off=0.06)
    s.steps(((-13.6,-3.2),(-13.6,3.2)),0.5,w=2.4,top=0.45,n=3)

    # Stage-5 fix: curvilinear (Mission) entry parapet as stepped curved
    # profile, tall regular east classroom windows, stronger chimney.
    # The stage-3 disc/cylinder cap is removed; no overlapping bays.
    for (half,h0,h1) in [(2.9,4.6,5.0),(2.25,5.0,5.35),(1.45,5.35,5.65)]:
        s.box(-13.88,-13.5,-half,half,h0,h1,mat='wall')
        s.box(-13.95,-13.43,-half-0.08,half+0.08,h1-0.09,h1,mat='trim')
    W((-12.8,9.2),(18.4,9.2),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.42,1.0,3.55)
    for i in range(9):
        u=-12.0+i*3.74; s.box(u-0.16,u+0.16,9.12,9.34,0.9,3.7,mat='trim')
    s.box(1.45,2.55,-0.55,0.55,5.55,6.1,mat='wall')  # chimney stack above ridge
    s.box(1.32,2.68,-0.68,0.68,5.98,6.12,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m, hip ridge 5.6 m, entry parapet ~5.65 m, chimney 6.1 m (stage-5); Overture height 6.01 m broadly consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

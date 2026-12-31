#!/usr/bin/env python3
"""Mizpah Hotel (100 Main St., Tonopah).
Evidence: Five-story hotel block ~65 ft high at Main/Brougher, reinforced concrete frame, brick/stone veneer, symmetrical facades 3 bays Main / 5 bays Brougher, paired/triplet upper windows, stone piers at first level, large metal cornice at top, lesser cornices at 1st/2nd levels, projecting frontispiece with large arch on Brougher facade, balcony balustrades at 2nd floor, large lighted roof sign (lettering not modelled).
MATCH: Named Mizpah Hotel footprint, 17.0 m, score 48; second named footprint e1716d67 (27.5 m) is an overlapping duplicate source outline, rejected; Belvada e2795199 is the neighbouring hotel.
Frame u at -161.09 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -11.82..20.86 m, V -7.68..7.76 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001725"; NAME='Mizpah Hotel'; GERS="c9779d2f-a526-447c-88a6-9aed128c5281"
ANG=-161.09; EAVE=19.8; TOTAL=21.2
U0,U1,V0,V1=-11.82,20.86,-7.68,7.76
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-117.23062578333334, 38.06835718333333)
FOOTPRINTS=[
 {'gersId': 'c9779d2f-a526-447c-88a6-9aed128c5281', 'version': 1, 'outline': [[-117.2305239, 38.0684606], [-117.2308873, 38.0683619], [-117.2308276, 38.0682259], [-117.2304956, 38.0683162], [-117.2305258, 38.068385], [-117.2304945, 38.0683935], [-117.2305239, 38.0684606]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000091dc50e7c04e5dc043082351c3084340f4a386dbc64e5dc06e652e15c0084340e84020e1c54e5dc0be9e54a0bb084340cdf79d70c04e5dc0bc64d295be08434097f848efc04e5dc0bb44f5d6c00843401bda006cc04e5dc026e1421ec108434091dc50e7c04e5dc043082351c3084340",-117.23062578333334,38.06835718333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,19.8)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,19.55,19.8,mat='roof')
    s.band(U0,U1,V0,V1,19.25,19.8,mat='wall',off=0.05)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.0,4.2); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,1.0,4.2)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,1.0,4.2); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,1.0,4.2)
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,5.2,7.6); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,5.2,7.6)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,5.2,7.6); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,5.2,7.6)
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,8.6,11.0); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,8.6,11.0)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,8.6,11.0); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,8.6,11.0)
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,12.0,14.4); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,12.0,14.4)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,12.0,14.4); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,12.0,14.4)
    W(((U0,V0),(U1,V0)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,15.4,17.8); W(((U1,V1),(U0,V1)),[0.167, 0.333, 0.5, 0.667, 0.833],1.0,15.4,17.8)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,15.4,17.8); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,15.4,17.8)
    s.win(((U0,V0),(U1,V0)),0.5,3.2,0.2,5.0,'arch')  # Brougher frontispiece arch (face inferred)
    s.band(U0,U1,V0,V1,4.7,5.0,mat='trim',off=0.10); s.band(U0,U1,V0,V1,8.0,8.3,mat='trim',off=0.08)
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,18.9,19.8,mat='trim',off=0.16)  # large metal cornice
    s.rail(((U0+2,V0-0.35),(U1-2,V0-0.35)),5.0,5.9,n=16)

    # stage 5 fix: projecting Brougher frontispiece + large arch, stone piers,
    # projecting 1st/2nd cornices, balcony deck/rails, dark paired sash, framed sign
    _c=(U0+U1)/2
    s.box(_c-2.3,_c+2.3,V0-0.75,V0,0,8.35,mat='wall')
    s.win(((_c-2.3,V0-0.75),(_c+2.3,V0-0.75)),0.5,3.4,0.2,7.9,'arch',mat='roof')
    for _u in [U0+0.4,U0+6.5,U0+13.0,U0+19.5,U1-0.4]:
        s.box(_u-0.38,_u+0.38,V0-0.38,V0,0,4.7,mat='accent')
        s.box(_u-0.38,_u+0.38,V1,V1+0.38,0,4.7,mat='accent')
    s.band(U0,U1,V0,V1,4.7,5.05,mat='trim',off=0.24); s.band(U0,U1,V0,V1,8.0,8.35,mat='trim',off=0.20)
    s.box(U0+1,U1-1,V0-0.7,V0,4.95,5.15,mat='trim')
    s.rail(((U0+1,V0-0.65),(U1-1,V0-0.65)),5.15,6.05,n=30)
    s.rail(((U0+1,V0-0.65),(U0+1,V0)),5.15,6.05,n=3); s.rail(((U1-1,V0-0.65),(U1-1,V0)),5.15,6.05,n=3)
    for _h0,_h1 in [(5.2,7.6),(8.6,11.0),(12.0,14.4),(15.4,17.8)]:
        for _seg,_ts in [(((U0,V0),(U1,V0)),[0.167,0.333,0.5,0.667,0.833]),(((U1,V1),(U0,V1)),[0.167,0.333,0.5,0.667,0.833]),(((U1,V0),(U1,V1)),[0.25,0.5,0.75]),(((U0,V1),(U0,V0)),[0.25,0.5,0.75])]:
            for _t in _ts: s.win(_seg,_t,1.05,_h0,_h1,mat='roof')
    s.box(_c-4.35,_c+4.35,-0.30,0.30,19.95,21.05,mat='roof')
    s.box(_c-4.75,_c+4.75,-0.38,0.38,21.02,21.2,mat='trim'); s.box(_c-4.75,_c+4.75,-0.38,0.38,19.8,19.98,mat='trim')
    s.box(_c-4.75,_c-4.5,-0.38,0.38,19.8,21.2,mat='trim'); s.box(_c+4.5,_c+4.75,-0.38,0.38,19.8,21.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'65 ft = 19.8 m to cornice per nomination; sign board to 21.2 m inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

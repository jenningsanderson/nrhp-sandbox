#!/usr/bin/env python3
"""Hoke County Courthouse (79001725), Main and Edenborough Sts., Raeford.
Evidence: NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO thematic nomination HK0001 text read via search extract, no photos viewed. 1911-12 modest Neoclassical Revival three-story tan brick courthouse by Milburn & Heister on high ashlar base, main facade fronted by tetrastyle pedimented Ionic portico framing main entrance, sash windows with stone lintels/sills, tall triple-hung second-story windows on north and south elevations lighting courtroom, small portico at secondary south entrance, modillion+dentil cornice at base of hipped roof, east-west hall with perpendicular hall from south entrance. No cupola documented for this building (thematic text: cupolas generally absent except Cherokee) - none modelled. Main facade WEST (-u): nomination boundary bounded west by Main St, east by parking lot/county office; portico modelled projecting west of footprint (portico excluded from footprint), east footprint projection modelled as rear pavilion/addition - orientation corrected from earlier east assumption. PARTIAL FOOTPRINT CHECK: chosen footprint only 201.6m2 (13.0x18.3m bbox) with adjacent 169.5m2 footprint 12.9m east of same depth; chosen may be main block only / part of courthouse complex, east building not modelled - footprint too-small/one-of-several risk flagged, identity held for judge/coordinator.
MATCH: score 90.0 point-in-footprint, dist 0.0m, margin 62.9, BUT area only 201.6m2 for three-story courthouse and adjacent east footprint suggests partial/split complex; sculpted on chosen footprint only, identity/completeness flagged, do not treat as complete complex. Chosen GERS f309d95c-736a-44a0-990f-b42498cd1526 v2, score 90.0, dist 0.0m, area 201.6m2, margin 62.9. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, dimensions explicit in build() from footprint extents + evidence.
No procedural generator; individual specification."""
import math, sys
from pathlib import Path
REF="79001725"; NAME="Hoke County Courthouse"; GERS="f309d95c-736a-44a0-990f-b42498cd1526"
ANG=0; EAVE=11.0; TOTAL=13.4
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-79.22174966, 34.9807324)
FOOTPRINTS=[{'gersId': 'f309d95c-736a-44a0-990f-b42498cd1526', 'version': 2, 'outline': [[-79.2217958, 34.9807759], [-79.2218243, 34.9807756], [-79.2218224, 34.9806358], [-79.2217123, 34.9806368], [-79.2217128, 34.9806759], [-79.2216813, 34.9806762], [-79.2216825, 34.9807735], [-79.2217344, 34.980773], [-79.2217347, 34.9808009], [-79.2217961, 34.9808004], [-79.2217958, 34.9807759]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f8d802e731ce53c03c9a8f108a7d4140517d8c5e32ce53c07e5b0b0e8a7d41404b61945632ce53c0b6245179857d4140bd67c98830ce53c086a0b481857d4140b246e28a30ce53c0d93cb3c9867d4140a068c30630ce53c0977b37cc867d41401de6cb0b30ce53c048a46dfc897d41407c197be530ce53c060e63bf8897d4140db38bde630ce53c095b146e28a7d414058f844e831ce53c0adf314de8a7d4140f8d802e731ce53c03c9a8f108a7d4140",-79.22174966,34.9807324)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage1 massing: three-story main block, west portico (outside footprint), east rear projection in footprint
    s.walls(-6.7,3.4,-10.7,4.6,0,EAVE)
    s.walls(-4.2,1.4,4.6,7.6,0,8.6)  # north projection in footprint
    s.walls(3.4,6.2,-6.2,4.5,0,8.6)  # east rear pavilion/addition in footprint
    s.roof_hip(-6.7,3.4,-10.7,4.6,EAVE,TOTAL,3.4,over=0.45)
    s.roof_hip(3.4,6.2,-6.2,4.5,8.6,9.8,1.4,over=0.3)
    s.box(-9.5,-6.7,-6.2,4.5,9.55,10.35,mat='trim')  # west portico entablature
    s.roof_gable(-9.5,-6.7,-6.2,4.5,10.35,11.95,axis='u',over=0.3)  # pedimented tetrastyle portico, facing Main St west
    # STAGE2
    F=((-6.7,4.6),(-6.7,-10.7))  # west main facade
    for i in range(5):
        t=(i+0.5)/5
        s.win(F,t,1.15,1.7,4.1); s.win(F,t,1.15,8.15,10.25)
        if i!=2: s.win(F,t,1.2,4.9,7.5)
    s.win(F,0.5,1.9,1.35,4.45,'door')
    for v in (4.6,-10.7):  # north/south elevations, tall triple-hung courtroom level
        seg=((-6.7,v),(3.4,v)) if v>0 else ((3.4,v),(-6.7,v))
        for i in range(3):
            t=(i+0.5)/3
            s.win(seg,t,1.25,1.7,4.1); s.win(seg,t,1.3,4.65,7.85); s.win(seg,t,1.15,8.15,10.25)
    E=((6.2,-6.2),(6.2,4.5))  # east rear elevation
    for i in range(4):
        t=(i+0.5)/4; s.win(E,t,1.1,1.7,4.1); s.win(E,t,1.15,4.9,7.5)
    # STAGE3
    s.band(-6.7,3.4,-10.7,4.6,0,1.35,mat='trim',off=0.1)  # high ashlar base
    s.band(-6.7,3.4,-10.7,4.6,10.45,11.02,mat='trim',off=0.16)  # modillion/dentil cornice
    s.band(-6.7,3.4,-10.7,4.6,4.45,4.72,mat='trim',off=0.07)
    for v in (-4.9,-1.65,1.65,3.9): s.column(-9.15,v,1.35,9.55,r=0.34)  # Ionic portico columns, simplified
    s.box(-9.65,-6.6,-6.5,4.8,0,1.35,mat='trim'); s.steps(((-9.65,-6.5),(-9.65,4.8)),0.5,w=3.2,top=1.35,n=5)
    s.box(-3.4,0.6,-12.15,-10.7,3.85,4.15,mat='trim')  # small south secondary portico roof
    for u in (-3.1,0.3): s.column(u,-11.95,0.7,3.85,r=0.17)
    s.box(-3.6,0.8,-12.3,-10.6,0,0.7,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m inferred from three stories on high ashlar base; hip ridge 13.4m inferred; Overture height 6.59m inconsistent with three stories, not used.",photo_credit="NRHP nomination substitute text (NC HPO/NARA; NPS PDF not digitized, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

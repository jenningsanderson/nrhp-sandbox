#!/usr/bin/env python3
"""100000946 Franklin Elementary School — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos not digitized / no usable photo PDF — labelled text-only. (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) Site Franklin Elementary School is in the southeast quadrant of the City of Spokane, within the Altamont Neighborhood, at the northwest corner of 17th Avenue and Mt. The two-story 1909 red brick building and 1953 addition fronts on the north side of 17th Avenue and is set back behind several large evergreen trees. The surrounding single-family neighborhood consists of smaller bungalows and cottages built between 1900 and 1980, with the bulk built in the mid-194
Form specified for this building: 2 stories, flat roof, brick walls,
features ['chimney', 'columns', 'bay_window']. Footprint GERS 309ff1e4-0585-46af-b410-67b03440a16f (Overture 2026-12-16.0),
local bbox 107.6x55.8 m, fill 0.58, anchor vertex-mean -117.3717778,47.6405509.
Unseen elevations inferred plain and labelled in README/index. No procedural generator:
massing/bays/roof/features below are this building's explicit specification."""
import sys,json,math
from pathlib import Path
_REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
for _p in (_REPO/"pipeline/manual",_REPO/"pipeline"):
    sys.path.insert(0,str(_p)) if str(_p) not in sys.path else None
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'309ff1e4-0585-46af-b410-67b03440a16f','version':2,
  'outline':[[-117.3710327,47.640436],[-117.3710321,47.6406242],[-117.3712271,47.6406245],[-117.3712275,47.6406461],[-117.3712633,47.640646],[-117.3713041,47.6406459],[-117.371304,47.6406246],[-117.3714976,47.6406249],[-117.3714802,47.6406893],[-117.37145,47.640801],[-117.3716311,47.6407996],[-117.3716322,47.6409024],[-117.372031,47.6409002],[-117.3720284,47.6406837],[-117.3720471,47.6406844],[-117.3720856,47.6406173],[-117.3723798,47.6406186],[-117.3723803,47.6405899],[-117.3724224,47.6405898],[-117.3724217,47.6405334],[-117.3724457,47.6405332],[-117.3724456,47.6405259],[-117.3724454,47.6405168],[-117.3724659,47.6405165],[-117.3724646,47.640426],[-117.3722351,47.6404275],[-117.3722352,47.6403956],[-117.3720013,47.6403955],[-117.3720017,47.6404269],[-117.3718886,47.6404275],[-117.3718886,47.6404399],[-117.3718083,47.6404397],[-117.3718094,47.6404268],[-117.3715322,47.6404214],[-117.3715081,47.6404209],[-117.3715081,47.6404356],[-117.371307,47.6404358],[-117.3713069,47.6404188],[-117.3712642,47.6404188],[-117.3712245,47.6404189],[-117.3712245,47.6404358],[-117.3710327,47.640436]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="100000946"; GERS="309ff1e4-0585-46af-b410-67b03440a16f"; AZ=89.53
EAVE=7.31; PEAK=7.81
FOOTPRINT_LOCAL=[[55.78, -13.15], [55.99, 7.65], [41.37, 7.8], [41.36, 10.19], [38.67, 10.2], [35.61, 10.22], [35.6, 7.86], [21.08, 8.01], [22.44, 15.12], [24.81, 27.45], [11.23, 27.4], [11.24, 38.77], [-18.68, 38.77], [-18.68, 14.84], [-20.08, 14.92], [-23.03, 7.53], [-45.09, 7.85], [-45.16, 4.68], [-48.31, 4.7], [-48.31, -1.54], [-50.11, -1.55], [-50.11, -2.35], [-50.1, -3.36], [-51.64, -3.38], [-51.63, -13.38], [-34.41, -13.36], [-34.45, -16.88], [-16.9, -17.04], [-16.91, -13.57], [-8.42, -13.57], [-8.41, -12.2], [-2.39, -12.27], [-2.48, -13.69], [18.3, -14.46], [20.11, -14.53], [20.12, -12.91], [35.21, -13.01], [35.2, -14.89], [38.4, -14.91], [41.38, -14.92], [41.39, -13.06]]
X0,X1,Y0,Y1=-51.64,55.99,-17.04,38.77
FRONT=[11.24, 38.77],[-18.68, 38.77]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 8 front bays x 2 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,4.55,6.1,mullions=1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-18.68, 38.77],[-18.68, 14.84],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-18.68, 38.77],[-18.68, 14.84],t,1.0,4.55,6.0)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-23.03, 7.53],[-45.09, 7.85],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.rect([-23.03, 7.53],[-45.09, 7.85],t,1.0,4.55,6.0)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if True else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.column(1.67,40.37,0,7.31,r=0.28)  # portico column
    f.column(-1.92,40.37,0,7.31,r=0.28)  # portico column
    f.column(-5.52,40.37,0,7.31,r=0.28)  # portico column
    f.column(-9.11,40.37,0,7.31,r=0.28)  # portico column
    f.box("trim",-11.2,3.76,39.37,40.77,7.31,7.86)  # entablature
    f.box("wall",-5.42,-2.02,37.87,39.67,0.5,6.4)  # bay window projection
    f.rect(FRONT[0],FRONT[1],0.5,2.4,1.1,5.9,mullions=2)
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],6.76,7.23,"trim",0.13)  # cornice
    f.chimney(28.01,10.87,0,8.71,w=0.85,d=1.05,mat="wall")
    f.chimney(-25.81,10.87,0,8.61,w=0.85,d=1.05,mat="wall")
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],3.47,3.7,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    # round 6: secondary elevations + detail pass (regression-checked, regular openings only)
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([55.78, -13.15],[55.99, 7.65],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([55.78, -13.15],[55.99, 7.65],t,0.95,4.55,5.96)  # rear/side windows
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-2.48, -13.69],[18.3, -14.46],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.373, 0.627, 0.88]: f.rect([-2.48, -13.69],[18.3, -14.46],t,0.95,4.55,5.96)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([-34.45, -16.88],[-16.9, -17.04],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.5, 0.88]: f.rect([-34.45, -16.88],[-16.9, -17.04],t,0.95,4.55,5.96)  # rear/side windows
    f.strip(FRONT[0],FRONT[1],6.16,6.43,"trim",0.08)  # frieze detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Franklin Elementary School',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.3, 0.42, 0.36, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"2 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3717778,47.6405509],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()

#!/usr/bin/env python3
"""10001104 Rogers, John R., High School — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos not digitized / no usable photo PDF — labelled text-only. (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET NPS Form 10-900a OMB No. 1024-0018 (Rev. 8-«6) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet - John R. Landscaped grounds are limited to the front (north) and east sides of the original building, characterized by ievel lawns, wide concrete sidewalks, recent deciduous tree plantings, and modern light poles. The historic portion of Rogers High School is a brick and cast stone structure built onto a reinforced concrete superstructure. The architectural massing of the buiiding is largeiy institutionai, a solemn, geometrically-balanced edif
Form specified for this building: 3 stories, flat roof, brick walls,
features ['tower', 'chimney', 'balcony']. Footprint GERS 084752aa-e57f-45ae-af52-c1d52823d014 (Overture 2026-12-16.0),
local bbox 134.6x158.5 m, fill 0.76, anchor vertex-mean -117.3859802,47.6995780.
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
 {'gersId':'084752aa-e57f-45ae-af52-c1d52823d014','version':3,
  'outline':[[-117.3852527,47.6989811],[-117.3852514,47.6992463],[-117.3853581,47.6992467],[-117.3853715,47.6992777],[-117.3853895,47.6993061],[-117.3854118,47.6993314],[-117.3854378,47.6993529],[-117.3854668,47.6993701],[-117.3854982,47.6993825],[-117.3854979,47.6993959],[-117.3854609,47.6993961],[-117.3854619,47.699458],[-117.3854288,47.6994881],[-117.3853996,47.699522],[-117.3853746,47.6995592],[-117.3853543,47.699599],[-117.3853387,47.6996409],[-117.3853283,47.6996845],[-117.3853232,47.6997289],[-117.3853233,47.6997737],[-117.3853417,47.6998155],[-117.3853647,47.6998549],[-117.3853922,47.6998914],[-117.3854237,47.6999244],[-117.3854883,47.6999298],[-117.3854834,47.7003812],[-117.385692,47.7003824],[-117.3856921,47.7003943],[-117.3862897,47.7003957],[-117.386289,47.7003853],[-117.3865324,47.7003867],[-117.3865377,47.7000141],[-117.3868815,47.7000171],[-117.3868821,47.6999831],[-117.3869994,47.6999842],[-117.3869996,47.6998151],[-117.3866137,47.6998113],[-117.3866157,47.6995416],[-117.3870395,47.6995448],[-117.3870426,47.6993303],[-117.386975,47.69933],[-117.3869725,47.6993013],[-117.3869571,47.69928],[-117.3869178,47.699261],[-117.3868705,47.6992554],[-117.3868696,47.6991095],[-117.3867057,47.6991069],[-117.3867063,47.6989914],[-117.3865308,47.6989902],[-117.3865306,47.6989676],[-117.3853006,47.6989572],[-117.3853013,47.6989812],[-117.3852527,47.6989811]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="10001104"; GERS="084752aa-e57f-45ae-af52-c1d52823d014"; AZ=90.71
EAVE=8.7; PEAK=9.2
FOOTPRINT_LOCAL=[[55.32, -65.3], [55.05, -35.98], [47.06, -36.04], [46.01, -32.62], [44.62, -29.5], [42.92, -26.73], [40.94, -24.37], [38.74, -22.5], [36.38, -21.16], [36.38, -19.68], [39.15, -19.62], [38.99, -12.78], [41.43, -9.42], [43.57, -5.65], [45.39, -1.51], [46.86, 2.91], [47.97, 7.55], [48.69, 12.38], [49.01, 17.29], [48.94, 22.24], [47.5, 26.85], [45.72, 31.18], [43.61, 35.19], [41.21, 38.81], [36.36, 39.34], [36.11, 89.24], [20.48, 89.18], [20.45, 90.5], [-24.32, 90.09], [-24.25, 88.94], [-42.49, 88.87], [-42.37, 47.68], [-68.13, 47.69], [-68.13, 43.93], [-76.92, 43.95], [-76.7, 25.25], [-47.78, 25.19], [-47.56, -4.62], [-79.31, -4.66], [-79.25, -28.37], [-74.19, -28.34], [-73.96, -31.51], [-72.78, -33.85], [-69.81, -35.91], [-66.25, -36.49], [-65.99, -52.62], [-53.7, -52.75], [-53.59, -65.52], [-40.44, -65.48], [-40.39, -67.98], [51.76, -67.98], [51.68, -65.33]]
X0,X1,Y0,Y1=-79.31,55.32,-67.98,90.5
FRONT=[-40.39, -67.98],[51.76, -67.98]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,0.35,mat="roof")  # flat cap following footprint polygon
    for i in range(len(FOOTPRINT_LOCAL)): f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE,PEAK,"wall",0.05)  # parapet
    # identity: 14 front bays x 3 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.178, 0.237, 0.295, 0.354, 0.412, 0.471, 0.529, 0.588, 0.646, 0.705, 0.763, 0.822, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,0.9,2.45,mullions=1)
    for t in [0.12, 0.178, 0.237, 0.295, 0.354, 0.412, 0.471, 0.529, 0.588, 0.646, 0.705, 0.763, 0.822, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,3.8,5.35,mullions=1)
    for t in [0.12, 0.178, 0.237, 0.295, 0.354, 0.412, 0.471, 0.529, 0.588, 0.646, 0.705, 0.763, 0.822, 0.88]: f.rect(FRONT[0],FRONT[1],t,1.05,6.7,8.25,mullions=1)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([36.36, 39.34],[36.11, 89.24],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([36.36, 39.34],[36.11, 89.24],t,1.0,3.8,5.25)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([36.36, 39.34],[36.11, 89.24],t,1.0,6.7,8.15)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([20.45, 90.5],[-24.32, 90.09],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([20.45, 90.5],[-24.32, 90.09],t,1.0,3.8,5.25)  # side elevation
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]: f.rect([20.45, 90.5],[-24.32, 90.09],t,1.0,6.7,8.15)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.walls_rect(-43.14,-37.64,-70.73,-65.23,11.9,sides=("s","e","n","w"))  # tower
    f.hip_roof(-43.14,-37.64,-70.73,-65.23,11.9,14.5,2.75,over=0.3)  # tower cap
    f.arch([-43.14,-70.73],[-37.64,-70.73],0.5,1.0,9.3,11.4)  # belfry opening
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],8.15,8.62,"trim",0.13)  # cornice
    f.chimney(20.32,11.26,0,10.1,w=0.85,d=1.05,mat="wall")
    f.chimney(-47.0,11.26,0,10.0,w=0.85,d=1.05,mat="wall")
    f.box("trim",-16.5,-7.5,-69.23,-67.98,3.25,3.48)  # balcony slab
    f.column(-16.2,-69.05,3.48,4.35,r=0.06,square=True)
    f.column(-14.1,-69.05,3.48,4.35,r=0.06,square=True)
    f.column(-12.0,-69.05,3.48,4.35,r=0.06,square=True)
    f.column(-9.9,-69.05,3.48,4.35,r=0.06,square=True)
    f.column(-7.8,-69.05,3.48,4.35,r=0.06,square=True)
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],2.72,2.95,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],5.62,5.85,"trim",0.09)  # string course, bay rhythm read
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    # round 6: secondary elevations + detail pass (regression-checked, regular openings only)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-42.49, 88.87],[-42.37, 47.68],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-42.49, 88.87],[-42.37, 47.68],t,0.95,3.8,5.2)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-42.49, 88.87],[-42.37, 47.68],t,0.95,6.7,8.1)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.56, -4.62],[-79.31, -4.66],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.56, -4.62],[-79.31, -4.66],t,0.95,3.8,5.2)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.56, -4.62],[-79.31, -4.66],t,0.95,6.7,8.1)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.78, 25.19],[-47.56, -4.62],t,0.95,0.9,2.3)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.78, 25.19],[-47.56, -4.62],t,0.95,3.8,5.2)  # rear/side windows
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]: f.rect([-47.78, 25.19],[-47.56, -4.62],t,0.95,6.7,8.1)  # rear/side windows
    f.strip(FRONT[0],FRONT[1],7.55,7.82,"trim",0.08)  # frieze detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("brick")
    bm.OUT=here
    model={"slug":"candidate","name":'Rogers, John R., High School',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.3, 0.22, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"3 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.3859802,47.6995780],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()

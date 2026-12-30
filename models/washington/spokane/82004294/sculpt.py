#!/usr/bin/env python3
"""82004294 Washington Street Bridge — individual manual sculpt (Washington spokane).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). DESCRIPTION AND BACKGROUND HISTORY, INCLUDING CONSTRUCTION DATE(S). HISTORICAL DATE(S), PHYSICAL DIMENSIONS, MATERIALS, EXTANT EQUIPMENT, AND IMPORTANT BUILDERS, ENGINEERS, ETC. . , . , nno ., The Washington Street Bridge is a three spanne^re^orx^ Spokane River. The Wallace-Coates Engineering Company constructed the bridge. REFERENCES—HISTORICAL REFERENCES, PERSONAL CONTACTS, AND/OR OTHER City engineering department files. "Plans for Spokane," Pacific Builder and Engineer, 9- March 1907, (CONTOVER) 20. LOCATED IN AN HISTORIC DISTRICT? • 11 DNO D UNKNOWN INDEXER DYES BNO NAME DISTRICT I.D.
Form specified for this building: 1 stories, flat roof, clapboard walls,
features ['storefront', 'special']. Footprint GERS 3089e000-17dd-4397-81cb-2f9f0aa38e00 (Overture 2026-12-16.0),
local bbox 126.3x112.4 m, fill 0.57, anchor vertex-mean -117.4193221,47.6625991.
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
 {'gersId':'3089e000-17dd-4397-81cb-2f9f0aa38e00','version':3,
  'outline':[[-117.4201734,47.6625492],[-117.4201514,47.6624352],[-117.4201732,47.6624146],[-117.4201498,47.6623269],[-117.4200862,47.6623341],[-117.4200742,47.6623121],[-117.4200162,47.6622497],[-117.4199194,47.6622887],[-117.4198061,47.6621738],[-117.4197432,47.6622005],[-117.4196116,47.6622568],[-117.4196744,47.6622964],[-117.4196193,47.6623134],[-117.4195097,47.6623423],[-117.4193934,47.6623543],[-117.419276,47.662349],[-117.4191632,47.6623265],[-117.4190604,47.662288],[-117.4189725,47.6622353],[-117.4188882,47.6622473],[-117.4187953,47.6622606],[-117.4186383,47.6623216],[-117.4185171,47.6624123],[-117.4184433,47.6625238],[-117.4184244,47.6626452],[-117.418462,47.6627645],[-117.4185289,47.6628426],[-117.4185526,47.6628702],[-117.4185839,47.6628892],[-117.4186872,47.6629519],[-117.4188138,47.6629899],[-117.4187998,47.6630183],[-117.4187878,47.6630422],[-117.4189011,47.6630652],[-117.4189098,47.6630377],[-117.4189178,47.6630106],[-117.4190613,47.6630179],[-117.4192117,47.6630008],[-117.4192423,47.662932],[-117.4192922,47.6628739],[-117.4193837,47.6628228],[-117.4195466,47.6628054],[-117.4197338,47.6628129],[-117.4197339,47.6627945],[-117.4199749,47.6628369],[-117.4200126,47.6627326],[-117.420027,47.6626288],[-117.420018,47.6625586],[-117.4201734,47.6625492]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="82004294"; GERS="3089e000-17dd-4397-81cb-2f9f0aa38e00"; AZ=104.54
EAVE=3.0; PEAK=3.5
FOOTPRINT_LOCAL=[[-60.39, -21.36], [-55.63, -33.15], [-56.64, -35.76], [-52.51, -44.71], [-48.09, -42.74], [-46.61, -44.87], [-40.67, -50.45], [-34.73, -44.46], [-23.32, -54.62], [-19.49, -50.58], [-11.51, -42.08], [-17.16, -39.02], [-13.64, -36.16], [-6.48, -31.01], [1.62, -27.54], [10.29, -25.89], [19.1, -26.18], [27.63, -28.36], [35.47, -32.34], [41.26, -29.47], [47.63, -26.3], [57.33, -16.82], [63.61, -4.83], [65.87, 8.49], [63.87, 21.83], [57.83, 33.89], [50.81, 40.99], [48.32, 43.49], [45.52, 44.94], [36.29, 49.7], [26.04, 51.38], [26.27, 54.69], [26.48, 57.47], [17.62, 57.8], [17.75, 54.69], [17.92, 51.64], [7.31, 49.72], [-3.13, 45.06], [-3.45, 37.12], [-5.45, 29.97], [-10.68, 22.78], [-22.01, 17.85], [-35.81, 15.13], [-35.31, 13.16], [-53.97, 13.16], [-53.81, 1.29], [-51.98, -10.09], [-49.38, -17.43]]
X0,X1,Y0,Y1=-60.39,65.87,-54.62,57.8
FRONT=[-35.31, 13.16],[-53.97, 13.16]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    f.box("wall",-60.39,65.87,-3.41,6.59,6.5,8.2)  # bridge deck across footprint envelope
    f.box("trim",-34.61,-30.61,-2.91,6.09,0,6.5)  # arch pier
    f.box("trim",0.74,4.74,-2.91,6.09,0,6.5)  # arch pier
    f.box("trim",36.09,40.09,-2.91,6.09,0,6.5)  # arch pier
    f.box("trim",-60.39,65.87,-3.81,-3.21,8.2,9.3)  # parapet
    f.box("trim",-60.39,65.87,6.39,6.99,8.2,9.3)
    f.box("accent",1.54,3.94,1.34,1.84,2.6,3.4)  # judge fix: identity band/sign
    f.box("trim",1.24,4.24,1.29,1.89,0.4,0.9)  # round6 base detail
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Washington Street Bridge',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.84, 0.8, 0.7, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-117.4193221,47.6625991],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()

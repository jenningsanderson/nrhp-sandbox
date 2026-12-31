#!/usr/bin/env python3
"""San Ysidro Church (80002570), Church Rd., Corrales.
Evidence read/viewed: NPS nomination Section 7 and photos. Post-1868 one-story adobe cruciform church, corner front towers with wooden cupolas and steep pyramid corrugated-metal roofs and crosses, main gable roof, transept hip roofs, sacristy shed roof, polygonal apse, center double doors, square window above, long narrow 2/2 windows, buttressed front towers.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Nearest historic cruciform footprint, 14.0 m. Rejected named San Ysidro Catholic Church candidate 296.4 m away: nomination distinguishes historic west church from 1966 east highway church.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -17 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='80002570'; NAME='San Ysidro Church'; GERS='41301925-b785-4630-8bc3-03b0e37cc351'
ANG=-17; EAVE=5.5; TOTAL=11.2
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.55, 0.5, 0.46, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-106.61563438333333,35.23367034166667)
FOOTPRINTS=[{'gersId': '41301925-b785-4630-8bc3-03b0e37cc351', 'version': 2, 'outline': [[-106.6155478, 35.233687], [-106.615531, 35.2337322], [-106.6156661, 35.2337657], [-106.6156836, 35.2337185], [-106.6157363, 35.2337316], [-106.6157609, 35.2336654], [-106.6157069, 35.233652], [-106.6157233, 35.2336079], [-106.6156545, 35.2335908], [-106.6156396, 35.2336309], [-106.6154947, 35.2335949], [-106.6154679, 35.2336672], [-106.6155478, 35.233687]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000fc87992265a75ac00c40a374e99d414026ab22dc64a75ac0d582cdefea9d41406030c91267a75ac09936d208ec9d4140bfab2f5c67a75ac02ffce07cea9d414071dd393968a75ac05805c5eaea9d4140f4e967a068a75ac0779a71bfe89d4140fbdae9bd67a75ac08f52094fe89d4140a738b30268a75ac02b4b19dde69d4140a8c821e266a75ac0c052a74de69d4140d707a3a366a75ac0e36a099ee79d414020d7e14364a75ac096010c70e69d4140388f79d363a75ac0ee128bcee89d4140fc87992265a75ac00c40a374e99d4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-9,11,-4,4,0,5.5)
    s.roof_gable(-9,11,-4,4,5.5,8.0,axis='u',over=0.32)
    s.walls(5,11,-8.5,8.5,0,5.5)
    s.roof_hip(5,11,-8.5,8.5,5.5,7.5,2.52,over=0.32)
    s.walls(-12.6,-9.4,-6.6,-3.4,0,6.4)
    s.pyramid(-11.0,-5.0,1.85,1.85,6.4,10.4)
    s.walls(-12.6,-9.4,3.4,6.6,0,6.4)
    s.pyramid(-11.0,5.0,1.85,1.85,6.4,10.4)
    s.prism([(11,-3),(13.4,-2.3),(14.8,0),(13.4,2.3),(11,3)],0,4.5,mat='wall',cap='roof')  # polygonal apse
    s.cone(12.6,0,2.1,4.5,5.7,mat='roof',seg=6)
def openings(s):
    for t in (0.5,): s.win(((-9, -4), (-9, 4)),t,1.8,0,3.2,'door')
    for t in (0.5,): s.win(((-9, -4), (-9, 4)),t,1.1,3.8,5.0,'rect')
    for t in (0.5,): s.win(((-13, -7), (-13, -3)),t,1.0,4.6,6.4,'arch')
    for t in (0.5,): s.win(((-13, 3), (-13, 7)),t,1.0,4.6,6.4,'arch')
    for t in (0.08, 0.5, 0.92): s.win(((-9, 4), (5, 4)),t,0.85,1.5,4.4,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-9, -4), (5, -4)),t,0.85,1.5,4.4,'rect')
def refinement(s):
    s.box(-11.12,-10.88,-5.15,-4.85,10.2,11.2,mat='trim')  # tower cross
    s.box(-11.45,-10.55,-5.12,-4.88,10.8,10.97,mat='trim')
    s.box(-11.12,-10.88,4.85,5.15,10.2,11.2,mat='trim')
    s.box(-11.45,-10.55,4.88,5.12,10.8,10.97,mat='trim')
    s.box(-13.7,-12.9,-7.2,-2.8,0,4.8,mat='wall')  # tower buttress mass
    s.box(-13.7,-12.9,2.8,7.2,0,4.8,mat='wall')
    # stage-5: smaller corner cupolas, long narrow windows, transept/tower openings
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-9,4),(5,4)),t,0.72,1.4,4.65,'rect')
        s.win(((-9,-4),(5,-4)),t,0.72,1.4,4.65,'rect')
    for t in (0.25,0.75):
        s.win(((5,8.5),(11,8.5)),t,0.8,1.5,4.4,'rect')
        s.win(((5,-8.5),(11,-8.5)),t,0.8,1.5,4.4,'rect')
    for v in (-5,5):
        s.win(((-12.6,v-1.6),(-12.6,v+1.6)),0.5,0.95,4.2,6.0,'arch')
        s.band(-12.6,-9.4,v-1.6,v+1.6,6.08,6.44,mat='trim',off=0.07)
    # stage-6: cupolas + front doors/square window at scale
    for v in (-5,5):
        s.cyl(-11,v,2.05,6.2,7.6,mat='wall',seg=8)  # cupola drum
        s.win(((-13.05,v-1.6),(-13.05,v+1.6)),0.5,1.35,4.0,6.2,'arch')
        s.cyl(-11,v,2.3,7.6,7.95,mat='trim',seg=8)  # cupola cornice
        s.cone(-11,v,2.25,7.95,10.9,mat='roof',seg=8)
        s.box(-11.16,-10.84,v-0.16,v+0.16,10.9,12.0,mat='trim')
        s.box(-11.55,-10.45,v-0.14,v+0.14,11.45,11.72,mat='trim')
    s.box(-9.45,-8.95,-1.55,1.55,0,3.7,mat='accent')  # paired front doors
    s.box(-9.55,-8.9,-0.1,0.1,0,3.7,mat='trim')
    s.box(-9.5,-9.0,-1.85,1.85,3.7,4.05,mat='trim')  # door lintel
    s.box(-9.48,-9.02,-1.05,1.05,4.25,6.15,mat='accent')  # square window
    s.box(-9.6,-9.48,-0.08,0.08,4.25,6.15,mat='trim'); s.box(-9.6,-9.48,-1.05,1.05,5.12,5.28,mat='trim')
    for w,h in ((3.2,6.6),(2.2,7.4),(1.2,8.2)):
        s.box(-9.45,-8.9,-w,w,h-0.8,h,mat='wall')  # stepped front gable
    s.steps(((-9,-3),(-9,3)),0.5,w=4.6,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.5m/total 11.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
 photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    # stage-6: every material carries explicit evidence baseColorFactor, no texture
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    _trim=[min(1.0,c+0.20) for c in WALL[:3]]+[1]  # pale stone/stucco trim from wall colour
    _cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":_trim}
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]=_cols.get(m["name"],WALL)
        m["pbrMetallicRoughness"].pop("baseColorTexture",None)
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()

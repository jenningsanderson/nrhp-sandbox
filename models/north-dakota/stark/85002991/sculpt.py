#!/usr/bin/env python3
"""Stark County Courthouse (1937), Third St N, Dickinson. Section 7 + Photo 22 viewed: Art Moderne, main 3-story flat-roof block, 1-story flat-roof wing projecting each corner, light buff Hebron brick, Indiana limestone base+trim, tall narrow window strips with stone spandrels, carved stone spandrels above 1st-floor front windows/doors, southeast front entrance steps, reflective glass replacements noted. Match: certain: point-in-footprint score 115, Overture name Stark County Courthouse; merged outline incl corner wings. Anchor=footprint ring vertex-mean. Frame u at -6deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="85002991"; NAME='Stark County Courthouse'; GERS="6fbb1e63-363b-46d9-a90a-eebb1fd772d1"
ANG=-6; EAVE=13.5; TOTAL=14.3
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-102.78447373548387,46.88225009032258)
FOOTPRINTS=[
 {"gersId": "6fbb1e63-363b-46d9-a90a-eebb1fd772d1", "version": 3, "outline": [[-102.7845177, 46.8823817], [-102.7845728, 46.8823858], [-102.7845907, 46.8822739], [-102.7846658, 46.8822795], [-102.784631, 46.8824967], [-102.784801, 46.8825095], [-102.7848161, 46.8824151], [-102.7848416, 46.8822563], [-102.7848484, 46.8822141], [-102.7846753, 46.8822012], [-102.7846716, 46.8822247], [-102.7845893, 46.8822185], [-102.784606, 46.8821147], [-102.7844489, 46.8821029], [-102.7844419, 46.8821466], [-102.7844164, 46.8821447], [-102.7843947, 46.882143], [-102.7843651, 46.8821409], [-102.7843312, 46.8821383], [-102.7843133, 46.8821369], [-102.7842875, 46.8821351], [-102.7842612, 46.8821331], [-102.7842679, 46.8820913], [-102.7841166, 46.88208], [-102.7840742, 46.882345], [-102.7841917, 46.8823538], [-102.7842002, 46.8823009], [-102.7843361, 46.8823111], [-102.7844515, 46.8823197], [-102.7844424, 46.8823761], [-102.7845177, 46.8823817]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f0000008528ba8935b259c0610b30e2f17047403255d57036b259c037ba9404f2704740ba4fe9bb36b259c0a44ee559ee7047408a52e7f637b259c03337df88ee704740611bf16437b259c0f9a9e0a6f57047408f37f92d3ab259c064744012f6704740f4b74e6d3ab259c090ff5dfaf2704740942243d83ab259c0519841c6ed7047405994c8f43ab259c0f8c84164ec704740a8debf1e38b259c0f83e0bf8eb70474066063b0f38b259c0991c2dbdec704740a8120ab636b259c08db62a89ec704740b48f15fc36b259c012e96d22e970474086b8286934b259c0779a71bfe87047402d87cc4b34b259c088a3062eea7047408c1cd8e033b259c07c6b161eea704740f7e9d38533b259c09ab2d30fea704740ec27ad0933b259c065fb35fee9704740e04e7d7b32b259c0478666e8e97047405754693032b259c0230ca8dce970474058ca32c431b259c0ac938ecde97047406461e35531b259c00b9cc7bce97047405e73fd7131b259c006cb225ee87047400c5064f72eb259c0543a58ffe7704740cba88d452eb259c0026553aef0704740db52623230b259c02b4025f8f07047401121095630b259c09d5d633cef7047409fa40a9032b259c0ebb2f391ef7047401573107434b259c0ea0e18daef7047402166e54d34b259c0d22236b3f17047408528ba8935b259c0610b30e2f1704740",-102.78447373548387,46.88225009032258)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-16,16,-10,10,0,13.5)                # main 3-story block
    s.box(-16.3,16.3,-10.3,10.3,13.5,14.3,mat="roof")
    for u0,u1,v0,v1 in ((-24,-16,-13,-3),(16,24,-13,-3),(-24,-16,3,13),(16,24,3,13)):
        s.walls(u0,u1,v0,v1,0,5.0)               # corner 1-story wings
        s.box(u0-0.25,u1+0.25,v0-0.25,v1+0.25,5.0,5.6,mat="roof")
def identity(s):
    for u in (-13,-9.5,-6,-2.5,2.5,6,9.5,13):
        s.win(((-16,-10),(16,-10)),(u+16)/32,1.6,3.4,12.6)     # tall strips S
        s.win(((16,10),(-16,10)),(16-u)/32,1.6,3.4,12.6)
    for v in (-6.5,-2.5,2.5,6.5):
        s.win(((16,-10),(16,10)),(v+10)/20,1.6,3.4,12.6)
        s.win(((-16,10),(-16,-10)),(10-v)/20,1.6,3.4,12.6)
    s.win(((-16,-10),(16,-10)),0.5,3.2,0.2,3.8,"door")         # south entrance
    for u in (-20,20):
        for v in (-8,8): s.win(((u-4,v-5),(u+4,v-5)),0.5,4.5,1.4,4.2)
def finish(s):
    s.band(-16,16,-10,10,0,1.1,mat="trim",off=0.1)              # limestone base
    s.band(-16,16,-10,10,12.85,13.5,mat="trim",off=0.12)
    for u in (-14.7,-11.2,-7.7,-4.2,4.2,7.7,11.2,14.7):
        s.box(u-0.32,u+0.32,-10.32,-10.05,1.1,13.5,mat="trim")  # piers S
    s.steps(((-16,-10),(16,-10)),0.5,w=4.2,top=0.6,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5m from photo 3-story block; wings 5m.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

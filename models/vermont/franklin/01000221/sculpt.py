#!/usr/bin/env python3
"""Parish of the Holy Trinity (01000221), Swanton, Franklin County, VT.
Evidence: V-shaped complex: 1876 clapboard parish house and 1909 red/purple Swanton marble church at 110 degrees, connected by flat-roofed angled hall (Section 7).
Evidence: Marble wing 1x6 bay, stepped buttresses, large Gothic north window, two-story crenelated bell tower.
Evidence: Parish house 3x4 bay with projecting vestibule, Gothic sash, scalloped slate roof; photos confirm marble church/tower + clapboard house.
Match: confident: point-in named Holy Trinity footprint. Chosen bfbc5775-9593-48d2-9aea-9182ec5559f7 score 90.0 dist 0.0m.
Footprint problem: complex merged V footprint; angled wings approximated as offset rectangular masses + hall, tower simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -31.9 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.00 HELD): red/purple marble church vs white clapboard parish house, crenelated tower with pinnacles, stepped buttresses, large Gothic north window, angled hall."""
import sys
from pathlib import Path
REF="01000221"; NAME='Parish of the Holy Trinity'; GERS="bfbc5775-9593-48d2-9aea-9182ec5559f7"
ANG=-31.9; EAVE=6.2; TOTAL=14.2
WALL=[0.5, 0.32, 0.35, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-73.12372952941176, 44.9172367117647)
FOOTPRINTS=[
 {'gersId': 'bfbc5775-9593-48d2-9aea-9182ec5559f7', 'version': 1, 'outline': [[-73.1238301, 44.9174415], [-73.1239559, 44.9174036], [-73.1238369, 44.9172056], [-73.123818, 44.9172113], [-73.1238016, 44.917184], [-73.1237649, 44.9171677], [-73.1237905, 44.9171389], [-73.1237569, 44.917124], [-73.123771, 44.9171081], [-73.1237081, 44.9170802], [-73.1236084, 44.9171926], [-73.1235738, 44.9171772], [-73.1235364, 44.9172194], [-73.1235674, 44.9172331], [-73.1235036, 44.9173051], [-73.1237677, 44.9174224], [-73.1238108, 44.9174094], [-73.1238301, 44.9174415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000ab7015d5ec4752c0213f1bb96e7546405c29bae4ee4752c0c89d2d7b6d7546406fe29af1ec4752c0a2da3bfe66754640fe2955a2ec4752c0c5820c2e6775464051cc8b5dec4752c00d350a496675464022799dc3eb4752c049394ec0657546408d43fd2eec4752c0d8b1b6ce64754640e1890fa2eb4752c03830b951647546405e4c33ddeb4752c0c73258cc6375464005f060d5ea4752c092674de262754640b2e03433e94752c00d912e91667546401e6915a2e84752c08451ff0f6675464066773705e84752c0dd20ff716775464083763d87e84752c083a7ebe4677546400dbca47be74752c01d7ae6406a75464046f35bcfeb4752c0154fe2186e75464010392284ec4752c08005d5ab6d754640ab7015d5ec4752c0213f1bb96e754640",-73.12372952941176,44.9172367117647)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-18.0,-4.0,-6.0,12.0,0,5.4,mat='trim')  # white clapboard parish house
    s.roof_gable(-18.0,-4.0,-6.0,12.0,5.4,9.4,axis='v',gable='trim')
    s.walls(2.0,11.1,-13.8,10.0,0,6.2)
    s.roof_gable(2.0,11.1,-13.8,10.0,6.2,10.8,axis='v')
    s.prism([(-4.0,-8.0),(2.0,-4.0),(2.0,2.0),(-4.0,2.0)],0,4.2,mat='trim',cap='roof')  # angled connecting hall (V junction)
    W(((-18.0,-6.0),(-4.0,-6.0)),[0.125, 0.375, 0.625, 0.875],1.15,1.4,4.6,'gothic')
    W(((-4.0,12.0),(-18.0,12.0)),[0.125, 0.375, 0.625, 0.875],1.15,1.4,4.6,'gothic')
    W(((-18.0,12.0),(-18.0,-6.0)),[0.167, 0.5, 0.833],1.15,1.4,4.6,'gothic')
    W(((-4.0,-6.0),(-4.0,12.0)),[0.167, 0.5, 0.833],1.15,1.4,4.6,'gothic')
    W(((2.0,-13.8),(11.1,-13.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.4,5.2,'gothic')
    W(((11.1,10.0),(2.0,10.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.4,5.2,'gothic')
    W(((2.0,10.0),(2.0,-13.8)),[0.5],1.15,1.4,5.2,'gothic')
    W(((11.1,-13.8),(11.1,10.0)),[0.5],1.15,1.4,5.2,'gothic')
    W(((-4.0,-8.0),(2.0,-8.0)),[0.25, 0.75],1.15,1.2,3.4,'gothic')
    W(((2.0,2.0),(-4.0,2.0)),[0.25, 0.75],1.15,1.2,3.4,'gothic')
    W(((-4.0,2.0),(-4.0,-8.0)),[0.25, 0.75],1.15,1.2,3.4,'gothic')
    W(((2.0,-8.0),(2.0,2.0)),[0.25, 0.75],1.15,1.2,3.4,'gothic')
    s.win(((-4.0,-6.0),(-4.0,12.0)),0.5,1.25,0.25,2.85,'door')
    # two-story crenelated marble bell tower with corner pinnacles
    s.box(8.2,11.8,-13.8,-9.8,0,12.2,mat='wall'); s.box(8.05,11.95,-13.95,-9.65,12.2,12.85,mat='wall')
    for u in (8.55,9.55,10.55,11.45):
        s.box(u-0.24,u+0.24,-14.05,-13.7,12.85,13.55,mat='wall'); s.box(u-0.24,u+0.24,-10.0,-9.65,12.85,13.55,mat='wall')
    for u,v in ((8.35,-13.65),(11.65,-13.65),(8.35,-9.95),(11.65,-9.95)):
        s.cone(u,v,0.34,12.85,14.2,mat='wall',seg=6)  # pinnacles
    s.win(((8.2,-13.8),(11.8,-13.8)),0.5,1.3,8.6,11.5,'gothic')
    s.win(((2.0,-13.8),(11.1,-13.8)),0.42,3.1,1.3,6.1,'gothic')  # large Gothic north window
    s.box(-15.5,-11.5,-8.2,-6.0,0,4.4,mat='trim'); s.roof_gable(-15.5,-11.5,-8.2,-6.0,4.4,6.0,axis='v',over=0.15,gable='trim')  # parish vestibule
    s.win(((-15.5,-8.2),(-11.5,-8.2)),0.5,1.4,0.25,3.2,'door')
    s.band(2.0,11.1,-13.8,10.0,5.8,6.2,mat='trim',off=0.08); s.chimney(0,4,5.5,8.5,w=0.8,mat='wall')
    for v in (-10.5,-6.5,-2.5,1.5,5.5,9.0):  # stepped marble buttresses, church sides
        s.box(1.45,2.05,v-0.42,v+0.42,0,2.8,mat='wall'); s.box(1.65,2.05,v-0.32,v+0.32,2.8,5.8,mat='wall')
        s.box(11.05,11.65,v-0.42,v+0.42,0,2.8,mat='wall'); s.box(11.05,11.45,v-0.32,v+0.32,2.8,5.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 10.8m/tower 15.0m; Overture height 9.2m is main-roof scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

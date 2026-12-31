#!/usr/bin/env python3
"""Vermont Statehouse (70000739), Montpelier, Washington County, VT.
Evidence: 1859 Vermont State House, granite exterior walls, Doric portico with granite columns/entablature, windows with moulded granite caps and brackets (nomination description).
Evidence: Central building surmounted by dome and cupola capped by Ceres, Goddess of Agriculture; 1886 rough-granite annex (remodelled 1918) for committee rooms.
Evidence: Photos viewed: hexastyle portico, pediment, gilded dome on drum, flanking wings. Modelled central block + annex wing inside merged footprint.
Match: confident (point-in-footprint, named Vermont State Capitol, score 107.9). Chosen 62752887-90b5-43a2-8458-0a166b6da608 score 107.9 dist 0.0m.
Footprint problem: severely merged footprint (2837m2, whole capitol complex); central block/annex partition inferred, portico/dome placed from photos, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -17.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="70000739"; NAME='Vermont Statehouse'; GERS="62752887-90b5-43a2-8458-0a166b6da608"
ANG=-17.8; EAVE=12.6; TOTAL=16.4
WALL=[0.74, 0.72, 0.68]; ROOF=[0.34, 0.36, 0.38]; ACCENT=[0.85, 0.62, 0.18]; TEXTURE="ashlar"
ANCHOR=(-72.58059765909091, 44.26273831590909)
FOOTPRINTS=[
 {'gersId': '62752887-90b5-43a2-8458-0a166b6da608', 'version': 2, 'outline': [[-72.5807537, 44.2627747], [-72.5809569, 44.2628182], [-72.581014, 44.2626863], [-72.5809287, 44.2626675], [-72.5808548, 44.2626512], [-72.5809167, 44.2624928], [-72.5807146, 44.262452], [-72.5807341, 44.2624069], [-72.5804235, 44.262338], [-72.5804021, 44.2623875], [-72.5802287, 44.262349], [-72.5801725, 44.2624789], [-72.5803519, 44.2625187], [-72.5802892, 44.2626411], [-72.5806157, 44.2627165], [-72.5806202, 44.2627089], [-72.5806989, 44.2627273], [-72.580683, 44.2627602], [-72.5806626, 44.2627577], [-72.5806538, 44.2627779], [-72.5805644, 44.2627615], [-72.5805653, 44.2627513], [-72.5804981, 44.2627361], [-72.5804839, 44.2627247], [-72.5804636, 44.262719], [-72.5804494, 44.2627019], [-72.5804131, 44.2627044], [-72.5804043, 44.2627152], [-72.5803901, 44.2627108], [-72.5803742, 44.2627247], [-72.5803146, 44.2628693], [-72.5804122, 44.2628853], [-72.580402, 44.2629042], [-72.5805545, 44.2629377], [-72.5805464, 44.2629654], [-72.5806114, 44.2629755], [-72.5805951, 44.2630236], [-72.5806968, 44.2630381], [-72.5807029, 44.2630134], [-72.5807984, 44.263028], [-72.5808513, 44.2629057], [-72.5808899, 44.2629115], [-72.5809041, 44.2628504], [-72.5807354, 44.2628169], [-72.5807537, 44.2627747]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002d000000fc2191112b2552c0ad5bf399a2214640ad78d9652e2552c094e5da06a4214640292158552f2552c0bacd65b49f214640b3f391ef2d2552c06d1cb1169f214640606e9cb92c2552c0a920f58d9e214640d10c3dbd2d2552c0bdb7335d99214640d2d3916d2a2552c08962f2069821464002cb5bbf2a2552c054df9e8c962146401c959ba8252552c0c03fa54a94214640e781d94e252552c08ab0e1e995214640d7ac8e77222552c0b491eba6942146407862d68b212552c0edb199e898214640f9aa4b7c242552c0528b77369a214640350e5075232552c0f18a3b399e214640d3c2c0ce282552c04fcfbbb1a02146406899a0e1282552c01feffa71a0214640af14b82b2a2552c019a2540ca1214640f69507e9292552c060d85020a2214640a9407793292552c0d722580ba221464014538e6e292552c0484ecbb4a221464033ce95f7272552c0ef92382ba2214640512c5cfb272552c0a13da8d5a1214640f8b880e1262552c0427d2656a1214640b196f1a5262552c0fb2c85f6a02146402ea1cc50262552c0d784b4c6a0214640e77e3d15262552c06d8c4237a0214640e1aafc7c252552c0f5413b4ca02146404cbd1358252552c0c014d4a6a0214640059b841c252552c02b27eb81a02146404c1cd4d9242552c0fb2c85f6a02146400b19d9df232552c0ab4f83b3a5214640c34c3679252552c0b10cbb39a62146401d226e4e252552c0937d46d8a6214640ecc20fce272552c057314bf1a7214640e07316ac272552c0627da8d9a8214640d3abb7bc282552c01b13622ea9214640f1ad5978282552c0c009e0c1aa2146401439e9222a2552c00e8d823bab214640500c7f3c2a2552c073b44f6caa2146406d640dcd2b2552c055f7c8e6aa214640b455eeaa2c2552c04bb7dbe4a6214640e9c4d44c2d2552c0041f8315a721464030e763882d2552c0c9def714a521464049a8cfc42a2552c0052bf3fba3214640fc2191112b2552c0ad5bf399a2214640",-72.58059765909091,44.26273831590909)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-26,17,-17,26,0,12.6)
    s.roof_gable(-26,17,-17,26,12.6,16.4,axis='v')
    s.walls(17,41,-32,-2,0,10.8)
    s.roof_gable(17,41,-32,-2,10.8,14.0,axis='u')
    # stage-2 identity/openings
    W(((-26,-17),(17,-17)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,1.6,4.6)
    W(((17,26),(-26,26)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,1.6,4.6)
    W(((-26,26),(-26,-17)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,1.6,4.6)
    W(((17,-17),(17,26)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,1.6,4.6)
    W(((-26,-17),(17,-17)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,6.2,9.2)
    W(((17,26),(-26,26)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,6.2,9.2)
    W(((-26,26),(-26,-17)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,6.2,9.2)
    W(((17,-17),(17,26)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,6.2,9.2)
    W(((-26,-17),(17,-17)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,10.2,12.0)
    W(((17,26),(-26,26)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.45,10.2,12.0)
    W(((-26,26),(-26,-17)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,10.2,12.0)
    W(((17,-17),(17,26)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.45,10.2,12.0)
    W(((17,-32),(41,-32)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,1.6,4.4)
    W(((41,-2),(17,-2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,1.6,4.4)
    W(((17,-2),(17,-32)),[0.125, 0.375, 0.625, 0.875],1.45,1.6,4.4)
    W(((41,-32),(41,-2)),[0.125, 0.375, 0.625, 0.875],1.45,1.6,4.4)
    W(((17,-32),(41,-32)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,6.0,9.0)
    W(((41,-2),(17,-2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.45,6.0,9.0)
    W(((17,-2),(17,-32)),[0.125, 0.375, 0.625, 0.875],1.45,6.0,9.0)
    W(((41,-32),(41,-2)),[0.125, 0.375, 0.625, 0.875],1.45,6.0,9.0)
    s.win(((-26,26),(-26,-17)),0.5,1.25,0.25,2.85,'door')
    BX(-32,-26,-8,12,11.8,13.0,mat='accent')
    for v in (-6,-2,2,6,10): s.column(-31.2,v,0,11.8,r=0.72)
    s.roof_gable(-32,-26,-9,13,13.0,16.2,axis='u',over=0.3)
    s.cyl(-4,4,7.5,15.8,21.5,mat='wall',seg=18)
    s.cyl(-4,4,1.95,27.9,29.7,mat='trim',seg=12); s.cone(-4,4,2.3,29.7,31.1,mat='accent',seg=12)
    for i in range(12):
        import math as _m; a=_m.radians(i*30)
        s.win(((-4+7.5*_m.cos(a-0.13),4+7.5*_m.sin(a-0.13)),(-4+7.5*_m.cos(a+0.13),4+7.5*_m.sin(a+0.13))),0.5,1.4,17.2,20.4)
    # stage-3 materials/refinement
    s.band(-26,17,-17,26,12.1,12.6,mat='trim',off=0.14); s.band(-26,17,-17,26,0,1.2,mat='trim',off=0.1)
    s.steps(((-26,26),(-26,-17)),0.55,w=6.0,top=0.9,n=4)
    # stage-5 judge fix: gilded hemispherical dome on drum, Ceres lantern,
    # hexastyle Doric portico with pediment facing front, larger windows
    _c=s.T(-4,4); s.B.g.sphere('accent',[_c[0],21.4,-_c[1]],8.25,y_scale=0.86,segments=24,rings=12)
    s.cyl(-4,4,0.34,31.0,32.5,mat='accent',seg=8)
    s.cone(-4,4,0.62,32.5,33.6,mat='accent',seg=8)
    BX(-32.3,-25.8,-8.6,12.6,11.55,13.05,mat='trim')
    s.band(17,41,-32,-2,10.35,10.8,mat='trim',off=0.11)
    s.band(17,41,-32,-2,0,1.0,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.6m/ridge 16.4m, dome top 27.5m, Ceres lantern to 30.6m; Overture height 9.4m excludes dome.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

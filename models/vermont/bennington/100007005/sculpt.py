""" E. J. Bullock Block (100007005), Readsboro, Bennington County, VT.
1891 Second Empire 3-story wood-frame commercial block, dormered mansard roof, pyramidal tower over front central bay (substitute: Wikipedia summary of nomination; NPS pdfhost not digitized).
Ground-floor storefronts either side of recessed centre entrance, each with recessed entry flanked by large four-pane windows; offices above, hall third floor.
Match: matched score 115, point-in-footprint, exact name 'E. J. Bullock Block'. Footprint problem: none.
Frame u at 64.3 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='100007005'; NAME='E. J. Bullock Block'; GERS='b5eaea24-b828-4427-b2b8-a4c0a597ed75'
ANG=64.3; EAVE=9.6; TOTAL=15.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-72.948515325,42.7720482)
FOOTPRINTS=[{"gersId":'b5eaea24-b828-4427-b2b8-a4c0a597ed75',"version":1,"outline":[[-72.9485259, 42.7721712], [-72.9486524, 42.7719771], [-72.9485047, 42.7719252], [-72.9483783, 42.7721193], [-72.9485259, 42.7721712]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000050000002dfaf9a5b43c52c0e0748181d662454067518eb8b63c52c066e14625d06245408ca60e4db43c52c0a87ae871ce6245401cafe53ab23c52c0220e23ced46245402dfaf9a5b43c52c0e0748181d6624540',-72.948515325,42.7720482)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-11.22,11.22,-6.01,6.01,0,9.6,mat='wall')
    s.roof_hip(-11.22,11.22,-6.01,6.01,9.6,12.6,3.61)
    s.band(-11.22,11.22,-6.01,6.01,9.1,9.6,mat="trim",off=0.12)
def _stage2(s):
    s.win(((-9.42,6.01),(9.42,6.01)),0.1,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.3,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.5,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.7,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.9,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.1,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.3,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.5,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.7,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.9,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.1,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.3,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.5,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.7,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,6.01),(9.42,6.01)),0.9,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.125,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.375,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.625,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.875,1.05,0.5,3.6,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.125,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.375,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.625,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.875,1.05,4.4,7.0,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.125,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.375,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.625,1.05,7.8,9.4,kind='rect')
    s.win(((-9.42,-6.01),(9.42,-6.01)),0.875,1.05,7.8,9.4,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.125,1.05,0.5,3.6,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.375,1.05,0.5,3.6,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.625,1.05,0.5,3.6,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.875,1.05,0.5,3.6,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.125,1.05,4.4,7.0,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.375,1.05,4.4,7.0,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.625,1.05,4.4,7.0,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.875,1.05,4.4,7.0,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.125,1.05,7.8,9.4,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.375,1.05,7.8,9.4,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.625,1.05,7.8,9.4,kind='rect')
    s.win(((-11.22,-5.05),(-11.22,5.05)),0.875,1.05,7.8,9.4,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.125,1.05,0.5,3.6,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.375,1.05,0.5,3.6,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.625,1.05,0.5,3.6,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.875,1.05,0.5,3.6,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.125,1.05,4.4,7.0,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.375,1.05,4.4,7.0,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.625,1.05,4.4,7.0,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.875,1.05,4.4,7.0,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.125,1.05,7.8,9.4,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.375,1.05,7.8,9.4,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.625,1.05,7.8,9.4,kind='rect')
    s.win(((11.22,-5.05),(11.22,5.05)),0.875,1.05,7.8,9.4,kind='rect')
    s.win(((-9.87,6.01),(9.87,6.01)),0.18,2.4,0.5,3.6)
    s.win(((-9.87,6.01),(9.87,6.01)),0.38,2.4,0.5,3.6)
    s.win(((-9.87,6.01),(9.87,6.01)),0.62,2.4,0.5,3.6)
    s.win(((-9.87,6.01),(9.87,6.01)),0.82,2.4,0.5,3.6)
    s.win(((-9.87,6.01),(9.87,6.01)),0.5,1.6,0.1,3.4,kind="door")
def _stage3(s):
    s.band(-11.22,11.22,-6.01,6.01,0,0.55,mat="accent",off=0.06)
    s.band(-11.22,11.22,-6.01,6.01,9.15,9.6,mat="trim",off=0.10)
    s.walls(-1.6,1.6,3.88,7.08,0,11.8)
    s.pyramid(0.0,5.48,1.9,1.9,11.8,15.0)
    s.win(((-1.6,5.48),(1.6,5.48)),0.5,1.0,9.4,11.2,kind="arch")
    s.dormer(-5.97,5.08,"N",9.2)
    s.dormer(0.0,5.08,"N",9.2)
    s.dormer(5.97,5.08,"N",9.2)
    s.steps(((-9.87,6.01),(9.87,6.01)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: steep dormered mansard, larger pyramidal tower over front central bay, storefronts + recessed centre entrance
    s.roof_hip(-11.35,11.35,-6.15,6.15,9.55,12.35,1.85)   # steep mansard slope
    s.roof_hip(-9.55,9.55,-4.35,4.35,12.35,13.15,2.6)     # shallow mansard cap
    s.band(-11.22,11.22,-6.01,6.01,9.15,9.7,mat="trim",off=0.16)  # mansard cornice
    for u in (-8.6,-4.3,4.3,8.6):
        s.dormer(u,5.55,"N",9.55,w=1.3,h=1.85); s.dormer(u,-5.55,"S",9.55,w=1.3,h=1.85)
    for v in (-3.2,0.0,3.2):
        s.dormer(-10.7,v,"W",9.55,w=1.3,h=1.85); s.dormer(10.7,v,"E",9.55,w=1.3,h=1.85)
    s.walls(-2.25,2.25,3.7,7.45,0,12.45,mat="wall")        # tower over front central bay, enlarged
    s.band(-2.25,2.25,3.7,7.45,11.9,12.45,mat="trim",off=0.14)
    s.pyramid(0.0,5.55,2.65,2.65,12.45,15.35)
    s.win(((-1.5,7.45),(1.5,7.45)),0.5,1.35,9.7,11.7,kind="arch")
    s.win(((-1.5,7.45),(1.5,7.45)),0.5,1.5,4.5,7.1); s.win(((-1.5,7.45),(1.5,7.45)),0.5,1.5,7.8,9.35)
    for c in (-6.6,6.6):                                    # storefronts either side of centre
        for du in (-2.7,2.7): s.win(((c+du-1.55,6.01),(c+du+1.55,6.01)),0.5,2.75,0.45,3.55)
        s.win(((c-0.95,6.01),(c+0.95,6.01)),0.5,1.55,0.1,3.3,kind="door")  # recessed store entry
    s.box(-11.3,11.3,5.95,6.22,3.65,4.15,mat="trim")       # storefront cornice/sign band
    s.win(((-1.05,7.45),(1.05,7.45)),0.5,1.8,0.1,3.45,kind="door")  # recessed centre entrance
    for seg in [((-9.42,-6.01),(9.42,-6.01)),((-11.22,-5.05),(-11.22,5.05)),((11.22,-5.05),(11.22,5.05))]:
        for t in (0.14,0.32,0.5,0.68,0.86):
            for z0,z1 in [(4.45,7.0),(7.85,9.35)]: s.win(seg,t,1.4,z0,z1)  # side/rear upper rows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m, total 15.0m; Overture height 13.8; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

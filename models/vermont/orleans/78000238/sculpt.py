#!/usr/bin/env python3
"""Hayden, William, House (78000238), Albany, Orleans County, VT.
Evidence: Brick Greek Revival mansion 35x48ft, 2.5 stories, 5 bays wide x 4 deep, centred entrance east facade, pedimented gable ends, raised granite foundation.
Evidence: Brick pilasters with granite capitals form recessed panels (5 front, 3 south, 4 north), bracketed cornice, granite entrance posts/lintel with Ionic columns, pseudo-Palladian triple window above.
Evidence: 6/6 sash with granite sills/lintels, triangular gable windows, sheet-metal roof, four chimneys in Georgian pairs. Burned 2.5-story brick wing 31x26ft + servants wing formerly attached. Photos show mansion front/gable, historic wing left.
Match: Chosen f730401b score33.6 name William Hayden House dist22.6m; rejected 085a9108 (same name, 68m2, 55.9m) as small outbuilding/garage fragment.
Footprint problem: merged/oversize: 487m2 footprint merges mansion (35x48ft), restored wing and outbuildings; modelled mansion + wing at documented scale, garage not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 70 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): 22 m wing + servants block removed;
burned 31x26 ft wing shown only as its granite foundation/cellar hole as at
listing (modern restored wing in the merged footprint not built), triangular
gable windows, raised granite foundation, pilaster capitals, Ionic entrance
with sidelights, pseudo-Palladian triple window."""
import sys
from pathlib import Path
REF="78000238"; NAME='Hayden, William, House'; GERS="f730401b-6bdc-43fb-a231-a85d320cc015"
ANG=70; EAVE=7.6; TOTAL=11.8
WALL=[0.5, 0.26, 0.2]; ROOF=[0.44, 0.46, 0.48]; ACCENT=[0.88, 0.86, 0.8]; TEXTURE="brick"
ANCHOR=(-72.39006345909091, 44.709853754545456)
FOOTPRINTS=[
 {'gersId': 'f730401b-6bdc-43fb-a231-a85d320cc015', 'version': 1, 'outline': [[-72.3899963, 44.7098084], [-72.3899746, 44.7098838], [-72.3898928, 44.709872], [-72.3898512, 44.7100166], [-72.3900179, 44.7100409], [-72.3900225, 44.7100249], [-72.3900593, 44.7100303], [-72.3900788, 44.7099624], [-72.390043, 44.7099572], [-72.3900465, 44.7099451], [-72.3900907, 44.7099515], [-72.3901351, 44.7097978], [-72.3901495, 44.7097999], [-72.3901535, 44.7097863], [-72.3901809, 44.7097903], [-72.390203, 44.7097139], [-72.3901565, 44.7097071], [-72.3901521, 44.7097221], [-72.390067, 44.7097097], [-72.3900621, 44.7097267], [-72.390044, 44.709724], [-72.3900188, 44.7098117], [-72.3899963, 44.7098084]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000e8830ab3f51852c08a366c00db5a464053510658f51852c0e87aec78dd5a4640893cee00f41852c04d2cf015dd5a46409b937252f31852c0fe4eeed2e15a4640b256a30df61852c04529c69ee25a4640118dee20f61852c03f6c8e18e25a46400b4048bbf61852c0a4d5da45e25a46403a37120df71852c0e1b1440ce05a46402942ea76f61852c0a5c7a5e0df5a4640d55a9885f61852c04c3a257bdf5a464052befb3ef71852c0821fd5b0df5a464063e135f9f71852c0e9e280a7da5a464040c39b35f81852c01f9a1eb9da5a4640e0ba6246f81852c00dd30847da5a464087414fb9f81852c04fc29668da5a464045f30016f91852c02002b3e7d75a464099f4f752f81852c0981ea8aed75a4640ce7d8340f81852c0cd5f7c2cd85a4640ed0f94dbf61852c0b59377c4d75a46402eba06c7f61852c08bcc1253d85a464011001c7bf61852c0d9976c3cd85a4640d0b46911f61852c0bae81a1cdb5a4640e8830ab3f51852c08a366c00db5a4640",-72.39006345909091,44.709853754545456)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def Pt(u,v,h):
        x,y=s.T(u,v); return [x,h,-y]
    # mansion 14 x 11 m (48 x 35 ft), raised granite foundation
    s.walls(8,22,-6,5,0,7.6); s.roof_gable(8,22,-6,5,7.6,11.8,axis="v")
    s.walls(7.88,22.12,-6.12,5.12,0,1.0,mat="trim",sides="NESW")
    # burned wing (31 x 26 ft = 9.4 x 7.9 m): granite foundation + cellar
    # hole only, as documented at listing; no full-mass wing/servants block
    s.walls(-1.4,8,-4,3.9,0,0.9,mat="trim")
    s.box(-1.15,7.75,-3.75,3.65,0,0.28,mat="accent")  # cellar hole
    for u in (9.8,12.4,17.6,20.2):
        W(((8,-6),(22,-6)),((u-8)/14,),1.1,1.2,3.4); W(((8,-6),(22,-6)),((u-8)/14,),1.1,4.6,6.9)
    s.win(((8,-6),(22,-6)),0.5,1.7,0.35,3.3,"door")
    for u in (13.55,16.45):  # entrance sidelights
        W(((8,-6),(22,-6)),((u-8)/14,),0.55,0.9,3.1)
    s.box(13.9,16.1,-6.14,-5.98,3.32,3.62,mat="trim")  # transom band
    for u in (14.15,15.0,15.85):  # pseudo-Palladian triple window above
        W(((8,-6),(22,-6)),((u-8)/14,),0.72,4.5,6.8,"arch" if u==15.0 else "rect")
    for u in (8.6,11.1,13.7,16.3,18.9,21.4):  # brick pilasters, granite capitals
        s.box(u-0.28,u+0.28,-6.35,-6.0,0,7.6,mat="wall")
        s.box(u-0.38,u+0.38,-6.42,-5.98,6.95,7.3,mat="trim")
    for v in (-4,-1,2,4):
        W(((22,-6),(22,5)),((v+6)/11,),1.1,1.2,3.4); W(((22,-6),(22,5)),((v+6)/11,),1.1,4.6,6.9)
    # triangular gable windows in both pedimented ends (not discs)
    for v,off in ((-6,-0.1),(5,0.1)):
        s.B.g.triangle("accent",Pt(13.7,v+off,8.35),Pt(16.3,v+off,8.35),Pt(15.0,v+off,10.05))
        s.B.g.triangle("trim",Pt(13.55,v+off*0.7,8.2),Pt(16.45,v+off*0.7,8.2),Pt(15.0,v+off*0.7,10.2))
    for u,v in ((10,-3),(10,2),(20,-3),(20,2)): s.chimney(u,v,8.6,12.5,w=0.85,mat="wall")
    s.band(8,22,-6,5,7.15,7.6,mat="trim",off=0.12)  # bracketed cornice/entablature band
    s.brackets(((8,-6),(22,-6)),7.15,n=12)
    s.box(13.2,16.8,-7.0,-6.0,3.35,3.7,mat="trim")  # granite entrance lintel
    for u in (13.6,16.4): s.column(u,-6.8,0.35,3.35,r=0.16)  # Ionic columns
    s.steps(((8,-6),(22,-6)),0.5,w=3.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/ridge 11.8m from 2.5-story mansion, steep c.60deg gable pediments in text/photos; Overture height 12.3m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
""" Jackson, Richard, House (68000009), Northwest St., Portsmouth.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1664 Richard Jackson, oldest Portsmouth, 2 full storeys steep gable shingle roof east front, weathered clapboard, two-room center-chimney plan, entrance porch centre, lean-to rear sweeping nearly to ground, 18th-c wings either end (larger north shipping office) corner fireplaces, narrow leaded casement triple windows. Photo viewed south/east fronts: saltbox steep roof, massive central chimney, end wings.
MATCH: confident: top score82.3 dist6.8 area173.0 elongated footprint matches main+wings+lean-to. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 35deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="68000009"; NAME="Jackson, Richard, House"; GERS="e1f7d328-510f-43a4-a34f-ad937819295a"
ANG=35; EAVE=5.6; TOTAL=9.2
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.46, 0.28, 0.22, 1]; TEXTURE="clapboard"  # accent=brick (stage5)
ANCHOR=(-70.7670798125,43.0808740875)
FOOTPRINTS=[{'gersId': 'e1f7d328-510f-43a4-a34f-ad937819295a', 'version': 1, 'outline': [[-70.7669662, 43.0809435], [-70.7670325, 43.0809632], [-70.7670548, 43.0809234], [-70.7670993, 43.0809367], [-70.7671527, 43.0808411], [-70.7671213, 43.0808317], [-70.7671455, 43.0807884], [-70.7670662, 43.0807647], [-70.7669662, 43.0809435]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cb8866f915b151c071a94a5b5c8a4540069e7b0f17b151c0fa168c005d8a4540590f046d17b151c0963daeb25b8a45403592a92718b151c0e9c53f225c8a45407062a30719b151c01a564c00598a454029e4ef8318b151c073fd71b1588a4540827170e918b151c0b6f23746578a45407db7d49c17b151c0ec95687f568a4540cb8866f915b151c071a94a5b5c8a4540",-70.7670798125,43.0808740875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.5,5.5,-1.5,5.8,0,EAVE)
    s.roof_gable(-3.5,5.5,-1.5,5.8,EAVE,9.2,axis='u',over=0.3)
    # lean-to + end wings shrunk inside the 173 m2 footprint (stage5; modelled plan was ~225 m2)
    s.walls(-3.5,5.5,-6.2,-1.5,0,2.0)
    s.roof_shed_v(-3.5,5.5,-6.2,-1.5,1.3,6.2,over=0.25)
    s.walls(5.5,10.3,-2.8,4.2,0,4.2)
    s.roof_gable(5.5,10.3,-2.8,4.2,4.2,6.8,axis='u',over=0.28)
    s.walls(-8.8,-3.5,-4.6,3.2,0,4.0)
    s.roof_gable(-8.8,-3.5,-4.6,3.2,4.0,6.5,axis='u',over=0.28)

    F=((-3.5,5.8),(5.5,5.8)); NF=((5.5,4.2),(10.3,4.2)); SF=((-8.8,3.2),(-3.5,3.2))
    s.win(F,0.5,1.1,0.3,2.5,'door')
    for t in (0.18,0.82):  # narrow leaded triple casements, not single wide windows
        for dt in (-0.062,0,0.062):
            s.win(F,t+dt,0.42,1.0,2.7,mat='roof'); s.win(F,t+dt,0.42,3.6,5.2,mat='roof')
    for t in (0.3,0.7): s.win(NF,t,1.0,1.0,2.6,mat='roof'); s.win(NF,t,1.0,3.2,4.0,mat='roof'); s.win(SF,t,1.0,1.0,2.6,mat='roof')
    Bk=((5.5,-6.2),(-3.5,-6.2))
    for t in (0.25,0.75): s.win(Bk,t,0.9,0.8,1.8,mat='roof')

    s.chimney(1.0,1.2,5.0,10.0,w=1.7,mat='accent')
    s.chimney(9.6,0.6,4.0,7.2,w=0.9,mat='accent'); s.chimney(-8.0,-0.8,3.8,6.9,w=0.9,mat='accent')
    s.box(-0.1,2.1,5.8,6.9,2.6,2.85,mat='roof')  # entrance porch, enlarged from token
    s.column(0.15,6.7,0.3,2.6,0.1); s.column(1.85,6.7,0.3,2.6,0.1)
    s.band(-3.5,5.5,-1.5,5.8,0,0.5,mat='roof',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.2m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

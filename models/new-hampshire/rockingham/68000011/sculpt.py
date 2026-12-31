#!/usr/bin/env python3
""" Wentworth--Coolidge Mansion (68000011), 2 mi. S of Portsmouth, off US 1A, Portsmouth.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). Wentworth-Coolidge Mansion c.1695/1730/1750, rambling 40-room frame clapboard, 3 main sections roughly H, each 2 stories attic gabled roof, 1-story wing rear north of western leg, windows 4/4 6/6 9/9 12/12 paneled shutters molded cornices, U carriage shed west separate, lilac hedges lawn. Photo viewed south front: white H sections, gables, chimneys, shutters.
MATCH: confident identity despite dist57.9: score55.0 margin25 over 466.3m2 U-shaped carriage-shed candidate west (50.2m, score30) explicitly rejected; chosen 581.8m2 rambling H footprint matches 40-room mansion; NRHP point in lawn south. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -20deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="68000011"; NAME="Wentworth--Coolidge Mansion"; GERS="b553115e-95a1-40f9-b361-16d7633e171f"
ANG=-20; EAVE=6.2; TOTAL=9.4
WALL=[0.95, 0.93, 0.89, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="clapboard"  # white, brick chimneys (stage5)
ANCHOR=(-70.7379687273,43.0619759227)
FOOTPRINTS=[{'gersId': 'b553115e-95a1-40f9-b361-16d7633e171f', 'version': 2, 'outline': [[-70.7377847, 43.0620566], [-70.7378598, 43.0620821], [-70.737898, 43.062022], [-70.7378689, 43.0620121], [-70.7379351, 43.0619082], [-70.7380491, 43.0619469], [-70.7379874, 43.0620438], [-70.738038, 43.062061], [-70.7380101, 43.0621049], [-70.7381939, 43.0621674], [-70.7382387, 43.062097], [-70.7380912, 43.0620468], [-70.7381785, 43.0619097], [-70.7380437, 43.0618639], [-70.7380291, 43.0618868], [-70.7379725, 43.0618675], [-70.7379927, 43.0618357], [-70.7378539, 43.0617885], [-70.7378051, 43.0618651], [-70.7378715, 43.0618877], [-70.7377965, 43.0620054], [-70.7378136, 43.0620112], [-70.7377847, 43.0620566]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000004f7f51dd37af51c01fc07d78f18745401e824f1839af51c06095664ef28745402a7288b839af51c0f6d03e56f0874540128f7a3e39af51c067ba3203f0874540834424543aaf51c0572d9f9bec874540e7d54a323caf51c057cb42e0ed8745400bf7802f3baf51c0b4f51d0df1874540234dbc033caf51c0b4ad669df187454088e7b68e3baf51c0ef35a90df3874540d4a6a0913eaf51c04df0f219f58745400f49884d3faf51c0011764cbf2874540c95ddfe23caf51c025694826f1874540100709513eaf51c0106734a8ec87454035a1a41b3caf51c0c9a60128eb874540c4ff67de3baf51c0ed061be8eb8745403b3602f13aaf51c0b7973446eb874540f4cbbb453baf51c0d69c723bea874540786e90ff38af51c06b6281afe88745409cd4e13238af51c0c3a11232eb874540a149624939af51c028c3a7efeb8745409ca6cf0e38af51c07396fecaef874540d1a2885638af51c02cfea5fbef8745404f7f51dd37af51c01fc07d78f1874540",-70.7379687273,43.0619759227)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # H blocks shrunk to the ~582 m2 footprint outline (stage5; modelled plan was ~830 m2)
    s.walls(-21.0,-11.0,-10.0,10.5,0,EAVE)
    s.roof_gable(-21.0,-11.0,-10.0,10.5,EAVE,9.2,axis='v',over=0.32)
    s.walls(-11.0,2.5,-4.4,5.4,0,EAVE)
    s.roof_gable(-11.0,2.5,-4.4,5.4,EAVE,9.0,axis='u',over=0.32)
    s.walls(2.5,12.3,-13.0,11.0,0,EAVE)
    s.roof_gable(2.5,12.3,-13.0,11.0,EAVE,9.4,axis='v',over=0.32)
    s.walls(-20.5,-11.5,10.5,11.7,0,3.2)
    s.roof_shed_v(-20.5,-11.5,10.5,11.7,3.9,3.2,over=0.2)

    WF=((-21.0,-10.0),(-11.0,-10.0)); CF=((-11.0,-4.4),(2.5,-4.4)); EF=((2.5,-13.0),(12.3,-13.0))
    for seg in (WF,EF):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.0,1.0,3.2,mat='roof'); s.win(seg,t,1.0,3.9,5.8,mat='roof')
    s.win(CF,0.5,1.3,0.4,2.9,'door')
    for t in (0.12,0.3,0.7,0.88): s.win(CF,t,1.0,1.0,3.2,mat='roof'); s.win(CF,t,1.0,3.9,5.8,mat='roof')
    s.win(CF,0.5,1.0,3.9,5.8,mat='roof')
    for seg in (((-11.0,10.5),(-21.0,10.5)),((12.3,11.0),(2.5,11.0))):
        for t in (0.16,0.38,0.62,0.84): s.win(seg,t,1.0,1.0,3.2,mat='roof'); s.win(seg,t,1.0,3.9,5.8,mat='roof')
    # dense shuttered fenestration on the long leg side walls (were blank)
    for seg in (((-21.0,10.5),(-21.0,-10.0)),((12.3,-13.0),(12.3,11.0)),((2.5,11.0),(2.5,5.4)),((2.5,-4.4),(2.5,-13.0)),((-11.0,-10.0),(-11.0,-4.4)),((-11.0,5.4),(-11.0,10.5))):
        _n=6 if abs(seg[1][1]-seg[0][1])>15 else 2
        for _i in range(_n):
            _t=(_i+0.5)/_n; s.win(seg,_t,1.0,1.0,3.2,mat='roof'); s.win(seg,_t,1.0,3.9,5.8,mat='roof')

    for (a,b,c,dd) in [(-21.0,-11.0,-10.0,10.5),(-11.0,2.5,-4.4,5.4),(2.5,12.3,-13.0,11.0)]:
        s.band(a,b,c,dd,5.85,6.2,mat='trim',off=0.09)
    s.chimney(-16.0,5.0,7.5,10.2,w=1.1,mat='accent'); s.chimney(-4.2,0.5,7.5,10.0,w=1.1,mat='accent')
    s.chimney(7.4,6.0,7.5,10.4,w=1.1,mat='accent'); s.chimney(7.4,-7.5,7.5,10.2,w=1.0,mat='accent')
    s.box(-5.25,-3.25,-4.62,-4.4,2.95,3.3,mat='trim')  # molded door cornice; undocumented columned portico removed (stage5)
    s.steps(CF,0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.4m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

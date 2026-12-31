#!/usr/bin/env python3
"""Neuburg Congregational Church (1925), Mott vicinity. Section 7 + Photos 1-2 viewed: wood gable-roof church 30x46ft, concrete basement, south steeple/bell tower entrance vestibule, double 5-panel doors, half-circle transom, pent-gable/pediment with full eave return, bell tower 3 windows, hipped roof + 4-sided spire + wooden cross, Gothic-arched single-hung windows 4 equally spaced each side, basement windows below, 2 windows flanking steeple 2nd story, north apse/rear. Match: certain reassignment: Overture name 'New Burke Church' = Neuburg, footprint outline includes tower+apse, nomination UTM longitude exact, 26.5m edge distance. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="07000822"; NAME='Neuburg Congregational Church'; GERS="2aeebff1-c5fa-4648-b1e7-e6f8825dc609"
ANG=0; EAVE=4.9; TOTAL=12.5
WALL=[0.9, 0.88, 0.83, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.3, 0.34, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-102.15668077333333,46.58786462666667)
FOOTPRINTS=[
 {"gersId": "2aeebff1-c5fa-4648-b1e7-e6f8825dc609", "version": 1, "outline": [[-102.1567436, 46.5877848], [-102.1566971, 46.5877846], [-102.1566973, 46.5877608], [-102.156652, 46.5877606], [-102.1566518, 46.5877844], [-102.1566076, 46.5877842], [-102.1566063, 46.5879266], [-102.1566423, 46.5879267], [-102.1566421, 46.5879464], [-102.1566642, 46.5879622], [-102.1566922, 46.5879624], [-102.1567146, 46.5879467], [-102.1567147, 46.587927], [-102.1567422, 46.5879272], [-102.1567436, 46.5877848]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000def64e16088a59c0ff8a46883c4b474032f84553078a59c0d50b99863c4b4740c7b71c54078a59c076eff2be3b4b474097361c96068a59c04d7045bd3b4b474003774595068a59c0ab8ceb843c4b47408613e2db058a59c0820d3e833c4b47403f366ed6058a59c068b9c72d414b4740e5ea6c6d068a59c0fc789e2e414b4740502b966c068a59c085e6dfd3414b47400edd47c9068a59c061246a58424b474073a2b83e078a59c08ba3175a424b47409173ac9c078a59c0442564d6414b47405bd3179d078a59c0bbb72231414b4740ccb96f10088a59c0e536d032414b4740def64e16088a59c0ff8a46883c4b4740",-102.15668077333333,46.58786462666667)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-4.6,4.6,-8.9,6.9,0,4.9)             # nave 30x46ft
    s.walls(-1.7,1.7,-11.5,-8.9,0,6.4)           # south tower/vestibule
    s.roof_gable(-4.6,4.6,-8.9,6.9,4.9,8.3,axis="v",over=0.4)
    s.walls(-1.5,1.5,-11.3,-9.1,6.4,9.2)         # bell tower
    s.pyramid(0,-10.2,2.0,1.6,9.2,12.2)          # spire
    s.cyl(0,6.9,2.4,0,4.3,mat="wall",seg=12)     # north apse
def identity(s):
    s.win(((-1.7,-11.5),(1.7,-11.5)),0.5,1.8,0.5,3.4,"door")
    s.win(((-1.7,-11.5),(1.7,-11.5)),0.5,1.4,3.5,4.4,"arch")   # half-circle transom
    for v in (-6,-2.5,1,4.5):
        s.win(((4.6,-8.9),(4.6,6.9)),(v+8.9)/15.8,0.95,1.9,4.3,"gothic")
        s.win(((-4.6,6.9),(-4.6,-8.9)),(6.9-v)/15.8,0.95,1.9,4.3,"gothic")
        s.win(((4.6,-8.9),(4.6,6.9)),(v+8.9)/15.8,0.85,0.35,1.35)
    for u in (-3.1,3.1): s.win(((-4.6,-8.9),(4.6,-8.9)),(u+4.6)/9.2,0.9,2.6,4.5,"gothic")
    s.win(((-1.5,-11.3),(1.5,-11.3)),0.5,0.8,7.2,8.8,"gothic")
def finish(s):
    s.box(-2.0,2.0,-11.7,-11.35,4.7,5.6,mat="trim")             # pent-gable pediment band
    s.band(-4.6,4.6,-8.9,6.9,0,0.8,mat="trim",off=0.07)         # concrete basement
    s.box(-0.12,0.12,-10.32,-10.08,12.2,13.1,mat="trim")        # cross
    s.box(-0.42,0.42,-10.32,-10.08,12.65,12.85,mat="trim")
    s.steps(((-1.7,-11.5),(1.7,-11.5)),0.5,w=2.6,top=0.5,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9m/spire cross 12.5m from photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

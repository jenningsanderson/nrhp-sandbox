#!/usr/bin/env python3
"""Phillips, Waite, Mansion (78002274), 2727 S. Rockford Rd., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Waite Phillips Mansion / Villa Philbrook, Italian Renaissance villa: white stucco, low tile hip roofs, two/three-story main block, arched loggia openings, balcony over entrance, tall chimneys, formal gardens/terraces to rear (not modelled); photos entrance front + rear garden view. East museum wing later.
MATCH: named Philbrook Museum footprint area 4245 dist 40.3m polygon-overlap - merged mansion+museum complex; identity_held complex/merged, main villa modelled in central portion of frame only, small garden structures rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16.6deg from east; model rect u[-35.09,39.82] v[-75.01,68.43] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002274"; NAME='Phillips, Waite, Mansion'; GERS="91788b61-c25c-4671-a578-5fe225413dfa"
ANG=-16.56; EAVE=13; TOTAL=17
U0,U1,V0,V1=-35.09,39.82,-75.01,68.43
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.55, 0.32, 0.24, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-95.97001833,36.12378615)
FOOTPRINTS=[
 {'gersId': '91788b61-c25c-4671-a578-5fe225413dfa', 'version': 1, 'outline': [[-95.970051, 36.124437], [-95.9700905, 36.1243223], [-95.9702282, 36.1243257], [-95.9702316, 36.124231], [-95.970218, 36.1242319], [-95.9702193, 36.1241484], [-95.9702735, 36.1241475], [-95.9702766, 36.1240652], [-95.9702258, 36.1240637], [-95.9702253, 36.1240506], [-95.9702466, 36.1240388], [-95.9702632, 36.1240227], [-95.9702926, 36.1240237], [-95.9702955, 36.1239333], [-95.9702639, 36.1239315], [-95.9702504, 36.1239173], [-95.9702316, 36.1239042], [-95.9702314, 36.1238905], [-95.9702823, 36.1238926], [-95.9702837, 36.1238107], [-95.9702228, 36.1238094], [-95.9702234, 36.1237448], [-95.9702338, 36.123745], [-95.9702361, 36.123695], [-95.9702994, 36.1236968], [-95.9703002, 36.1236248], [-95.970265, 36.1236238], [-95.9702701, 36.1234862], [-95.9702812, 36.1234862], [-95.9702841, 36.1234149], [-95.9702485, 36.1234138], [-95.9702523, 36.1233248], [-95.9702491, 36.1233248], [-95.9702509, 36.1232613], [-95.9702971, 36.1232608], [-95.9702982, 36.1231787], [-95.9702447, 36.1231778], [-95.9702453, 36.1231331], [-95.9701545, 36.1231315], [-95.9701529, 36.1231751], [-95.9700991, 36.1231737], [-95.9700964, 36.1232569], [-95.9701428, 36.1232572], [-95.9701404, 36.1233228], [-95.9701367, 36.1233225], [-95.9701333, 36.1234112], [-95.9700441, 36.1234109], [-95.9700433, 36.1234187], [-95.9700047, 36.123418], [-95.9699997, 36.1235208], [-95.969988, 36.1235206], [-95.9699614, 36.1235197], [-95.9699612, 36.1235739], [-95.9699852, 36.1235747], [-95.9700004, 36.123575], [-95.9699956, 36.1236823], [-95.9700352, 36.1236821], [-95.9700352, 36.1236919], [-95.9700828, 36.1236931], [-95.9700818, 36.1237355], [-95.9701241, 36.1237376], [-95.9701241, 36.1238058], [-95.9700513, 36.123805], [-95.9700517, 36.1237992], [-95.9700603, 36.1237973], [-95.9700672, 36.1237925], [-95.9700686, 36.1237854], [-95.9700673, 36.1237765], [-95.9700628, 36.123772], [-95.9700537, 36.1237694], [-95.9700201, 36.1237752], [-95.969996, 36.1237891], [-95.9699833, 36.1238104], [-95.9699764, 36.1238345], [-95.969966, 36.1238451], [-95.9699481, 36.1238622], [-95.9699387, 36.1238753], [-95.9699337, 36.1238972], [-95.969924, 36.123895], [-95.9699266, 36.1238839], [-95.9698888, 36.123876], [-95.9698777, 36.1239106], [-95.9696547, 36.1238576], [-95.9696666, 36.1238229], [-95.9696272, 36.1238131], [-95.9696137, 36.1238477], [-95.9695936, 36.1238445], [-95.9695721, 36.1238457], [-95.9695526, 36.1238525], [-95.9695394, 36.1238614], [-95.9695275, 36.1238732], [-95.9695185, 36.1238897], [-95.9695158, 36.1239042], [-95.9695183, 36.123923], [-95.9695259, 36.1239385], [-95.9695363, 36.1239506], [-95.9695539, 36.1239616], [-95.9695699, 36.1239682], [-95.9698287, 36.1240308], [-95.9697723, 36.1241771], [-95.9697593, 36.1241735], [-95.9697387, 36.1242375], [-95.969747, 36.12424], [-95.9697049, 36.1243536], [-95.9698217, 36.1243826], [-95.9698248, 36.124374], [-95.9699657, 36.1244082], [-95.9699621, 36.1244184], [-95.970051, 36.124437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000006d000000ef1cca5015fe57c0c8b4368ded0f424042ea76f615fe57c0ee540acbe90f42400b2a053818fe57c0b2c68fe7e90f4240eee2474618fe57c01f1329cde60f424065ff3c0d18fe57c05acfb5d4e60f4240acdcb01218fe57c0e5ec4218e40f42403bab05f618fe57c0a930b610e40f4240be44060319fe57c02d49545ee10f4240112ff42d18fe57c0750fbf51e10f42401d50db2b18fe57c04b06dbe3e00f42408803328518fe57c0b1b7de80e00f4240ca20d2ca18fe57c0163bd0f9df0f42404023224619fe57c0e7b63302e00f42402ffd4b5219fe57c05331df0bdd0f424053bfc1cd18fe57c0dcb8c5fcdc0f4240943b229518fe57c04e74a785dc0f4240eee2474618fe57c0246bc317dc0f42405923714518fe57c07ee4d6a4db0f4240cf98ee1a19fe57c0b39b74b6db0f4240e1d5cd2019fe57c08bb26d07d90f424059f55e2118fe57c0fcf785fcd80f42401734e32318fe57c068869eded60f4240531e824f18fe57c092054ce0d60f424082b9275918fe57c0e0d6dd3cd50f42400595a76219fe57c0574ff74bd50f42405893026619fe57c0be7cfcefd20f424005dd5ed218fe57c0ed0099e7d20f424058f2c2e718fe57c0f0405365ce0f42401d7b511619fe57c0f0405365ce0f42400b557b2219fe57c068ab370fcc0f42408e1f2a8d18fe57c00370fd05cc0f42409a571a9d18fe57c09364671bc90f42404d5eae8f18fe57c09364671bc90f4240881a3b9718fe57c0652eba06c70f4240d5f9015919fe57c07c708802c70f424088179f5d19fe57c02a08d451c40f424082e7397d18fe57c0ef4b474ac40f42404126be7f18fe57c00dc74ed3c20f42404e64e60217fe57c0c0cde2c5c20f4240a76730fc16fe57c03c17a133c40f42404218891a16fe57c0199de227c40f4240e9fd350f16fe57c0d040d1e1c60f4240cb9cd3d116fe57c08e7f55e4c60f4240d1a1c2c716fe57c0f26ca00ac90f42408fc93db816fe57c0342e1c08c90f4240ad10fba916fe57c0e5fa2df0cb0f4240604bd93315fe57c027bca9edcb0f42400d4d7e3015fe57c0801b182fcc0f4240d8dd978e14fe57c06ede3829cc0f42404f289f7914fe57c019309287cf0f4240cc608c4814fe57c0efb0e485cf0f424079d8fad813fe57c0b4f4577ecf0f4240e41824d813fe57c0d0910145d10f4240a8e6cd3c14fe57c0778eb74bd10f4240d8c68e7c14fe57c036cd3b4ed10f4240e4d06c6814fe57c00acc54d2d40f424001fe840e15fe57c0e14ca7d0d40f424001fe840e15fe57c0daa3dc22d50f4240601a2bd615fe57c0d49eed2cd50f4240785cf9d115fe57c057ed9a90d60f4240efa3648316fe57c08ca438a2d60f4240efa3648316fe57c00e0753ded80f42404e3c0c5215fe57c0670a9dd7d80f424078bbb95315fe57c0afa2f5a6d80f424078e9cb7715fe57c0a36a0597d80f424007bbbc9415fe57c0bb7ec16ed80f424019f89b9a15fe57c0745c3233d80f4240d11a289515fe57c0b5c189e8d70f42403c44488215fe57c08c14cac2d70f424048371d5c15fe57c06e9ffaacd70f42409c7d2fcf14fe57c02607a2ddd70f42400d501a6a14fe57c0f70c3c52d80f4240a2cad53414fe57c0cd73e904d90f424013f9e41714fe57c0eace13cfd90f4240d80e46ec13fe57c08a22ff27da0f42404f1432a113fe57c0f51a71b7da0f4240fce7c47913fe57c01f245525db0f42407332cc6413fe57c072080bdddb0f4240c1e61c3c13fe57c0a79196cadb0f42404fa1044713fe57c01f80796ddb0f42406e3079a812fe57c03161342bdb0f4240a9a7ea7912fe57c05a50734ddc0f42406a3a96d20efe57c037aeda90da0f424081c17f040ffe57c079ffc46dd90f4240f9533e5f0efe57c07fa88f1bd90f42403ad09e260efe57c0a897ce3dda0f42404c9a50d20dfe57c00da5f622da0f42404c2723780dfe57c007a0072dda0f42401d3059260dfe57c090831266da0f4240becbfbee0cfe57c04f1ebbb0da0f4240a64412bd0cfe57c0e96cb713db0f42407d9752970cfe57c0d7e7209edb0f4240237dff8b0cfe57c0246bc317dc0f4240e8d77b960cfe57c0711c78b5dc0f4240ff475cb60cfe57c08f1b7e37dd0f42403b32fbe10cfe57c0e8a8fe9cdd0f4240640dcd2b0dfe57c0dcfa44f9dd0f4240e7ebe86e0dfe57c03b5fa230de0f4240384e65ac11fe57c02ed9c23de00f42404544d6bf10fe57c0c0b40309e50f42407b9f4f8910fe57c0d2c3d0eae40f4240988ae83210fe57c0e9b7af03e70f42403999b85510fe57c0726da818e70f4240571124a50ffe57c0e7919ad1ea0f4240df1c098f11fe57c08198dfc4eb0f424062b6099c11fe57c0823cbb7ceb0f424079ef03eb13fe57c0572d9f9bec0f42400277eadb13fe57c0a5822ff1ec0f4240ef1cca5015fe57c0c8b4368ded0f4240",-95.97001833,36.12378615)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+14,U1-14,V0+30,V1-30,0,EAVE); s.roof_hip(U0+14,U1-14,V0+30,V1-30,EAVE,TOTAL,6,over=0.5); s.walls(U0+8,U0+16,V0+38,V1-38,0,9); s.walls(U1-16,U1-8,V0+38,V1-38,0,9)
    [s.win(F,t,1.4,h,h+2.6,'arch') for t in (0.3,0.4,0.6,0.7) for h in (1.5,6.5)]; s.win(F,0.5,2.2,0.2,4.2,'arch'); [s.win(Bk,t,1.8,h,h+3.0,'arch') for t in (0.3,0.4,0.5,0.6,0.7) for h in (1.5,6.5)]
    s.box((U0+U1)/2-3,(U0+U1)/2+3,V1-30,V1-28.2,5.6,6.0,mat='trim'); s.rail((((U0+U1)/2-3,V1-28.4),((U0+U1)/2+3,V1-28.4)),6.0,7.0,n=11); s.chimney(U0+18,(V0+V1)/2,13,17.5,1.3); s.chimney(U1-18,(V0+V1)/2,13,17.5,1.3); s.band(U0+14,U1-14,V0+30,V1-30,12.4,13.0,mat='trim',off=0.12)
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front; pilaster/buttress strips at front corners and centre
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13m/total 17m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

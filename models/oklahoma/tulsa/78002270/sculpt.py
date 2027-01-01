#!/usr/bin/env python3
"""Boston Avenue Methodist Episcopal Church (78002270), 1301 South Boston Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Boston Avenue Methodist Episcopal Church 1927-29 Art Deco Gothic: strongly horizontal four-story limestone wings either side of central section with ~15-story / 250ft tower, vertical window strips, pointed-arch openings, pinnacles, stepped tower crown with metal finial grille; photos south, north entrance, tower detail.
MATCH: score 109.5 point-in-footprint area 4592 name exact; footprint is whole church complex, tower modelled at centre of frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.2deg from east; model rect u[-26.51,29.66] v[-60.94,48.4] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002270"; NAME='Boston Avenue Methodist Episcopal Church'; GERS="dd626b32-f5a9-49f2-ab22-a8d6d8c737b8"
ANG=-89.19; EAVE=16; TOTAL=76
U0,U1,V0,V1=-26.51,29.66,-60.94,48.4
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.38, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-95.98429796,36.14387354)
FOOTPRINTS=[
 {'gersId': 'dd626b32-f5a9-49f2-ab22-a8d6d8c737b8', 'version': 2, 'outline': [[-95.9844029, 36.14411], [-95.9845906, 36.14411], [-95.9845906, 36.1440341], [-95.9846362, 36.1440341], [-95.9846362, 36.1440531], [-95.9847519, 36.144053], [-95.9847518, 36.1440381], [-95.9847965, 36.1440381], [-95.9847965, 36.1440268], [-95.9848465, 36.1440133], [-95.9849659, 36.1439103], [-95.9849759, 36.1438721], [-95.9849715, 36.1438169], [-95.9849471, 36.1437657], [-95.9848981, 36.1437197], [-95.9848418, 36.1436967], [-95.9847877, 36.1436967], [-95.9847877, 36.143677], [-95.9845871, 36.1436769], [-95.9845872, 36.1436039], [-95.9844079, 36.1436039], [-95.9844079, 36.1437833], [-95.9842978, 36.1437833], [-95.9842978, 36.1437016], [-95.9842794, 36.1437016], [-95.9842792, 36.1436347], [-95.9842063, 36.1436349], [-95.9841251, 36.143635], [-95.9841254, 36.1437005], [-95.9840592, 36.1437007], [-95.984059, 36.1436694], [-95.9840706, 36.1436693], [-95.9840701, 36.1436273], [-95.983838, 36.143629], [-95.9838383, 36.1436497], [-95.9838131, 36.1436499], [-95.9838129, 36.1436381], [-95.9837774, 36.1436384], [-95.9837783, 36.1436953], [-95.9837564, 36.1436955], [-95.9837623, 36.1440337], [-95.9837899, 36.1440334], [-95.9837909, 36.1440883], [-95.9838232, 36.1440953], [-95.9838238, 36.1440526], [-95.9838501, 36.1440529], [-95.9838495, 36.1440987], [-95.9840859, 36.1441008], [-95.9840865, 36.1440572], [-95.9840678, 36.144057], [-95.9840683, 36.1440221], [-95.984146, 36.1440227], [-95.9841453, 36.1440832], [-95.9842107, 36.1440836], [-95.9842805, 36.1440841], [-95.9842814, 36.1440079], [-95.984309, 36.1440081], [-95.9843092, 36.1439853], [-95.9842995, 36.1439853], [-95.9842998, 36.1439067], [-95.9843195, 36.1439067], [-95.9843195, 36.1439398], [-95.984403, 36.1439398], [-95.9844029, 36.14411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000400000009b65057500ff57c066834c3272124240bdbc4a8803ff57c066834c3272124240bdbc4a8803ff57c020819ab56f1242404b5d8d4704ff57c020819ab56f1242404b5d8d4704ff57c097b1fc5470124240214bd52c06ff57c002f225547012424056eb692c06ff57c0627028d76f124240c72de6e706ff57c0627028d76f124240c72de6e706ff57c0afdf5d786f12424020459db907ff57c032d81e076f124240370b6aae09ff57c05e0718a76b12424048765bd809ff57c04727a6666a1242407effe6c509ff57c0590e99976812424090b28f5f09ff57c0aee419ea661242401f590a9208ff57c03da5396865124240f6aee6a507ff57c0858549a7641242403240fdc206ff57c0858549a7641242403240fdc206ff57c0fc1708026412424010a49c7903ff57c06858310164124240db03087a03ff57c0fe09d39c61124240231bfe8900ff57c0fe09d39c61124240231bfe8900ff57c0019bbd7d67124240952133bcfefe57c0019bbd7d67124240952133bcfefe57c0023164d0641242401948066ffefe57c0023164d06412424084882f6efefe57c00f89319f6212424019c16b3cfdfe57c03908dfa0621242400eebd7e7fbfe57c0cec7b5a1621242406d0a1ae9fbfe57c09df529c764124240fd5470d3fafe57c0c674d7c864124240689599d2fafe57c0cd3747c26312424020fd4003fbfe57c0387870c1631242402c1e2801fbfe57c009281e6162124240f9a3a833f7fe57c0ebe0606f6212424058c3ea34f7fe57c044ca051d63124240177838cbf6fe57c06e49b31e6312424082b861caf6fe57c0d3fab6bb62124240cfe27b35f6fe57c092393bbe62124240ed404239f6fe57c0610b8b9b64124240c44e67ddf5fe57c08b8a389d641242406a6226f6f5fe57c0cd823fb26f124240a6a8e969f6fe57c00e44bbaf6f1242408e661b6ef6fe57c03d1e447c71124240f34295f5f6fe57c0ef80fcb671124240b18119f8f6fe57c0aff3ca5070124240a5ea6866f7fe57c06d324f5370124240e7abe463f7fe57c0b4f281d3711242401a3d6d43fbfe57c0e9a91fe571124240d97bf145fbfe57c06d60617770124240fd8282f7fafe57c043e1b37570124240f1619bf9fafe57c05cb3f0506f1242404f1f813ffcfe57c0d930f9556f124240c680913cfcfe57c096f37b5171124240e437e04efdfe57c0eaf1d65471124240cb65a373fefe57c0d2af085971124240e9c36977fefe57c0cd6ed2d96e124240240a2debfefe57c0f7ed7fdb6e124240b9c903ecfefe57c0684d3d1c6e124240077e54c3fefe57c0684d3d1c6e124240669d96c4fefe57c07016e5886b1242402a543717fffe57c07016e5886b1242402a543717fffe57c0e0cb8e9e6c12424065c5707500ff57c0e0cb8e9e6c1242409b65057500ff57c066834c3272124240",-95.98429796,36.14387354)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof'); s.walls((U0+U1)/2-7,(U0+U1)/2+7,(V0+V1)/2-7,(V0+V1)/2+7,0,62)
    [s.win(F,t,1.2,h,h+3.2,'arch') for t in (0.08,0.16,0.24,0.32,0.68,0.76,0.84,0.92) for h in (2,9)]; [s.win(F,t,2.2,1.0,7.5,'arch') for t in (0.44,0.5,0.56)]; [s.win(Bk,t,1.2,h,h+3.2,'arch') for t in (0.12,0.24,0.36,0.64,0.76,0.88) for h in (2,9)]
    [s.win(F,0.5,1.6,h,h+4.5,'arch') for h in (18,27,36,45,54)]; s.walls((U0+U1)/2-5,(U0+U1)/2+5,(V0+V1)/2-5,(V0+V1)/2+5,62,70); s.pyramid((U0+U1)/2,(V0+V1)/2,4.5,4.5,70,76); s.column((U0+U1)/2,(V0+V1)/2,76,79,0.12,mat='accent'); [s.pyramid(U0+(U1-U0)*t,V1-1,0.8,0.8,16,20) for t in (0.05,0.35,0.65,0.95)]; s.steps(F,0.5,w=8,top=1.0,n=5)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16m/total 76m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

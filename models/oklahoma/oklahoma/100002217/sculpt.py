#!/usr/bin/env python3
"""Dunbar Elementary School (100002217), 1432 Northeast Seventh St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Mostly two-story red-brick Classical Revival school, flat roof with stone parapet caps, 350 ft north facade, 122 ft metal-clad gymnasium at west set back about 15 ft, limestone/precast accents, stone entrances, basket-weave brick panels and banks of five windows. MATCH: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2878.2 m2; GERS 9c685bae-6e90-47b5-9568-0eef41ffe93d v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=121.1 m D=27.7 m at 179.9 deg, footprint fill 0.60. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100002217'; NAME='Dunbar Elementary School'; GERS='9c685bae-6e90-47b5-9568-0eef41ffe93d'
ANG=179.850; EAVE=9.5; TOTAL=10.5; W=121.061; D=27.731; CU=7.072; CV=-1.497; PX=-13.885; PY=-8.494; BAYS=15; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.48648740,35.47458248)
FOOTPRINTS=[{'gersId':'9c685bae-6e90-47b5-9568-0eef41ffe93d','version':1,'outline':[[-97.4869445, 35.4747464], [-97.4869445, 35.4746973], [-97.4873581, 35.4747009], [-97.4873608, 35.4745352], [-97.4869431, 35.4745316], [-97.4869434, 35.4745717], [-97.4869417, 35.4746539], [-97.4868621, 35.4746529], [-97.4868628, 35.4746473], [-97.486812, 35.4746486], [-97.4868089, 35.474577], [-97.4865963, 35.4745796], [-97.4865963, 35.4746473], [-97.4865209, 35.474646], [-97.4865178, 35.4744528], [-97.4864084, 35.4744503], [-97.486413, 35.4745808], [-97.4862972, 35.4745822], [-97.4862959, 35.4745469], [-97.4861801, 35.4745469], [-97.4861792, 35.474577], [-97.4861323, 35.4745767], [-97.4861323, 35.4745537], [-97.485903, 35.4745523], [-97.4859017, 35.4744992], [-97.4858649, 35.4745005], [-97.4858661, 35.4744453], [-97.4857706, 35.4744478], [-97.4857768, 35.4747439], [-97.4869445, 35.4747464]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001e000000e59d43192a5f58c066f2727dc4bc4140e59d43192a5f58c0f07f91e1c2bc4140343c07e0305f58c0de70c4ffc2bc41408e565aeb305f58c08166c691bdbc4140d36064132a5f58c093759373bdbc41403280a6142a5f58c0b68df5c3bebc4140c123850d2a5f58c09db58075c1bc41405c4aa7bf285f58c0cd391d6dc1bc4140e5e896c2285f58c03e51233ec1bc414039d384ed275f58c0cd0b0b49c1bc4140b63984e0275f58c086376bf0bebc4140b2b6ce64245f58c0a4ac3a06bfbc4140b2b6ce64245f58c03e51233ec1bc414083948e28235f58c0af963b33c1bc414000fb8d1b235f58c071bf8ddebabc4140fb9fb250215f58c0e80995c9babc41405ad6fd63215f58c09ea74b10bfbc4140ba884a7e1f5f58c0c2210a1cbfbc414073abd6781f5f58c087f5ebf3bdbc4140d35d23931d5f58c087f5ebf3bdbc4140b5ff5c8f1d5f58c086376bf0bebc4140df81a6ca1c5f58c0c8f8e6edbebc4140df81a6ca1c5f58c010d9f62cbebc4140cf81e508195f58c0ec5e3821bebc414088a47103195f58c034fdc863bcbc41408ef11769185f58c0c3b7b06ebcbc41400b6f206e185f58c0d69ea39fbabc4140ee1692dd165f58c05f549cb4babc4140f44993f7165f58c0dd3c7a68c4bc4140e59d43192a5f58c066f2727dc4bc4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.walls(X0+W*.16,X1,Y0,Y1,0,EAVE);s.box(X0+W*.16,X1,Y0,Y1,EAVE-.3,EAVE,mat='roof');s.walls(X0,X0+W*.17,Y0+2,Y1-2,0,EAVE+1.2,mat='accent');s.roof_gable(X0,X0+W*.17,Y0+2,Y1-2,EAVE+1.2,TOTAL+1.2,axis='v',over=.25)
    grid(F,BAYS,2,EAVE);grid(Bk,BAYS-2,2,EAVE);grid(Rt,4,2,EAVE);door(F)
    s.band(X0,X1,Y0,Y1,4.55,5.0,mat='accent',off=.09);s.band(X0,X1,Y0,Y1,EAVE-.65,EAVE-.25,mat='trim',off=.09);[s.box(CU+dx-1.4,CU+dx+1.4,Y1,Y1+.55,0,4.4,mat='trim') for dx in (-W*.28,0,W*.28)];s.steps(F,.5,w=4,top=.6,n=4)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5 m/total 10.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()

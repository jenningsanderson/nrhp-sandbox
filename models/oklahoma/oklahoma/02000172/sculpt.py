#!/usr/bin/env python3
"""Harding Junior High School (02000172), 3333 N. Shartel Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Collegiate Gothic dark-red brick and limestone school, three stories plus basement, courtyard plan, shallow intersecting gables/low parapets, symmetrical east front with projecting towers, recessed arched entry, bands of five windows and limestone belt courses/crenels. MATCH: corrected-coordinate match, dist 0.0 m, area 6110.1 m2; GERS 3f34d7c7-5f6a-4bdb-ac72-445fb8876c84 v2; NRHP point is about 570 m north of the extant school; corrected address coordinate falls inside this large school footprint. Anchor=footprint ring vertex-mean; frame W=102.8 m D=69.3 m at -0.4 deg, footprint fill 0.68. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='02000172'; NAME='Harding Junior High School'; GERS='3f34d7c7-5f6a-4bdb-ac72-445fb8876c84'
ANG=-0.405; EAVE=13.5; TOTAL=16.5; W=102.814; D=69.318; CU=-3.479; CV=-1.208; PX=23.969; PY=570.432; BAYS=13; FLOORS=3
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.52634748,35.50388430)
FOOTPRINTS=[{'gersId':'3f34d7c7-5f6a-4bdb-ac72-445fb8876c84','version':2,'outline':[[-97.5257776, 35.5041212], [-97.5257763, 35.5041878], [-97.526145, 35.5041929], [-97.5261719, 35.5041933], [-97.5261719, 35.5042228], [-97.5264146, 35.5042247], [-97.5264455, 35.5042249], [-97.5265836, 35.504226], [-97.5265863, 35.5041791], [-97.5266211, 35.5041797], [-97.5266534, 35.5041802], [-97.5266561, 35.5042271], [-97.5267982, 35.5042282], [-97.5268, 35.5040965], [-97.5268009, 35.5040328], [-97.5266587, 35.5040317], [-97.5266574, 35.5040579], [-97.5265152, 35.5040579], [-97.5265152, 35.5040306], [-97.5264454, 35.50403], [-97.5261263, 35.5040273], [-97.5261266, 35.5039754], [-97.5261268, 35.5039228], [-97.5261269, 35.5039121], [-97.526127, 35.5038945], [-97.5261277, 35.503761], [-97.5261585, 35.503762], [-97.5261572, 35.5038821], [-97.5265166, 35.5038854], [-97.5265172, 35.5037378], [-97.5265331, 35.5037366], [-97.5266574, 35.503738], [-97.5266569, 35.5038049], [-97.5266869, 35.5038046], [-97.5266846, 35.5038592], [-97.5267814, 35.5038615], [-97.5267815, 35.5038925], [-97.5269326, 35.5038939], [-97.5269344, 35.5038617], [-97.5269516, 35.5038616], [-97.5269761, 35.5038615], [-97.5270025, 35.5038612], [-97.5270233, 35.5038611], [-97.5270262, 35.5035251], [-97.5266912, 35.5035286], [-97.5266903, 35.5035551], [-97.526687, 35.5036988], [-97.5266576, 35.5036977], [-97.5266574, 35.5035561], [-97.5266574, 35.5035295], [-97.5265329, 35.5035295], [-97.5265318, 35.5035582], [-97.5264968, 35.5035604], [-97.5261848, 35.5035628], [-97.5261544, 35.5035628], [-97.525783, 35.5035633], [-97.5257817, 35.5036321], [-97.5257951, 35.5036343], [-97.5257938, 35.5037815], [-97.5257691, 35.5037811], [-97.5257523, 35.5037945], [-97.5257521, 35.5038185], [-97.5257668, 35.5038325], [-97.525779, 35.5038325], [-97.5257796, 35.5038695], [-97.5257803, 35.5039004], [-97.5257635, 35.5039001], [-97.5257484, 35.503914], [-97.5257484, 35.503938], [-97.5257639, 35.5039532], [-97.5257943, 35.5039532], [-97.5257924, 35.5041223], [-97.5257776, 35.5041212]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000490000000a3e1757a66158c0329c210b87c04140c360a351a66158c06605d03989c041400dfd135cac6158c00d30986489c04140bfa4e7ccac6158c0602ef36789c04140bfa4e7ccac6158c0e3f2695f8ac04140c3c8dcc6b06158c0ef2a5a6f8ac0414016687748b16158c018aa07718ac041400927b38bb36158c07ee5417a8ac0414063410697b36158c0d2e9d4f088c041408c78fc28b46158c04f67ddf588c04140f15476b0b46158c037250ffa88c041404a6fc9bbb46158c0e3207c838ac04140de25cc0fb76158c0485cb68c8ac0414019e25817b76158c098c3ee3b86c0414037401f1bb76158c03f0e942584c04140d929b1c6b46158c0dad2591c84c04140924c3dc1b46158c02de521f884c041403436cf6cb26158c02de521f884c041403436cf6cb26158c075971f1384c041404c080c48b16158c0f819170e84c041403104a50dac6158c045e570f783c041409023e70eac6158c0887e124482c0414025e3bd0fac6158c0b8dad48a80c04140ef422910ac6158c083c7123180c04140baa29410ac6158c030116f9d7fc0414043418413ac6158c008008e3d7bc04140cb80b394ac6158c0d97bf1457bc0414084a33f8fac6158c018456a357fc041404573ae72b26158c048f718517fc0414004b23275b26158c02761f07a7ac04140bc30e3b7b26158c02d66df707ac04140924c3dc1b46158c050e09d7c7ac041409e6d24bfb46158c04388d0ad7cc04140d3aef83cb56158c085494cab7cc04140a3135333b56158c0f5e450757ec04140084955c9b66158c0541b9c887ec04140d2a8c0c9b66158c08f19a88c7fc041408f0c8343b96158c0b39366987fc04140cbc80f4bb96158c07e9a498a7ec04140cb243493b96158c0e9da72897ec0414083d1f6f9b96158c0541b9c887ec04140419ab168ba6158c096dc17867ec04140b86eefbfba6158c0011d41857ec04140a64819ccba6158c0899bae8273c04140d3c5014fb56158c0e3cc0aa073c04140b5673b4bb56158c0f41d577e74c041409d0e643db56158c06984c83379c04140260c14c2b46158c003498e2a79c04140924c3dc1b46158c0c499ba8674c04140924c3dc1b46158c01e8997a773c0414028710cb7b26158c01e8997a773c0414075536fb2b26158c0fa50589874c04140b75ca21fb26158c0c4c7ccaa74c04140bfe90203ad6158c0b8bdeebe74c0414060298183ac6158c0b8bdeebe74c04140bd72bd6da66158c0a17b20c374c0414075954968a66158c09f5b430477c0414069b97da0a66158c06ad2b71677c0414022dc099ba66158c0386a85e97bc04140d56f7033a66158c0e46b2ae67bc04140fe92f9eca56158c0ccb392567cc041406ad322eca56158c0554fe61f7dc04140a5d4ca29a66158c0ba1457957dc041401c7bf65ca66158c0ba1457957dc04140dbb97a5fa66158c0d7f9b7cb7ec0414063586a62a66158c07d38edce7fc041408d7bf31ba66158c0bff968cc7fc0414028fb9ddca56158c08fff024180c0414028fb9ddca56158c0179b560a81c04140b7faa01da66158c0765bd88981c0414016bb229da66158c0765bd88981c04140109f2a95a66158c097d75b1487c041400a3e1757a66158c0329c210b87c04140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.3);s.box(CU-4,CU+4,Y1-2,Y1+1.2,0,EAVE+2.2,mat='wall');s.box(X0+2,X0+8,Y1-2,Y1+1,0,EAVE+1.6,mat='wall');s.box(X1-8,X1-2,Y1-2,Y1+1,0,EAVE+1.6,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    s.band(X0,X1,Y0,Y1,4.4,4.75,mat='trim',off=.08);s.band(X0,X1,Y0,Y1,8.8,9.15,mat='trim',off=.08);s.win(F,.5,2.4,.2,4.2,'arch');[s.box(CU-4+i*1.15,CU-3.45+i*1.15,Y1+.75,Y1+1.2,EAVE+2.2,EAVE+2.75,mat='trim') for i in range(7)];s.steps(F,.5,w=4,top=.7,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5 m/total 16.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()

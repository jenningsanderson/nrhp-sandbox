#!/usr/bin/env python3
"""Pachyderm Building for the Lincoln Park Zoo (100006906), 2000 Remington Place, Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: 1960s midcentury Modern pachyderm building by Sorey Hill and Sorey, zigzag repetition, flat and folded-plate roof, clerestory windows, fieldstone/concrete facade and single-story multi-level plan. MATCH: score 24.4, margin 3.9 over next coordinator candidate, dist 15.6 m, area 1609.2 m2; GERS d4ce2fbe-0e92-4a34-952e-ad64a56a2fb8 v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=63.2 m D=29.7 m at 150.2 deg, footprint fill 0.53. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100006906'; NAME='Pachyderm Building for the Lincoln Park Zoo'; GERS='d4ce2fbe-0e92-4a34-952e-ad64a56a2fb8'
ANG=150.155; EAVE=7.5; TOTAL=9.5; W=63.160; D=29.718; CU=-0.140; CV=6.212; PX=8.914; PY=39.272; BAYS=13; FLOORS=1
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.52, 0.5, 0.46, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='stone'
ANCHOR=(-97.47219495,35.52253402)
FOOTPRINTS=[{'gersId':'d4ce2fbe-0e92-4a34-952e-ad64a56a2fb8','version':1,'outline':[[-97.4724869, 35.5227395], [-97.4725074, 35.5227336], [-97.4725455, 35.5227173], [-97.4725796, 35.522706], [-97.4725794, 35.52268], [-97.472591, 35.5226807], [-97.4726221, 35.5226487], [-97.4725362, 35.5224995], [-97.4724725, 35.5224979], [-97.4724575, 35.5224897], [-97.4724468, 35.5224919], [-97.4724321, 35.5224868], [-97.4724395, 35.5224658], [-97.472383, 35.5224417], [-97.4723879, 35.5223985], [-97.4723553, 35.5223797], [-97.4723575, 35.5223493], [-97.4718401, 35.522311], [-97.4718385, 35.5223415], [-97.47182, 35.5223506], [-97.4718133, 35.5224009], [-97.4717633, 35.5224244], [-97.4717634, 35.5224397], [-97.4717635, 35.5224576], [-97.4718107, 35.5224849], [-97.4718372, 35.5224756], [-97.4718467, 35.5224842], [-97.4718569, 35.5224776], [-97.4718815, 35.522491], [-97.4719056, 35.5224819], [-97.4719168, 35.5224888], [-97.47193, 35.5224824], [-97.4719496, 35.522495], [-97.4719727, 35.5224862], [-97.4719853, 35.5224932], [-97.4719986, 35.5224875], [-97.472021, 35.5225009], [-97.4720436, 35.522492], [-97.4720572, 35.5225022], [-97.472072, 35.5224923], [-97.4720908, 35.5225067], [-97.4721099, 35.5224976], [-97.4721263, 35.5225086], [-97.4721402, 35.5225], [-97.4721619, 35.5225115], [-97.4721806, 35.5225028], [-97.4721953, 35.522512], [-97.4722107, 35.5225044], [-97.4722288, 35.5225158], [-97.4722547, 35.5225063], [-97.4722819, 35.5225255], [-97.4722806, 35.5225424], [-97.4722942, 35.5225508], [-97.4722909, 35.5225867], [-97.4723133, 35.5225968], [-97.4723097, 35.522611], [-97.4723233, 35.5226152], [-97.4723198, 35.5226369], [-97.4723441, 35.5226503], [-97.4723397, 35.5226627], [-97.4723531, 35.522669], [-97.4723497, 35.5226912], [-97.4723706, 35.5227022], [-97.4723681, 35.5227162], [-97.4723819, 35.5227228], [-97.4723791, 35.5227522], [-97.4724869, 35.5227395]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000004300000076d2b1393d5e58c0e869c020e9c241408d87ad8f3d5e58c09b4242efe8c24140ce177b2f3e5e58c0d6468666e8c241406fb081be3e5e58c024b6bb07e8c24140daf0aabd3e5e58c0fb22a12de7c24140925852ee3e5e58c00d608033e7c241407ab7c3703f5e58c001e61027e6c24140454b79083e5e58c093567c43e1c2414099f04bfd3c5e58c0455d1036e1c24140ffcf61be3c5e58c099ff46f1e0c2414064c680913c5e58c06376bb03e1c2414029c5d8533c5e58c0bd4bf3d8e0c24140ab75e2723c5e58c0a523ca28e0c24140ed0be8853b5e58c088c89f5edfc24140ac61759a3b5e58c05f7d3cf4ddc24140e865b9113b5e58c012cc8756ddc241404da1f31a3b5e58c0544b8457dcc241403f9cd1a0325e58c0a8ab3b16dbc24140999f1b9a325e58c0fbeb1516dcc241405166834c325e58c0e3056c62dcc2414057546930325e58c053735e08dec24140ff3cb25e315e58c0f35080cddec24140c99c1d5f315e58c0e7d0d84ddfc2414093fc885f315e58c0f9c500e4dfc24140c9998125325e58c0b11303c9e0c2414051c2a794325e58c09f7aff7ae0c241406f4e80bc325e58c09fd623c3e0c24140167948e7325e58c04072c68be0c241409885764e335e58c028ba2efce0c2414027b38bb3335e58c040a0d8afe0c24140b69b85e2335e58c05d43bae9e0c241401500e319345e58c0285e0ab4e0c241400f57186c345e58c069a9bc1de1c24140b5c6fbcc345e58c040ceead3e0c2414056ecd401355e58c0f230a30ee1c2414080b09d39355e58c0ce88d2dee0c241409d819197355e58c0b6d03a4fe1c2414050125cf6355e58c0f8359204e1c24140d8f5662f365e58c0458b225ae1c24140de567a6d365e58c0b7741607e1c2414085af54bc365e58c06f38e27fe1c241408b27710c375e58c0871e8c33e1c2414037853a51375e58c07b70d28fe1c241401f88878b375e58c07b14ae47e1c24140b4ba8be6375e58c0572426a8e1c2414090b3fa34385e58c0c2082b5fe1c24140cbb4a272385e58c03fe257ace1c2414090543ab3385e58c01002976ce1c24140ad0e25ff385e58c0575238cce1c2414077f8c66b395e58c01c3a877ce1c2414089bfdcdd395e58c0bce9961de2c2414042e268d8395e58c0fd625babe2c24140cac573113a5e58c0d33fd2f1e2c24140b36c9c033a5e58c08be9f81ee4c24140d03d90613a5e58c0447fb273e4c2414059c576523a5e58c0d2c3d0eae4c24140e2a8818b3a5e58c03d320c0ee5c241403590d37c3a5e58c0679714c4e5c24140597dbfe23a5e58c04fdf7c34e6c241408f064bd03a5e58c066ab819ce6c24140832a7f083b5e58c007d15ad1e6c24140a0713cfa3a5e58c018f4948be7c24140e2a5e5513b5e58c00c46dbe7e7c241401d4b69473b5e58c0710b4c5de8c241403bee4a813b5e58c0d06fa994e8c2414017748c753b5e58c0be74498be9c2414076d2b1393d5e58c0e869c020e9c24140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);[s.box(X0+W*i/8,X0+W*(i+1)/8,Y0,Y1,EAVE+(i%2)*1.15,EAVE+.35+(i%2)*1.15,mat='roof') for i in range(8)]
    row(F,13,4.9,6.9,1.8);row(Bk,13,4.9,6.9,1.8);row(F,9,.7,3.7,2.0);row(Lf,6,1.2,6.5,1.6);row(Rt,6,1.2,6.5,1.6);door(F)
    [s.box(X0+W*i/8-.28,X0+W*i/8+.28,Y1,Y1+.3,0,EAVE+1.15,mat='trim') for i in range(9)];s.box(CU-4,CU+4,Y1,Y1+1.6,0,4.4,mat='trim');s.band(X0,X1,Y0,Y1,0,1.0,mat='accent',off=.07)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5 m/total 9.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()

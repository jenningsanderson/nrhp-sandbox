#!/usr/bin/env python3
"""Three Mediterranean Cottages on Pajarito Street (85001872), 102--104 Pajarito, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1927 Three Mediterranean Cottages, adobe stucco, flat/shed Mexican clay tile, parapets/tile coping, 1/1+2/2 windows, parapeted entry porch, round-arched window hoods, glazed tile inlay, each cottage 30x25ft, site 3 cottages+garage; photo white cottages tile roofs arched porch. Stage-5 models all three cottages; flanker spacing inferred, garage not modelled (position unevidenced).
MATCH: GERS 011d7e7e-c07b-4b21-821c-01420f2e3827 v1 score 90.0 dist 0.0m area 111.4m2 margin 51.4; ['point-in-footprint', 'dist 0.0m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.93630633999999, 31.341813536000075].
Frame: u front width 11m at 62.7deg, v depth 8.5m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001872"; NAME='Three Mediterranean Cottages on Pajarito Street'; GERS="011d7e7e-c07b-4b21-821c-01420f2e3827"
ANG=62.7; EAVE=3.5; TOTAL=4.3; W=11; D=8.5; CU=0; CV=0
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="adobe"
ANCHOR=(-110.93626807,31.34178440)
FOOTPRINTS=[{'gersId': '011d7e7e-c07b-4b21-821c-01420f2e3827', 'version': 1, 'outline': [[-110.9362363, 31.3418347], [-110.9362826, 31.341855], [-110.9363506, 31.3417418], [-110.9362617, 31.3417028], [-110.9362173, 31.3417767], [-110.9362599, 31.3417954], [-110.9362363, 31.3418347]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ff74a84bebbb5bc05223997a82573f4016b4da0decbb5bc05df92ccf83573f40c225112bedbb5bc01aadfe637c573f40d57f31b6ebbb5bc09ef3aed579573f40c35cf7fbeabb5bc0e90885ad7e573f4099c3a4aeebbb5bc059ec40e77f573f40ff74a84bebbb5bc05223997a82573f40",-110.93626807,31.34178440)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: all three documented cottages (matched centre on footprint; flankers
    # at documented 30x25ft size, spacing/offset inferred from photo row, flagged held)
    def cottage(cu,cv,w,d,main=False):
        a,b,c,e=cu-w/2,cu+w/2,cv-d/2,cv+d/2
        s.walls(a,b,c,e,0,EAVE)
        s.box(a+0.18,b-0.18,c+0.18,e-0.18,EAVE-0.1,EAVE+0.04,mat='accent')
        s.band(a,b,c,e,EAVE-0.08,EAVE+0.42,mat='wall',off=0.09)
        s.band(a,b,c,e,EAVE+0.42,EAVE+0.56,mat='roof',off=0.11)
        f=((a,e),(b,e)); bk=((b,c),(a,c)); lf=((a,c),(a,e)); rt=((b,e),(b,c))
        s.win(f,.5,1.1,0.15,2.7,'door')
        for t in (.22,.78):
            s.win(f,t,1.25,0.82,2.78,'arch',mat='trim')
            s.win(f,t,0.95,0.9,2.6,'arch')
        s.win(f,.5,0.5,2.95,3.45,'disc',mat='trim')
        for t in (.3,.65): s.win(lf,t,0.9,0.9,2.5); s.win(rt,t,0.9,0.9,2.5); s.win(bk,t,0.9,0.9,2.5)
        s.box(cu-w*.15,cu+w*.15,e,e+1.35,2.88,3.08,mat='roof')
        s.box(cu-w*.15,cu+w*.15,e+1.2,e+1.38,2.55,3.08,mat='wall')
        s.win(((cu-w*.15,e+1.38),(cu+w*.15,e+1.38)),.5,1.15,0.15,2.55,'arch')
        for u in (cu-w*.12,cu+w*.12): s.column(u,e+1.18,0,2.88,0.13)
        if main: s.chimney(b-1.2,cv-1,3.8,5.0,0.6)
    cottage(0,0,W,D,main=True)
    cottage(-12.6,-0.6,9.1,7.6)
    cottage(12.6,-0.6,9.1,7.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 4.3m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

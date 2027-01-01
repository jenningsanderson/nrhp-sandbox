#!/usr/bin/env python3
"""Jackson County Courthouse (77000747), 413 4th St., Jackson, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1908 two-storey stone/concrete Neoclassical/Renaissance Revival courthouse, raised basement on east principal facade reading as third storey, symmetrical facades, projecting central bays/corner pavilions with stone quoins, bracketed cornice + parapet, east two-storey Corinthian portico (two pairs of columns, bracketed pediment), central octagonal dome rising two more storeys with octagonal metal roof and cast-metal Justice statue, portico motif repeated on dome base faces. Photo p.1 viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 852.0m2, margin 90 over next; footprint 28.1x37.2m with east portico projection and corner pavilions matches plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="77000747"; NAME='Jackson County Courthouse'; GERS="26656da9-0e35-4131-b3e2-22ab26a87a62"
ANG=0.0; EAVE=11.0; TOTAL=20.5
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-94.99014265,43.62121584)
FOOTPRINTS=[
 {'gersId': '26656da9-0e35-4131-b3e2-22ab26a87a62', 'version': 2, 'outline': [[-94.9902956, 43.6211592], [-94.9902981, 43.6210586], [-94.9902327, 43.6210578], [-94.9902332, 43.6210362], [-94.9901031, 43.6210345], [-94.9901026, 43.6210538], [-94.9900155, 43.6210527], [-94.990013, 43.621157], [-94.9899791, 43.6211566], [-94.9899774, 43.6212273], [-94.989977, 43.6212449], [-94.9899767, 43.6212607], [-94.9900232, 43.6212613], [-94.990021, 43.6213581], [-94.9901138, 43.6213592], [-94.9901135, 43.6213704], [-94.9901316, 43.6213706], [-94.9902134, 43.6213715], [-94.9902137, 43.6213539], [-94.990299, 43.6213549], [-94.9903012, 43.6212506], [-94.9903221, 43.6212551], [-94.9903245, 43.6211595], [-94.9902956, 43.6211592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000dad7cb0061bf57c005ce082582cf45409f32480b61bf57c024f323d97ecf4540827bf9f85fbf57c07ef66dd27ecf4540765a12fb5fbf57c0e9503c1d7ecf4540c48a64d95dbf57c00798f90e7ecf4540d0ab4bd75dbf57c03c07e0b07ecf45401ec2f8695cbf57c0d7cba5a77ecf45405a677c5f5cbf57c03a57941282cf45404e8e4cd15bbf57c0e758390f82cf4540dd312bca5bbf57c0f2704c6084cf4540b3b27dc85bbf57c04527f0f384cf454054933bc75bbf57c021657a7885cf45400092448a5cbf57c09ee2827d85cf45409b560a815cbf57c0674d87a988cf45405f9445065ebf57c0cc88c1b288cf4540007503055ebf57c0ea59b51089cf45401d2fee505ebf57c013d9621289cf4540e74306a85fbf57c04f95ef1989cf4540466348a95fbf57c0fcde4b8688cf4540bc900e0f61bf57c0cc5aaf8e88cf454022cc481861bf57c069cfc02385cf45406300f26f61bf57c0927c804985cf45405dfb027a61bf57c0c30c8d2782cf4540dad7cb0061bf57c005ce082582cf4540",-94.99014265,43.62121584)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main block, corner pavilions, east portico projection, dome mass
    s.walls(-13.0,10.4,-18.0,15.7,0,EAVE)
    s.walls(10.4,13.4,-6.5,5.0,0,EAVE)
    s.box(-13.0,10.4,-18.0,15.7,EAVE,EAVE+0.35,mat='roof')
    s.cyl(-1.3,-1.1,5.6,EAVE,15.8,mat='wall',seg=8)
    s.cone(-1.3,-1.1,5.9,15.8,18.6,mat='roof',seg=8)
    # STAGE2
    E=((10.4,-18.0),(10.4,15.7)); W=((-13.0,15.7),(-13.0,-18.0))
    N=((-13.0,15.7),(10.4,15.7)); S=((10.4,-18.0),(-13.0,-18.0))
    Ep=((13.4,-6.5),(13.4,5.0))
    for seg,ts in ((E,(0.08,0.18,0.82,0.92)),(W,(0.12,0.3,0.5,0.7,0.88)),
                   (N,(0.15,0.35,0.5,0.65,0.85)),(S,(0.15,0.35,0.5,0.65,0.85))):
        for t in ts:
            s.win(seg,t,1.1,1.0,2.8); s.win(seg,t,1.15,4.2,6.8); s.win(seg,t,1.15,7.8,10.2)
    s.win(Ep,0.5,2.0,0.3,3.6,'door'); s.win(Ep,0.5,1.6,5.0,8.6,'arch')
    # STAGE3
    s.band(-13.0,10.4,-18.0,15.7,10.35,11.0,mat='trim',off=0.12)
    s.band(-13.0,10.4,-18.0,15.7,3.45,3.75,mat='trim',off=0.08)
    for v in (-5.6,-3.4,1.9,4.1):  # portico columns (two pairs)
        s.column(13.7,v,0.4,9.2,0.42,mat='trim')
    s.box(10.2,14.3,-7.0,5.5,9.2,9.9,mat='trim')  # portico entablature
    s.pyramid(12.25,-0.75,2.05,6.25,9.9,11.6,mat='trim')  # pediment mass
    s.steps(Ep,0.5,w=4.0,top=0.45,n=3)
    for du,dv in ((-5.2,0),(5.2,0),(0,-5.2),(0,5.2)):  # dome-base portico columns
        s.column(-1.3+du,-1.1+dv,11.0,15.2,0.32,mat='trim')
    s.cyl(-1.3,-1.1,1.1,18.4,19.2,mat='trim',seg=8)
    s.column(-1.3,-1.1,19.2,20.5,0.16,mat='accent')  # Justice statue mass
    s.box(-1.75,-0.85,-1.25,-0.95,20.1,20.35,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 20.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

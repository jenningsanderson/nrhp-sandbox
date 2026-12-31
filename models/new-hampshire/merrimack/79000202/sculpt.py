#!/usr/bin/env python3
"""Merrimack County Courthouse (79000202), 163 N. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Merrimack County Courthouse: free-standing 2-story buff brick/white granite, 3-bay main block flanked lower 2-bay wings, paneled brick parapet/pedestals screening truncated hip roofs, hooded interior chimneys, 10 banded brick pilasters granite capitals, recessed central entrance semicircular granite arch colonnettes/frieze/pediment, paired 1/1 sash granite lintels/sills, large courtroom windows outer bays. Photo 1 viewed.
MATCH: Top 45d49942 score90 point-in-footprint 1068m2; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 23deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000202"; NAME="Merrimack County Courthouse"; GERS="45d49942-ad87-43c5-bf2c-f201e069da91"
ANG=23; EAVE=9.5; TOTAL=11.5
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-71.538606900,43.209920600)
FOOTPRINTS=[{'gersId': '45d49942-ad87-43c5-bf2c-f201e069da91', 'version': 2, 'outline': [[-71.538452, 43.21014], [-71.538714, 43.21006], [-71.538662, 43.209969], [-71.538728, 43.209948], [-71.538749, 43.209985], [-71.538792, 43.209972], [-71.538664, 43.209751], [-71.538528, 43.209793], [-71.538507, 43.209758], [-71.538273, 43.20983], [-71.538452, 43.21014]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d09d60ff75e251c06dca15dee59a45406ef9484a7ae251c05019ff3ee39a454045662e7079e251c04016a243e09a4540215c01857ae251c028ee7893df9a45402cf015dd7ae251c046d3d9c9e09a45402cd670917be251c0b189cc5ce09a454015e2917879e251c0d2a6ea1ed99a4540bdfe243e77e251c001f73c7fda9a4540b16a10e676e251c08509a359d99a454078d4981073e251c01edc9db5db9a4540d09d60ff75e251c06dca15dee59a4540",-71.538606900,43.209920600)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-11.6,21.0,-19.8,17.6
F=((-11.6,-15.4),(0.4,-15.4))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: compact courthouse inside complex footprint; wing fronts recessed
    # 0.8m behind main front (v=-16), right/rear wing shrunk from 13x37m to
    # 9x17.2m, left wing likewise; rear additions in footprint not modelled.
    s.walls(-8,8,-16,4,0,9.5)
    s.walls(-11.6,-8,-15.2,2,0,8.2)
    s.walls(8,17,-15.2,2,0,8.2)
    # Paneled brick parapet + granite coping screening truncated hips:
    # parapet bands rise above eaves, hips inset behind them.
    for (u0,u1,v0,v1,e,top) in ((-8,8,-16,4,9.5,11.5),(-11.6,-8,-15.2,2,8.2,9.7),(8,17,-15.2,2,8.2,9.7)):
        s.band(u0,u1,v0,v1,e-0.15,e+0.85,mat='wall',off=0.14)
        s.band(u0,u1,v0,v1,e+0.85,e+1.02,mat='trim',off=0.2)
        s.roof_hip(u0+0.7,u1-0.7,v0+0.7,v1-0.7,e+0.55,top,3.2,over=0.05)
        # parapet pedestals at corners
        for cu in (u0+0.25,u1-0.25):
            for cv in (v0+0.25,v1-0.25):
                s.box(cu-0.32,cu+0.32,cv-0.32,cv+0.32,e-0.15,e+1.25,mat='wall')
                s.box(cu-0.4,cu+0.4,cv-0.4,cv+0.4,e+1.25,e+1.42,mat='trim')
    # main openings: arched centre entrance, large courtroom windows outer bays
    s.win(((-8,-16),(8,-16)),0.5,2.2,0.4,4.4,'arch')
    for t in (0.18,0.82):
        s.win(((-8,-16),(8,-16)),t,1.7,1.4,4.2); s.win(((-8,-16),(8,-16)),t,1.9,5.6,8.8)
    s.win(((-8,-16),(8,-16)),0.5,1.3,6.2,8.6)
    # paired sash in each wing bay (2 bays/wing), regular both floors
    for seg,centres in ( (((-11.6,-15.2),(-8,-15.2)),(-10.7,-8.9)), (((8,-15.2),(17,-15.2)),(10.25,14.75)) ):
        a,b=seg
        for cu in centres:
            for du in (-0.55,0.55):
                t=(cu+du-a[0])/(b[0]-a[0])
                s.win(seg,t,0.85,1.4,4.0); s.win(seg,t,0.85,5.2,7.6)
                # granite lintel/sill read
                s.box(cu+du-0.55,cu+du+0.55,-15.42,-15.18,4.02,4.2,mat='trim')
                s.box(cu+du-0.55,cu+du+0.55,-15.42,-15.18,7.62,7.8,mat='trim')
    # side windows, regular rhythm
    for seg in (((-11.6,2),(-11.6,-15.2)),((17,-15.2),(17,2))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.1,1.6,4.0); s.win(seg,t,1.1,5.4,7.6)
    # 10 banded pilasters across front: 4 main + 3 per wing, granite capitals
    for u in (-8,-2.7,2.7,8):
        s.box(u-0.35,u+0.35,-16.28,-15.95,0,9.5,mat='wall')
        s.box(u-0.45,u+0.45,-16.34,-15.92,8.9,9.5,mat='trim')
    for u in (-11.6,-9.8,-8,8,12.5,17):
        s.box(u-0.32,u+0.32,-15.48,-15.18,0,8.2,mat='wall')
        s.box(u-0.42,u+0.42,-15.54,-15.15,7.65,8.2,mat='trim')
    s.box(-2.6,2.6,-16.4,-15.9,4.6,5.6,mat='trim'); s.pyramid(0,-16.15,2.8,0.5,5.6,6.5,mat='trim')
    s.band(-8,8,-16,4,9.0,9.6,mat='trim',off=0.12)
    # hooded interior chimneys, main + wings
    for cu,cv,base_h,top_h in ((-4,-3,10.4,12.3),(4,-3,10.4,12.3),(-9.8,-6,9.2,10.8),(12.5,-6,9.2,10.8)):
        s.chimney(cu,cv,base_h,top_h,1.1,mat='wall')
        s.pyramid(cu,cv,0.85,0.85,top_h,top_h+0.55,mat='roof')
    s.steps(((-8,-16),(8,-16)),0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 11.5m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

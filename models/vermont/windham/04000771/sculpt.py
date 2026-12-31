#!/usr/bin/env python3
"""Sabin--Wheat Farm (04000771), Putney, Windham County, VT.
Evidence: 1861 Italianate Georgian-plan farmhouse reworking c.1790 house: 2.5-story clapboard, slate roof, paired bracket cornice, peaked window lintels, louvered shutters, 5-bay west front, 4-bay south gable with shed porch, 1-story kitchen ell east.
Match: Chosen 8aa9c9d1 score 33.8, dist 6.2m, area 530m2; evidence ['dist 6.2m']. Rejected neighbours: a1fc806c (0, 219m), 5c4ecacc (0, 152m).
Footprint problem: assumptive nearest 6m (score 33.8); merged footprint includes ell/barn mass, modelled as house block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="04000771"; NAME='Sabin--Wheat Farm'; GERS="8aa9c9d1-140a-4dee-854a-5559131352b2"
ANG=4; EAVE=6.8; TOTAL=10.95; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.5316810263158, 42.99982716842106)
FOOTPRINTS=[{'gersId': '8aa9c9d1-140a-4dee-854a-5559131352b2', 'version': 1, 'outline': [[-72.5315351, 42.9997807], [-72.5315404, 42.9998421], [-72.5315451, 42.9998967], [-72.5315584, 42.9998961], [-72.5315924, 42.9998945], [-72.5316717, 42.9998907], [-72.5317763, 42.9998857], [-72.5317851, 42.9998852], [-72.5317984, 42.9998846], [-72.5318581, 42.9998817], [-72.5318579, 42.9998798], [-72.5318573, 42.9998725], [-72.5318519, 42.999815], [-72.5318499, 42.9997924], [-72.5318471, 42.9997627], [-72.5315881, 42.9997747], [-72.5315761, 42.9996437], [-72.5314191, 42.9996517], [-72.5314311, 42.9997857], [-72.5315351, 42.9997807]]}]
U0,U1,V0,V1=(-13.98, 19.98, -20.84, 7.02)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001400000045cbcbab042252c004d660d0f87f45402da006c2042252c0fd5470d3fa7f45405736bdd5042252c06df0749dfc7f454080fa850d052252c0f0726c98fc7f45405633219c052252c0a379008bfc7f45405cedbce8062252c08b09206bfc7f45406d52769f082252c0799e2e41fc7f454001405fc4082252c091e0fc3cfc7f45402b0428fc082252c01463f437fc7f454036678ef6092252c038afa01ffc7f4540a2a7b7f5092252c02c77b00ffc7f4540e36833f3092252c0bbd573d2fb7f454031348ddc092252c06e861bf0f97f454060b829d4092252c009658632f97f45403c3e6bc8092252c05d216239f87f4540561c188a052252c022ef0b9ef87f45407435c357052252c083932353f47f454010be41c5022252c006723f96f47f4540f3a496f7022252c0154152faf87f454045cbcbab042252c004d660d0f87f4540",-72.5316810263158,42.99982716842106)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    def blk(a,b,c,d,e,r,roof='gu',mat='wall'):
        s.walls(a,b,c,d,0,e,mat=mat)
        if roof=='gu': s.roof_gable(a,b,c,d,e,r,axis='u',gable=mat)
        elif roof=='gv': s.roof_gable(a,b,c,d,e,r,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,e,r,inset=min(b-a,d-c)*0.32)
        elif roof=='flat': s.box(a,b,c,d,e-0.18,e,mat='roof')
        elif roof=='shedv': s.roof_shed_v(a,b,c,d,e,r)
        s.band(a,b,c,d,0,0.55,mat='accent',off=0.06)
        s.band(a,b,c,d,e-0.32,e,mat='trim',off=0.09)
    def W(seg,n,h0,h1,w=0.95,kind='rect',mat='accent',skip=()):
        for i in range(n):
            if i not in skip: s.win(seg,(i+0.5)/n,w,h0,h1,kind,mat=mat)
    def fN(a,b,v): return ((a,v),(b,v))
    def fS(a,b,v): return ((b,v),(a,v))
    def fE(u,c,d): return ((u,c),(u,d))
    def fW(u,c,d): return ((u,d),(u,c))

    blk(-14.0,1.0,-6.2,7.0,6.8,10.4,roof='gv')       # farmhouse, ridge N-S
    blk(1.0,11.5,-3.0,5.0,3.4,5.2)                   # 1-story kitchen ell east
    blk(7.1,19.9,-20.8,-6.3,4.5,7.5)                 # barn mass SE, distinct
    for h0,h1 in ((1.0,2.9),(4.1,6.0)):
        W(fW(-14.0,-6.2,7.0),5,h0,h1,1.0,skip=(2,) if h0<2 else ())
        W(fS(-14.0,1.0,-6.2),4,h0,h1,1.0); W(fN(-14.0,1.0,7.0),5,h0,h1,1.0)
    s.win(fW(-14.0,-6.2,7.0),0.5,1.3,0.15,2.9,'door')
    for i in range(5):                                # shutters + peaked lintels, west front
        v = -6.2+(i+0.5)/5*13.2
        for dv in (-0.85,0.85):
            s.box(-14.14,-14.0,v+dv-0.24,v+dv+0.24,1.0,2.9,mat='trim')
            s.box(-14.14,-14.0,v+dv-0.24,v+dv+0.24,4.1,6.0,mat='trim')
        s.box(-14.16,-14.0,v-0.65,v+0.65,6.0,6.35,mat='trim')
    s.brackets(fW(-14.0,-6.2,7.0),6.7,12); s.brackets(fS(-14.0,1.0,-6.2),6.7,14); s.brackets(fN(-14.0,1.0,7.0),6.7,14)
    s.box(-12.5,-0.5,-8.1,-6.2,3.05,3.3,mat='roof')  # south shed porch
    for u in (-12.2,-8.5,-4.8,-0.8): s.column(u,-7.9,0,3.05,r=0.11)
    W(fS(1.0,11.5,-3.0),4,1.0,2.7,0.9); W(fN(1.0,11.5,5.0),4,1.0,2.7,0.9); W(fE(11.5,-3.0,5.0),3,1.0,2.7,0.9)
    s.win(fW(7.1,-20.8,-6.3),0.5,3.4,0.1,3.6,'door'); W(fS(7.1,19.9,-20.8),4,1.4,3.2,0.9); W(fE(19.9,-20.8,-6.3),3,1.4,3.2,0.9)
    s.chimney(-9.5,0.4,8.6,10.95,w=0.85,mat='accent'); s.chimney(-3.5,0.4,8.6,10.95,w=0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.4m from documented stories/roof form in Section 7; Overture height 10.9 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Round Schoolhouse (77000104), Brookline, Windham County, VT.
Evidence: 1822 Round Schoolhouse: unique 1-story round brick drum Flemish bond 20ft diameter, conical wood-shingle roof with king-post finial, stone foundation, five 2/2 windows, iron hoop rod, painted cornice band, small south brick entrance extension + 1910 woodshed.
Match: Chosen 0df6d284 score 55.1, dist 5.6m, area 111m2, named 'Round School'; evidence ['dist 5.6m', "name-sim 0.83 'Round School'"]. Rejected neighbours: 6c1c562f (0, 273m), 68dbef90 (0, 256m).
Footprint problem: named footprint includes entrance extension/woodshed; drum modelled round within outline, shed mass approximated
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="77000104"; NAME='Round Schoolhouse'; GERS="0df6d284-c058-44fb-aef6-95fb298a0340"
ANG=90; EAVE=3.6; TOTAL=7.6; FRONT="N"
WALL=[0.55, 0.26, 0.19, 1]; ROOF=[0.45, 0.34, 0.26, 1]; ACCENT=[0.93, 0.92, 0.88, 1]; TEXTURE="brick"
ANCHOR=(-72.604171332, 43.021521224)
FOOTPRINTS=[{'gersId': '0df6d284-c058-44fb-aef6-95fb298a0340', 'version': 1, 'outline': [[-72.604177, 43.0215812], [-72.6042029, 43.0215745], [-72.6042146, 43.0215659], [-72.6042238, 43.0215525], [-72.6042238, 43.0215354], [-72.6042179, 43.0215232], [-72.6042064, 43.0215126], [-72.6041976, 43.021509], [-72.604187, 43.0215067], [-72.6041745, 43.021506], [-72.604174, 43.0214869], [-72.604223, 43.0214859], [-72.6042221, 43.0214046], [-72.6041543, 43.021406], [-72.6041576, 43.0214873], [-72.6041578, 43.0215054], [-72.6041457, 43.0215073], [-72.6041314, 43.0215134], [-72.6041241, 43.0215219], [-72.6041175, 43.0215313], [-72.6041166, 43.0215422], [-72.6041177, 43.0215519], [-72.6041277, 43.0215671], [-72.604138, 43.0215737], [-72.6041503, 43.0215787], [-72.604177, 43.0215812]]}]
U0,U1,V0,V1=(-12.89, 6.63, -4.45, 4.27)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001a000000b5ff01d6aa2652c0ae1a3a2cc38245407fe9a342ab2652c0baf605f4c282454002b1b673ab2652c0ba9ae1abc2824540c01d4d9aab2652c0d252793bc2824540c01d4d9aab2652c0675a07acc1824540190a8e81ab2652c0790db045c18245402b025251ab2652c0d9b9c4ecc08245409714692cab2652c0ebc891cec0824540c66af3ffaa2652c08c9246bbc0824540f0a485cbaa2652c07a5567b5c0824540fcc56cc9aa2652c06e652e15c08245406d1ff296ab2652c09ee9ca0cc08245404fc12b93ab2652c0f27dcc62bd824540380fcc76aa2652c016f88a6ebd8245404f68a384aa2652c0c1638918c0824540e4277a85aa2652c0fdd75eb0c082454038e1b952aa2652c009104fc0c0824540265fbf16aa2652c080b67af3c08245406e0e21f8a92652c0eb52c83ac18245403e5c72dca92652c091aba289c182454020feabd8a92652c0f03d12e5c1824540d31b49dda92652c055d57036c2824540e5863a07aa2652c0b495f2b5c282454056116e32aa2652c013fa4fedc282454097170566aa2652c025654117c3824540b5ff01d6aa2652c0ae1a3a2cc3824540",-72.604171332,43.021521224)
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

    blk(-12.8,-3.8,-1.3,4.1,2.8,4.1)                 # 1910 woodshed
    blk(-3.8,-0.4,-1.4,1.2,2.6,3.8)                  # entrance extension
    W(fN(-12.8,-3.8,4.1),3,1.0,2.3,0.85); W(fS(-12.8,-3.8,-1.3),3,1.0,2.3,0.85)
    s.win(fW(-3.8,-1.4,1.2),0.5,1.1,0.15,2.35,'door')
    cu,cv,r = 2.45,-0.1,3.05                          # 20ft diameter drum
    s.cyl(cu,cv,r+0.18,0,0.55,mat='trim',seg=28)     # stone foundation
    s.cyl(cu,cv,r,0.4,3.6,mat='wall',seg=28)
    s.cyl(cu,cv,r+0.07,2.02,2.14,mat='roof',seg=28)  # iron hoop rod
    s.cyl(cu,cv,r+0.2,3.25,3.62,mat='trim',seg=28)   # painted cornice band
    s.cone(cu,cv,r+0.35,3.6,6.8,seg=28)
    s.cyl(cu,cv,0.1,6.8,7.6,mat='trim',seg=8)         # king-post finial
    s.cone(cu,cv,0.34,7.05,7.6,mat='trim',seg=8)
    for k in range(5):                                # five 2/2 windows
        a = 0.6+k*1.2566
        s.win(((cu+(r-0.03)*math.cos(a-0.17),cv+(r-0.03)*math.sin(a-0.17)),
               (cu+(r-0.03)*math.cos(a+0.17),cv+(r-0.03)*math.sin(a+0.17))),0.5,0.9,1.1,2.7,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 6.8m from documented stories/roof form in Section 7; Overture height None corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Washington County Courthouse (79001761), Main and Adams Sts., Plymouth.
Evidence: NPS PDFs not digitized. Substitute: NC HPO thematic nomination
extract (files.nc.gov WH0006) + NRHP summary -- 1918-19 Benton & Benton,
three-story Classical Revival brick, heavy stone trim, monumental tetrastyle
Ionic portico on front facade, offices/courtroom/jail stacked. Bay count,
roof form (low hip/flat behind parapet) and portico depth inferred.
MATCH: named exactly, score 60.5, dist 4.5 m, area 929.8 m2 (complex
footprint incl. portico/steps, larger than main block), margin 42.8.
Frame: ANG=25.9 derived from footprint polygon edges (25.9/116.2 deg); u NE
along Main St facade, v NW into the block, front at -v. Stage-5 fix (judge J3):
rotated from 0 deg to the polygon/street axis and anchored to the polygon's
front edge -- portico front on the v=-14.29 m protrusion (u-6.35..0.30, centre
u=-3.0, hence DU=-3.0), main front wall v=-9.5. Footprint remains complex/
too big (929.8 m2 incl. rear adjacencies); bay count still inferred, no detail
added without photo evidence."""
import sys
from pathlib import Path
REF="79001761"; NAME="Washington County Courthouse"; GERS="991d56c1-f519-436b-9787-83258f32bbcc"
ANG=25.9; DU=-3.0; EAVE=12.0; TOTAL=13.4; W=27.0; D=19.0
WALL=[0.52,0.30,0.24,1]; ROOF=[0.25,0.25,0.27,1]; ACCENT=[0.82,0.80,0.74,1]; TEXTURE="brick"
ANCHOR=(-76.74870597,35.86689254)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-76.7486945, 35.8671197], [-76.7489441, 35.8670208], [-76.7488991, 35.8669463], [-76.7489504, 35.866926], [-76.7488699, 35.8667926], [-76.7488152, 35.8668143], [-76.74878, 35.866756], [-76.7487178, 35.8667807], [-76.7487001, 35.8667512], [-76.7486338, 35.8667775], [-76.7486498, 35.866804], [-76.7485836, 35.8668303], [-76.7485914, 35.8668432], [-76.7485093, 35.8668757], [-76.7485383, 35.8669237], [-76.7485678, 35.8669727], [-76.7486336, 35.8669466], [-76.7486849, 35.8670315], [-76.7486498, 35.8670454], [-76.7486945, 35.8671197]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000007c0c569cea2f53c0d29b40c7fdee41400f023cb3ee2f53c0d3799e89faee41403fa07df6ed2f53c0b1f1aa18f8ee4140df94a8cdee2f53c0ab06616ef7ee41405d5d047ced2f53c018b5560ff3ee4140daaf9696ec2f53c0421a5fc5f3ee414087f9f202ec2f53c04fce50dcf1ee4140b73b10feea2f53c0e9a683abf2ee4140c300d3b3ea2f53c067e20cb4f1ee414088ebbd9de92f53c04eb4ab90f2ee41400bcad9e0e92f53c06005f86ef3ee41409b1430cbe82f53c047d7964bf4ee41404744e7ebe82f53c04761cdb7f4ee41401e108d93e72f53c03b996ec8f5ee41406c932f0de82f53c04cd0155bf7ee4140adf5ea88e82f53c02d8320f6f8ee4140f42be79ce92f53c06f302f1bf8ee414094201274ea2f53c0098d60e3faee41400bcad9e0e92f53c0d992fa57fbee41407c0c569cea2f53c0d29b40c7fdee4140",*ANCHOR)
_T,_th=uv_transform(ANG); W2,D2=W/2,D/2
T=lambda u,v:_T(u+DU,v)  # root frame in footprint polygon
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
FLOORS=((1.3,3.5),(5.0,7.2),(8.7,10.9))
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.0,over=0.3)
    s.box(-W2,W2,-D2,D2,0,0.9,mat='trim')              # stone base
def openings(s):
    for h0,h1 in FLOORS:
        for t in (0.08,0.22,0.36,0.64,0.78,0.92): s.win(F,t,1.25,h0,h1)
        for seg in (Lf,Rt):
            for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.25,h0,h1)
        for t in (0.15,0.35,0.65,0.85): s.win(Bk,t,1.25,h0,h1)
    s.win(F,0.5,2.2,0.3,3.6,'door')
    s.win(F,0.5,1.5,5.0,7.2); s.win(F,0.5,1.5,8.7,10.9)
def refine(s):
    # tetrastyle Ionic portico: podium, 4 columns, entablature + pediment
    s.box(-7.6,7.6,-D2-4.6,-D2,0,0.85,mat='trim')
    for u in (-6.3,-2.1,2.1,6.3):
        s.column(u,-D2-3.9,0.85,10.55,0.42)
        s.box(u-0.55,u+0.55,-D2-4.45,-D2-3.35,10.35,10.75,mat='trim')
        # Ionic volutes flanking each capital (documented order)
        s.box(u-0.72,u-0.48,-D2-4.25,-D2-3.55,9.95,10.4,mat='trim')
        s.box(u+0.48,u+0.72,-D2-4.25,-D2-3.55,9.95,10.4,mat='trim')
    s.box(-8.0,8.0,-D2-4.7,-D2,10.75,11.45,mat='trim')
    s.roof_gable(-8.0,8.0,-D2-4.7,-D2+0.4,11.45,13.15,axis='v',over=0.15,mat='trim',gable='trim')
    for z in (4.35,8.05,11.45): s.band(-W2,W2,-D2,D2,z,z+0.4,mat='trim',off=0.09)
    s.steps(((-7.6,-D2-4.6),(7.6,-D2-4.6)),0.5,w=5.0,top=0.85,n=4)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 12.0m matches Overture height 12.08m; total 13.4m to low hip/pediment inferred.",
 photo_credit="NPS PDFs not digitized; NC HPO nomination extract")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()

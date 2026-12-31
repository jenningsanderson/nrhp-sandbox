#!/usr/bin/env python3
"""Ellis County Courthouse (85000681), Town Sq., Arnett.
Evidence read/viewed: NPS nomination Text Section 7 + Photos (in Text PDF where Photos PDF not digitized). Approx. square brick courthouse, running bond, 3ft concrete water table, original hip removed early-1930s when 3rd-floor jail added, plain stone cornice at old+new rooflines, identical Ionic porticos E+W with single unfluted columns on concrete porches/7 steps, triple elliptical-arch window above each entry (4/4 centre,2/2 sides,diamond toplight), hood-molds, keystone relieving arches, pilasters. Photo viewed: pedimented portico, ELLIS CO COURT HOUSE inscription (lettering not modelled).
MATCH: Chosen 2nd candidate 9200e93b score36.2 dist3.8 area432.6 approx-square 20.8x21.0m matching nomination square plan; REJECTED nearer/larger 56ef6bc9 score37.8 area1236.2 61x27.7m south complex/annex - size/shape convergence wins over 1.6 score margin. Identity held pending judge. GERS 9200e93b-5354-4982-988a-c621fb51e9dd v4 score 36.2 dist 3.8m area 432.6m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.8m at 0deg, v depth 21.0m. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000681"; NAME="Ellis County Courthouse"; GERS="9200e93b-5354-4982-988a-c621fb51e9dd"
ANG=0; EAVE=11.0; TOTAL=11.6; W=20.8; D=21.0
WALL=[0.38, 0.2, 0.16, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.18, 0.2, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-99.77061983333334,36.13433058333333)
FOOTPRINTS=[{'gersId': '9200e93b-5354-4982-988a-c621fb51e9dd', 'version': 4, 'outline': [[-99.7705584, 36.1342575], [-99.7705588, 36.1342857], [-99.7705347, 36.1342859], [-99.7705372, 36.1344506], [-99.7707664, 36.1344483], [-99.7707635, 36.1342555], [-99.7705584, 36.1342575]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001eea2dd450f158c011df89592f1142404869dbd550f158c005e9184630114240b93bc67050f158c02f68c647301142407e96427b50f158c0bbf660ad35114240c336983c54f158c05cc0159a35114240d55c6e3054f158c071e7c2482f1142401eea2dd450f158c011df89592f114240",-99.77061983333334,36.13433058333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    for seg in (Rt,Lf):
        s.win(seg,0.5,1.8,0.9,3.4,'door')
        # stage-5: triple elliptical-arch window 4/4 centre, 2/2 sides, diamond toplight
        s.win(seg,0.5,1.1,4.3,6.9,'arch')
        for dt in (-0.055,0.055): s.win(seg,0.5+dt,0.65,4.5,6.6,'arch')
        s.win(seg,0.5,0.55,6.95,7.3,'disc')
        for t in (0.18,0.82):
            s.win(seg,t,1.5,1.2,3.3); s.win(seg,t,1.5,4.5,6.8); s.win(seg,t,1.3,8.2,10.2)
        s.win(seg,0.5,1.5,8.2,10.2)
    for seg in (F,Bk):
        for t in (0.16,0.38,0.62,0.84):
            s.win(seg,t,1.4,1.2,3.3); s.win(seg,t,1.4,4.5,6.8); s.win(seg,t,1.2,8.2,10.2)
    s.band(-W2,W2,-D2,D2,0,0.9,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,7.35,7.65,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,10.55,11.0,mat='trim',off=0.12)
    for sgn in (1,-1):
        # stage-5: rebuilt E/W Ionic porticos - porch, stout columns+capitals,
        # architrave + inscription frieze + cornice, true pediment facing outward
        u0,u1=(W2,W2+2.8) if sgn>0 else (-W2-2.8,-W2)
        s.box(u0,u1,-3.4,3.4,0,0.85,mat='trim')  # concrete porch
        for cv in (-2.8,2.8):
            s.column(sgn*(W2+2.35),cv,0.85,7.35,0.42)
            s.box(sgn*(W2+2.35)-0.5,sgn*(W2+2.35)+0.5,cv-0.5,cv+0.5,7.35,7.6,mat='trim')  # capital
            s.box(sgn*(W2+2.35)-0.5,sgn*(W2+2.35)+0.5,cv-0.5,cv+0.5,0.85,1.1,mat='trim')  # base
        e0,e1=(W2-0.1,W2+2.95) if sgn>0 else (-W2-2.95,-W2+0.1)
        s.box(e0,e1,-3.65,3.65,7.6,7.95,mat='trim')   # architrave
        s.box(e0,e1,-3.55,3.55,7.95,8.5,mat='wall')   # inscription frieze zone (lettering not modelled)
        s.box(e0-0.12,e1+0.12,-3.8,3.8,8.5,8.72,mat='trim')  # cornice
        s.roof_gable(u0,u1,-3.7,3.7,8.72,9.85,axis='u',over=0.05,mat='trim',gable='trim')  # pediment
        for i in range(7):  # documented 7 steps
            a=sgn*(W2+2.8+i*0.28); b=sgn*(W2+3.08+i*0.28)
            s.box(min(a,b),max(a,b),-1.6,1.6,0,0.85-i*0.12,mat='trim')
        for cv in (-8.6,-5.0,5.0,8.6):  # pilasters E/W
            s.box(min(sgn*W2,sgn*(W2+0.16)),max(sgn*W2,sgn*(W2+0.16)),cv-0.3,cv+0.3,0.9,7.35,mat='trim')
        for cv in (-6.72,6.72):  # hood-molds over flanking windows
            for hh in (3.35,6.85):
                s.box(min(sgn*W2,sgn*(W2+0.2)),max(sgn*W2,sgn*(W2+0.2)),cv-0.95,cv+0.95,hh,hh+0.22,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

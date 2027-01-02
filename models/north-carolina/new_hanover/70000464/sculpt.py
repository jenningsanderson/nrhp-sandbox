#!/usr/bin/env python3
"""City Hall/Thalian Hall (70000464), 100 N. 3rd. St., Wilmington.
Evidence: NPS PDFs not-digitized placeholders. SAH Archipedia extract: 1854-58 stuccoed-brick City Hall/Thalian Hall, L-shaped, City Hall west with grand two-story tetrastyle Corinthian portico facing N. Third St, five-bay facade, high basement, modest first story, prominent second story with Doric pilasters and tall paired round-headed windows with arched hoods; Thalian Hall east, Princess St (south) entrance flanked 3 bays left/4 right, one-story Corinthian porch, Palladian window above. Later expansions are inside footprint; historic massing modelled approximately, expansion detail flagged as gap.
MATCH: Rejected nearest candidate 0 'CresCom Bank' (score 33.2, dist 6.8 m, 961 m2) as wrong building by name. Chosen candidate 1 named 'Thalian Hall': score 18.8, dist 38.9 m, area 2167.9 m2, name-sim 0.71; name+address (102 N. 3rd/310 Chestnut) convergence overrides score/distance.
Frame: u width 64.7m at 5.7deg, v depth 36.3m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000464"; NAME='City Hall/Thalian Hall'; GERS="7fae727d-7fef-4808-beee-1c4a81c5ab42"
ANG=5.7; EAVE=12.0; TOTAL=14.6; W=64.7; D=36.3
WALL=[0.88, 0.82, 0.68, 1]; ROOF=[0.4, 0.41, 0.43, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stucco"
ANCHOR=(-77.94569891875,34.23716474375)
FOOTPRINTS=[{'gersId': '7fae727d-7fef-4808-beee-1c4a81c5ab42', 'version': 3, 'outline': [[-77.945984, 34.2371804], [-77.9460266, 34.2371769], [-77.946007, 34.2370155], [-77.9459624, 34.2370192], [-77.9459545, 34.2369534], [-77.9453713, 34.2370016], [-77.9453731, 34.237016], [-77.9453017, 34.2370219], [-77.9453363, 34.2373093], [-77.9454053, 34.2373036], [-77.9454083, 34.2373284], [-77.9457584, 34.2372996], [-77.9457528, 34.2372527], [-77.945774, 34.2372509], [-77.9457753, 34.2372622], [-77.9459917, 34.2372443], [-77.945984, 34.2371804]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000083a279008b7c53c048a066ed5b1e4140590927b38b7c53c0ef6e0ad05b1e41405fb2f1608b7c53c092921e86561e4140b9cfe0a58a7c53c0154328a5561e41404240be848a7c53c087d62f7d541e4140ee04a0f6807c53c0c28c8411561e414029c12cfe807c53c07a50508a561e41409b96b3d27f7c53c0c877cebb561e41402f0ed363807c53c0b144b126601e4140c43d3b85817c53c08d9ce0f65f1e41407c77d091817c53c0bd34eac6601e4140b57a3d4e877c53c04cad52d55f1e41406d86c036877c53c0a0b1e54b5e1e41400edaab8f877c53c02939cc3c5e1e414055b71f95877c53c0dcc9969b5e1e41406572c5208b7c53c0cad46e055e1e414083a279008b7c53c048a066ed5b1e4140",-77.94569891875,34.23716474375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # u east, +v north (Chestnut); City Hall west block, theatre east block
    s.walls(-30,-7,-17,14,0,EAVE)
    s.walls(-7,35,-19,13,0,EAVE-0.8)
    s.box(-30,-7,-17,14,EAVE,TOTAL-1.4,mat='roof')
    s.box(-7,35,-19,13,EAVE-0.8,TOTAL-2.0,mat='roof')
    Wf=((-30,14),(-30,-17))  # five-bay N. Third St facade
    for i in range(5):
        t=(i+0.5)/5
        s.win(Wf,t,1.5,1.4,4.4); s.win(Wf,t,2.1,6.0,10.8,'arch')
    s.win(Wf,0.5,2.0,0.3,4.2,'door')
    Sf=((35,-19),(-7,-19))  # Princess St theatre front: entrance with 3+4 bays
    for i in range(8):
        t=(i+0.5)/8
        if i!=3:
            s.win(Sf,t,1.6,1.4,4.4); s.win(Sf,t,1.8,6.0,10.2,'arch')
    s.win(Sf,3.5/8,2.0,0.3,4.4,'door')
    s.win(Sf,3.5/8,2.6,6.2,10.4,'arch')  # Palladian window (simplified)
    Nf=((-7,13),(35,13))
    for i in range(9):
        t=(i+0.5)/9
        s.win(Nf,t,1.6,1.4,4.4); s.win(Nf,t,1.8,6.0,10.2,'arch')
    for v in (-13.5,-4.5,4.5,13.0):  # tetrastyle Corinthian portico, west front
        s.column(-33.2,v,1.0,11.6,0.55)
    s.roof_gable(-34.6,-29.8,-16.5,15.5,11.6,14.6,axis='u',over=0.3)  # portico pediment
    s.box(-34.4,-30.0,-16.2,15.2,0,1.0,mat='trim')  # portico podium
    for u in (-22,-15):  # Princess St one-story porch columns (approx. position)
        s.column(u,-21.2,0.3,5.2,0.34)
    s.box(-24.5,-12.5,-22.0,-19.0,5.2,5.7,mat='trim')
    s.band(-30,35,-19,14,11.45,12.0,mat='trim',off=0.16)  # entablature/cornice approx.
    s.band(-30,35,-19,14,0,1.3,mat='trim',off=0.07)  # high basement
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 14.6m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""MacKay School of Mines Building (University of Nevada, Reno campus, Reno).
Evidence: 1906 Mackay Mines, front section 40x112 ft two-story, rear 80x110 ft (1926 second stories, copper-sheathed hipped roof), Flemish-bond brick, Indiana limestone, south two-story portico four monumental Tuscan columns + limestone pediment, three 6/6 bays each side of portico, three bays side facades (Section 7; photo view from south).
MATCH: ACCEPT top: score 104, point-in-footprint, name 'Mackay Mines', 1265 m2 converges 112x120 ft.
Frame u at 30 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="82003258"; NAME="MacKay School of Mines Building"; GERS="afa66ece-2473-4241-8674-2bfd313f0363"
ANG=30; EAVE=8.6; TOTAL=11.2
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.36, 0.52, 0.46, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.81447685, 39.539361485)
FOOTPRINTS=[
 {'gersId': 'afa66ece-2473-4241-8674-2bfd313f0363', 'version': 3, 'outline': [[-119.8145673, 39.5396065], [-119.8147302, 39.5395751], [-119.8146973, 39.5394708], [-119.8146644, 39.5393664], [-119.8146715, 39.5393651], [-119.8146354, 39.5392503], [-119.8145381, 39.5392685], [-119.8145034, 39.539275], [-119.8144975, 39.5392565], [-119.8144706, 39.5392619], [-119.8144549, 39.5392645], [-119.8144374, 39.5392683], [-119.814402, 39.5392743], [-119.8143729, 39.5392798], [-119.8143788, 39.5392983], [-119.8143405, 39.5393055], [-119.8142449, 39.5393234], [-119.8142811, 39.5394382], [-119.8142915, 39.5394363], [-119.8143573, 39.539645], [-119.8145673, 39.5396065]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000000679e2de21f45dc0c11a67d311c543401104238a24f45dc0331e00cc10c54340eee8240024f45dc0cf9211610dc54340cacd267623f45dc0d7474cf509c54340ee5eee9323f45dc0488d64ea09c543407d4a84fc22f45dc0d96d612706c543402436696421f45dc0a9a10dc006c54340c65eded220f45dc0744694f606c543401f4b1fba20f45dc0e5d3635b06c543406da34b4920f45dc04a3db08806c5434049e4710720f45dc068b27f9e06c54340ea680bbe1ff45dc0802260be06c5434002f390291ff45dc06209b5f006c54340ea0f83af1ef45dc05c32d81e07c54340912342c81ef45dc0eaa408ba07c54340bbd39d271ef45dc0c6866ef607c54340d41ba4961cf45dc0d87b968c08c543400f90792e1df45dc0479b994f0cc543404a7a185a1df45dc03b63a93f0cc5434091b0146e1ef45dc097395d1613c543400679e2de21f45dc0c11a67d311c54340",-119.81447685,39.539361485)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Shrunk to 34x36.6m centred, centred 4-column Tuscan portico/pediment, 3 bays each side + within-portico bays, limestone cornice/foundation, copper hip.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # documented 112ft wide x ~120ft deep, centred (was 40x42m slab)
    s.box(-17.3,17.3,-18.6,18.6,0,.45,mat='trim')  # limestone-sheathed foundation
    s.walls(-17.05,17.05,-18.3,18.3,.45,8.6); s.roof_hip(-17.05,17.05,-18.3,18.3,8.6,11.2,inset=12.5,over=.45)  # copper hip
    s.band(-17.05,17.05,-18.3,18.3,8.18,8.55,mat='trim',off=.1)  # limestone cornice
    for t in (.08,.19,.3,.7,.81,.92):  # three 6/6 bays each side of portico
        W((-17.05,-18.3),(17.05,-18.3),[t],1.5,.9,3.79); W((-17.05,-18.3),(17.05,-18.3),[t],1.5,5.67,7.87)
    W((-17.05,-18.3),(17.05,-18.3),[.42,.58],1.3,.9,3.79); W((-17.05,-18.3),(17.05,-18.3),[.42,.5,.58],1.3,5.67,7.87)  # within portico
    for seg in [((17.05,-18.3),(17.05,18.3)),((-17.05,18.3),(-17.05,-18.3)),((17.05,18.3),(-17.05,18.3))]:
        W(seg[0],seg[1],[.2,.5,.8],1.4,.9,3.79); W(seg[0],seg[1],[.2,.5,.8],1.4,5.67,7.87)  # three side bays
    for u in (-6.4,-2.15,2.15,6.4): s.column(u,-21,.45,8.1,.3)  # four monumental Tuscan columns, centred
    s.roof_gable(-7.6,7.6,-21.4,-18,8.1,9.7,axis='v',over=.25)  # limestone pediment
    s.box(-7.6,7.6,-21.4,-18,7.75,8.1,mat='trim'); s.box(-7.6,7.6,-21.4,-18,0,.45,mat='trim')
    W((-17.05,-18.3),(17.05,-18.3),[.5],1.9,.45,3.4,'door')
    s.steps(((-7.6,-21.4),(7.6,-21.4)),.5,w=6,top=.45,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m, total 11.2 m from Section 7 story count/dimensions + photo proportion; Overture height 8.3336763381958 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 3.5, 2.5],"stage":5}))
if __name__=="__main__":
    main()

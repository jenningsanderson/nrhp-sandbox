#!/usr/bin/env python3
"""McKinley Park School (Riverside Dr. and Keystone Ave., Reno).
Evidence: 1909 one-story stucco Mission Revival school 150x160 ft, U-shaped central court facing south, two-story central tower at base of U + one-story north wing, intersecting gables, scroll parapets on court wings, battered pilasters paired windows, arcade arched openings under tower, belt course (Section 7; photo south elevation).
MATCH: REASSIGNED: top candidates 147-202 m2 houses rejected; chosen named 'Mckinley Arts & Culture Center' 1567 m2 bbox53x58 at 69.8 m converging with 150x160 ft U-plan. Anchor unverified.
Frame u at 29 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="85002406"; NAME="McKinley Park School"; GERS="6a1c8d2b-70c0-4d77-a67d-899e94507d1e"
ANG=29; EAVE=4.6; TOTAL=8.4
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.7, 0.45, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-119.82403978214286, 39.52138322857143)
FOOTPRINTS=[
 {'gersId': '6a1c8d2b-70c0-4d77-a67d-899e94507d1e', 'version': 3, 'outline': [[-119.8241246, 39.5216291], [-119.8241971, 39.5216156], [-119.8241938, 39.5216048], [-119.8242519, 39.521594], [-119.8242223, 39.5214993], [-119.8241641, 39.5215101], [-119.824129, 39.5213978], [-119.8241871, 39.521387], [-119.8243173, 39.5213627], [-119.8242762, 39.5212314], [-119.824243, 39.5211252], [-119.824044, 39.5211622], [-119.8240713, 39.5212493], [-119.8240376, 39.5212556], [-119.8240493, 39.5212931], [-119.8240109, 39.5213002], [-119.823972, 39.5213075], [-119.8239603, 39.5212699], [-119.8239255, 39.5212764], [-119.8238983, 39.5211893], [-119.8237013, 39.521226], [-119.8237368, 39.5213394], [-119.8237405, 39.5213512], [-119.8237756, 39.5214635], [-119.8238861, 39.521443], [-119.8239618, 39.5214289], [-119.8240063, 39.5215712], [-119.8240299, 39.5216467], [-119.8241246, 39.5216291]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000010351b75bef45dc02a920abec4c24340517d31a5bff45dc0ad8acb4cc4c2434039245a97bff45dc0e3b732f2c3c243409d8a0a8bc0f45dc019e59997c3c2434092c8e30ec0f45dc08631337dc0c243406302c81abff45dc05004ccd7c0c24340daab8f87bef45dc06a9ac129bdc243403f12407bbff45dc09fc728cfbcc24340bb41599dc1f45dc058ed5003bcc24340c177f6f0c0f45dc0fb52e4b5b7c243403e3db665c0f45dc08c8f053bb4c24340c39d0b23bdf45dc0a9746671b5c243409fc48c95bdf45dc00d480c4cb8c2434028ab3308bdf45dc0ae6de580b8c24340ab724639bdf45dc0b31078bbb9c243400bc33698bcf45dc0fa3207f7b9c2434076340ef5bbf45dc06bd44334bac24340f36cfbc3bbf45dc0d171daf8b8c24340ca350532bbf45dc09b16612fb9c24340b86eefbfbaf45dc03843bb54b6c243400d4ba885b7f45dc096e99788b7c24340c0208e1ab8f45dc0e28edc3fbbc2434001f9122ab8f45dc07cddd8a2bbc243408a4f4bbdb8f45dc06347e350bfc2434041c8c38cbaf45dc033ddeba4bec24340d00946cabbf45dc03958a42ebec24340ab8ceb84bcf45dc08a4457d8c2c2434046dbe7e7bcf45dc07d48ae51c5c2434010351b75bef45dc02a920abec4c24340",-119.82403978214286,39.52138322857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-23.19,18.25,-21.69,21.59,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-22.99,-10.68,-21.49,21.40,0.45,4.6)  # west court wing
    s.walls(5.73,18.05,-21.49,21.40,0.45,4.6)  # east court wing
    s.walls(-22.99,18.05,6.82,21.40,0.45,4.6)  # rear bar / north wing base
    s.roof_gable(-22.99,-10.68,-21.49,21.40,4.6,6.20,axis='v',over=0.35)
    s.roof_gable(5.73,18.05,-21.49,21.40,4.6,6.20,axis='v',over=0.35)
    s.walls(-5.09,0.15,3.39,10.91,0.45,7.00)  # two-story central tower
    s.walls(-5.09,0.15,10.91,21.40,0.45,4.60)  # one-story north wing behind tower
    s.roof_gable(-5.09,0.15,3.39,10.91,7.00,8.40,axis='v',over=0.3)
    s.roof_gable(-5.09,0.15,10.91,21.40,4.60,6.00,axis='v',over=0.3)  # north wing gable
    W((-22.99,-21.49),(18.05,-21.49),[0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88],1.31,1.61,3.85,'arch')  # front floor 1
    W((18.05,21.40),(-22.99,21.40),[0.12, 0.373, 0.627, 0.88],1.15,1.61,3.85,'arch')  # rear floor 1 (documented rhythm)
    W((18.05,-21.49),(18.05,21.40),[0.12, 0.373, 0.627, 0.88],1.09,1.61,3.85,'arch')  # side E floor 1
    W((-22.99,21.40),(-22.99,-21.49),[0.12, 0.373, 0.627, 0.88],1.09,1.61,3.85,'arch')  # side W floor 1
    W((-22.99,-21.49),(18.05,-21.49),[0.5],1.48,0.45,3.10,'door')  # main entrance front centre
    s.walls(-22.99,18.05,-21.71,-21.49,3.90,5.15,sides='S')  # front parapet
    s.box(-9.04,4.09,-21.76,-21.48,5.10,5.65,mat='trim')  # raised central parapet/scroll panel
    W((-22.99,-21.73),(18.05,-21.73),[0.5],0.95,4.35,5.10,'disc')  # circular parapet window
    s.band(-22.99,18.05,-21.49,21.40,4.18,4.52,mat='trim',off=0.07)  # cornice/frieze band
    s.brackets(((-22.99,-21.49),(18.05,-21.49)),4.55,n=22)  # eave brackets/dentils front
    # stage-5: arcade at base of U (court side), scroll parapets on court wings, belt course
    W((-9.00,6.78),(4.00,6.78),[0.18,0.50,0.82],2.40,0.45,3.90,'arch')  # arcade under tower
    s.box(-22.99,-10.68,-21.85,-21.35,4.60,5.90,mat='trim')  # west scroll parapet
    s.box(5.73,18.05,-21.85,-21.35,4.60,5.90,mat='trim')  # east scroll parapet
    s.band(-22.99,18.05,-21.49,21.40,1.05,1.35,mat='trim',off=0.06)  # belt course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m, total 8.4 m from Section 7 story count/dimensions + photo proportion; Overture height 5.911372184753418 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

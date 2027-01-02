#!/usr/bin/env python3
"""Hyde County Courthouse (78002558) — NPS Text description + Photos PDF west front. 1911 Neoclassical Revival, two story + high basement, light-gray Indiana limestone, sandstone basement, centre projects on each facade, west two unfluted Doric columns + two square supports + pediment, modillion cornice, attic, symmetrical flat-topped windows, central 2nd west Palladian, entry transom/pediment, copper art-glass dome not visible from street. Match: only candidate within 200 m, 4.2 m from NRHP point, assumptive. Stage-5: invented black cone removed for low copper-patina dome below pediment sightline, sandstone basement (roof-sandstone material), true three-part Palladian, single centre projection per N/S/E facade (pilasters removed), modillions. Held pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'c0bfc02a-f631-434b-ad70-000c6ff60596', 'version': 3, 'outline': [[-99.4392545, 44.5165857], [-99.4395231, 44.5165839], [-99.4395222, 44.5165165], [-99.4395446, 44.5165163], [-99.4395436, 44.5164423], [-99.4395168, 44.5164424], [-99.4395158, 44.5163662], [-99.4392517, 44.516368], [-99.4392545, 44.5165857]]},
]
import sys
from pathlib import Path
REF="78002558"; NAME="Hyde County Courthouse"
GERS="c0bfc02a-f631-434b-ad70-000c6ff60596"
ANG=0; EAVE=10.2; TOTAL=12.6
WALL=[0.82, 0.80, 0.74, 1]; ROOF=[0.62, 0.50, 0.36, 1]; ACCENT=[0.28, 0.38, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-99.4394590375, 44.5164776625)
WKB="01030000000100000009000000bc07e8be1cdc58c0678aef7a1f4246408a157f2521dc58c0f011d66b1f4246406cb7b82121dc58c015ac71361d4246408a88ac7f21dc58c0eb2cc4341d424640a1ca7a7b21dc58c0b16202c81a424640ba82120b21dc58c04622d9c81a424640d1c4e00621dc58c041e1a24918424640988d29b31cdc58c0b859bc5818424640bc07e8be1cdc58c0678aef7a1f424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
# roof material = sandstone (basement + low roof behind parapet); accent = copper patina/glass.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-5.0,-12.2),(16.4,-12.2),(16.4,11.85),(-5.0,11.85)],0,EAVE,mat="wall")
    s.box(-5.0,16.4,-12.2,11.85,EAVE,EAVE+0.55,"trim")  # cornice/attic band
    s.roof_hip(-3.5,14.9,-10.7,10.35,EAVE+0.55,12.0,4.5,over=0.2)  # low roof behind parapet
    s.prism([(-6.75,-3.9),(-5.0,-3.9),(-5.0,4.3),(-6.75,4.3)],0,9.4,mat="wall")  # west centre projection
    # single centre projection on each other facade (no repeated pilasters)
    s.box(4.7,6.7,-12.55,-12.2,0,EAVE,"wall")   # south
    s.box(4.7,6.7,11.85,12.2,0,EAVE,"wall")     # north
    s.box(16.4,16.75,-2.2,1.85,0,EAVE,"wall")   # east
    # west portico
    for v in (-2.6,2.9): s.column(-7.15,v,1.6,9.0,r=0.42,mat="trim")
    for v in (-4.15,4.55): s.box(-7.45,-6.85,v-0.35,v+0.35,1.6,9.0,"trim")
    s.box(-7.6,-4.9,-4.9,5.3,9.0,9.55,"trim")
    s.B.g.triangle("trim",[s.T(-7.6,-4.9)[0],9.55,-s.T(-7.6,-4.9)[1]],[s.T(-7.6,5.3)[0],9.55,-s.T(-7.6,5.3)[1]],[s.T(-7.6,0.2)[0],TOTAL,-s.T(-7.6,0.2)[1]])
    W=((-5.0,11.85),(-5.0,-12.2))
    for v in (-9.5,-6.5,7.0,10.0):
        t=(11.85-v)/24.05; s.win(W,t,1.25,2.6,5.2); s.win(W,t,1.25,6.2,8.9); s.win(W,t,1.1,0.45,1.7)
    # true three-part Palladian: arched centre + flat side lights
    C=((-6.75,4.3),(-6.75,-3.9))
    s.win(C,0.5,1.15,5.9,9.0,"arch")
    for v in (-1.05,1.45): s.win(C,(4.3-v)/8.2,0.65,6.0,8.55)
    s.win(C,0.5,1.7,0.2,3.4,"door")  # entry with transom
    s.box(-7.0,-6.7,-1.15,1.55,3.95,4.15,"trim")  # entry entablature
    s.B.g.triangle("trim",[s.T(-7.0,-1.15)[0],4.15,-s.T(-7.0,-1.15)[1]],[s.T(-7.0,1.55)[0],4.15,-s.T(-7.0,1.55)[1]],[s.T(-7.0,0.2)[0],4.65,-s.T(-7.0,0.2)[1]])
    for v in (-2.9,3.3): s.win(C,(4.3-v)/8.2,0.55,1.4,3.2)
    for seg,ts in ((((-5.0,-12.2),(16.4,-12.2)),(0.14,0.32,0.68,0.86)),
                   (((16.4,11.85),(-5.0,11.85)),(0.14,0.32,0.68,0.86)),
                   (((16.4,-12.2),(16.4,11.85)),(0.16,0.34,0.66,0.84))):
        for t in ts:
            s.win(seg,t,1.25,2.6,5.2); s.win(seg,t,1.25,6.2,8.9); s.win(seg,t,1.1,0.45,1.7)
    s.win(((4.7,-12.55),(6.7,-12.55)),0.5,1.1,6.2,8.9); s.win(((4.7,-12.55),(6.7,-12.55)),0.5,1.1,2.6,5.2)
    s.win(((6.7,12.2),(4.7,12.2)),0.5,1.1,6.2,8.9); s.win(((6.7,12.2),(4.7,12.2)),0.5,1.1,2.6,5.2)
    s.win(((16.75,-2.2),(16.75,1.85)),0.5,1.1,6.2,8.9); s.win(((16.75,-2.2),(16.75,1.85)),0.5,1.1,2.6,5.2)
    # sandstone high basement (not near-black)
    s.band(-5.0,16.4,-12.2,11.85,0,1.95,mat="roof",off=0.06)
    s.band(-6.75,-5.0,-3.9,4.3,0,1.95,mat="roof",off=0.06)
    s.band(-5.0,16.4,-12.2,11.85,5.55,5.85,mat="trim",off=0.07)
    s.band(-5.0,16.4,-12.2,11.85,9.75,10.2,mat="trim",off=0.09)  # cornice band
    # modillions under cornice, west + south + north
    v=-11.5
    while v<11.5: s.box(-5.28,-5.0,v,v+0.28,9.45,9.75,"trim"); v+=0.9
    u=-4.3
    while u<16.0:
        s.box(u,u+0.28,-12.48,-12.2,9.45,9.75,"trim"); s.box(u,u+0.28,11.85,12.13,9.45,9.75,"trim"); u+=0.9
    # low copper dome, below pediment (12.6) and set back: not street-visible, never black cone
    s.cyl(5.7,-0.2,2.2,10.6,11.05,mat="trim",seg=16)
    s.cone(5.7,-0.2,2.3,11.05,11.8,mat="accent",seg=16)
    s.steps(((-7.6,-3.9),(-7.6,4.3)),0.5,w=3.2,top=1.0,n=5)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: Limestone block (sandstone basement+2 stories, eave 10.2, pediment 12.6 m), west Doric portico, three-part Palladian, centre projection each facade, modillion cornice, low copper dome below pediment sightline. Held pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"assumptive","heldReason":"held pending independent re-judge after stage-5 fix; dome form behind pediment inferred low/not street-visible; bay counts from photo/text symmetry; rear entry not modelled."}))

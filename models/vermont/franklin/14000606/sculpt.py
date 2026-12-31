#!/usr/bin/env python3
"""U.S. Inspection Station--West Berkshire, Vermont (14000606), Berkshire, Franklin County, VT.
Evidence: West Berkshire twin of Richford: 1.5-story side-gabled brick Colonial Revival station, three-bay front, 4-bay aluminium-sided garage wings (Section 7).
Evidence: Flat porte-cochere, jack arch/marble keystone/plaque, shed dormers front/rear with 8/8 sash.
Evidence: Garage roll-up doors, rear concrete plinth/bumpout; Photos placeholder, Text photos include residence not station front.
Match: confident: point-in exact-name footprint. Chosen 4332bf57-3247-4203-b4b8-0f931fd6514d score 115.0 dist 0.0m.
Footprint problem: merged main/wings footprint; porte-cochere canopy outside footprint modelled lightly
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="14000606"; NAME='U.S. Inspection Station--West Berkshire, Vermont'; GERS="4332bf57-3247-4203-b4b8-0f931fd6514d"
ANG=88.7; EAVE=4.4; TOTAL=8.6
WALL=[0.52, 0.27, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-72.8257938125, 45.015371625)
FOOTPRINTS=[
 {'gersId': '4332bf57-3247-4203-b4b8-0f931fd6514d', 'version': 1, 'outline': [[-72.8257961, 45.0155539], [-72.8258894, 45.0155555], [-72.8259014, 45.0151853], [-72.8257975, 45.0151836], [-72.825793, 45.0153222], [-72.8256881, 45.0153205], [-72.8256847, 45.0154251], [-72.8258003, 45.0154269], [-72.8257961, 45.0155539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000085aae2d7d93452c0a2e991abfd8146403cc7365fdb3452c0efe2fdb8fd8146401fae8b91db3452c0a2708797f181464096e7c1ddd93452c0c0b74489f18146400211e2cad93452c08ef3ed13f6814640918ce612d83452c0ac3aab05f6814640afd3a304d83452c0ce041e73f9814640ba6180e9d93452c0457d3782f981464085aae2d7d93452c0a2e991abfd814640",-72.8257938125,45.015371625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def QUOINS(u,v,h1):
        h=0.35
        while h<h1:
            s.box(u-0.28,u+0.28,v-0.28,v+0.28,h,min(h+0.42,h1),mat="trim"); h+=0.84
    def ROLL(seg,ts,w=2.5,h1=3.25):
        for t in ts:
            P(seg,t,w+0.3,0.08,h1+0.18,mat="wall",off=0.08)
            P(seg,t,w,0.18,h1,mat="trim",off=0.11)
            for i in range(6):
                hh=0.55+i*0.46; P(seg,t,w*0.96,hh,hh+0.07,mat="roof",off=0.14)
    # stage-5: brick main vs aluminium wings, slope shed dormers, jack arch, roll-up doors
    s.walls(-5.5,6.1,-8.4,8.0,0,4.4,mat="wall"); s.roof_gable(-5.5,6.1,-8.4,8.0,4.4,7.6,axis="v")
    for a,b in [(-20.8,-5.5),(6.1,20.1)]:
        s.walls(a,b,-0.2,8.0,0,3.6,mat="trim"); s.roof_hip(a,b,-0.2,8.0,3.6,4.95,2.4)
    front=((-5.5,-8.4),(6.1,-8.4)); rear=((6.1,8.0),(-5.5,8.0))
    W(front,[0.18,0.82],1.7,0.9,3.7); W(rear,[0.18,0.5,0.82],1.35,1.0,3.7)
    W(((-5.5,8.0),(-5.5,-8.4)),[0.18,0.42,0.66,0.9],1.15,1.1,3.7)
    W(((6.1,-8.4),(6.1,8.0)),[0.18,0.42,0.66,0.9],1.15,1.1,3.7)
    s.win(front,0.5,1.35,0.2,3.0,"door"); P(front,0.5,1.95,3.12,3.48,mat="trim",off=0.12)
    P(front,0.5,0.3,3.0,3.62,mat="trim",off=0.15); P(front,0.5,1.1,3.85,4.25,mat="trim",off=0.1)  # keystone + plaque
    for u,v in [(-5.5,-8.4),(6.1,-8.4)]: QUOINS(u,v,4.4)
    for a,b in [(-20.8,-5.5),(6.1,20.1)]:
        ROLL(((a,-0.2),(b,-0.2)),[0.14,0.38,0.62,0.86])
        W(((b,8.0),(a,8.0)),[0.2,0.45,0.7,0.92],0.95,1.3,3.0)
    W(((-20.8,8.0),(-20.8,-0.2)),[0.5],1.0,1.3,3.0); W(((20.1,-0.2),(20.1,8.0)),[0.5],1.0,1.3,3.0)
    s.box(-5.7,6.3,-12.0,-8.3,3.62,3.92,mat="trim"); s.box(-5.7,6.3,-12.05,-11.75,3.45,3.95,mat="roof")
    for u in (-5.2,-2.6,0.3,3.2,5.8): s.box(u-0.15,u+0.15,-11.75,-11.45,0,3.62,mat="trim")
    # shed dormers on both roof slopes (8/8 sash), replacing the hollow lump
    for uf,sgn in [(5.35,-1),(-4.75,1)]:
        ub=uf+sgn*3.6
        s.walls(min(uf,ub),max(uf,ub),-5.6,5.6,4.35,6.15,mat="trim",sides="NS"+("E" if sgn<0 else "W"))
        s.roof_shed_u(min(uf,ub),max(uf,ub),-5.6,5.6,7.05 if sgn<0 else 6.15,6.15 if sgn<0 else 7.05)
        W(((uf,-5.6),(uf,5.6)),[0.16,0.38,0.62,0.84],1.15,4.65,5.95)
    s.chimney(0.3,5.8,6.9,8.6,w=0.85,mat="wall"); s.band(-5.5,6.1,-8.4,8.0,4.05,4.4,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.6m; Overture height 9.3m above ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Snyder, L. E., House (93000784), sully County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1911 brick American Foursquare, facade west on Sixth St, NE corner Sixth/Cedar: screened wraparound porch front+north, medium-pitch hipped roof, flared eaves with Craftsman brackets, arched Colonial Revival dormer west, north pedimented gable with bullseye window, 2-story octagonal bay south, rear balustrade, detached brick garage (contributing). MATCH: top candidate 0efa4f17 (32x8m strip, point-in) rejected as implausible house plan; candidate #1 d5973ebb (22x13.5m, 10.1m) chosen, read as house (west) + garage (east) merged. Identity unverified, held. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'd5973ebb-0a13-4769-8d44-fc1d48bea025', 'version': 2, 'outline': [[-100.0654976, 44.7052938], [-100.0657739, 44.7052919], [-100.0657722, 44.705172], [-100.065496, 44.7051739], [-100.0654976, 44.7052938]]},
]
import math, sys
from pathlib import Path
REF='93000784'; NAME='Snyder, L. E., House'
GERS='d5973ebb-0a13-4769-8d44-fc1d48bea025'
ANG=0; EAVE=6.6; TOTAL=9.4
WALL=[0.48, 0.3, 0.24, 1]; ROOF=[0.33, 0.3, 0.28, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE='brick'
ANCHOR=(-100.065634925, 44.7052329)
WKB='01030000000100000005000000db7dd81c310459c029893611475a46408b5bbba3350459c01d514601475a46401aff999c350459c007077b13435a464034812216310459c0133f6b23435a4640db7dd81c310459c029893611475a4640'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-3.0,0)
    # Stage 1 massing: house west portion, garage east (merged footprint)
    s.prism([(-8.6,-6.0),(2.6,-6.0),(2.6,6.0),(-8.6,6.0)],0,EAVE,mat="wall")          # house
    s.prism([(-10.7,-6.0),(-8.6,-6.0),(-8.6,6.0),(-10.7,6.0)],0,0.55,mat="trim")      # porch deck W
    s.prism([(-10.7,4.2),(0.5,4.2),(0.5,6.45),(-10.7,6.45)],0,0.55,mat="trim")        # porch deck N wrap
    s.roof_hip(-8.6,2.6,-6.0,6.0,6.05,6.85,inset=0.55,over=1.2)                       # flared eave skirt
    s.roof_hip(-8.6,2.6,-6.0,6.0,EAVE,9.25,inset=3.4,over=0.85)                       # medium-pitch hip
    s.roof_shed_u(-10.85,-8.5,-6.1,6.45,3.15,3.75,over=0.2)                           # porch roof W
    s.roof_shed_v(-10.7,0.5,4.1,6.55,3.75,3.15,over=0.2)                              # porch roof N
    s.prism([(5.2,-4.2),(10.6,-4.2),(10.6,3.2),(5.2,3.2)],0,3.4,mat="wall")            # detached garage E
    s.box(5.0,10.8,-4.4,3.4,3.4,3.65,"roof")                                          # garage flat roof
    # octagonal bay S, 2 story
    import math as _m
    bay=[(0.6+2.1*_m.cos(_m.radians(a)),-6.0+2.1*_m.sin(_m.radians(a))) for a in range(0,360,45)]
    s.prism(bay,0,EAVE,mat="wall"); s.pyramid(0.6,-6.0,2.25,2.25,EAVE,7.5,mat="roof")
    # Stage 2 openings/features
    W=((-8.6,6.0),(-8.6,-6.0)); N=((-8.6,6.0),(2.6,6.0)); S=((2.6,-6.0),(-8.6,-6.0)); E=((2.6,-6.0),(2.6,6.0))
    s.win(W,0.42,1.2,0.55,2.9,"door")
    for t in (0.16,0.68,0.88): s.win(W,t,1.15,1.0,2.95,"rect")
    for t in (0.2,0.45,0.7,0.9): s.win(W,t,0.9,4.0,5.9,"rect")                         # small 2nd windows W
    for t in (0.3,0.55,0.82):
        s.win(N,t,1.1,1.0,2.95,"rect"); s.win(N,t,1.0,4.0,5.9,"rect")
        s.win(S,t,1.1,1.0,2.95,"rect"); s.win(S,t,1.0,4.0,5.9,"rect")
    s.win(E,0.5,1.15,0.4,2.8,"door"); s.win(E,0.25,1.0,4.0,5.9,"rect"); s.win(E,0.75,1.0,4.0,5.9,"rect")
    s.win((( -1.5,-8.05),(2.7,-8.05)),0.5,1.7,1.0,2.95,"rect")                         # bay windows
    s.win(((-1.5,-8.05),(2.7,-8.05)),0.5,1.7,4.0,5.95,"rect")
    for z0,z1 in ((1.0,2.95),(4.0,5.95)):  # octagonal bay angled facets
        s.win(((2.1,-7.45),(2.7,-6.0)),0.5,0.7,z0,z1,"rect"); s.win(((-0.9,-6.0),(-1.5,-7.45)),0.5,0.7,z0,z1,"rect")
    # Arched Colonial Revival dormer, west: body + barrel arch roof + arch window.
    s.prism([(-9.15,-0.95),(-7.55,-0.95),(-7.55,0.95),(-9.15,0.95)],6.55,8.05,mat="wall")
    for i in range(10):
        a0=math.pi*i/10; a1=math.pi*(i+1)/10
        def dp(a,x): return P(s.T(x,0.98*math.cos(a)),8.05+0.98*math.sin(a))
        s.B.g.quad("roof",dp(a0,-9.3),dp(a1,-9.3),dp(a1,-7.45),dp(a0,-7.45))
    s.win(((-9.15,0.95),(-9.15,-0.95)),0.5,1.15,6.8,8.6,"arch")
    s.prism([(-4.5,5.55),(-0.7,5.55),(-0.7,6.55),(-4.5,6.55)],5.9,6.95,mat="wall")    # N pediment projection
    s.B.g.triangle("wall",P(s.T(-4.5,6.55),6.95),P(s.T(-0.7,6.55),6.95),P(s.T(-2.6,6.55),8.25))  # pediment face
    s.roof_gable(-4.6,-0.6,5.2,6.55,6.95,8.3,axis="v",over=0.3)                       # N pedimented gable roof
    s.win(((-0.7,6.58),(-4.5,6.58)),0.5,0.9,6.95,7.85,"disc")                         # bullseye, recessed in gable
    for v in (-5.8,-3.6,-1.4,0.8,3.0,5.2): s.column(-10.5,v,0.55,3.15,r=0.1,mat="trim")
    for u in (-8.0,-5.5,-3.0,-0.5): s.column(u,6.25,0.55,3.15,r=0.1,mat="trim")
    s.win(((5.2,3.2),(5.2,-4.2)),0.5,2.6,0.25,2.7,"door")                             # garage entry W
    for t in (0.25,0.75): s.win(((10.6,-4.2),(5.2,-4.2)),t,0.95,1.2,2.6,"rect")
    s.chimney(-1.0,2.8,8.2,10.0,w=0.75,mat="wall")
    # Stage 3 refinement: foundation, porch screens/rail, brackets, trellis, balustrade
    s.band(-8.6,2.6,-6.0,6.0,0,0.85,mat="trim",off=0.05)
    s.rail(((-10.6,-6.0),(-10.6,6.4)),0.55,1.45,n=18); s.rail(((-10.6,6.4),(0.4,6.4)),0.55,1.45,n=16)
    s.brackets(((-8.6,-6.0),(-8.6,6.0)),6.05,n=12); s.brackets(((-8.6,6.0),(2.6,6.0)),6.05,n=12)
    s.brackets(((2.6,-6.0),(-8.6,-6.0)),6.05,n=12); s.brackets(((2.6,6.0),(2.6,-6.0)),6.05,n=12)  # soffited brackets under flare
    # Screened wraparound porch: dark screen panels front + north, entry gap.
    s.seg((-10.55,-5.9),(-10.55,0.05),1.5,3.08,"accent",0.02)
    s.seg((-10.55,1.95),(-10.55,6.35),1.5,3.08,"accent",0.02)
    s.seg((-10.55,6.35),(0.35,6.35),1.5,3.08,"accent",0.02)
    for v in (-5.9,-3.6,-1.3,1.95,4.2,6.35): s.box(-10.62,-10.48,v-0.06,v+0.06,0.55,3.12,"trim")  # screen frames
    for u in (-8.0,-5.5,-3.0,-0.5,0.35): s.box(u-0.06,u+0.06,6.28,6.42,0.55,3.12,"trim")
    for v0,v1 in ((-3.6,-1.9),(0.9,2.6)):  # white trellis either side of garage entrance
        s.box(5.02,5.14,v0,v1,0.3,3.0,"trim")
        for vv in [v0+0.28*i for i in range(6)]: s.box(4.98,5.1,vv,vv+0.07,0.35,2.95,"accent")
    s.box(2.6,4.4,-2.2,1.4,3.35,3.55,"trim"); s.rail(((4.4,-2.2),(4.4,1.4)),3.55,4.45,n=7)  # rear balustrade
    s.steps(((-10.7,6.0),(-10.7,-6.0)),0.58,w=2.0,top=0.55,n=4)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: west dormer arched (barrel roof + arch window), north pedimented gable projected with bullseye, flared eaves + soffited brackets, screened wraparound porch front+north, octagonal south bay kept, trellis at garage; merged house+garage footprint identity still unverified, quality pending re-judge',"footprintProblem":'merged'}))

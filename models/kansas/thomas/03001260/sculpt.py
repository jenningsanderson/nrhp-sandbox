#!/usr/bin/env python3
"""Colby Community High School (03001260), 750 W. Third St., Colby. Evidence: NPS Section 7 + Photos viewed. c.1935 two-story brick Mediterranean Revival, French tile roof, auditorium west with gabled parapet, 9 narrow arched windows, 3-door arcaded entrance; classroom block ribbons of 6/6; tower with arched pair, clock, 3 arched windows, plaque, pyramidal cap+finial; east gable-front+wing 6 windows/level; gym south-east with piers/paired 9-pane; non-contributing 1960/1968/1994 additions. MATCH: fc01d13f score90 point-in-footprint area7233m2 MERGED campus footprint - historic core modelled in north strip, additions as quiet masses, footprintProblem merged flagged. Anchor=vertex-mean. u=east v=north. No generator."""
import math, sys
from pathlib import Path
REF="03001260"; NAME="Colby Community High School"; GERS="fc01d13f-8969-4519-8151-cee0bab066cf"
ANG=0.0; EAVE=8.4; TOTAL=17.2; W=156.1; D=77.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.48, 0.26, 0.2, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-101.05367532,39.39563034)
FOOTPRINTS=[{'gersId': 'fc01d13f-8969-4519-8151-cee0bab066cf', 'version': 5, 'outline': [[-101.0527456, 39.3956628], [-101.0527469, 39.395831], [-101.0528034, 39.3958307], [-101.0528036, 39.3958529], [-101.0528883, 39.3958525], [-101.0528881, 39.3958321], [-101.0529705, 39.3958316], [-101.0529697, 39.395751], [-101.0530361, 39.3957506], [-101.0530368, 39.3958246], [-101.0531739, 39.3958238], [-101.0531741, 39.3958454], [-101.0532684, 39.3958449], [-101.0532683, 39.3958301], [-101.0533634, 39.3958296], [-101.0533633, 39.3958142], [-101.0536868, 39.395813], [-101.0536868, 39.3958215], [-101.0537433, 39.3958213], [-101.0537437, 39.3959256], [-101.0538293, 39.3959255], [-101.0539202, 39.3959253], [-101.0539194, 39.3956965], [-101.0539554, 39.3956964], [-101.0539552, 39.3955974], [-101.05384, 39.3955976], [-101.05384, 39.3955793], [-101.0541792, 39.395579], [-101.0541793, 39.3956747], [-101.0540676, 39.3956748], [-101.054068, 39.3959064], [-101.0541123, 39.3959064], [-101.0541468, 39.3959063], [-101.0541467, 39.3958411], [-101.0543382, 39.3958409], [-101.0543383, 39.3958553], [-101.0543383, 39.3958719], [-101.0544284, 39.3958718], [-101.0544284, 39.3958588], [-101.0544283, 39.3958416], [-101.0545603, 39.3958414], [-101.0545595, 39.3953498], [-101.0545366, 39.3953499], [-101.0545365, 39.3952856], [-101.0542977, 39.3952859], [-101.0542976, 39.3952229], [-101.0540552, 39.3952233], [-101.0540556, 39.3953867], [-101.0539705, 39.3953868], [-101.0539637, 39.3953813], [-101.0539449, 39.3953815], [-101.0539116, 39.395387], [-101.0538804, 39.3953823], [-101.05384, 39.3953896], [-101.0538056, 39.3953895], [-101.0538056, 39.3953951], [-101.0537811, 39.395395], [-101.053782, 39.3952551], [-101.0534174, 39.3952536], [-101.0534169, 39.3953292], [-101.0534598, 39.3953293], [-101.0534587, 39.3955638], [-101.0536407, 39.3955642], [-101.0536406, 39.3955975], [-101.0537068, 39.3955976], [-101.0537068, 39.395652], [-101.0533542, 39.3956521], [-101.0533541, 39.3954735], [-101.0532869, 39.3954735], [-101.0532865, 39.3953508], [-101.0530877, 39.3953511], [-101.0530881, 39.3954753], [-101.0530427, 39.3954754], [-101.0530439, 39.3956901], [-101.0529641, 39.3956904], [-101.0529639, 39.3956618], [-101.0527456, 39.3956628]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000004d00000081c0142f604359c0341f2114a5b24340c99d8834604359c01adf1797aab2434087078321614359c05ba09394aab243401cc75922614359c06dc3cd4eabb24340d4b59b85624359c019c5724babb243403ff6c484624359c07f1a52a0aab24340c74961de634359c0975c209caab24340744b06db634359c0fd2d01f8a7b2434079c086f1644359c0aa2fa6f4a7b24340025f76f4644359c0e4f96761aab243400d608033674359c03efdb15aaab24340a21f5734674359c0d2a2e30fabb2434041fadcbf684359c0eae4b10babb24340779a71bf684359c0de228b8faab243406a73524e6a4359c0f664598baab24340a013e74d6a4359c06d252a0aaab24340858ec29a6f4359c0732a1900aab24340858ec29a6f4359c0dec66647aab2434043f8bc87704359c0b547b945aab243406d776a89704359c018d3a7b0adb2434043c472f0714359c08313d1afadb2434000e6b56d734359c05a9423aeadb24340ade75a6a734359c02252d32ea6b24340549c5901744359c08d92fc2da6b24340bfdc8200744359c0fab083efa2b24340ddcd531d724359c0243031f1a2b24340ddcd531d724359c0bf3cae57a2b24340e60709ac774359c000fe2955a2b24340b16774ac774359c0642df477a5b243407c71f3d7754359c0f9ecca78a5b24340a6f0a0d9754359c07823980fadb24340edb36f93764359c07823980fadb24340b7cb2324774359c0e363c10eadb24340ed6bb823774359c0d274d1ebaab243401bfbed467a4359c0a9f523eaaab24340e55a59477a4359c061b9ef62abb24340e55a59477a4359c0e4f32feeabb24340507e41c17b4359c04f3459edabb24340507e41c17b4359c0baea4b80abb24340851ed6c07b4359c0ba3203f0aab243403d0a7cea7d4359c091b355eeaab24340e90b21e77d4359c075bd7ed29ab24340d85b14877d4359c00a7d55d39ab243400dfca8867d4359c0354af2b798b24340e06f0f9d794359c0f38876ba98b243401510a49c794359c0ad10fba996b24340700bf1a3754359c0000f56ad96b243409a8a9ea5754359c0fee208089cb24340b91caf40744359c092a2df089cb24340f4aa2924744359c09879bcda9bb243404e524fd5734359c0c2f869dc9bb2434001b8a349734359c0bc218d0a9cb243404ef9c6c6724359c069f51fe39bb24340ddcd531d724359c0da965c209cb24340de150b8d714359c045d7851f9cb24340de150b8d714359c0d4bf7f4e9cb2434025694826714359c03f00a94d9cb2434043c70e2a714359c0e20918b897b243406482d0306b4359c029d082ab97b2434070a3b72e6b4359c0b193b0259ab24340a529a7e26b4359c0465387269ab24340f20b0ade6b4359c0a13da8d5a1b24340030f67d96e4359c0f53b03d9a1b2434038affbd86e4359c08f705af0a2b24340a964a5ee6f4359c0243031f1a2b24340a964a5ee6f4359c06a4c88b9a4b24340ac06bc276a4359c0ff0b5fbaa4b24340e2a650276a4359c0a3772ae09eb243408933750d694359c0a3772ae09eb243405fb4c70b694359c04639e2da9ab2434079d4f3c9654359c0047866dd9ab24340a253a1cb654359c01af043ef9eb24340a972350d654359c0afaf1af09eb2434026f03d12654359c0ed6c23f9a5b243402c5789c3634359c0ababa7fba5b243409797b2c2634359c064a3bd0ba5b2434081c0142f604359c0341f2114a5b24340",-101.05367532,39.39563034)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing. u=east, v=north, north facade at v~20-33. Merged footprint:
    # historic core auditorium/classroom/tower/east wing + quiet addition masses.
    s.walls(-76.1,-40.0,-31.0,23.3,0,7.0)       # 1960 middle-school/industrial merged west mass
    s.walls(-53.5,-32.7,-45.0,-31.0,0,5.5)      # south-west addition mass
    s.walls(-32.7,-9.2,-41.6,-5.7,0,6.0)        # south-central merged mass
    s.box(-76.1,-40.0,-31.0,23.3,7.0,7.35,mat='roof')
    s.box(-53.5,-32.7,-45.0,-31.0,5.5,5.85,mat='roof')
    s.box(-32.7,-9.2,-41.6,-5.7,6.0,6.35,mat='roof')
    s.walls(-21.0,-5.9,7.3,32.6,0,9.0)          # auditorium (projects north)
    s.roof_gable(-21.0,-5.9,7.3,32.6,9.0,12.4,axis='v',over=0.3)
    s.walls(-5.9,35.0,2.4,22.0,0,8.4)           # classroom block
    s.roof_gable(-5.9,35.0,2.4,22.0,8.4,11.0,axis='u',over=0.3)
    s.walls(35.0,43.1,13.0,23.8,0,15.2)         # tower (front portion)
    s.pyramid(39.05,18.4,4.4,5.7,15.2,17.2,mat='roof')
    s.walls(43.1,60.7,6.6,22.2,0,8.4)           # east gable-front + wing
    s.roof_gable(43.1,60.7,6.6,22.2,8.4,11.0,axis='u',over=0.3)
    s.walls(60.7,80.0,3.6,22.2,0,8.0)           # 1994 east addition
    s.roof_gable(60.7,80.0,3.6,22.2,8.0,10.2,axis='u',over=0.3)
    s.walls(27.6,54.3,-30.9,2.4,0,9.2)          # gymnasium south of east end
    s.roof_hip(27.6,54.3,-30.9,2.4,9.2,11.2,6.0,over=0.3)
    # Stage 2: openings - auditorium arcade + 9 arched windows, classroom ribbons,
    # tower arched pair/clock/3 windows/door, east wing 6+6, gym paired windows.
    A=((-21.0,32.6),(-5.9,32.6))
    for i in range(9):
        s.win(A,0.14+0.09*i,0.85,6.6,8.7,'arch')
    for t in (0.32,0.5,0.68):
        s.win(A,t,1.7,0.2,3.6,'door')
    C=((-5.9,22.0),(35.0,22.0))
    for i in range(10):
        t=0.06+0.095*i; s.win(C,t,1.5,5.2,7.8); s.win(C,t,1.5,1.6,4.2)
    for i in range(4):  # one-story shed section arched windows near tower
        s.win(((18.0,22.15),(33.0,22.15)),0.15+0.23*i,1.3,1.2,3.4,'arch')
    Tw=((35.0,23.8),(43.1,23.8))
    s.win(Tw,0.38,1.15,11.6,14.6,'arch'); s.win(Tw,0.62,1.15,11.6,14.6,'arch')
    s.win(Tw,0.5,2.4,9.7,11.3)                  # clock face panel
    for t in (0.32,0.5,0.68):
        s.win(Tw,t,0.85,7.3,8.9,'arch')
    s.win(Tw,0.5,2.0,0.2,3.8,'door')
    Ew=((43.1,22.2),(60.7,22.2))
    for i in range(6):
        t=0.1+0.16*i; s.win(Ew,t,1.4,5.2,7.8); s.win(Ew,t,1.4,1.6,4.2)
    Ad=((60.7,22.2),(80.0,22.2))
    for t in (0.18,0.82):
        s.win(Ad,t,1.3,5.0,7.4); s.win(Ad,t,1.3,1.6,4.0)
    for t in (0.38,0.5,0.62):
        s.win(Ad,t,1.1,1.6,3.8)
    G=((54.3,-30.9),(54.3,2.4))
    for i in range(4):
        t=0.16+0.22*i; s.win(G,t,1.6,5.4,8.2); s.win(G,t,1.6,1.6,4.4)
    Wm=((-76.1,23.3),(-40.0,23.3))
    for i in range(8):
        s.win(Wm,0.07+0.12*i,1.8,4.4,6.4)
    # Stage 3: stone bands, buttresses/piers, pilasters, steps, chimneys.
    s.band(-21.0,-5.9,7.3,32.6,8.55,8.85,mat='trim',off=0.08)
    s.band(-5.9,35.0,2.4,22.0,4.55,4.8,mat='trim',off=0.07)
    s.band(43.1,60.7,6.6,22.2,4.55,4.8,mat='trim',off=0.07)
    s.band(35.0,43.1,13.0,23.8,4.55,4.85,mat='trim',off=0.09)
    for u in (-20.4,-6.5):  # auditorium squared buttresses
        s.box(u-0.7,u+0.7,32.2,33.1,0,9.0,mat='wall')
    for u in (35.4,42.7):   # tower corner pilasters
        s.box(u-0.55,u+0.55,23.4,24.15,0,15.2,mat='wall')
    for v in (-24.0,-14.0,-4.0):  # gym east piers
        s.box(53.9,54.8,v-0.6,v+0.6,0,9.2,mat='wall')
    s.box(36.2,41.9,23.8,24.05,6.35,7.05,mat='trim')  # tower name plaque (lettering not modelled)
    s.column(39.05,18.4,17.0,18.1,0.09,mat='trim')    # tower finial
    s.steps(A,0.5,w=7.0,top=0.4,n=2)
    s.steps(Tw,0.5,w=3.2,top=0.4,n=2)
    s.chimney(10.0,12.0,10.2,12.0,0.9); s.chimney(52.0,14.0,10.2,12.0,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m two-story, tower total 17.2m from photo proportion; Overture height 7.45m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

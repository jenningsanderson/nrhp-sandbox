#!/usr/bin/env python3
"""Victor Railroad Depot (95000508), 70 Depot St., Victor.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1913 frame combination depot expanded south 1928, rectangular 150x26 ft, north/south axis, east facade Depot St west facade tracks, six bays long one wide (freight north three, baggage/ticket fourth, waiting fifth, dressing sixth), two-story original with crew quarters upper, drop siding upper two-thirds first story and second story, vertical beaded siding bottom third, first-story hipped roof flared eaves boxed cornice wide 5ft overhang, second-story pyramidal hipped roof flared eaves, two interior brick chimneys corbeled caps, asphalt shingles, grouped 12/1 sash and 12-light casements. Photos east facade viewed.
MATCH: Nearest footprint 10.5 m, 495.5 m2, 41.7x10.4 m rotated; length/width vs stated 45.7x7.9 m depot (merged platform/width), assumptive nearest<=25 m on Depot St flagged. Depot modelled 8 m wide inset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.1m at -29deg, v depth 46.5m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: roof lightened, bottom-third band changed from dark accent to siding colour with vertical battens (vertical beaded siding), boxed cornice raised clear of door heads, freight/baggage doors enlarged with sliding rails, platform lightened. Stage-5 fix (HELD round): crew block shortened to original north portion with pyramidal flared-eave hip; 5 ft flared eaves + boxed cornices both roofs; openings moved onto u=+-4 wall planes; east freight/baggage doors added; siding split band. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="95000508"; NAME="Victor Railroad Depot"; GERS="b20df829-7ff8-4b1c-be9c-572e1ab5e5bc"
ANG=-29; EAVE=3.7; TOTAL=8.7; W=13.10; D=46.46
U0=-6.69; U1=6.41; V0=-23.28; V1=23.17
WALL=[0.78, 0.7, 0.55, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-111.113241725,43.603738050)
FOOTPRINTS=[
 {'gersId': 'b20df829-7ff8-4b1c-be9c-572e1ab5e5bc', 'version': 2, 'outline': [[-111.1131787, 43.6039458], [-111.113425, 43.6035713], [-111.1133071, 43.6035324], [-111.1130561, 43.6039027], [-111.1131787, 43.6039458]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a5c6df513ec75bc03dc791184ecd45402063ee5a42c75bc0f02609d341cd4540e5396c6c40c75bc0c709b88c40cd45404007a74f3cc75bc0a93b05af4ccd4540a5c6df513ec75bc03dc791184ecd4540",-111.113241725,43.603738050)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    v0,v1=V0+0.8,V1-0.8  # 150 ft length; walls u=+-4.0 = 26 ft width, inset in wider merged footprint
    pwalls(-4.0,4.0,v0,v1,0,EAVE)
    # first-storey hipped roof with flared eaves: wide 5 ft (1.5 m) overhang skirt + boxed cornice
    s.band(-4.0,4.0,v0,v1,3.4,3.66,mat='trim',off=0.14)  # boxed cornice, clear of door heads
    s.roof_hip(-4.0,4.0,v0,v1,3.42,4.0,3.1,over=1.5)  # flared eave skirt
    s.roof_hip(-4.0,4.0,v0,v1,EAVE,5.15,3.4,over=1.15)  # main first-storey hip
    # crew-quarters upper block shortened to the original north portion, pyramidal hip with flared eaves
    pwalls(-3.6,3.6,7.5,21.0,EAVE,6.85)
    s.band(-3.6,3.6,7.5,21.0,6.5,6.85,mat='trim',off=0.13)  # boxed cornice, upper
    s.roof_hip(-3.6,3.6,7.5,21.0,6.55,7.1,3.4,over=1.3)  # flared eave skirt, upper
    s.roof_hip(-3.6,3.6,7.5,21.0,6.85,TOTAL,3.4,over=0.9)  # pyramidal hip
    # siding split: vertical beaded bottom third, drop siding above
    s.band(-4.0,4.0,v0,v1,0,1.18,mat='wall',off=0.05)  # vertical beaded siding, siding colour (not dark)
    for v in range(-21,22,2):  # vertical battens on east/west bottom third
        s.box(4.0,4.1,v-0.05,v+0.05,0,1.18,mat='accent'); s.box(-4.1,-4.0,v-0.05,v+0.05,0,1.18,mat='accent')
    s.band(-4.0,4.0,v0,v1,1.18,1.34,mat='trim',off=0.09)  # siding split rail
    E=((4.0,v0),(4.0,v1)); W=((-4.0,v1),(-4.0,v0))  # east Depot St / west track facades, on wall planes
    def t_of(v): return (v-v0)/(v1-v0)
    # east facade: freight doors in north bays, baggage door, passenger doors/windows south, regular rhythm
    for v in (17.5,11.0):
        s.win(E,t_of(v),3.0,0.15,3.35,'door')  # sliding freight doors, east, enlarged
        s.box(4.02,4.14,v-1.9,v+1.9,3.3,3.44,mat='accent')  # sliding-door rail
    s.win(E,t_of(14.2),1.15,1.35,3.15)  # twelve-light casement between freight doors
    s.win(E,t_of(4.5),1.85,0.15,3.1,'door')  # baggage-room door, east, enlarged
    s.win(E,t_of(7.6),1.15,1.35,3.15)
    for v in (-2.5,-9.5): s.win(E,t_of(v),1.4,0.25,2.95,'door')  # passenger doors
    for v in (-5.8,-12.8,-16.5,-19.5): s.win(E,t_of(v),1.35,1.35,3.15)
    # west facade: grouped sash, sliding freight door second bay, small baggage freight door
    for v in (19.0,15.8,8.6,5.4,-5.8,-12.8): s.win(W,1-t_of(v),1.7,1.35,3.15)
    s.win(W,1-t_of(12.2),2.9,0.15,3.35,'door')  # sliding freight door, track side, enlarged
    s.box(-4.14,-4.02,10.3,14.1,3.3,3.44,mat='accent')  # sliding rail, west
    s.win(W,1-t_of(1.2),1.7,0.15,3.0,'door')  # baggage freight door, enlarged
    for v in (-2.5,-9.5): s.win(W,1-t_of(v),1.4,0.25,2.95,'door')
    s.win((( -4.0,v0),(4.0,v0)),0.32,1.2,1.5,3.0); s.win(((-4.0,v0),(4.0,v0)),0.68,1.2,1.5,3.0)  # south hopper pairs
    s.win(((4.0,v1),(-4.0,v1)),0.5,2.9,0.15,3.35,'door')  # north sliding freight door, sealed, enlarged
    # upper fenestration per text: two pairs east; single centred between two pairs west
    for v in (10.2,12.4,16.2,18.4): s.win(((3.6,7.5),(3.6,21.0)),(v-7.5)/13.5,1.15,4.55,6.35)
    for v in (9.8,12.0,14.25,16.5,18.7): s.win(((-3.6,21.0),(-3.6,7.5)),(21.0-v)/13.5,1.15,4.55,6.35)
    s.box(4.0,5.7,v0+1.0,v1-1.0,0,0.42,mat='trim')  # east freight dock/platform, lightened
    s.rail(((5.55,7.0),(5.55,v1-1.2)),0.42,1.25,n=14)  # dock railing, north section
    s.chimney(0,9.8,TOTAL-1.3,TOTAL+0.45,0.55); s.chimney(0,18.7,TOTAL-1.3,TOTAL+0.45,0.55)  # brick chimneys, corbeled caps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 8.7m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

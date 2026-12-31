#!/usr/bin/env python3
"""US Post Office--Torrington Main, 2145 Main St, Torrington (87000783).
Evidence: nomination Section 7 + Photos (May 1984, front view east, south
side view). One-story buff brick on raised basement, attic story behind
parapet; 5-bay symmetrical front (west), centered entry up granite steps
flanked by square sandstone buttresses, cut/polished green-marble
architrave with fluted pilasters/entablature/stepped frontispiece, double
glass doors + transom, 2 flat-arched steel-sash window bays each side,
terra-cotta bas-relief frieze ('United States Post Office'), eagle panel
above entry extending above parapet, palmette panels in parapet over bays,
green-marble panels above windows, sandstone coping; red flat-tile hipped
roof with flat-roofed dormers aligned over bays (5 front, 5 south, 3
north); side facades similar bays; 1966/67 rear (east) addition detailed to
match, southward-projecting loading wing/platform. Match: top candidate
3dd47ebe point-in-footprint, Overture name 'United States Post Office',
L-plan 23.7x20.8 m - accepted; modelled as main block + SE loading wing
following outline. Local u east (front at -u), v north. Origin = footprint
vertex-mean. No arguments; writes candidate.gltf beside itself."""
FOOTPRINTS=[
 {'gersId': '3dd47ebe-994c-4e88-85c3-0a1c38531636', 'version': 1, 'outline': [[-104.1838542, 42.0659117], [-104.1841374, 42.0659086], [-104.1841345, 42.0657576], [-104.1839621, 42.0657595], [-104.1839614, 42.0657237], [-104.1838506, 42.0657249], [-104.1838542, 42.0659117]]},
]
import math, sys
from pathlib import Path
REF="87000783"; NAME="US Post Office--Torrington Main"
GERS="3dd47ebe-994c-4e88-85c3-0a1c38531636"
ANG=0.0; EAVE=5.9; TOTAL=7.3
WALL=[0.72,0.62,0.50,1]; ROOF=[0.50,0.30,0.24,1]  # muted buff / tile  # buff brick / red clay tile
ACCENT=[0.16,0.28,0.24,1]; TEXTURE="brick"        # green marble / dark sash
ANCHOR=(-104.18398336666667,42.06579766666667)
WKB="01030000000100000007000000dd0e6844c40b5ac03ef669cb6f0845401cbe3be8c80b5ac038c368b16f0845402ee411dcc80b5ac052bbbabe6a08454006cdf808c60b5ac05ef3aace6a0845407d2e0906c60b5ac03b095ba26908454066964e35c40b5ac035046cac69084540dd0e6844c40b5ac03ef669cb6f084540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# main block (front west u=-12.6) + SE loading wing, from outline local coords
U0,U1,V0,V1=-12.6,10.8,-4.3,12.5
WU0,WV0=1.8,-8.1
FC=4.1  # front centre v

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: raised basement + main block to parapet, red-tile
    # hipped attic roof behind parapet, lower SE loading wing, chimney.
    s.walls(U0,U1,V0,V1,0,1.0)
    s.walls(U0,U1,V0,V1,1.0,EAVE)
    s.walls(WU0,7.5,WV0,V0,0,3.4)                     # loading wing ~10 ft full-story projection
    s.box(WU0-0.1,7.6,WV0-0.1,V0+0.1,3.4,3.58,"roof")
    s.walls(7.5,U1,WV0,V0,0,1.1)                      # stepping down to platform
    s.box(7.4,U1+0.1,WV0-0.1,V0+0.1,1.1,1.28,"trim")  # platform roof/deck
    for a,b,c,d in ((U0-0.15,U1+0.15,V1-0.1,V1+0.2),(U0-0.15,U1+0.15,V0-0.2,V0+0.1),
                    (U0-0.2,U0+0.1,V0,V1),(U1-0.1,U1+0.2,V0,V1)):
        s.box(a,b,c,d,EAVE,EAVE+0.35,"wall")           # parapet perimeter
    s.roof_hip(U0+1.5,U1-1.5,V0+1.5,V1-1.5,EAVE+0.15,TOTAL,inset=5.5,over=0.15)
    s.chimney(3.0,FC,6.6,7.9,w=0.75,mat="wall")
    # Openings/features: 5-bay west front, side bays, dormers,
    # marble entry architrave, steps+buttresses, loading doors.
    bays=[FC-5.6,FC-2.8,FC,FC+2.8,FC+5.6]
    s.win(((U0,FC+1.6),(U0,FC-1.6)),0.5,1.9,1.0,4.15,"door")   # entry + transom zone
    for v in (bays[0],bays[1],bays[3],bays[4]):
        s.win(((U0,v+1.3),(U0,v-1.3)),0.5,1.55,1.75,4.55,"rect")
    for v in (FC-1.75,FC+1.75):  # sandstone buttresses flanking steps
        s.box(U0-1.15,U0+0.05,v-0.42,v+0.42,0,1.85,"trim")
    s.steps(((U0,FC+1.6),(U0,FC-1.6)),0.5,w=2.7,top=1.0,n=5)
    # green-marble architrave: pilasters + entablature + stepped frontispiece
    for v in (FC-1.35,FC+1.35):
        s.box(U0-0.34,U0,v-0.3,v+0.3,1.0,4.75,"accent")
    s.box(U0-0.38,U0,FC-1.85,FC+1.85,4.75,5.2,"accent")
    s.box(U0-0.3,U0,FC-1.15,FC+1.15,5.2,5.62,"accent")
    s.win(((U0-0.31,FC+0.55),(U0-0.31,FC-0.55)),0.5,0.72,5.02,5.74,"disc")  # rosette
    # south facade bays (v=V0) + north facade bays (v=V1)
    south_bays=[-9.5,-5.0,-0.5,4.0,8.5]               # five documented south bays
    north_bays=[-9.5,-5.0,-0.5,4.0]                   # four north + one shortened
    for u in south_bays:
        s.win(((u-1.3,V0),(u+1.3,V0)),0.5,1.55,1.75,4.55,"rect")
    for u in north_bays:
        s.win(((u+1.3,V1),(u-1.3,V1)),0.5,1.55,1.75,4.55,"rect")
    s.win(((9.8,V1),(7.2,V1)),0.5,1.55,2.7,4.55,"rect")  # shortened north bay
    # rear (east) 5 bays
    for v in bays:
        s.win(((U1,v-1.3),(U1,v+1.3)),0.5,1.55,1.75,4.55,"rect")
    # basement windows front/south
    for v in (bays[0],bays[1],bays[3],bays[4]):
        s.win(((U0,v+1.0),(U0,v-1.0)),0.5,1.0,0.22,0.85,"rect")
    # loading wing doors south + east overhead door
    for u in (3.6,6.2):
        s.win(((u-1.2,WV0),(u+1.2,WV0)),0.5,1.7,0.15,2.9,"door")
    s.win(((7.5,WV0+0.4),(7.5,V0-0.4)),0.5,2.4,1.28,3.2,"door")  # onto platform
    # Low FLAT-roofed dormers aligned over bays (Section 7): 5 west, 5 south,
    # 3 north. Recessive behind parapet, not gabled (stage-5 fix).
    def flat_dormer(cu,cv,face):
        if face=="W":   u0,u1,v0,v1=U0+1.15,U0+2.75,cv-0.55,cv+0.55; seg=((u0,v1),(u0,v0))
        elif face=="S": u0,u1,v0,v1=cu-0.55,cu+0.55,V0+1.15,V0+2.75; seg=((u0,v0),(u1,v0))
        else:           u0,u1,v0,v1=cu-0.55,cu+0.55,V1-2.75,V1-1.15; seg=((u1,v1),(u0,v1))
        s.walls(u0,u1,v0,v1,6.0,6.9)
        s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,6.9,7.03,"roof")  # flat cap
        s.win(seg,0.5,0.7,6.2,6.78,"rect")
    for v in bays: flat_dormer(0,v,"W")
    for u in south_bays: flat_dormer(u,0,"S")
    for u in (-6.0,0.0,6.0): flat_dormer(u,0,"N")
    # Materials/refinement: terra-cotta frieze band, belt course,
    # water table, sandstone coping, eagle panel, palmette parapet panels,
    # green-marble panels above front windows.
    s.band(U0,U1,V0,V1,5.25,5.9,mat="trim",off=0.10)       # terra-cotta frieze
    s.band(U0,U1,V0,V1,4.55,4.78,mat="trim",off=0.07)      # belt course over bays
    s.band(U0,U1,V0,V1,0.92,1.14,mat="trim",off=0.08)      # water table
    s.band(U0,U1,V0,V1,0,0.4,mat="trim",off=0.05)          # sandstone basement
    s.band(U0,U1,V0,V1,EAVE+0.22,EAVE+0.38,mat="trim",off=0.16)  # coping
    # eagle panel above entry, extending above parapet
    s.box(U0-0.22,U0+0.05,FC-1.25,FC+1.25,5.55,6.75,"trim")
    s.box(U0-0.34,U0-0.2,FC-0.95,FC+0.95,6.05,6.45,"accent")  # eagle relief hint
    for v in (bays[0],bays[1],bays[3],bays[4]):
        s.box(U0-0.16,U0+0.04,v-0.8,v+0.8,5.95,6.45,"trim")    # palmette panels
        s.box(U0-0.12,U0+0.02,v-0.85,v+0.85,4.82,5.22,"accent")  # marble panels
    for u in south_bays:
        s.box(u-0.85,u+0.85,V0-0.12,V0+0.02,4.82,5.22,"accent")
    for u in north_bays+[8.5]:
        s.box(u-0.85,u+0.85,V1-0.02,V1+0.12,4.82,5.22,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Raised basement 1.0 m, parapet 5.9-6.25 m, low tile hip ridge 7.3 m barely above parapet, flat dormers to 7.03 m, chimney 7.9 m from Photos (no documented heights).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; point-in name-matched L-plan footprint accepted, anchor unverified"}))

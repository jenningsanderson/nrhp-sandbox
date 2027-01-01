#!/usr/bin/env python3
"""Big Stone County Courthouse (85001764), 20 2nd St., SE, Ortonville.
Evidence: 1902 courthouse, light-brown pressed brick, rockfaced Ortonville granite trim, slate hipped roof with projecting gables N/W/S, five-bay main facade, projecting central two-story entrance bay with large granite arch, name/date panel, trio of narrow windows, modillion cornice, polygonal staircase bay, tall exterior chimney south. Photos viewed.
MATCH: GERS 7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6 v3 score 54.4 dist 10.6m area 493.2m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['dist 10.6m', "name-sim 1.00 'Big Stone County Courthouse'"]. awaiting judge
Anchor = footprint ring vertex-mean (-96.44443420,45.30461288), never NRHP point [-96.44417253799998, 45.30447646300007].
Frame: u at 35deg, modelled bounds u -12..12 v -10..10 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001764"; NAME="Big Stone County Courthouse"; GERS="7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6"
ANG=35; EAVE=10.5; TOTAL=14.5
U0,U1,V0,V1=-12,12,-10,10
WALL=[0.68, 0.52, 0.38, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.78, 0.72, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-96.44443420,45.30461288)
FOOTPRINTS=[{'gersId': '7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6', 'version': 3, 'outline': [[-96.4444189, 45.3047684], [-96.4446093, 45.3046745], [-96.4445116, 45.3045766], [-96.4444108, 45.3044755], [-96.4442204, 45.3045694], [-96.4444189, 45.3047684]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000005b4ef85b711c58c0586da3a602a74640d6bf907a741c58c06bb6f292ffa64640542cc8e0721c58c03d10b45dfca646404ffffe39711c58c075779d0df9a64640d48d661b6e1c58c0612e4e21fca646405b4ef85b711c58c0586da3a602a74640",-96.44443420,45.30461288)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,14.5,6.0,over=0.4)
    s.walls(-3.2,3.2,V1,V1+1.3,0,11.0); s.roof_gable(-3.2,3.2,V1-1,V1+1.3,11.0,14.2,axis='v',over=0.3)
    s.prism([(12,-2),(14.2,-1),(14.6,1.5),(12,3)],0,9.5,cap='roof')
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    s.win(((-3.2,V1+1.3),(3.2,V1+1.3)),0.5,2.6,0.3,4.2,'arch')
    for t in (0.36,0.5,0.64):
        s.win(((-3.2,V1+1.3),(3.2,V1+1.3)),t,0.65,6.2,9.2)
    for t in (0.1,0.24,0.76,0.9):
        for h0,h1 in ((1.2,3.8),(5.0,7.6),(8.4,10.0)):
            s.win(F,t,1.15,h0,h1)
    for seg in (Lf,Rt):
        for t in (0.18,0.38,0.62,0.82):
            for h0,h1 in ((1.2,3.8),(5.0,7.6)):
                s.win(seg,t,1.1,h0,h1)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.1,5.0,7.6)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,10.05,10.5,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,0,0.9,mat='accent',off=0.07)
    s.box(-2.4,2.4,V1+1.3,V1+1.42,9.45,10.15,mat='trim')
    s.chimney(-7.5,V0-0.45,0,15.2,1.1)
    s.steps(((-3.2,V1+1.3),(3.2,V1+1.3)),0.5,w=4.2,top=0.7,n=4)
    s.column(0,0,14.3,16.2,0.04,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 14.5m (chimney/flagpole above) from photo proportion, 2 stories over raised basement; Overture height 9.8m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

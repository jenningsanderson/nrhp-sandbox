#!/usr/bin/env python3
"""Sioux County Courthouse, Off IA 10 (Central Ave.) Orange City (77000559).
Richardsonian Romanesque, rectangular 80x100 ft 3-story, red Minnesota sandstone rock-faced ashlar, white sandstone trim, tile hipped roof; 120-ft square tower in 5 stages above entrance, 4 corner turrets, octagonal spire topped by statue of Blind Justice (statue, not finial), clocks in gables each face below spire, 2-story compound-arch arcade + smaller engaged-column arcade, main door recessed in compound Romanesque arch, side entrance arch + small turret with flagpole, long main-floor windows/smaller Romanesque above/smallest top. Photo confirms. Footprint 745.8m2 = 80x100ft, tower projecting N. footprintProblem minor: vertex-mean anchor offset by tower projection; modelled in local coords rooted to outline.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '2da5a1ce-828e-4ca9-b52c-251a1d0ad381', 'version': 2, 'outline': [[-96.0589666, 43.0046397], [-96.0590017, 43.0046394], [-96.0589976, 43.0044216], [-96.0586864, 43.0044236], [-96.0586904, 43.004532], [-96.0586944, 43.0046417], [-96.058734, 43.0046413], [-96.0587348, 43.0046838], [-96.0587966, 43.0046824], [-96.0587975, 43.0047255], [-96.0588615, 43.0047246], [-96.0589198, 43.0047237], [-96.058919, 43.004681], [-96.0589677, 43.00468], [-96.0589672, 43.0046624], [-96.0589666, 43.0046397]]},
]
import math, sys
from pathlib import Path
REF="77000559"; NAME="Sioux County Courthouse"; GERS="2da5a1ce-828e-4ca9-b52c-251a1d0ad381"
ANG=0; EAVE=13.5; TOTAL=36.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.36, 0.34, 0.38, 1]; ACCENT=[0.4, 0.5, 0.58, 1]; TEXTURE="stone"
ANCHOR=(-96.05884901, 43.00463351)
WKB="010300000001000000100000009ba3d81bc60358c0b2e19f089880454023fa10afc60358c0f4a21b0698804540b8a2de9dc60358c0b0b211e390804540142e9a84c10358c051aad8f390804540b5256195c10358c08ae42b8194804540551d28a6c10358c053d9661998804540734a404cc20358c000db0b1698804540c6489b4fc20358c017e98f7a998045406c87d052c30358c0f36ed16e998045408ae59656c30358c087fa5dd89a804540965f0663c40358c04c3ed1d09a8045408f858d57c50358c0108244c99a8045403c873254c50358c0cff41263998045404dc17520c60358c0ff78af5a9980454059e25c1ec60358c0acc20bc7988045409ba3d81bc60358c0b2e19f0898804540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.walls(-12.2,13,-23.2,0.8,0,EAVE); s.roof_hip(-12.2,13,-23.2,0.8,EAVE,17.6,7.0,over=0.4)
    s.box(-5.5,4.3,0.8,10.0,0,26.8,mat='wall')  # square tower, 5 stages
    for u,v in [(-5.5,10),(4.3,10),(-5.5,0.8),(4.3,0.8)]: s.cyl(u,v,1.15,0,28.6,mat='wall',seg=12); s.cone(u,v,1.45,28.6,31.2,mat='roof',seg=12)
    s.cone(-0.6,5.4,4.7,26.8,34.6,mat='roof',seg=8)  # octagonal spire
    s.cyl(-0.6,5.4,0.32,34.6,35.9,mat='trim',seg=8); s.box(-0.95,-0.25,5.05,5.75,35.9,36.6,mat='trim')  # Blind Justice statue
    N=((-12.2,0.8),(13,0.8)); S=((13,-23.2),(-12.2,-23.2)); W=((-12.2,0.8),(-12.2,-23.2)); E=((13,-23.2),(13,0.8))
    TN=((-5.5,10),(4.3,10))
    s.win(TN,0.5,3.4,0.5,5.6,kind='arch'); s.win(TN,0.5,2.0,0.5,3.8,kind='door'); s.steps(TN,0.5,w=3.6,top=0.5,n=3)
    for t in (0.28,0.5,0.72): s.win(TN,t,1.25,7.5,13.5,kind='arch'); s.win(TN,t,1.1,15,19.5,kind='arch')
    for t in (0.2,0.35,0.5,0.65,0.8): s.win(TN,t,0.8,21,23.4,kind='arch')  # engaged-column arcade
    s.win(TN,0.5,2.0,23.9,26.3,kind='disc',mat='trim')  # clock
    for seg in (N,S,W,E):
        for t in (0.1,0.25,0.4,0.6,0.75,0.9):
            s.win(seg,t,1.5,1.6,5.6); s.win(seg,t,1.35,6.8,10.2,kind='arch'); s.win(seg,t,1.1,11.2,12.9)
    s.band(-12.2,13,-23.2,0.8,0,1.1,mat='trim',off=0.1); s.band(-12.2,13,-23.2,0.8,6.2,6.65,mat='trim',off=0.12)
    s.band(-12.2,13,-23.2,0.8,12.95,13.5,mat='trim',off=0.14)
    for h in (6.8,14.2,20.2,23.6): s.band(-5.5,4.3,0.8,10.0,h,h+0.45,mat='trim',off=0.18)  # tower stage cornices
    s.cyl(-12.2,-11,1.5,0,15.5,mat='wall',seg=12); s.cone(-12.2,-11,1.8,15.5,17.8,mat='roof',seg=12); s.cyl(-12.2,-11,0.07,17.6,21.5,mat='trim',seg=6)  # side turret+flagpole
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":3,"status":"pending-judge","heldReason":"pending-judge; footprintProblem evidence in README; anchor unverified"}))

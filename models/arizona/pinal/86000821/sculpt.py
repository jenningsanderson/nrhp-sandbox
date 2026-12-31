#!/usr/bin/env python3
"""Casa Grande Union High School and Gymnasium (86000821), 420 E. Florence Blvd., Casa Grande.
Evidence: Text inventory form + Photos PDF facade/rear viewed: large two-story-with-basement rectangular Spanish Colonial Revival school, red clay tile mansard roof bracketed boxed eaves, stucco, decorative plastered arched entry portal, arched windows, iron balconets, symmetrical wings with projecting entry walls scrolled coping/parapet hoods and large central arched entries, first-floor large ten-light casements with sidelights/transoms, second-floor band arched windows eight-light radiating transoms, band course at sill height, rear adobe gymnasium 116x61ft barrel-vaulted metal roof, seven rectangular rear gym windows.
MATCH: Score 34.3 dist 5.7m area 1720.3m2 named Casa Grande City Hall (reuse), margin 14.2 over auditorium footprint 129m away named Old Casa Grande Union High School Auditorium; complex footprint includes later city-hall/gym masses, main school + rear gym modelled inside outline, identity_held complex.
Frame: u at 0.6deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="86000821"; NAME="Casa Grande Union High School and Gymnasium"; GERS="d2d1ba5b-1bb4-4a47-a15b-af4f42b2cd0e"
ANG=0.6; EAVE=7.6; TOTAL=10.2
WALL=[0.95, 0.91, 0.82, 1]; ROOF=[0.62, 0.27, 0.18, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.74758281,32.88034322); CENTER=(0, -4)
FOOTPRINTS=[
 {'gersId': 'd2d1ba5b-1bb4-4a47-a15b-af4f42b2cd0e', 'version': 2, 'outline': [[-111.7477688, 32.8805189], [-111.7479211, 32.8805175], [-111.7479173, 32.880226], [-111.7477984, 32.880227], [-111.7477976, 32.8801671], [-111.747367, 32.8801709], [-111.7473675, 32.8802143], [-111.7472514, 32.8802153], [-111.747256, 32.8805772], [-111.7473924, 32.880576], [-111.7473896, 32.8803559], [-111.7477666, 32.8803525], [-111.7477688, 32.8805189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("0103000000010000000d000000073eab71dbef5bc04481e3d7b4704040411f76f0ddef5bc0210725ccb470404035e785e0ddef5bc0618bdd3eab7040401200d2eddbef5bc031074147ab704040bf0177eadbef5bc0f1c1c650a970404004c765dcd4ef5bc00932a770a9704040f8a57eded4ef5bc05bfcb7dcaa704040f93889f7d2ef5bc02c781be5aa704040586fd40ad3ef5bc037cdf1c0b6704040dad1ee46d5ef5bc03dd2e0b6b6704040b757303bd5ef5bc09aab8b80af704040a2027168dbef5bc0d6390664af704040073eab71dbef5bc04481e3d7b4704040",-111.74758281,32.88034322)
T,_th=uv_transform(ANG)
F=((-28.0,-14.0),(28.0,-14.0)); Bk=((28.0,2.0),(-28.0,2.0)); Lf=((-28.0,2.0),(-28.0,-14.0)); Rt=((28.0,-14.0),(28.0,2.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=east, v=north; facade south at v-)
    s.walls(-28.0,28.0,-14.0,2.0,0,7.6)  # main two-story school
    s.roof_hip(-28.0,28.0,-14.0,2.0,7.6,9.05,inset=2.4,over=0.45)  # mansard lower steep tile tier, boxed eave
    s.roof_hip(-25.6,25.6,-11.6,-0.4,9.05,10.15,inset=5.4,over=0.1)  # mansard upper low tier
    s.walls(-3.2,3.2,-16.2,-14.0,0,5.6)  # central arched entry portal, attached
    for i in range(8):
        a=-3.2+6.4*i/8; b=-3.2+6.4*(i+1)/8; h=5.85+0.55*math.cos(((a+b)/2)/3.2*math.pi/2)**2; s.box(a,b,-16.25,-13.95,5.6,h,mat='wall')  # arched portal hood, curved
    for u in (-21.0,21.0):
        s.walls(u-3.4,u+3.4,-15.4,-14.0,0,6.4)  # wing projecting entry walls
        for i in range(10):  # scrolled parapet hood: curved cosine segments
            a=u-3.4+6.8*i/10; b=u-3.4+6.8*(i+1)/10
            h=6.75+0.85*math.cos(((a+b)/2-u)/3.4*math.pi/2)**2
            s.box(a,b,-15.45,-13.95,6.4,h,mat='wall')
    s.walls(-17.0,18.0,2.0,19.5,0,5.2)  # rear gymnasium 116x61ft documented
    for i in range(12):  # BARREL-VAULT metal roof: arc-profile strips along gym length
        a=-17.0+35.0*i/12; b=-17.0+35.0*(i+1)/12
        for j in range(8):
            v0=2.0+17.5*j/8; v1=2.0+17.5*(j+1)/8
            h0=5.2+2.6*math.sin(math.pi*j/8); h1=5.2+2.6*math.sin(math.pi*(j+1)/8)
            s.B.roof_quad('trim',(T(a,v0),h0),(T(b,v0),h0),(T(b,v1),h1),(T(a,v1),h1))
    # Stage 2: arched upper band + large lower windows on modelled facade
    for i in range(13):
        t=0.055+i*0.0742
        s.win(F,t,1.75,4.55,7.05,'arch')
    for t in (0.10,0.22,0.34,0.66,0.78,0.90):
        s.win(F,t,2.5,1.15,3.55)
        s.rail(((-28.0+56.0*t-1.35,-14.35),(-28.0+56.0*t+1.35,-14.35)),0.75,1.2,n=7)  # iron balconets
    s.win(((-3.2,-16.2),(3.2,-16.2)),0.5,2.5,0.15,4.3,'arch')  # portal arch
    for u in (-21.0,21.0):
        s.win(((u-3.4,-15.4),(u+3.4,-15.4)),0.5,2.3,0.15,4.0,'arch')
    for t in (0.14,0.26,0.38,0.5,0.62,0.74,0.86):
        s.win(((18.0,19.5),(-17.0,19.5)),t,1.6,2.2,4.3)  # seven rear gym windows
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.7,4.55,7.05,'arch'); s.win(Rt,t,1.7,4.55,7.05,'arch')
    # Stage 3: band course, boxed eaves brackets, inscription band
    s.band(-28.0,28.0,-14.0,2.0,3.85,4.15,mat='trim',off=0.07)  # sill band course
    s.brackets(F,7.6,n=25)
    for i in range(6): s.box(-4.6+9.2*i/6,-4.6+9.2*(i+1)/6,-14.2,-14.0,4.55,5.05,mat='accent')  # inscription band panelled
    s.steps(((-3.2,-16.2),(3.2,-16.2)),0.5,w=3.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.2m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

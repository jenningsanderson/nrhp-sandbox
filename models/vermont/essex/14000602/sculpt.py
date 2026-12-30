#!/usr/bin/env python3
"""U.S. Inspection Station--Beecher Falls (14000602), Canaan, Essex County, VT.
Evidence (Section 7 + Text PDF photos pp.21-27, 2006): 2-story Colonial
Revival centre, solid American-bond brick, steep Dutch gambrel roof in
asphalt shingle, 5 gabled dormers front and rear (8/8 + lunette), two large
brick ridge chimneys (south fake), brick quoins; 1-story four-bay brick
garage wings with hipped roofs and semicircular arches over garage entries;
flat metal porte-cochere over two lanes in front (east, -v, merged into the
Overture footprint); front 5 bays, paired entry doors; rear 13 bays.
Match: 9b7231a6 score 38.2, 1.8m, named 'United States Customs and Border
Protection'. Frame u at 67.6 deg (to north end), v to rear (NW). Anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions. Stage-5 fix (judge mean 3.30): solid roll-up garage doors in
semicircular brick arches with marble keystones (not glazed fanlights),
larger lunette dormers with pilasters/entablatures, shallower wing hips,
six porte-cochere poles, split paired entry doors."""
import math, sys
from pathlib import Path
REF="14000602"; NAME="U.S. Inspection Station--Beecher Falls, Vermont"; GERS="9b7231a6-8ec9-4b0b-804e-b10541570d73"
ANG=67.6; EAVE=4.4; TOTAL=11.6
WALL=[0.55, 0.28, 0.21, 1]; ROOF=[0.23, 0.23, 0.25, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-71.505990625, 45.01274109166667)
FOOTPRINTS=[{'gersId': '9b7231a6-8ec9-4b0b-804e-b10541570d73', 'version': 3, 'outline': [[-71.5059089, 45.0129376], [-71.5060248, 45.0129714], [-71.5062413, 45.0126001], [-71.5061496, 45.0125733], [-71.5060763, 45.012699], [-71.5060096, 45.0126796], [-71.5059493, 45.012662], [-71.5058827, 45.0126426], [-71.5058175, 45.0127546], [-71.5058865, 45.0127747], [-71.5059541, 45.0127943], [-71.5059869, 45.0128039], [-71.5059089, 45.0129376]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000005710b9cf60e051c0c27174f0a7814640c2bdd7b562e051c04464fd0ba98146409cd8e84166e051c092b64ce19c8146408bb84ac164e051c0c2267c009c814640f771d98d63e051c090d8ee1ea081464092dd167662e051c0c6a9317c9f814640c83b2c7961e051c073f38de89e8146402e07d56160e051c0a9c4d0459e814640a60f5d505fe051c0d1ef56f1a18146403a3fc57160e051c0ad5bf399a2814640bc314e8d61e051c0a1095e3ea381464015ede01662e051c071e1e58ea38146405710b9cf60e051c0c27174f0a7814640",-71.505990625,45.01274109166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: gambrel centre + brick garage wings + porte-cochere
    s.walls(-22.04,-6.90,4.46,12.28,0,3.9)              # south garage wing
    s.walls(6.59,22.68,4.46,12.28,0,3.9)                # north garage wing
    s.roof_hip(-22.04,-6.90,4.46,12.28,3.9,5.55,3.8)
    s.roof_hip(6.59,22.68,4.46,12.28,3.9,5.55,3.8)
    s.walls(-6.90,6.59,-0.40,12.28,0,4.4)               # brick centre
    prof=[(-0.70,4.4),(2.2,8.2),(5.94,10.3),(9.68,8.2),(12.58,4.4)]  # gambrel profile (v,h)
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(T(-7.2,v0),h0),(T(6.89,v0),h0),(T(6.89,v1),h1),(T(-7.2,v1),h1))
    for u in (-6.90,6.59):                              # gambrel gable ends
        for i in range(1,len(prof)-1):
            s.B.g.triangle("wall",P(T(u,prof[0][0]+0.3),4.4),P(T(u,prof[i][0]),prof[i][1]),
                           P(T(u,prof[i+1][0]),prof[i+1][1]))
    s.box(-6.90,6.59,-12.04,-0.40,4.55,4.9,mat="roof")  # metal porte-cochere (in footprint)
    for u in (-6.2,-3.75,-1.25,1.25,3.75,6.0):  # six cylindrical poles (Section 7)
        s.column(u,-11.45,0,4.55,r=0.13,mat="trim")
    def lunette_dormer(u,rear):                        # 8/8 + latticed lunette, pilasters, entablature
        v=12.0 if rear else -0.2; sgn=1 if rear else -1
        s.dormer(u,v,"N" if rear else "S",4.35,w=1.6,h=2.25,depth=2.1)
        s.win(((u-0.8,v),(u+0.8,v)),0.5,0.95,4.75,6.4,"arch")  # lunette-headed sash
        for du in (-0.68,0.68):                         # square pilasters flanking sash
            s.box(u+du-0.11,u+du+0.11,v+sgn*0.02,v+sgn*0.24,4.6,6.45,mat="trim")
        s.box(u-0.95,u+0.95,v+sgn*0.02,v+sgn*0.30,6.45,6.72,mat="trim")  # entablature/frieze
        s.box(u-0.6,u+0.6,v+sgn*0.02,v+sgn*0.22,4.55,4.72,mat="trim")    # sill
    for u in (-5.0,-2.5,0.0,2.5,5.0):                   # five dormers, front + rear
        lunette_dormer(u,False); lunette_dormer(u,True)
    s.chimney(-6.1,5.94,9.3,11.6,w=1.05)
    s.chimney(5.8,5.94,9.3,11.6,w=1.05)
    # stage-2 identity: openings from Section 7 / photos
    front=((-6.90,-0.40),(6.59,-0.40))
    for u in (-0.58,0.58):                              # paired entry doors, split (not one wide door)
        s.win(front,(u+6.90)/13.49,0.98,0.1,2.75,"door")
    for u in (-1.3,0.0,1.3):                            # entry pilasters + centre panel
        s.box(u-0.12,u+0.12,-0.66,-0.40,0.1,3.45,mat="trim")
    s.box(-1.55,1.55,-0.68,-0.40,3.45,3.68,mat="trim")  # continuous entry cornice
    s.box(-0.2,0.2,-0.66,-0.40,3.68,4.05,mat="trim")    # marble keystone over entry
    for u in (-5.2,-2.6,2.6,5.2):
        s.win(front,(u+6.90)/13.49,1.15,1.0,3.25)       # front 12/12 bays
    sfront=((-22.04,4.46),(-6.90,4.46)); nfront=((6.59,4.46),(22.68,4.46))
    def garage_door(u):                                 # solid roll-up door, semicircular brick arch
        # stacked solid strips (not a fan-triangulated arch panel: no glazing/spokes)
        s.box(u-1.6,u+1.6,4.38,4.46,0.05,1.95,mat="wall")    # brick arch surround, jambs
        s.box(u-1.35,u+1.35,4.30,4.42,0.1,1.95,mat="trim")   # solid pale roll-up door
        for k in range(7):                              # arched heads as regular horizontal bands
            h0=1.95+k*0.23; hm=h0+0.115
            bw=2*math.sqrt(max(0.05,1.6**2-(hm-1.95)**2))
            s.box(u-bw/2,u+bw/2,4.38,4.46,h0,h0+0.23,mat="wall")
            if hm<3.3:
                dw=2*math.sqrt(max(0.05,1.35**2-(hm-1.95)**2))
                s.box(u-dw/2,u+dw/2,4.30,4.42,h0,min(h0+0.23,3.3),mat="trim")
        for h in (0.7,1.3,1.9):                         # roll-up slats (regular, no glazing)
            s.box(u-1.35,u+1.35,4.26,4.32,h,h+0.05,mat="accent")
        s.box(u-0.18,u+0.18,4.20,4.46,3.28,3.78,mat="trim")  # marble keystone
    for u in (-12.4,-8.6):                              # south wing garage entries
        garage_door(u)
    s.win(sfront,(-20.1+22.04)/15.14,1.15,1.0,3.1)      # converted bays: window + door
    s.win(sfront,(-16.3+22.04)/15.14,1.15,0.1,2.8,"door")
    for u in (8.6,12.5,16.4,20.3):                      # north wing four garage bays
        garage_door(u)
    rear=((-22.04,12.28),(22.68,12.28))
    for i in range(13):                                 # rear 13-bay programme
        u=-20.5+i*3.42
        if i==6: continue                               # centre bay is marble slab
        s.win(rear,(u+22.04)/44.72,1.15,1.0,3.25)
    for u in (-22.04,22.68):                            # wing end window pairs
        seg=((u,4.46),(u,12.28))
        for t in (0.35,0.65): s.win(seg,t,1.15,1.0,3.25)
    for u in (-6.90,6.59):                              # gable lunette windows
        s.win(((u,-0.40),(u,12.28)),0.19,1.0,5.3,7.5,"arch")
    # stage-3 materials/refinement: quoins, cornice, keystones, slab, steps
    s.band(-6.90,6.59,-0.40,12.28,4.12,4.4,mat="trim",off=0.1)
    s.band(-22.04,-6.90,4.46,12.28,3.62,3.9,mat="trim",off=0.1)
    s.band(6.59,22.68,4.46,12.28,3.62,3.9,mat="trim",off=0.1)
    s.band(-22.04,22.68,4.46,12.28,0,0.45,mat="accent",off=0.05)
    for u in (-6.90,6.59):                              # brick quoins, centre front corners
        for k in range(6):
            s.box(u-0.24,u+0.24,-0.64,-0.40,0.3+k*0.68,0.72+k*0.68,mat="trim")
    for u in (-5.2,-2.6,2.6,5.2):
        s.box(u-0.2,u+0.2,-0.64,-0.40,3.3,3.72,mat="trim")  # marble keystones
    s.box(-0.75,0.75,12.28,12.46,1.3,2.6,mat="trim")    # rear centre marble slab
    s.box(-6.90,6.59,-12.12,-11.92,4.4,4.9,mat="trim")      # canopy fascia
    for u in (-22.04,22.68):                            # brick quoins, garage-wing outer corners
        for k in range(5):
            s.box(u-0.24,u+0.24,4.22,4.46,0.3+k*0.68,0.72+k*0.68,mat="trim")
    for u in (-6.90,6.59):                              # paired attic vents in gambrel gables
        for v in (5.35,6.53):
            s.box(u-0.07,u+0.07,v-0.16,v+0.16,7.7,8.55,mat="accent")
    s.steps(front,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 4.4m, gambrel ridge 10.3m (Overture height 10.5m), chimneys 11.6m; 2-story centre + 1-story brick garage wings per Section 7.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

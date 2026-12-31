#!/usr/bin/env python3
"""Dupont, P. S., High School (Thirty-fourth St. between N. Monroe and N. Franklin Sts., Wilmington).
Evidence: Text Sec.7 + Photos 1,3,5,7,9,11,13,15,17,19,21 viewed. 'four-story structure with a footprint resembling a stylized E... red brick laid in flemish bond... Georgian... main facade faces the southwest... gentle curve... main triple-doored entryway at the very center... four colossal Ionic columns embrace three banks of windows... denticulated triangular pediment with porthole window... hipped roof dark reddish-brown shingles... wood three-level tower and cupola... bell-like copper roof and weathervane... elbow urns... ends repeat entry design, single double doors, pilasters, pediment... one-and-one-half story gymnasium on either side, arched roofs... middle wing recedes from auditorium to single story cafeteria.'
MATCH: Top candidate chosen: score 106.3, dist 0.0 m, area 8293.8 m2, point-in-footprint, Overture name 'P. S. Dupont Middle School'. Identity confident; E-plan footprint includes gyms/auditorium/cafeteria wings.
Frame u at -60.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Gentle facade curve approximated rectilinearly; wing height splits and rear fenestration inferred from Photos 15-21; lettering/ornament not modelled."""
import math, sys
from pathlib import Path
REF="86002917"; NAME="Dupont, P. S., High School"; GERS="2f93cf4e-ac4e-4d9b-abdd-b37ab1cf3f1f"
ANG=-60.5; EAVE=14.5; TOTAL=29.0
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.22, 0.19, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.53272373157895, 39.76449091052631)
FOOTPRINTS=[
 {'gersId': '2f93cf4e-ac4e-4d9b-abdd-b37ab1cf3f1f', 'version': 2, 'outline': [[-75.5333942, 39.7646555], [-75.5336872, 39.7647586], [-75.5337812, 39.7646007], [-75.53348, 39.7644947], [-75.5330079, 39.7639009], [-75.5330454, 39.7636345], [-75.532835, 39.763617], [-75.5327996, 39.7638684], [-75.5321898, 39.7641323], [-75.5322049, 39.7641529], [-75.5321729, 39.7641668], [-75.5322624, 39.7642887], [-75.5322982, 39.7642731], [-75.5323092, 39.764288], [-75.532321, 39.7642829], [-75.5323324, 39.7642982], [-75.5325663, 39.7641959], [-75.5326571, 39.7643185], [-75.5322631, 39.7644909], [-75.5324264, 39.7647114], [-75.5324511, 39.7647006], [-75.532463, 39.7647165], [-75.5324935, 39.764703], [-75.5325053, 39.7647188], [-75.5325381, 39.7647042], [-75.5325184, 39.7646779], [-75.5328117, 39.7645477], [-75.5329017, 39.7646674], [-75.5328132, 39.7647067], [-75.532805, 39.7646958], [-75.5326754, 39.7647535], [-75.5326985, 39.7647841], [-75.5327959, 39.7649133], [-75.5328185, 39.7649433], [-75.5329538, 39.764883], [-75.5329411, 39.7648662], [-75.533143, 39.7647762], [-75.5331404, 39.7647665], [-75.5333942, 39.7646555]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002700000012386d2123e252c0709a3e3be0e14340ce925bee27e252c0d92a1c9ce3e143400f4e9f7829e252c0d67f8c6fdee143407c444c8924e252c0903b5bf6dae143409ec02acd1ce252c047713381c7e143402112746a1de252c075cc79c6bee1434082caf8f719e252c0b7d5ac33bee143409a547e6319e252c053399270c6e14340f290ce650fe252c09c285316cfe14340571124a50fe252c0605221c3cfe143405254ec1e0fe252c03058bb37d0e14340fd38509610e252c0e7994d36d4e143400f2e782c11e252c034db70b3d3e1434009579b5a11e252c0d55c6e30d4e14340567e198c11e252c02e32a605d4e143407a26eabb11e252c022b2fe85d4e14340e95cf69015e252c05f1ed72bd1e14340dc1ece0d17e252c0289d4830d5e1434086d73f9910e252c078cb7ad6dae14340bbe12d4613e252c06ff02a10e2e14340084ec7ad13e252c0a41d92b5e1e1434020d5b0df13e252c0151bf33ae2e1434049f59d5f14e252c09813b4c9e1e14340961c1c9114e252c074513e4ee2e14340efd7ae1a15e252c0920ec5d3e1e143402b210ec814e252c0ab3c26f7e0e14340469b3e9619e252c0b3ddf3b2dce14340e65ebb0f1be252c09fa8119fe0e143402338899c19e252c01bc4bde8e1e143404c89247a19e252c0bc314e8de1e143408f988f5a17e252c032005471e3e14340350873bb17e252c01a000572e4e14340587cf95319e252c042e3d3ade8e143400b0dc4b219e252c0ac657ca9e9e14340da5141ea1be252c01822a7afe7e143406fccfcb41be252c06c68b922e7e14340d845d1031fe252c02ce1bf2fe4e14340498be9f81ee252c0c74961dee3e1434012386d2123e252c0709a3e3be0e14340",-75.53272373157895,39.76449091052631)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-56,57,-54,-36,0,14.5)  # main classroom bar
    s.roof_hip(-56,57,-54,-36,14.5,17.0,inset=7,over=0.4)
    s.walls(-13,13,-58,-34,0,15.5)  # center pavilion
    s.roof_hip(-13,13,-58,-34,15.5,17.6,inset=6,over=0.4)
    for a,b in ((-64,-45),(45,64)):  # end pavilions
        s.walls(a,b,-62,-38,0,14.5); s.roof_hip(a,b,-62,-38,14.5,16.8,inset=6,over=0.4)
    s.walls(-47,-24,-36,18,0,8.0); s.roof_gable(-47,-24,-36,18,8.0,10.8,axis="v",over=0.35)  # NW gym, arched roof approx.
    s.walls(35,57,-35,23,0,8.0); s.roof_gable(35,57,-35,23,8.0,10.8,axis="v",over=0.35)  # SE gym
    s.walls(-9,19,-35,12,0,16.0); s.roof_hip(-9,19,-35,12,16.0,18.0,inset=8,over=0.35)  # auditorium
    s.walls(-9,19,12,34,0,6.5); s.roof_hip(-9,19,12,34,6.5,8.0,inset=6,over=0.3)  # cafeteria
def openings(s):
    for u in range(-52,54,4):  # front classroom banks, 3 floors
        if -14<u<14: continue
        for h0,h1 in ((1.0,3.4),(5.2,8.2),(9.6,12.6)):
            s.win(((u-0.8,-54),(u+0.8,-54)),0.5,1.5,h0,h1)
    for u in (-6,0,6):  # center triple doors + window banks
        s.win(((u-1.1,-58),(u+1.1,-58)),0.5,2.0,0.15,4.3,"arch")
        s.win(((u-0.9,-58),(u+0.9,-58)),0.5,1.7,5.4,8.6); s.win(((u-0.9,-58),(u+0.9,-58)),0.5,1.7,9.8,13.0)
    s.win(((-1.2,-58.3),(1.2,-58.3)),0.5,2.2,16.2,18.2,"disc")  # pediment porthole
    for a,b in ((-64,-45),(45,64)):  # end pavilion front doors/windows
        c=(a+b)/2
        s.win(((c-1.1,-62),(c+1.1,-62)),0.5,2.0,0.15,4.0,"arch")
        s.win(((c-0.9,-62),(c+0.9,-62)),0.5,1.7,5.4,8.6); s.win(((c-0.9,-62),(c+0.9,-62)),0.5,1.7,9.8,13.0)
        for u in (a+4,b-4):
            for h0,h1 in ((5.2,8.2),(9.6,12.6)): s.win(((u-0.8,-62),(u+0.8,-62)),0.5,1.5,h0,h1)
    for v in range(-28,16,7):  # gym tall windows
        s.win(((-47,v+1.2),(-47,v-1.2)),0.5,2.2,1.2,7.2,"arch"); s.win(((57,v-1.2),(57,v+1.2)),0.5,2.2,1.2,7.2,"arch")
    for u in range(-5,17,5):  # cafeteria arched windows NE
        s.win(((u+0.9,34),(u-0.9,34)),0.5,1.7,1.2,5.2,"arch")
    for u in range(-48,52,6):  # rear main-bar windows
        if -10<u<20: continue
        for h0,h1 in ((5.2,8.2),(9.6,12.6)): s.win(((u+0.8,-36),(u-0.8,-36)),0.5,1.5,h0,h1)
def refine(s):
    s.band(-56,57,-54,-36,13.9,14.6,mat='trim',off=0.18)  # stone cornice/parapet
    s.band(-13,13,-58,-34,4.55,4.95,mat='trim',off=0.16)  # rusticated ground-floor band
    s.box(-13,13,-58.4,-57.6,0,4.55,mat='trim')
    for u in (-9,-3,3,9): s.column(u,-58.7,4.9,13.9,0.55)  # four colossal Ionic columns
    s.box(-13.4,13.4,-59.2,-57.8,13.9,14.7,mat='trim')  # entablature
    s.B.g.triangle('trim',P(s.T(-13,-58.6),14.7),P(s.T(13,-58.6),14.7),P(s.T(0,-58.6),18.6))
    for a,b in ((-64,-45),(45,64)):  # end pediments + pilasters
        c=(a+b)/2
        s.B.g.triangle('trim',P(s.T(a,-62.4),14.5),P(s.T(b,-62.4),14.5),P(s.T(c,-62.4),17.4))
        for u in (a+2,c-3.4,c+3.4,b-2): s.column(u,-62.5,4.9,13.9,0.42)
    for u in (-29,29):  # elbow urns
        s.cyl(u,-55.2,0.55,14.5,15.6,mat='trim'); s.cone(u,-55.2,0.75,15.6,16.5,mat='trim')
    # three-level cupola
    s.box(-5.5,5.5,-51.5,-40.5,17.0,20.2,mat='trim')
    s.win(((-1.1,-51.5),(1.1,-51.5)),0.5,2.0,17.8,19.6,"disc")
    s.cyl(0,-46,3.3,20.2,24.0,mat='trim',seg=8)
    for a in range(0,360,45):
        import math as _m; s.box(_m.cos(_m.radians(a))*3.25-0.35,_m.cos(_m.radians(a))*3.25+0.35,-46+_m.sin(_m.radians(a))*3.25-0.35,-46+_m.sin(_m.radians(a))*3.25+0.35,20.9,23.4,mat='accent')
    s.cone(0,-46,3.9,24.0,27.2,mat='roof',seg=8)
    s.cyl(0,-46,0.09,27.2,29.0,mat='accent',seg=6)  # weathervane spike
    for u,v,h in ((-54,-44,19.5),(54,-44,19.5)): s.chimney(u,v,h-4,h,w=2.2)
    s.box(-13.1,-10.9,16.9,19.1,0,22.5,mat='wall'); s.box(-13.3,-10.7,16.7,19.3,22.1,22.5,mat='trim')  # tall boiler stack by auditorium

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave/parapet 14.5 m (ground + two tall classroom floors, Photos 5,7), hip ridge 17 m, cupola dome/weathervane to 29 m; Overture height 9.37 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

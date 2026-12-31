#!/usr/bin/env python3
"""Emerson, Ezekiel, Farm (01001284), Rochester, Windsor County, VT.
Evidence: 1.5-story gable-roofed vernacular farmhouse, now aluminum-sided over clapboard, high-style Queen Anne wraparound porch (Section 7).
Evidence: 1899 enlargement: original 1.5-story block perpendicular to road, two-story one-bay-deep ells on both eaves facades, shed wing rear; six-bay porch wraps front gable + southeast eaves.
Evidence: Horse shed linked by hyphen, milkhouse and bank barn separate and not modelled. Photos viewed.
Match: weak polygon-assumptive: 67223a2b (315m2) is merged house+ells+porch complex inside NRHP polygon; 169m2 h13.8 candidate is bank barn/silo, rejected. Chosen 67223a2b-1974-49af-a25a-3876d921ff5e score 30.0 dist 110.4m.
Footprint problem: merged/complex footprint; house mass modelled in two sub-blocks inside footprint, barn/milkhouse excluded, flagged assumptive
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -76.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="01001284"; NAME='Emerson, Ezekiel, Farm'; GERS="67223a2b-1974-49af-a25a-3876d921ff5e"
ANG=-76.0; EAVE=4.4; TOTAL=6.9
WALL=[0.85, 0.83, 0.78]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.82201540377358, 43.85535336226415)
FOOTPRINTS=[
 {'gersId': '67223a2b-1974-49af-a25a-3876d921ff5e', 'version': 1, 'outline': [[-72.8217893, 43.8552539], [-72.8218345, 43.8553853], [-72.8218373, 43.8553932], [-72.8218401, 43.8554014], [-72.8218403, 43.8554019], [-72.8218428, 43.8554014], [-72.8218522, 43.8553997], [-72.8218728, 43.8553959], [-72.8218821, 43.8553943], [-72.8219028, 43.8553905], [-72.8219119, 43.8553888], [-72.8219328, 43.855385], [-72.8219417, 43.8553833], [-72.8219628, 43.8553795], [-72.8219715, 43.8553779], [-72.8219928, 43.855374], [-72.8220013, 43.8553724], [-72.8220228, 43.8553685], [-72.8220263, 43.8553679], [-72.8220285, 43.8553739], [-72.8220383, 43.8554009], [-72.8220388, 43.8554008], [-72.8220463, 43.8553994], [-72.8220678, 43.8553954], [-72.8220761, 43.8553939], [-72.8220973, 43.8553899], [-72.8221059, 43.8553883], [-72.8221268, 43.8553844], [-72.8221357, 43.8553828], [-72.8221513, 43.8553799], [-72.822151, 43.855379], [-72.8221506, 43.855378], [-72.8221454, 43.8553628], [-72.8221431, 43.8553558], [-72.8221381, 43.8553412], [-72.8221355, 43.8553335], [-72.8221307, 43.8553196], [-72.8221279, 43.8553112], [-72.8221234, 43.855298], [-72.8221203, 43.855289], [-72.8221197, 43.8552873], [-72.8221193, 43.8552859], [-72.8220995, 43.8552895], [-72.8220681, 43.8552951], [-72.8220507, 43.8552982], [-72.8220308, 43.8553018], [-72.8220203, 43.8553037], [-72.8219935, 43.8553086], [-72.8219899, 43.8553092], [-72.8219637, 43.8553139], [-72.8219594, 43.8553147], [-72.8219473, 43.8553169], [-72.8219173, 43.8552309], [-72.8217893, 43.8552539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000036000000faec2532983452c06323b5f578ed45405e0ebbef983452c0557df8437ded4540828879fb983452c0439c3d867ded4540a6023807993452c0eff906cb7ded45403bc20e08993452c0d7b738cf7ded4540ff1c8b12993452c0eff906cb7ded45405249f839993452c00d41c4bc7ded4540345e5f90993452c0f5d0e39c7ded4540bd2a61b7993452c0a8d7778f7ded45406a9f330e9a3452c09067976f7ded45405eac5e349a3452c0aeae54617ded45409fe0078c9a3452c0963e74417ded4540fe2d5cb19a3452c0b48531337ded4540d421dc099b3452c09c1551137ded45409faf592e9b3452c04f1ce5057ded45400a63b0879b3452c0a2ec2de57ced45403f3157ab9b3452c055f3c1d77ced45403fa484059c3452c0a8c30ab77ced4540ecbc32149c3452c02b4602b27ced454051f86c1d9c3452c00d2d57e47ced4540cea387469c3452c0073cd5c67ded4540c282a0489c3452c0727cfec57ded45400f9315689c3452c04f0240ba7ded45400f0643c29c3452c00d13b2987ded4540b01413e59c3452c055d91c8c7ded45405068fe3d9d3452c013ea8e6a7ded4540509610629d3452c0c6f0225d7ded454092cab9b99d3452c019c16b3c7ded4540f1170edf9d3452c0ccc7ff2e7ded45404a777c209e3452c0f013ac167ded4540eb573a1f9e3452c0b4571f0f7ded4540c1d88c1d9e3452c0e4dbbb067ded4540a363bd079e3452c0851b3a877ced454074c817fe9d3452c0d2b8814c7ced4540eb121fe99d3452c0f07508d27bed45405c5837de9d3452c02cd670917bed4540686215ca9d3452c05cd0d61c7bed454044e856be9d3452c086f35fd67aed4540af1177ab9d3452c0c72aa5677aed45402c78769e9d3452c074d0251c7aed45406e39f29b9d3452c09217e30d7aed454044ba449a9d3452c06e9d24027aed4540b5a338479d3452c05c8e57207aed45406e2585c39c3452c0eb76514f7aed4540da098a7a9c3452c0f1a952697aed4540809312279c3452c0df9a85877aed45407b4908fb9b3452c0ebd275977aed45409301a08a9b3452c0687e90c07aed45401c89867b9b3452c0e5fb98c57aed4540f27fa20d9b3452c0382806ed7aed4540f26899fb9a3452c0df24bcf37aed45404622d9c89a3452c0a99b30067bed454010e1044b9a3452c0ab03c53478ed4540faec2532983452c06323b5f578ed4540",-72.82201540377358,43.85535336226415)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.5,5.2,-9.9,4.4,0,4.4)
    s.roof_gable(-5.5,5.2,-9.9,4.4,4.4,6.9,axis='v')
    s.walls(-1.8,15.1,4.4,14.9,0,5.4)
    s.roof_gable(-1.8,15.1,4.4,14.9,5.4,7.7,axis='u')
    # stage-2 identity/openings
    W(((-5.5,-9.9),(5.2,-9.9)),[0.167, 0.5, 0.833],1.05,0.9,2.7)
    W(((5.2,4.4),(-5.5,4.4)),[0.167, 0.5, 0.833],1.05,0.9,2.7)
    W(((-5.5,4.4),(-5.5,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.7)
    W(((5.2,-9.9),(5.2,4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.7)
    W(((-1.8,4.4),(15.1,4.4)),[0.125, 0.375, 0.625, 0.875],1.05,0.9,2.5)
    W(((15.1,14.9),(-1.8,14.9)),[0.125, 0.375, 0.625, 0.875],1.05,0.9,2.5)
    W(((-1.8,14.9),(-1.8,4.4)),[0.167, 0.5, 0.833],1.05,0.9,2.5)
    W(((15.1,4.4),(15.1,14.9)),[0.167, 0.5, 0.833],1.05,0.9,2.5)
    s.win(((-5.5,-9.9),(5.2,-9.9)),0.5,1.25,0.25,2.85,'door')
    s.box(-6.7,6.4,-11.1,-9.9,2.7,3.0,mat='roof')
    for u in (-6,-3,0,3,6): s.column(u,-10.9,0,2.7,r=0.09)
    s.box(-6.7,-5.5,-9.9,2,2.7,3.0,mat='roof')
    for v in (-8,-4,0): s.column(-6.5,v,0,2.7,r=0.09)
    # stage-3 materials/refinement
    s.chimney(0,-3,6.3,7.9,w=0.7,mat='roof'); s.band(-5.5,5.2,-9.9,4.4,3.0,3.4,mat='trim',off=0.07)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: Queen Anne wraparound porch + 2-story ell upper windows
    W(((-1.8,4.4),(15.1,4.4)),[0.125,0.375,0.625,0.875],1.05,3.4,5.0)
    W(((15.1,14.9),(-1.8,14.9)),[0.125,0.375,0.625,0.875],1.05,3.4,5.0)
    s.win(((-5.5,-9.9),(5.2,-9.9)),0.5,1.0,4.9,6.1,'arch')  # front gable window
    s.roof_shed_v(-6.8,6.5,-11.25,-9.75,2.8,3.45)  # sloped porch roofs, not slabs
    s.roof_shed_u(-6.85,-5.35,-9.9,2.1,2.8,3.45)
    s.box(-6.7,6.4,-11.1,-9.9,0,0.2,mat='trim'); s.box(-6.7,-5.5,-9.9,2.0,0,0.2,mat='trim')
    for u in (-6,-3,0,3,6):
        s.column(u,-10.9,0.2,2.8,r=0.16)
        s.box(u-0.22,u+0.22,-11.12,-10.68,2.45,2.8,mat='trim')  # turned-work capital block
        s.box(u-0.2,u+0.2,-11.1,-10.7,0.2,0.55,mat='trim')
    for v in (-8,-4,0):
        s.column(-6.5,v,0.2,2.8,r=0.16)
        s.box(-6.72,-6.28,v-0.22,v+0.22,2.45,2.8,mat='trim')
    s.rail(((-6.5,-10.9),(6.2,-10.9)),0.2,1.0,n=20)
    s.rail(((-6.5,-9.9),(-6.5,1.8)),0.2,1.0,n=16)
    s.box(-6.7,6.4,-11.15,-10.95,2.55,2.8,mat='trim')  # porch frieze
    s.box(-6.75,-6.55,-9.9,2.0,2.55,2.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 6.2m from 1.5 stories + ells; Overture height 7.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

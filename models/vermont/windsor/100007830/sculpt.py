#!/usr/bin/env python3
"""Bridgewater Village School (100007830), Bridgewater, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: Bridgewater town report/RFP 2026-12-30.
Evidence: 1912/13 village school opened 1914, wood-frame two floors, concrete foundation, c.13,400 sq ft; additions 1948 (two classrooms) and 1991/92.
Evidence: Debate wood vs brick/one vs two stories resolved as built two-story wood frame; adjacent town offices separate.
Match: confident (point-in-footprint, score 90). Chosen 82e05eb3-e06c-4745-9f6e-d402ea311b24 score 90.0 dist 0.0m.
Footprint problem: footprint merges original + additions; single mass modelled, entrance tower inferred, substitute sources, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 79.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100007830"; NAME='Bridgewater Village School'; GERS="82e05eb3-e06c-4745-9f6e-d402ea311b24"
ANG=79.5; EAVE=6.8; TOTAL=9.8
WALL=[0.88, 0.85, 0.78]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.62428947058822, 43.58819559117647)
FOOTPRINTS=[
 {'gersId': '82e05eb3-e06c-4745-9f6e-d402ea311b24', 'version': 1, 'outline': [[-72.6242112, 43.5881769], [-72.6242005, 43.5882183], [-72.6242003, 43.5882191], [-72.6241931, 43.5882469], [-72.6241919, 43.5882515], [-72.6241864, 43.5882731], [-72.6241862, 43.5882739], [-72.6242006, 43.5882758], [-72.6242397, 43.5882811], [-72.6242824, 43.5882868], [-72.6243003, 43.5882892], [-72.6243195, 43.5882918], [-72.6243401, 43.5882946], [-72.6243567, 43.5882968], [-72.6243799, 43.5882999], [-72.6244013, 43.5883028], [-72.6244198, 43.5883053], [-72.6244385, 43.5883078], [-72.6244612, 43.5883109], [-72.6245252, 43.5880589], [-72.6242967, 43.5880283], [-72.6242932, 43.5880278], [-72.6242898, 43.5880408], [-72.6242893, 43.5880429], [-72.6242843, 43.5880624], [-72.6242819, 43.5880714], [-72.6242773, 43.5880894], [-72.6242746, 43.5881], [-72.6242703, 43.5881164], [-72.6242672, 43.5881286], [-72.6242647, 43.588138], [-72.6242532, 43.5881829], [-72.624242, 43.5881813], [-72.6242227, 43.5881785], [-72.6242112, 43.5881769]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002300000001738813f32752c09fe1726149cb45406669a7e6f22752c051b4bcbc4acb4540d1a9d0e5f22752c0f8b072c34acb4540e3b89dc7f22752c098bca6ac4bcb4540663b95c2f22752c056293dd34bcb4540e9a683abf22752c0ebce6e884ccb454054e7acaaf22752c091cb248f4ccb454030c912e7f22752c09d03159f4ccb45405a17128bf32752c06ead8acb4ccb4540fadd2a3ef42752c091555bfb4ccb454083d83e89f42752c0854b7d0f4dcb454053b0c6d9f42752c0a3c04c254dcb454035c52d30f52752c0eab4c93c4dcb454077e2cd75f52752c0b52b3e4f4dcb4540e7b11cd7f52752c0bb5e3f694dcb45401dc5de30f62752c0971293814dcb454064fe767ef62752c020c88b964dcb454040f7e5ccf62752c0a97d84ab4dcb4540bde71b2cf72752c0afb085c54dcb4540c8618b38f82752c095cf978345cb45400c60257af42752c0adcfe68244cb45405f47776bf42752c0c511b57e44cb45407d8e345df42752c05a5bc2eb44cb454089af1b5bf42752c08f1260fd44cb454000fa2246f42752c0ee00f4a045cb454006ff113cf42752c0415b73ec45cb4540a7c8c628f42752c0e80f728346cb45404eae731df42752c088635ddc46cb45404e976a0bf42752c0e11ef06547cb4540cbfd69fef32752c0cf6b47cc47cb454006a3edf3f32752c076c4211b48cb4540189bb1c3f32752c081c8c79349cb454089b2b794f32752c034cf5b8649cb4540ef7ac443f32752c0ecdade6e49cb454001738813f32752c09fe1726149cb4540",-72.62428947058822,43.58819559117647)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-18.3,10.0,-3.1,15.9,0,6.8)
    s.roof_gable(-18.3,10.0,-3.1,15.9,6.8,9.8,axis='u')
    # stage-2 identity/openings
    W(((-18.3,-3.1),(10.0,-3.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.2)
    W(((10.0,15.9),(-18.3,15.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.2)
    W(((-18.3,15.9),(-18.3,-3.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((10.0,-3.1),(10.0,15.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-18.3,-3.1),(10.0,-3.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.4,6.4)
    W(((10.0,15.9),(-18.3,15.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.4,6.4)
    W(((-18.3,15.9),(-18.3,-3.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4)
    W(((10.0,-3.1),(10.0,15.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4)
    s.win(((-18.3,-3.1),(10.0,-3.1)),0.5,1.25,0.25,2.85,'door')
    s.chimney(6,6,9.2,11.0,w=0.8,mat='roof')
    # stage-3 materials/refinement
    s.band(-18.3,10.0,-3.1,15.9,6.3,6.8,mat='trim',off=0.1)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: entrance tower with open belfry + articulated addition bays
    s.walls(-2.2,1.2,-4.6,-3.1,0,8.6)
    s.band(-2.2,1.2,-4.6,-3.1,8.15,8.6,mat='trim',off=0.12)
    for u in (-2.0,1.0):
        for v in (-4.4,-3.3): s.column(u,v,8.6,10.0,r=0.13)
    for seg in (((-2.2,-4.6),(1.2,-4.6)),((-2.2,-3.1),(1.2,-3.1)),
                ((-2.2,-4.6),(-2.2,-3.1)),((1.2,-4.6),(1.2,-3.1))):
        s.win(seg,0.5,0.9,8.75,9.9,'arch')  # open belfry
    s.pyramid(-0.5,-3.85,2.05,1.25,10.0,11.7,mat='roof')
    s.win(((-2.2,-4.6),(1.2,-4.6)),0.5,1.5,0.15,3.3,'arch')  # entrance
    for u in (-1.55,0.55): s.box(u-0.16,u+0.16,-4.88,-4.6,0,3.7,mat='trim')
    s.box(-1.9,0.9,-4.92,-4.6,3.7,3.95,mat='trim')
    s.steps(((-2.2,-4.6),(1.2,-4.6)),0.5,w=2.2,top=0.4,n=2)
    for uc in (-12.0,5.5):  # projecting bays breaking the long merged block
        s.walls(uc-2.2,uc+2.2,-4.5,-3.1,0,6.8)
        s.roof_gable(uc-2.2,uc+2.2,-4.5,-3.1,6.8,8.3,axis='v')
        W(((uc-2.2,-4.5),(uc+2.2,-4.5)),[0.28,0.72],1.05,1.0,3.2)
        W(((uc-2.2,-4.5),(uc+2.2,-4.5)),[0.28,0.72],1.05,4.4,6.4)
    s.box(-0.15,0.15,-3.35,-3.1,0,6.8,mat='trim')  # addition junction strip
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2 stories; Overture height 8.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

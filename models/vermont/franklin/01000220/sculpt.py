#!/usr/bin/env python3
"""First Congregational Church of Swanton (01000220), Swanton, Franklin County, VT.
Evidence: 1823 church remodelled Italianate 1869, north-facing 3x5-bay pedimented gable-front, red Flemish-bond brick, multicoloured slate roof (Section 7).
Evidence: Projecting central entry, segmental stained-glass windows, bracketed cornice, rear c.1900 brick addition.
Evidence: Central white clock tower, octagonal belfry and spire; photos confirm brick church and tall white spire.
Match: defensible weak match: larger overlapping duplicate 01ca680d chosen over 3d199e9d for 3x5 church + rear addition plan. Chosen 01ca680d-0f9e-493a-ade3-479ab91c360a score 14.8 dist 25.2m.
Footprint problem: duplicate/undersize: overlapping footprints, chosen plan still compact; rear addition merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 22.2 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.10 HELD): white clock tower with octagonal belfry and tall spire, pediment, bracketed cornice, projecting entry, red Flemish-bond brick."""
import sys
from pathlib import Path
REF="01000220"; NAME='First Congregational Church of Swanton'; GERS="01ca680d-0f9e-493a-ade3-479ab91c360a"
ANG=22.2; EAVE=6.8; TOTAL=19.6
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.4, 0.42, 0.5, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-73.12181837307693, 44.91739312307693)
FOOTPRINTS=[
 {'gersId': '01ca680d-0f9e-493a-ade3-479ab91c360a', 'version': 1, 'outline': [[-73.1218374, 44.9173491], [-73.121836, 44.9173495], [-73.1218057, 44.9173582], [-73.1218017, 44.9173593], [-73.121783, 44.9173647], [-73.1217826, 44.9173648], [-73.1217678, 44.9173691], [-73.1217634, 44.9173703], [-73.1217451, 44.9173756], [-73.1217427, 44.9173763], [-73.1216074, 44.9174151], [-73.1216584, 44.9175051], [-73.121875, 44.917442], [-73.1218823, 44.9174399], [-73.1218884, 44.9174381], [-73.1218833, 44.9174291], [-73.1218824, 44.9174276], [-73.1218771, 44.9174183], [-73.1218747, 44.9174141], [-73.1218679, 44.9174022], [-73.1218669, 44.9174006], [-73.1218617, 44.9173914], [-73.1218567, 44.9173826], [-73.1218463, 44.9173645], [-73.1218437, 44.91736], [-73.1218401, 44.9173537], [-73.1218374, 44.9173491]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b000000801b182fcc4752c0edc1ffb16b7546406ede3829cc4752c040c05ab56b754640d97d22aacb4752c0d5db55fe6b75464039865b99cb4752c03a1790076c7546405c8dec4acb4752c09f80dc346c754640330e3f49cb4752c03440b3356c7546402dad2b0bcb4752c0346ec5596c7546406336b7f8ca4752c02e69d6636c754640b0bcf5abca4752c0fe124c906c754640b6c1e4a1ca4752c010502b966c754640e77c676ac84752c0a4ada5db6d75464028525040c94752c0e4349fce70754640cdcccccccc4752c009fd4cbd6e754640851d6bebcc4752c0d345afab6e754640c1f00005cd4752c05ccd959c6e7546406ddb9cefcc4752c0097316516e754640507dd6ebcc4752c0513981446e75464068a89bd5cc4752c03fa07df66d7546406ead8acbcc4752c0d43142d36d754640a93b05afcc4752c0a4236f6f6d754640c17dd3aacc4752c0572a03626d754640a3080495cc4752c0da50d6146d7546401a530b80cc4752c0b17504cb6c754640df686c54cc4752c075012f336c75464050ae8449cc4752c04c546f0d6c754640d9356b3acc4752c0ab2e96d86b754640801b182fcc4752c0edc1ffb16b754640",-73.12181837307693,44.91739312307693)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-3.2,8.0,-4.0,6.7,0,6.8)
    s.roof_gable(-3.2,8.0,-4.0,6.7,6.8,10.8,axis='v')
    s.walls(8.0,16.4,-4.0,6.7,0,5.6)
    s.roof_gable(8.0,16.4,-4.0,6.7,5.6,8.6,axis='u')
    W(((-3.2,-4.0),(8.0,-4.0)),[0.167, 0.5, 0.833],1.2,1.3,5.8,'arch')
    W(((8.0,6.7),(-3.2,6.7)),[0.167, 0.5, 0.833],1.2,1.3,5.8,'arch')
    W(((-3.2,6.7),(-3.2,-4.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.3,5.8,'arch')
    W(((8.0,-4.0),(8.0,6.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.3,5.8,'arch')
    W(((8.0,-4.0),(16.4,-4.0)),[0.167, 0.5, 0.833],1.2,1.0,3.4,'arch')
    W(((16.4,6.7),(8.0,6.7)),[0.167, 0.5, 0.833],1.2,1.0,3.4,'arch')
    W(((8.0,6.7),(8.0,-4.0)),[0.167, 0.5, 0.833],1.2,1.0,3.4,'arch')
    W(((16.4,-4.0),(16.4,6.7)),[0.167, 0.5, 0.833],1.2,1.0,3.4,'arch')
    W(((8.0,-4.0),(16.4,-4.0)),[0.167, 0.5, 0.833],1.2,4.2,5.4,'arch')
    W(((16.4,6.7),(8.0,6.7)),[0.167, 0.5, 0.833],1.2,4.2,5.4,'arch')
    W(((8.0,6.7),(8.0,-4.0)),[0.167, 0.5, 0.833],1.2,4.2,5.4,'arch')
    W(((16.4,-4.0),(16.4,6.7)),[0.167, 0.5, 0.833],1.2,4.2,5.4,'arch')
    s.win(((-3.2,6.7),(-3.2,-4.0)),0.5,1.25,0.25,2.85,'door')
    # central white clock tower, octagonal belfry, tall white spire
    s.box(-4.1,-1.3,-1.5,1.7,0,11.0,mat='trim')
    s.cyl(-2.7,0.1,1.42,11.0,13.7,mat='trim',seg=8)  # octagonal belfry
    s.cone(-2.7,0.1,1.62,13.7,19.6,mat='trim',seg=8)  # tall spire
    s.win(((-4.1,-1.5),(-4.1,1.7)),0.5,1.15,8.3,9.9,'disc')  # clock face
    s.win(((-4.1,-1.5),(-4.1,1.7)),0.5,0.95,11.4,13.3,'arch')  # belfry opening
    s.win(((-3.2,-4.0),(-3.2,6.7)),0.5,1.7,0.3,3.6,'door')
    s.brackets(((-3.2,-4.0),(-3.2,6.7)),6.7,n=7); s.brackets(((-3.2,-4.0),(8.0,-4.0)),6.7,n=8); s.brackets(((8.0,6.7),(-3.2,6.7)),6.7,n=8)
    s.band(-3.2,8.0,-4.0,6.7,6.35,6.8,mat='trim',off=0.09); s.win(((-4.0,-1.6),(-1.4,-1.6)),0.5,1.0,7.4,9.4,'arch')
    # pedimented gable front + projecting central entry
    s.B.g.triangle('trim',P(T(-3.35,-4.0),6.8),P(T(-3.35,6.7),6.8),P(T(-3.35,1.35),10.8))
    s.box(-4.6,-3.2,-0.6,3.3,0,4.3,mat='wall'); s.roof_gable(-4.6,-3.2,-0.6,3.3,4.3,5.5,axis='u',over=0.15)
    s.win(((-4.6,-0.6),(-4.6,3.3)),0.5,1.6,0.25,3.5,'door')
    s.band(8.0,16.4,-4.0,6.7,5.25,5.6,mat='trim',off=0.08)  # rear addition cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.8m/spire 17.5m from photos; Overture height 8.8m under-reads spire.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

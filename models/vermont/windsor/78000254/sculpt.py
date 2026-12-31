#!/usr/bin/env python3
"""Hartness House (78000254), Springfield, Windsor County, VT.
Evidence: 1904 Shingle Style house, T-shaped 2.5-story gable-roof wood frame, main facade south, fieldstone ground floor, shingled upper levels (Section 7).
Evidence: Recessed entrance porch segmental fieldstone arch, two-story three-part bay, semicircular bay conical shingled roof, cross-gables, wall dormer neo-Palladian window.
Evidence: Rear additions/ells for inn/restaurant (ballroom, guest wing) merged in footprint. Photos viewed.
Match: confident-ish (named Hartness House/Museum, polygon, score 42.7; NRHP point 269m off polygon centroid). Chosen ccca95f6-883a-4ee2-9c02-47963bb4139d score 42.7 dist 269.8m.
Footprint problem: severely merged footprint 2243m2 incl. inn additions; historic main block modelled at south portion, additions as flat wings, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000254"; NAME='Hartness House'; GERS="ccca95f6-883a-4ee2-9c02-47963bb4139d"
ANG=-5.2; EAVE=7.4; TOTAL=11.0
WALL=[0.58, 0.5, 0.44]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="shingle"
ANCHOR=(-72.47765721090909, 43.30180269272727)
FOOTPRINTS=[
 {'gersId': 'ccca95f6-883a-4ee2-9c02-47963bb4139d', 'version': 1, 'outline': [[-72.4777499, 43.301535], [-72.4773413, 43.3015079], [-72.4773207, 43.3015148], [-72.4773237, 43.3015829], [-72.4773568, 43.3016075], [-72.4773607, 43.3016191], [-72.4773837, 43.3016278], [-72.477419, 43.3016312], [-72.4774173, 43.3017148], [-72.4774318, 43.3017153], [-72.4774212, 43.30178], [-72.477502, 43.3017846], [-72.4774728, 43.3019682], [-72.4775385, 43.301976], [-72.477468, 43.3022471], [-72.4776385, 43.3022636], [-72.4775988, 43.3024817], [-72.4778014, 43.3025012], [-72.4778499, 43.3022345], [-72.477612, 43.3022116], [-72.4776697, 43.3020079], [-72.4775961, 43.3020035], [-72.4776016, 43.3019826], [-72.4776468, 43.301748], [-72.4776144, 43.3017457], [-72.4776196, 43.3016782], [-72.4776298, 43.3016772], [-72.4776403, 43.3016735], [-72.4776478, 43.301669], [-72.477655, 43.3016614], [-72.4777106, 43.301668], [-72.4777081, 43.3016831], [-72.4777202, 43.3016842], [-72.4777093, 43.3017659], [-72.4777479, 43.3017705], [-72.4777477, 43.3017785], [-72.477695, 43.301771], [-72.4776622, 43.3019547], [-72.4778209, 43.3019697], [-72.4778528, 43.3017918], [-72.4777771, 43.3017846], [-72.4777826, 43.3017541], [-72.4778103, 43.3017568], [-72.4778225, 43.3017703], [-72.4778319, 43.3017723], [-72.477848, 43.3017726], [-72.4778557, 43.3017701], [-72.4778609, 43.3017647], [-72.4778616, 43.3017548], [-72.4778575, 43.3017468], [-72.4778493, 43.3017388], [-72.4778565, 43.3016906], [-72.4778372, 43.3016891], [-72.4778504, 43.301601], [-72.4777413, 43.3015923], [-72.4777499, 43.301535]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000038000000b50a5174931e52c0b8cce9b298a64540ee2186c28c1e52c029fe94cf97a645400c0d1f6c8c1e52c047a1760998a64540c446b4788c1e52c03444ba449aa645407c2189038d1e52c03a5d16139ba6454053b9e4138d1e52c0ab2c65749ba645402fc95c748d1e52c03f4860bd9ba645404cdf6b088e1e52c004bae5d99ba64540db824a018e1e52c00e5c2f979ea6454082c41b3e8e1e52c0f619619b9ea64540b11aa6118e1e52c01f4b1fbaa0a6454093718c648f1e52c0ddb7b5e0a0a64540b12e13ea8e1e52c04bb7dbe4a6a645402d05a4fd8f1e52c0a5164a26a7a64540bd38f1d58e1e52c0cae77008b0a64540df3312a1911e52c0b862da92b0a64540f7a68efa901e52c0ba9168b8b7a64540eabe524c941e52c01980fc5bb8a645406639bf17951e52c0889cbe9eafa64540560bec31911e52c0653ca5deaea6454092f2ee23921e52c01bd1e231a8a645409e8c3bef901e52c086e3f90ca8a645401b214d06911e52c0047ba75da7a645408042e2c3911e52c014d1afad9fa645405006fd3b911e52c0b49a649a9fa645406e7bcc51911e52c0447529649da6454015a6947c911e52c074f9c55b9da645401bf09ea8911e52c0f148bc3c9da64540680014c8911e52c0c79bfc169da6454056f146e6911e52c098bb3bd79ca64540f6fc7acf921e52c0f71f990e9da6454032a2fec4921e52c0c120448d9da64540dee8bef7921e52c0265c7e969da64540af1f07ca921e52c025c6d743a0a64540e48eed6b931e52c0e4326e6aa0a645404fcf166b931e52c066118aada0a645409d9d0c8e921e52c0ccf09f6ea0a6454044e27904921e52c0cfaf9c73a6a6454019b61c9e941e52c004f170f1a6a645405413e923951e52c0b9991b1da1a64540c6d166e6931e52c0ddb7b5e0a0a64540436678fd931e52c08a77dbe09fa64540490ca771941e52c03dac81f79fa64540c0b2d2a4941e52c0bab3c068a0a6454013df3fcc941e52c05bab8779a0a64540601dc70f951e52c019ea0b7ca0a6454043ed1230951e52c090341367a0a645406062e245951e52c02bcbc639a0a64540e900d248951e52c09cb4bae69fa645407ea99f37951e52c019d69ea39fa64540a8fa3a15951e52c097f782609fa6454096eb6d33951e52c05c412ecc9da64540fbb37ae2941e52c0a30799bf9da645405a18d819951e52c06fb88fdc9aa64540b5dc3e50931e52c0db9c94939aa64540b50a5174931e52c0b8cce9b298a64540",-72.47765721090909,43.30180269272727)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-16.0,4.3,-14.6,2.6,0,7.4)
    s.roof_gable(-16.0,4.3,-14.6,2.6,7.4,11.0,axis='u')
    s.walls(2.7,20.2,-17.1,19.9,0,7.0,mat='trim')
    s.box(2.7,20.2,-17.1,19.9,7.0,7.5,mat='roof')
    s.walls(-19.8,13.2,16.7,50.9,0,6.6,mat='trim')
    s.box(-19.8,13.2,16.7,50.9,6.6,7.1,mat='roof')
    # openings / identity features
    W(((-16.0,-14.6),(4.3,-14.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.4)
    W(((4.3,2.6),(-16.0,2.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.4)
    W(((-16.0,2.6),(-16.0,-14.6)),[0.167, 0.5, 0.833],1.05,1.0,3.4)
    W(((4.3,-14.6),(4.3,2.6)),[0.167, 0.5, 0.833],1.05,1.0,3.4)
    W(((-16.0,-14.6),(4.3,-14.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.6,7.0)
    W(((4.3,2.6),(-16.0,2.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.6,7.0)
    W(((-16.0,2.6),(-16.0,-14.6)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((4.3,-14.6),(4.3,2.6)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((2.7,-17.1),(20.2,-17.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((20.2,19.9),(2.7,19.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((2.7,19.9),(2.7,-17.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.2)
    W(((20.2,-17.1),(20.2,19.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.2)
    W(((2.7,-17.1),(20.2,-17.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((20.2,19.9),(2.7,19.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((2.7,19.9),(2.7,-17.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.4,6.8)
    W(((20.2,-17.1),(20.2,19.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.4,6.8)
    W(((-19.8,16.7),(13.2,16.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.0)
    W(((13.2,50.9),(-19.8,50.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.0)
    W(((-19.8,50.9),(-19.8,16.7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.0)
    W(((13.2,16.7),(13.2,50.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.0)
    W(((-19.8,16.7),(13.2,16.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.0,6.4)
    W(((13.2,50.9),(-19.8,50.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.0,6.4)
    W(((-19.8,50.9),(-19.8,16.7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.0,6.4)
    W(((13.2,16.7),(13.2,50.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.0,6.4)
    s.win(((-16.0,-14.6),(4.3,-14.6)),0.5,1.25,0.25,2.85,'door')
    s.band(-16.0,4.3,-14.6,2.6,0,3.4,mat='accent',off=0.14)
    s.cyl(-13.5,-13.0,2.0,0,4.6,mat='wall',seg=12); s.cone(-13.5,-13.0,2.5,4.6,6.8,mat='roof',seg=12)
    s.dormer(-6,-14.2,'S',8.2,w=2.2,h=2.0,depth=1.8)
    s.chimney(-2,-6,10.4,12.2,w=0.9,mat='accent')
    # materials / refinement
    s.band(-16.0,4.3,-14.6,2.6,7.0,7.4,mat='trim',off=0.1)

    # stage-5 fix: inn wings as light additions; cross-gables, wall dormer,
    # fieldstone-arch porch, three-part bay on the historic block
    s.band(2.7,20.2,-17.1,19.9,6.55,7.0,mat='accent',off=0.12)
    s.band(-19.8,13.2,16.7,50.9,6.15,6.6,mat='accent',off=0.12)
    for u in (-12.0,-1.0):
        s.walls(u,u+5.0,-15.1,-13.4,0,7.4)
        s.roof_gable(u,u+5.0,-15.1,-6.0,7.4,10.3,axis='v',over=0.2)
        s.win(((u,-15.12),(u+5.0,-15.12)),0.5,1.1,4.6,7.0)
        s.win(((u,-15.12),(u+5.0,-15.12)),0.5,1.1,1.0,3.4)
    s.box(-7.6,-4.2,-15.3,-14.4,7.2,9.7,mat='wall')
    s.roof_gable(-7.6,-4.2,-15.3,-13.6,9.7,10.9,axis='v',gable='trim',over=0.12)
    for t in (0.22,0.5,0.78):
        s.win(((-7.6,-15.32),(-4.2,-15.32)),t,0.85,7.7,9.4,'arch' if t==0.5 else 'rect')
    s.win(((-16.0,-14.62),(4.3,-14.62)),0.5,2.3,0.15,3.7,'arch')
    for u in (-7.3,-4.4): s.box(u-0.42,u+0.42,-15.25,-14.55,0,3.9,mat='accent')
    s.box(-7.75,-3.95,-15.3,-14.5,3.9,4.25,mat='accent')
    s.walls(0.6,4.1,-16.3,-14.6,0,6.9)
    s.roof_shed_v(0.6,4.1,-16.3,-14.6,6.9,7.5)
    for h0,h1 in ((1.0,3.4),(4.4,6.6)):
        for t in (0.2,0.5,0.8): s.win(((0.6,-16.32),(4.1,-16.32)),t,0.9,h0,h1)
    s.band(-16.0,4.3,-14.6,2.6,3.4,3.75,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 11.0m; Overture height 11.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

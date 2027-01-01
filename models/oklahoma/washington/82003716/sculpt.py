#!/usr/bin/env python3
"""LaQuinta (82003716), 2201 Silver Lake Rd., Bartlesville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1932 La Quinta two-story Spanish Colonial Revival stucco mansion, red-tile low hipped roof, four courtyards, overall 290x185ft, second story only above south half east/south of Formal Courtyard, casement windows, iron balconets, east bay breakfast room, dominant three-tiered pierced tower with cupola, widow's walks, five pierced chimneys. Photo viewed (west front tower).
MATCH: score 53.9 dist 2.1m name 'La Quinta Mansion' area 1318.7 margin 53.9; 67-pt courtyard outline complex, model south 2-story block+tower+1-story wings simplified. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 50.0m, v north depth 73.1m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003716"; NAME="LaQuinta"; GERS="60c60f06-a73e-423c-9c21-c66c6ee46db4"
ANG=0; EAVE=7.4; TOTAL=10.2; W=50.0; D=73.1
WALL=[0.88, 0.84, 0.78, 1]; ROOF=[0.56, 0.3, 0.22, 1]; ACCENT=[0.25, 0.24, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-95.95853590,36.71777300)
FOOTPRINTS=[
 {'gersId': '60c60f06-a73e-423c-9c21-c66c6ee46db4', 'version': 1, 'outline': [[-95.9582931, 36.7180639], [-95.9582932, 36.7180879], [-95.9584293, 36.7180876], [-95.9584292, 36.7180704], [-95.9585087, 36.7180701], [-95.9585085, 36.7180173], [-95.9584833, 36.7180173], [-95.9584832, 36.718], [-95.958507, 36.7179999], [-95.9585063, 36.7178916], [-95.9584915, 36.7178917], [-95.9584913, 36.7178738], [-95.9585059, 36.7178737], [-95.9585051, 36.7177889], [-95.9585038, 36.7176608], [-95.9585321, 36.7176352], [-95.9587178, 36.7176354], [-95.9587176, 36.7177889], [-95.9585376, 36.7177887], [-95.9585374, 36.7178956], [-95.9586797, 36.7178957], [-95.9586797, 36.7179027], [-95.9587356, 36.7179026], [-95.9587356, 36.7178948], [-95.958803, 36.7178947], [-95.9588028, 36.7177898], [-95.9587922, 36.7177898], [-95.9587917, 36.7176348], [-95.9588321, 36.7176347], [-95.9588319, 36.7175613], [-95.9587347, 36.7175615], [-95.9587347, 36.7175684], [-95.958684, 36.7175686], [-95.9586834, 36.7174706], [-95.9586772, 36.7174707], [-95.9586769, 36.7174267], [-95.9586701, 36.7174267], [-95.9586117, 36.717427], [-95.9586119, 36.7174503], [-95.958612, 36.7174705], [-95.9586029, 36.7174706], [-95.9586033, 36.7175211], [-95.9585631, 36.7175213], [-95.9584812, 36.7175216], [-95.9584816, 36.7175672], [-95.9584651, 36.7175673], [-95.9584653, 36.7175984], [-95.9584655, 36.7176242], [-95.9584282, 36.7176244], [-95.958429, 36.71775], [-95.9584154, 36.7177496], [-95.9583981, 36.7177626], [-95.958398, 36.7177849], [-95.9584153, 36.7177971], [-95.9584292, 36.7177969], [-95.9584295, 36.717845], [-95.9584297, 36.7178681], [-95.9582715, 36.7178687], [-95.9582718, 36.7179197], [-95.9583949, 36.7179192], [-95.9584063, 36.7179192], [-95.9584063, 36.7179073], [-95.9584377, 36.7179072], [-95.958438, 36.7180115], [-95.9584297, 36.7180115], [-95.958293, 36.7180118], [-95.9582931, 36.7180639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000043000000e11e95ac54fd57c017789384e95b4240ab7e00ad54fd57c0a013e74dea5b4240cec1d8e756fd57c0e1d4624bea5b424003626de756fd57c0e21c1abbe95b42409ddbdf3458fd57c023de95b8e95b4240081c093458fd57c02abbaafde75b4240c7d056ca57fd57c02abbaafde75b4240fd70ebc957fd57c096438b6ce75b42402c7fbe2d58fd57c00184b46be75b4240a3e0ce2a58fd57c05c0938dfe35b42409d7fbbec57fd57c0f1c80ee0e35b424009c0e4eb57fd57c0dfd3e649e35b42407a61212958fd57c04a141049e35b42402663c62558fd57c04677b581e05b4240df85522058fd57c083cf204fdc5b4240a36a059758fd57c0ad3a6178db5b4240f545e7a15bfd57c0d7b90e7adb5b4240608610a15bfd57c04677b581e05b424020ff16ae58fd57c01cf80780e05b42408b3f40ad58fd57c09df8c500e45b4240b4b519025bfd57c032b89c01e45b4240b4b519025bfd57c0e51a553ce45b4240b3e08fec5bfd57c0505b7e3be45b4240b3e08fec5bfd57c0f7fb0ffae35b4240a11342075dfd57c0623c39f9e35b42400c546b065dfd57c081334289e05b42403caaf5d95cfd57c081334289e05b424048cbdcd75cfd57c05a3c0675db5b4240b8f64f815dfd57c0c57c2f74db5b4240243779805dfd57c00830760cd95b42409582c9e85bfd57c032af230ed95b42409582c9e85bfd57c04f520548d95b4240b4cc22145bfd57c079d1b249d95b4240f58d9e115bfd57c0b66b9d13d65b4240ef5a9df75afd57c04b2b7414d65b4240903b5bf65afd57c07be35aa3d45b4240ccc9d5d95afd57c07be35aa3d45b42400844e3e459fd57c03a22dfa5d45b42409c03bae559fd57c0b1805369d55b4240676325e659fd57c021acc612d65b42407356fabf59fd57c0b66b9d13d65b42409cd5a7c159fd57c050583dbbd75b4240c1690b1959fd57c07ad7eabcd75b42402cf587c157fd57c038166fbfd75b4240567435c357fd57c05557f43dd95b4240dfb6007e57fd57c0ea16cb3ed95b42407476d77e57fd57c0bad4ad43da5b42400936ae7f57fd57c0bae81a1cdb5b42401ba43be356fd57c0e367c81ddb5b42406ea296e656fd57c01d5a643bdf5b4240e6be8bad56fd57c0c95b0938df5b42401b03fc6456fd57c05ea516a5df5b424051a3906456fd57c004882760e05b42401b5f20ad56fd57c0f2d47ec6e05b424003626de756fd57c0c955d1c4e05b42406281afe856fd57c06e4c4f58e25b4240f74086e956fd57c0bb2b161ae35b4240164cfc5154fd57c038a91e1fe35b4240766b3e5354fd57c0bb53f0cae45b4240ce09905756fd57c0d295bec6e45b4240f1b1608756fd57c0d295bec6e45b4240f1b1608756fd57c0a387eb62e45b42403930140b57fd57c00ec81462e45b4240984f560c57fd57c0725303cde75b4240f74086e956fd57c0725303cde75b424016bf29ac54fd57c0309287cfe75b4240e11e95ac54fd57c017789384e95b4240",-95.95853590,36.71777300)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-18,18,-D2+8,-D2+24,0,EAVE); s.roof_hip(-18,18,-D2+8,-D2+24,EAVE,10.0,inset=7,over=0.6)
    s.walls(-22,-14,-D2+24,D2-6,0,4.2); s.roof_hip(-22,-14,-D2+24,D2-6,4.2,6.0,inset=3,over=0.5)
    s.walls(14,22,-D2+24,D2-6,0,4.2); s.roof_hip(14,22,-D2+24,D2-6,4.2,6.0,inset=3,over=0.5)
    s.walls(-22,22,D2-12,D2-6,0,4.2); s.roof_hip(-22,22,D2-12,D2-6,4.2,6.2,inset=8,over=0.5)
    #STAGE2
    for i in range(9):
        t=(i+0.5)/9; s.win(((-18,-D2+8),(18,-D2+8)),t,1.4,1.1,3.4); s.win(((-18,-D2+8),(18,-D2+8)),t,1.4,4.6,6.9)
    s.win(((-18,-D2+8),(18,-D2+8)),0.5,2.2,0.25,3.6,'arch')
    for t in (.2,.4,.6,.8): s.win(((-22,-D2+24),(-22,D2-6)),t,1.2,1.1,3.2); s.win(((22,D2-6),(22,-D2+24)),t,1.2,1.1,3.2)
    #STAGE3
    s.box(-3.2,3.2,-D2+13,-D2+19.4,0,10.5,mat='wall'); s.box(-3.8,3.8,-D2+12.4,-D2+20,10.5,11.0,mat='trim')
    s.box(-2.3,2.3,-D2+14,-D2+18.6,11.0,14.2,mat='wall'); s.pyramid(0,-D2+16.3,2.9,2.9,14.2,16.4,mat='roof')
    s.win(((-3.2,-D2+13),(3.2,-D2+13)),0.5,2.4,7.8,10.2,'arch'); s.win(((-2.3,-D2+14),(2.3,-D2+14)),0.5,1.6,11.6,13.8,'arch')
    for u,v,h0 in ((-14,-D2+12,5.4),(14,-D2+12,5.4),(-18,D2-9,3.6),(18,D2-9,3.6),(8,-D2+20,6.4)): s.chimney(u,v,h0,h0+3.3,0.85)
    s.band(-18,18,-D2+8,-D2+24,6.95,7.4,mat='trim',off=0.14); s.steps(((-18,-D2+8),(18,-D2+8)),0.5,w=3.4,top=0.4,n=3)

    #STAGE5 fix: pierced tower tiers/cupola, chimney seating, south mass, widow's walks
    for seg in (((-3.2,-D2+13),(3.2,-D2+13)),((-2.3,-D2+14),(2.3,-D2+14))):
        s.win(seg,0.25,1.3,7.8 if seg[0][0]==-3.2 else 11.6,10.2 if seg[0][0]==-3.2 else 13.8,'arch')
        s.win(seg,0.75,1.3,7.8 if seg[0][0]==-3.2 else 11.6,10.2 if seg[0][0]==-3.2 else 13.8,'arch')
    for u in (-1.7,1.7):
        for v in (-D2+14.6,-D2+17.9): s.column(u,v,14.2,15.4,0.16)  # cupola columns
    s.pyramid(0,-D2+16.3,2.3,2.3,15.4,17.2,mat='roof'); s.column(0,-D2+16.3,17.2,18.0,0.06,mat='accent')
    for i in range(9):  # south two-storey mass: balconets under upper casements
        u=-16+i*4; s.rail(((u-0.9,-D2+7.65),(u+0.9,-D2+7.65)),4.35,5.0,n=5)
    s.rail(((-16,-D2+10),(16,-D2+10)),9.9,10.45,n=17)  # widow's walk, south roof
    for t in (.25,.5,.75): s.win(((-14,-D2+24),(14,-D2+24)),t,1.3,1.1,3.2)  # courtyard-facing casements

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

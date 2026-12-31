#!/usr/bin/env python3
"""El Dorado Lodge (100009580), 6400 E. El Dorado Circle, Tucson.
Evidence: El Dorado Lodge/Stone Ashley 1934-36 Grosvenor Atterbury Italian Renaissance Revival, large 2-story + partial 3rd story 1949, native fieldstone + hand-hewn brick horizontal alternating bands, flat roof all stories, east two-story front three-arched loggia portico full length + covered second-story porch, arched picture + iron casement windows heavy wood lintels east, rectangular/arched picture windows south/west, heavy handmade wood entry door colored/leaded glass (modelled dark), iron gates/grilles. NPS PDFs not digitized; City of Tucson nomination draft Section 7 used. Bathhouse/B Building contributing but not modelled (main building only).
MATCH: identity_held: score 39.8, dist 0.2m, area 2000.4m2 merged complex footprint (82x68m incl terraces/contributing buildings); main lodge shrunk to ~38x20m offset toward NRHP point in SE portion, not centred on merged anchor. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36m at 0deg, v depth 18m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100009580"; NAME='El Dorado Lodge'; GERS="38b0aae4-0e43-4ce9-8fda-42f0656648bf"
ANG=0; EAVE=7.2; TOTAL=9.6; W=36; D=18
WALL=[0.61, 0.47, 0.35, 1]; ROOF=[0.49, 0.27, 0.19, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="ashlar"
ANCHOR=(-110.85468592,32.23855840)
FOOTPRINTS=[
 {'gersId': '38b0aae4-0e43-4ce9-8fda-42f0656648bf', 'version': 2, 'outline': [[-110.8551128, 32.2384965], [-110.8551064, 32.2384831], [-110.8549818, 32.238526], [-110.8549575, 32.2384699], [-110.8549024, 32.2384872], [-110.85491, 32.2385044], [-110.8548857, 32.2384933], [-110.854865, 32.2384861], [-110.8548434, 32.2384812], [-110.8548236, 32.2384784], [-110.8548017, 32.2384784], [-110.8547895, 32.2384794], [-110.8547799, 32.2384598], [-110.8546959, 32.2384899], [-110.8547303, 32.238558], [-110.8546681, 32.2385793], [-110.8546398, 32.2385228], [-110.8545644, 32.238548], [-110.8545354, 32.2384887], [-110.8545148, 32.2384952], [-110.8544653, 32.238395], [-110.8544884, 32.2383865], [-110.8544651, 32.2383372], [-110.8545534, 32.2383062], [-110.8545187, 32.2382378], [-110.8544405, 32.2382642], [-110.8544379, 32.2382591], [-110.8544074, 32.2382696], [-110.854412, 32.2382783], [-110.854357, 32.2382975], [-110.8544201, 32.2384318], [-110.854286, 32.2384786], [-110.8543159, 32.2385392], [-110.8542387, 32.2385668], [-110.8543131, 32.2387234], [-110.8545312, 32.2386476], [-110.8545627, 32.2387155], [-110.8545806, 32.23871], [-110.8546098, 32.2387704], [-110.854537, 32.2387952], [-110.8545596, 32.2388407], [-110.8547133, 32.2387859], [-110.8547461, 32.2388519], [-110.8547805, 32.2388394], [-110.8547606, 32.2387992], [-110.8547861, 32.2387893], [-110.8547745, 32.2387661], [-110.854795, 32.2387591], [-110.8547805, 32.2387306], [-110.8548621, 32.2387012], [-110.8548783, 32.2386935], [-110.8548908, 32.2386852], [-110.854901, 32.2386747], [-110.8549105, 32.2386613], [-110.8549162, 32.2386503], [-110.854916, 32.2386195], [-110.8550773, 32.2385656], [-110.8551128, 32.2384965]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003a0000000699092bbab65bc0f0daa50d871e40406ba63110bab65bc009933d9d861e4040376b9505b8b65bc0739f1c05881e4040137ea99fb7b65bc04aca822e861e404067518eb8b6b65bc0df41a2bf861e40407fc16ed8b6b65bc0def9ea4f871e40405bd48272b6b65bc056e8cdf2861e4040af5fb01bb6b65bc07a0668b6861e4040e48c17c1b5b65bc0fd5a4d8d861e404056760b6eb5b65bc0b566d075861e40402c843012b5b65bc0b566d075861e4040b5dd04dfb4b65bc086e2337e861e4040cdf1c0b6b4b65bc09234c9d9851e40409ea16e56b3b65bc0917648d6861e40409e59b7e6b3b65bc07e198c11891e4040ce9bd4e1b2b65bc0548039c4891e40400ab7216bb2b65bc0d8ac44ea871e4040db94e12eb1b65bc05b43a9bd881e40408e113fb5b0b65bc0977b37cc861e4040acfcd75eb0b65bc06220be02871e404047c4398fafb65bc0d44334ba831e4040ed331df0afb65bc069a7e672831e4040b204638eafb65bc0c9b557d5811e4040e16bbe00b1b65bc08eb74bd1801e40408294336fb0b65bc0e3d583937e1e40402ff83427afb65bc06067f9707f1e4040a03d4d1cafb65bc0b93c31467f1e4040771d609caeb65bc0c5d0459e7f1e4040d653abafaeb65bc059ec40e77f1e4040f486fbc8adb65bc0fa9b5088801e4040e2a2a4d1aeb65bc0c8a9e7ee841e404090db2f9facb65bc0dfe57d77861e4040fbbc981cadb65bc03168d773881e404090decbd8abb65bc0a8f45d5b891e4040d742da10adb65bc01ce5057d8e1e4040585aa1a3b0b65bc06ba22a018c1e40406a38c027b1b65bc02ec6c03a8e1e4040f332d472b1b65bc0349d9d0c8e1e4040d5754dedb1b65bc05da04907901e4040340ef5bbb0b65bc08c3853d7901e4040e79ebf1ab1b65bc014ba0155921e404033bd699fb3b65bc07b9f4f89901e40408c78fc28b4b65bc0328bf5b2921e40408c3045b9b4b65bc086ff194a921e404033bacd65b4b65bc0ce27e1f8901e4040d324c2d0b4b65bc03f11d5a5901e40401bbd1aa0b4b65bc05d7237e38f1e4040327216f6b4b65bc0ab0f7fa88f1e40408c3045b9b4b65bc0f8c66bb98e1e4040c185860fb6b65bc00bc2cbc28d1e4040d8237953b6b65bc0462234828d1e4040afe9e687b6b65bc00505943c8d1e40405514afb2b6b65bc0f9707fe48c1e404073a087dab6b65bc0112917748c1e404085f46ff2b6b65bc01ed7d0178c1e4040f03499f1b6b65bc00c5872158b1e404054c32396b9b65bc0aef94c51891e40400699092bbab65bc0f0daa50d871e4040",-110.85468592,32.23855840)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: main lodge shrunk/compact within merged complex footprint,
    # east three-arched loggia deep + pier-supported, stone/brick bands stronger.
    pwalls(s,-8,24,-13,5,0,7.2); flat(s,-8,24,-13,5,7.4)              # main lodge (centre u=8,v=-4)
    pwalls(s,-2,18,-9,1,7.2,9.4); flat(s,-2,18,-9,1,9.6)              # partial third, set back
    for z in (1.55,3.35,5.15): s.band(-8,24,-13,5,z,z+0.5,mat='roof',off=0.09)   # brick bands
    for z in (2.45,4.25,6.05): s.band(-8,24,-13,5,z,z+0.38,mat='trim',off=0.07)  # stone bands
    # east loggia: deep portico, three large arches between wall piers, porch above supported
    pwalls(s,24,27.6,-12,4,0,3.7); s.box(23.8,27.8,-12.2,4.2,3.7,3.98,mat='trim')
    for t in (0.19,0.5,0.81): s.win(((27.6,-12),(27.6,4)),t,3.1,0.22,3.45,'arch')
    for v in (-12,-6.7,-1.3,4): s.box(27.35,27.85,v-0.45,v+0.45,0,3.7,mat='wall')  # loggia piers
    s.win(((24,-6),(24,0)),0.5,2.0,0.2,3.4,'door')                     # heavy wood entry, dark
    for v in (-11,-4,3): s.column(27.3,v,3.98,6.85,0.17,mat='trim')
    s.box(23.8,27.8,-12.2,4.2,6.85,7.12,mat='trim'); s.rail(((27.65,-12),(27.65,4)),3.98,4.88,n=15)
    for t in (0.2,0.5,0.8): s.win(((24,-12),(24,4)),t,2.4,4.35,6.55)   # upper east windows behind porch
    # south/west/north arched picture + casement windows, regular by floor
    for fl,z in ((0,0.85),(1,4.35)):
        kind='arch' if fl==0 else 'rect'
        for seg in (((-8,5),(24,5)),((24,-13),(-8,-13))):
            for t in (0.13,0.32,0.5,0.68,0.87): s.win(seg,t,1.8,z,z+2.15,kind)
        for t in (0.3,0.7): s.win(((-8,-13),(-8,5)),t,1.8,z,z+2.15,kind)
    for t in (0.25,0.55,0.85): s.win(((-2,1),(18,1)),t,1.7,7.75,9.05)
    for t in (0.35,0.7): s.win(((18,-9),(-2,-9)),t,1.7,7.75,9.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from nomination stories/dimensions and text proportion; Overture height 4.9701642990112305 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

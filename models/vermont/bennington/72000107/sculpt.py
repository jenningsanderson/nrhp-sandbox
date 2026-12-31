""" Equinox House (72000107), Manchester, Bennington County, VT.
Two white 3-story clapboard main buildings, long sides parallel to Main St/green, connected by enclosed second-story bridge; north building flat-roofed with stepped wood tower at each end (Sec.7).
South building (former Taconic/Munson's Tavern) gabled roof in several levels, large west wing; two-story veranda with tapered fluted/square columns across street elevations of both.
Match: matched score 47.7, 9.0m, name 'Equinox Resort'; second candidate is part of same complex. Footprint problem: merged resort footprint includes west wings and later Equinox Resort additions; historic pair + veranda modelled, sub-mass identity approximate.
Frame u at 77.3 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='72000107'; NAME='Equinox House'; GERS='24727f13-2f3b-453c-aa81-534036d619e8'
ANG=77.3; EAVE=11.2; TOTAL=16.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.0729405340909,43.16236742727273)
FOOTPRINTS=[{"gersId":'24727f13-2f3b-453c-aa81-534036d619e8',"version":1,"outline":[[-73.073263, 43.1625314], [-73.0732758, 43.1623993], [-73.0732981, 43.1624], [-73.07332, 43.1623984], [-73.0733401, 43.162392], [-73.0733565, 43.1623814], [-73.0733676, 43.1623676], [-73.0733724, 43.162352], [-73.0733703, 43.162336], [-73.0733615, 43.1623213], [-73.0733469, 43.1623093], [-73.073328, 43.1623012], [-73.0733066, 43.1622978], [-73.0732862, 43.1622972], [-73.0732932, 43.1622413], [-73.0731463, 43.1622331], [-73.0731431, 43.1622691], [-73.0728942, 43.1622536], [-73.0728755, 43.1622524], [-73.0727813, 43.1622466], [-73.0725924, 43.1622383], [-73.0726044, 43.1620927], [-73.0725173, 43.1620906], [-73.0725147, 43.1621232], [-73.0724773, 43.1621216], [-73.0724698, 43.1622044], [-73.0723305, 43.162196], [-73.0723259, 43.162301], [-73.0723566, 43.1623029], [-73.0723533, 43.1623305], [-73.0723444, 43.1624165], [-73.0723094, 43.1624143], [-73.0722982, 43.162537], [-73.072517, 43.1625495], [-73.0725295, 43.1624335], [-73.0728606, 43.1624485], [-73.0730779, 43.1624571], [-73.0730755, 43.1624785], [-73.0731034, 43.1624802], [-73.0730738, 43.1627414], [-73.0731653, 43.1627469], [-73.0732409, 43.1627509], [-73.0732571, 43.1625865], [-73.0732617, 43.1625438], [-73.073263, 43.1625314]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000002d00000070404b57b04452c05bc933d4cd944540a625fb8cb04452c057321180c9944540f99683eab04452c0696ff085c994454022895e46b14452c01c768478c994454010bfac9ab14452c0e690d442c9944540bd1c76dfb14452c0463de9e9c894454081a5040eb24452c00bf72576c8944540759b2622b24452c0583849f3c7944540dabf5719b24452c0537b116dc794454046d26ef4b14452c0dc78c1f1c6944540d53032b7b14452c017ab178dc69445406478ec67b14452c0000d2549c69445402e652a0eb14452c03b9b9f2cc6944540e10f9ab8b04452c0be1d9727c69445403a41f6d5b04452c0bfc7aa52c4944540b394d16dae4452c0136ae10dc4944540659b6560ae4452c060d3de3bc59445405b446f4caa4452c042d4d8b9c49445407f4b00fea94452c048d9c7afc4944540aad0e572a84452c09071207fc49445400bfc975aa54452c04e548039c4944540ede2ec8ca54452c0ceb51e74bf9445403bf9991fa44452c098fe8062bf944540ac3eb214a44452c021f6f873c0944540f44cd477a34452c0d3fc8c66c0944540a63c5f58a34452c037a2201dc394454037001b10a14452c061c5a9d6c2944540d7c9cffca04452c0d68d7747c694454096a9937da14452c0e2c56757c69445407e50bc6fa14452c05952ee3ec79445401f03684aa14452c057ea5910ca944540600c9bb7a04452c08d73e5fdc9944540d223a188a04452c0eab12d03ce944540dcd9571ea44452c0963d096cce944540b29fc552a44452c02d23f59eca944540af8a81bfa94452c06364c91ccb944540dda3ed4ead4452c062c0ed64cb944540e3a8dc44ad4452c0cde67118cc9445407d0ee2b9ad4452c0af9fb426cc944540724cbb3dad4452c0465acfb5d4944540eeac82bdae4452c04083f2e3d4944540b28e99faaf4452c081728005d5944540ca2c8c3eb04452c0b4226aa2cf9445402963d751b04452c07395383cce94454070404b57b04452c05bc933d4cd944540',-73.0729405340909,43.16236742727273)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(4.09,33.02,-7.6,32.1,0,11.2,mat='wall')
    s.box(4.09,33.02,-7.6,32.1,11.2,11.55,mat="roof")
    s.walls(4.09,33.02,-50.76,-14.51,0,11.2,mat='wall')
    s.roof_gable(4.09,33.02,-50.76,-14.51,11.2,14.4,axis="v")
    s.walls(-21.14,4.09,-2.42,26.92,0,8.6,mat='trim')
    s.roof_gable(-21.14,4.09,-2.42,26.92,8.6,11.4,axis="u")
    s.walls(-21.14,4.09,-45.58,-17.96,0,8.6,mat='trim')
    s.roof_gable(-21.14,4.09,-45.58,-17.96,8.6,11.4,axis="u")
def _stage2(s):
    s.win(((6.4,-7.6),(30.71,-7.6)),0.042,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.125,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.208,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.292,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.375,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.625,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.708,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.792,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.875,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.958,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.042,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.125,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.208,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.292,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.375,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.458,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.542,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.625,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.708,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.792,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.875,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.958,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.042,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.125,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.208,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.292,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.375,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.458,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.542,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.625,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.708,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.792,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.875,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,-7.6),(30.71,-7.6)),0.958,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.125,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.375,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.625,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.875,1.5,0.6,3.8,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.125,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.375,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.625,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.875,1.5,4.6,7.6,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.125,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.375,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.625,1.5,8.4,11.0,kind='rect')
    s.win(((6.4,32.1),(30.71,32.1)),0.875,1.5,8.4,11.0,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.125,1.5,0.6,3.8,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.375,1.5,0.6,3.8,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.625,1.5,0.6,3.8,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.875,1.5,0.6,3.8,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.125,1.5,4.6,7.6,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.375,1.5,4.6,7.6,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.625,1.5,4.6,7.6,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.875,1.5,4.6,7.6,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.125,1.5,8.4,11.0,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.375,1.5,8.4,11.0,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.625,1.5,8.4,11.0,kind='rect')
    s.win(((4.09,-4.42),(4.09,28.92)),0.875,1.5,8.4,11.0,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.125,1.5,0.6,3.8,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.375,1.5,0.6,3.8,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.625,1.5,0.6,3.8,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.875,1.5,0.6,3.8,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.125,1.5,4.6,7.6,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.375,1.5,4.6,7.6,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.625,1.5,4.6,7.6,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.875,1.5,4.6,7.6,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.125,1.5,8.4,11.0,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.375,1.5,8.4,11.0,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.625,1.5,8.4,11.0,kind='rect')
    s.win(((33.02,-4.42),(33.02,28.92)),0.875,1.5,8.4,11.0,kind='rect')
    s.win(((5.83,-7.6),(31.28,-7.6)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(4.09,33.02,-7.6,32.1,0,0.55,mat="accent",off=0.06)
    s.band(4.09,33.02,-7.6,32.1,10.75,11.2,mat="trim",off=0.10)
    s.box(6.98,30.13,-10.0,-7.6,3.95,4.2,mat="trim")
    s.column(7.56,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(10.0,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(12.45,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(14.89,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(17.33,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(19.78,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(22.22,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(24.66,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(27.11,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.column(29.55,-9.75,0.0,3.95,r=0.16,mat="trim")
    s.box(6.98,30.13,-10.0,-7.6,7.35,7.6,mat="trim")
    s.column(7.56,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(10.0,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(12.45,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(14.89,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(17.33,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(19.78,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(22.22,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(24.66,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(27.11,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.column(29.55,-9.75,3.4,7.35,r=0.16,mat="trim")
    s.walls(16.45,20.05,-5.95,-2.35,0,13.4,mat="trim")
    s.pyramid(18.25,-4.15,2.1,2.1,13.4,16.0)
    s.walls(16.45,20.05,26.85,30.45,0,13.4,mat="trim")
    s.pyramid(18.25,28.65,2.1,2.1,13.4,16.0)
    s.steps(((5.83,-7.6),(31.28,-7.6)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: stepped end towers, multi-level south gable, enclosed 2nd-story bridge, two-story verandas both buildings, regular fenestration
    for v in (-7.6,32.1):                                  # stepped wood towers, north ends
        for i,(w,z0,z1) in enumerate([(5.2,10.6,12.4),(4.2,12.4,14.0),(3.2,14.0,15.6)]):
            s.walls(18.25-w/2,18.25+w/2,v-w/2,v+w/2,z0,z1,mat="trim")
        s.pyramid(18.25,v,2.0,2.0,15.6,17.6)
        s.win(((16.4,v),(20.1,v)),0.5,1.3,12.7,14.9,kind="arch")
    for v in (-42.0,-32.6,-23.2):                          # south roof, several gabled levels
        s.roof_gable(4.09,33.02,v-4.7,v+4.7,11.9,14.9,axis="v",gable="wall")
    s.walls(15.9,20.6,-14.51,-7.6,4.15,7.75,mat="wall")    # enclosed second-story bridge
    s.box(15.75,20.75,-14.65,-7.45,7.75,8.15,mat="roof")
    for u in (15.9,20.6):
        for t in (0.25,0.5,0.75): s.win(((u,-13.6),(u,-8.5)),t,1.25,4.8,7.2)
    for y0,y1 in [(-17.1,-14.51),(-10.0,-7.6)]:             # two-story verandas, both street elevations
        s.box(6.98,30.13,y0,y1,3.95,4.25,mat="trim"); s.box(6.98,30.13,y0,y1,7.35,7.75,mat="trim")
        for i in range(10):
            u=7.56+i*2.44
            s.box(u-0.3,u+0.3,(y0+y1)/2-0.3,(y0+y1)/2+0.3,0,1.2,mat="trim")   # tapered column bases
            s.column(u,(y0+y1)/2,0,7.35,r=0.27,mat="trim")
        s.rail(((7.2,(y0+y1)/2),(29.9,(y0+y1)/2)),3.95,4.85,n=20)
        s.rail(((7.2,(y0+y1)/2),(29.9,(y0+y1)/2)),0.15,1.0,n=20)
    for seg in [((6.4,-50.76),(30.71,-50.76)),((33.02,-48.0),(33.02,-17.0)),((4.09,-48.0),(4.09,-17.0)),((33.02,-4.42),(33.02,28.92)),((4.09,-4.42),(4.09,28.92))]:
        for t in (0.1,0.26,0.42,0.58,0.74,0.9):
            for z0,z1 in [(0.7,3.7),(4.7,7.5),(8.5,10.9)]: s.win(seg,t,1.4,z0,z1)
    for seg in [((-19.5,-2.42),(-19.5,26.92)),((-19.5,-45.58),(-19.5,-17.96))]:  # west wings
        for t in (0.18,0.42,0.66,0.88):
            for z0,z1 in [(0.7,3.4),(4.3,7.2)]: s.win(seg,t,1.35,z0,z1)
    s.band(4.09,33.02,-50.76,-14.51,10.7,11.25,mat="trim",off=0.15)
    s.band(4.09,33.02,-7.6,32.1,10.7,11.25,mat="trim",off=0.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.2m, total 16.0m; Overture height None; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

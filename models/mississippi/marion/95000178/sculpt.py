#!/usr/bin/env python3
"""Marion County Courthouse and Jail (95000178), Courthouse Sq., Columbia.
Evidence: 1905 Classical Revival courthouse (P.H. Weathers), 2-story stone-veneered brick, essentially square with slightly projecting corner pavilions, green ceramic tile roof, Baroque dome on octagonal drum with paired Corinthian columns at drum corners, open lantern, clock faces N/S/E/W; bilaterally symmetrical, pedimented distyle-in-antis portico each of 4 facades (S infilled, pediment retained; N main entrance, lettering not modeled); entablature with dentils/lion-head medallions; 1/1 windows stone hoods 1st, stringcourse 2nd, rusticated base; 1945-46 south wing + 1960s/70s west addition flagged; 1938-39 jail separate building behind, not modeled. Text+Photos PDF read/viewed.
MATCH: d3e909c8 score 74.2, 1.9 m, named 'Marion County Courthouse'; outline 42.2x42.9 m includes south/west additions, historic square block + dome modeled, jail excluded, anchor unverified.
Frame: u width 30m at 0deg, v depth 30m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000178"; NAME="Marion County Courthouse and Jail"; GERS="d3e909c8-aa82-49c2-8deb-67934c25262c"
ANG=0; EAVE=9.6; TOTAL=21.6; W=27; D=27
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.3, 0.48, 0.42, 1]; ACCENT=[0.2, 0.26, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-89.8352475,31.2507546)
FOOTPRINTS=[
 {'gersId': 'd3e909c8-aa82-49c2-8deb-67934c25262c', 'version': 3, 'outline': [[-89.8351146, 31.2507035], [-89.8351015, 31.2506931], [-89.835049, 31.2507435], [-89.8350709, 31.2507602], [-89.835071, 31.2508588], [-89.8350496, 31.250879], [-89.8351082, 31.2509244], [-89.8351299, 31.250904], [-89.8353113, 31.2509059], [-89.8353377, 31.250927], [-89.835396, 31.2508736], [-89.8353694, 31.2508523], [-89.835366, 31.2507571], [-89.8353871, 31.2507397], [-89.8353334, 31.250692], [-89.8354924, 31.2506893], [-89.8354883, 31.2505386], [-89.8353838, 31.2505407], [-89.8353849, 31.250583], [-89.8351249, 31.2505881], [-89.8351277, 31.2506928], [-89.8351146, 31.2507035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001600000060da8184727556c0247ec51a2e403f40cbd58f4d727556c036d5496c2d403f40ae635c71717556c0402fdcb930403f40d85537cd717556c06f230ad231403f40a2b5a2cd717556c0efe9454838403f406da2e073717556c0d1402c9b39403f40c5e7a969727556c0b7c4db943c403f405a1aaec4727556c0826f9a3e3b403f40acde86bd757556c09adf7a5e3b403f406aa7412c767556c0f3ae7ac03c403f4064cdc820777556c0066e934039403f40114537b1767556c05aa038db37403f402e8cf4a2767556c064bd079e31403f40058074fb767556c0114f1b7a30403f406a90381a767556c06c5ed5592d403f409f831db5787556c007f5882c2d403f40332ceba3787556c0b862354c23403f40ed269ded767556c023d1706f23403f409f443af2767556c0feee1d3526403f40d164b5af727556c04c44ae8a26403f40f5de73bb727556c0b95741672d403f4060da8184727556c0247ec51a2e403f40",-89.8352475,31.2507546)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (north main front at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)  # essentially square historic block
    for u in (-W2+2.0,W2-2.0):
        for v in (-D2+2.0,D2-2.0): s.walls(u-2.7,u+2.7,v-2.7,v+2.7,0,EAVE)  # projecting corner pavilions
    s.roof_hip(-W2,W2,-D2,D2,EAVE,12.2,inset=7.5,over=0.4)  # green tile roof, shrunk
    s.cyl(0,0,5.2,11.6,14.6,mat='wall',seg=8)  # octagonal drum
    for i in range(8):  # paired Corinthian columns at drum corners
        a=i*math.pi/4+math.pi/8
        for da in (-0.09,0.09): s.column(5.35*math.cos(a+da),5.35*math.sin(a+da),11.6,14.6,0.17,mat='trim')
    s.cone(0,0,5.9,14.6,17.2,mat='roof',seg=16)  # Baroque dome, bell profile
    s.cone(0,0,3.6,17.2,18.7,mat='roof',seg=16)
    s.cyl(0,0,1.35,18.7,20.2,mat='wall',seg=8); s.cone(0,0,1.75,20.2,TOTAL,mat='roof',seg=8)  # open lantern
    s.walls(-10,10,-D2-5.5,-D2,0,4.6)  # 1945 south wing, distinct/lower
    s.box(-10,10,-D2-5.5,-D2,4.6,5.0,mat='roof')
    s.walls(-W2-5,-W2,-7,7,0,4.4)  # 1960s/70s west addition, distinct
    s.box(-W2-5,-W2,-7,7,4.4,4.8,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((-10,-D2-5.5),(10,-D2-5.5)),t,1.2,1.3,3.8)
    # Openings/features
    for seg in (F,Bk,Lf,Rt):
        for i in range(7):
            t=(i+0.5)/7
            if i!=3: s.win(seg,t,1.35,1.6,4.4); s.win(seg,t,1.35,6.0,8.8)
        s.win(seg,0.5,2.1,0.4,4.3,'door'); s.win(seg,0.5,1.5,6.0,8.8)
    for seg in (((-2.6,-5.25),(2.6,-5.25)),((-2.6,5.25),(2.6,5.25)),((-5.25,2.6),(-5.25,-2.6)),((5.25,-2.6),(5.25,2.6))):
        s.win(seg,0.5,2.1,12.5,14.1,'disc')  # clock faces on drum N/S/E/W
    # Features/materials (stage-5)
    for u in (-2.7,2.7):  # pedimented distyle-in-antis portico, each facade
        s.column(u,D2+2.6,0.6,9.2,0.45,mat='trim'); s.column(u,-D2-2.6,0.6,9.2,0.45,mat='trim')
        s.column(-W2-2.6,u,0.6,9.2,0.45,mat='trim'); s.column(W2+2.6,u,0.6,9.2,0.45,mat='trim')
    s.box(-4.6,4.6,D2-0.2,D2+3.4,9.2,9.75,mat='trim'); s.roof_gable(-4.6,4.6,D2-0.2,D2+3.4,9.75,11.3,axis='v',over=0.25,mat='trim',gable='trim')
    s.box(-4.6,4.6,-D2-3.4,-D2+0.2,9.2,9.75,mat='trim'); s.roof_gable(-4.6,4.6,-D2-3.4,-D2+0.2,9.75,11.3,axis='v',over=0.25,mat='trim',gable='trim')
    s.box(-W2-3.4,-W2+0.2,-4.6,4.6,9.2,9.75,mat='trim'); s.roof_gable(-W2-3.4,-W2+0.2,-4.6,4.6,9.75,11.3,axis='u',over=0.25,mat='trim',gable='trim')
    s.box(W2-0.2,W2+3.4,-4.6,4.6,9.2,9.75,mat='trim'); s.roof_gable(W2-0.2,W2+3.4,-4.6,4.6,9.75,11.3,axis='u',over=0.25,mat='trim',gable='trim')
    s.brackets(((-W2,D2+0.1),(W2,D2+0.1)),9.25,n=21)  # dentils
    s.band(-W2,W2,-D2,D2,0,1.5,mat='trim'); s.band(-W2,W2,-D2,D2,5.0,5.35,mat='trim')  # rusticated base, stringcourse
    s.band(-W2,W2,-D2,D2,9.25,EAVE,mat='trim')  # entablature
    s.steps(F,0.5,w=4.6,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 13.0m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

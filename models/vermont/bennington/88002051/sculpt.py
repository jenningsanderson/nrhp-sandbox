""" Yester House (88002051), Manchester, Bennington County, VT.
1917-18 Colonial Revival house, 30+ rooms: 2.5-story eaves-front gable-roofed central block 66x41ft flanked symmetrically by hyphen (16x25ft) and ell (25x39ft) wings, white wide clapboards, slate roofs (Sec.7).
Two 1-story flat-roofed half-octagonal pavilions east; paired columns/entablature at west entrance, swan's-neck pediment east entrance, pilastered window surrounds, multi-light French doors/windows.
Match: reassigned within NRHP polygon by size/height/programme; assumptive, flagged for judge. Footprint problem: identity reassigned among Southern Vermont Arts Center buildings by documented overall dimensions (48m long, 11.2m high); top candidate e62d53cf rejected as another campus building; east pavilions not distinct in footprint.
Frame u at 81.8 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='88002051'; NAME='Yester House'; GERS='763be052-1ccd-41e8-b0f9-524a19837962'
ANG=81.8; EAVE=8.4; TOTAL=11.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.08051347058824,43.17733742058823)
FOOTPRINTS=[{"gersId":'763be052-1ccd-41e8-b0f9-524a19837962',"version":1,"outline":[[-73.0804033, 43.1770738], [-73.0803213, 43.1774888], [-73.080397, 43.1774968], [-73.0804037, 43.1774975], [-73.080492, 43.1775069], [-73.0805003, 43.1775078], [-73.0805004, 43.1775072], [-73.0805005, 43.1775068], [-73.0805047, 43.1774852], [-73.0805075, 43.1774711], [-73.0805131, 43.177442], [-73.0805145, 43.1774351], [-73.0805163, 43.1774258], [-73.0805144, 43.1774254], [-73.0805113, 43.1774248], [-73.0805143, 43.1774097], [-73.0805153, 43.1774041], [-73.0805213, 43.1773736], [-73.0805227, 43.1773663], [-73.0805283, 43.1773376], [-73.0805301, 43.1773285], [-73.0805354, 43.1773015], [-73.0805375, 43.1772906], [-73.0805424, 43.1772654], [-73.0805449, 43.1772528], [-73.0805494, 43.1772294], [-73.0805512, 43.1772203], [-73.0805565, 43.1771933], [-73.0805586, 43.1771825], [-73.0805635, 43.1771573], [-73.080566, 43.1771446], [-73.0805706, 43.1771212], [-73.0805734, 43.1771068], [-73.0805763, 43.1770918], [-73.0804033, 43.1770738]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000002300000064ffe153254552c03efdb15aaa964540052bf3fb234552c001b4f7f3b7964540946c7539254552c084921337b89645408e7e8f55254552c096cff23cb8964540bde5eac7264552c03c28cd8bb89645405df4baea264552c078e45993b8964540285426eb264552c0fb66518eb8964540f2b391eb264552c0a868f68ab8964540286b2ffd264552c013c3c4d5b79645404be5ed08274552c0193e7d5fb796454093d96a20274552c0ea77616bb6964540a5164a26274552c0ccd47f31b6964540e0d2d62d274552c0bb3b7ce3b5964540dab6de25274552c0673d21e0b5964540571dde18274552c0eabf18dbb596454010577325274552c020bf6d5cb5964540f814a529274552c091d6732db59645406988cf42274552c03f96992db49645407bc5ae48274552c0cef45cf0b3964540c2b92b60274552c0f22c9cffb2964540fe75b867274552c00a1346b3b2964540e64af37d274552c01004c8d0b19645408126c286274552c0b1715875b19645403f7c4f9b274552c02fdbf3a1b096454004d7cba5274552c0ed8f4138b096454098adabb8274552c0e271f673af964540d46938c0274552c0fa57a027af964540bc3e73d6274552c000492245ae964540571a42df274552c0367689eaad9645401570cff3274552c0b3df2417ad964540daca4bfe274552c0ddd49bacac96454039019711284552c0d2b650e8ab9645405d7b551d284552c019f3846fab9645404b557f29284552c0e4b1b0f1aa96454064ffe153254552c03efdb15aaa964540',-73.08051347058824,43.17733742058823)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-12.4,3.6,-11.87,0.46,0,8.8,mat='wall')
    s.roof_gable(-12.4,3.6,-11.87,0.46,8.8,11.2,axis="u")
    s.walls(-18.32,-10.9,-10.41,-1.0,0,7.6,mat='wall')
    s.roof_gable(-18.32,-10.9,-10.41,-1.0,7.6,10.0,axis="u")
    s.walls(2.09,9.51,-10.41,-1.0,0,7.6,mat='wall')
    s.roof_gable(2.09,9.51,-10.41,-1.0,7.6,10.0,axis="u")
    s.walls(-26.67,-18.32,-12.46,1.05,0,8.0,mat='wall')
    s.roof_gable(-26.67,-18.32,-12.46,1.05,8.0,10.6,axis="v")
    s.walls(9.51,17.86,-12.46,1.05,0,8.0,mat='wall')
    s.roof_gable(9.51,17.86,-12.46,1.05,8.0,10.6,axis="v")    # identity / openings
    s.win(((-9.86,0.46),(1.05,0.46)),0.056,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.167,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.278,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.389,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.611,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.722,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.833,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.944,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.056,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.167,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.278,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.389,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.5,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.611,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.722,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.833,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,0.46),(1.05,0.46)),0.944,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.167,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.5,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.833,1.05,0.6,4.0,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.167,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.5,1.05,4.8,8.2,kind='rect')
    s.win(((-9.86,-11.87),(1.05,-11.87)),0.833,1.05,4.8,8.2,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.167,1.05,0.6,4.0,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.5,1.05,0.6,4.0,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.833,1.05,0.6,4.0,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.167,1.05,4.8,8.2,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.5,1.05,4.8,8.2,kind='rect')
    s.win(((-10.9,-10.88),(-10.9,-0.53)),0.833,1.05,4.8,8.2,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.167,1.05,0.6,4.0,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.5,1.05,0.6,4.0,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.833,1.05,0.6,4.0,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.167,1.05,4.8,8.2,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.5,1.05,4.8,8.2,kind='rect')
    s.win(((2.09,-10.88),(2.09,-0.53)),0.833,1.05,4.8,8.2,kind='rect')
    s.win(((-10.12,0.46),(1.31,0.46)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-10.9,2.09,-11.87,0.46,0,0.55,mat="accent",off=0.06)
    s.band(-10.9,2.09,-11.87,0.46,8.35,8.8,mat="trim",off=0.10)
    s.box(-9.6,0.79,0.46,2.86,4.15,4.4,mat="trim")
    s.column(-9.34,2.61,0.0,4.15,r=0.16,mat="trim")
    s.column(0.53,2.61,0.0,4.15,r=0.16,mat="trim")
    s.roof_gable(-9.6,0.79,0.46,2.86,4.4,6.0,axis="v",gable="trim")
    s.chimney(-4.41,-5.71,9.0,10.8,w=0.85)
    s.steps(((-10.12,0.46),(1.31,0.46)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: half-octagonal east pavilions, entrances, French doors, surrounds
    for cu in (-8.6,-0.2):  # 1-story flat-roofed half-octagonal pavilions, east
        s.prism([(cu-2.6,-11.87),(cu-1.9,-14.2),(cu,-14.9),(cu+1.9,-14.2),(cu+2.6,-11.87)],0,3.9,mat="wall")
        s.prism([(cu-2.8,-11.8),(cu-2.0,-14.45),(cu,-15.15),(cu+2.0,-14.45),(cu+2.8,-11.8)],3.9,4.2,mat="roof")
        for du in (-1.3,0.0,1.3): s.win(((cu+du-0.8,-14.55),(cu+du+0.8,-14.55)),0.5,1.0,0.5,3.4)  # French doors
    for u in (-6.2,-5.7,-3.1,-2.6): s.column(u,2.61,0,4.15,r=0.17,mat="trim")  # paired west columns
    s.box(-9.6,0.79,0.46,2.95,4.15,4.5,mat="trim")  # west entablature
    s.box(-6.6,-4.55,-12.15,-11.8,3.55,3.85,mat="trim"); s.box(-4.25,-2.2,-12.15,-11.8,3.55,3.85,mat="trim")  # swan's-neck arms
    s.column(-4.4,-11.98,3.55,4.45,r=0.1,mat="trim")  # swan's-neck finial post
    s.win(((-5.4,-11.87),(-3.4,-11.87)),0.5,1.4,0.2,3.3,kind="door")
    for u in (-11,-8.5,-6, -2.8,-0.3,2.2):  # pilastered surrounds + multi-light French windows, west
        s.box(u-0.75,u+0.75,0.42,0.58,0.55,4.15,mat="trim")
        s.win(((u-0.8,0.62),(u+0.8,0.62)),0.5,1.05,0.7,4.0)
        s.box(u-0.05,u+0.05,0.6,0.7,0.7,4.0,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m, total 11.2m; Overture height 11.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

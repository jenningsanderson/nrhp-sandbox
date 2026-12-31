""" First Congregational Church of Bennington (73000186), Bennington, Bennington County, VT.
1804-05 Federal frame church: large rectangular 2-story clapboard structure, wood quoins, projecting pedimented 2-story vestibule with three round-headed doors (Sec.7).
Three-stage tower from gable roof: Palladian windows, balustrade, open belfry of eight columns, octagonal cupola/lantern with oval windows, dome and weathervane; two-tier windows, upper round-headed; east apse 1864.
Match: matched score 59.6, 5.4m, exact name. Footprint problem: rectangular footprint merges vestibule and apse into main rectangle; Overture height 6.2m is not the tower height.
Frame u at 12.9 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='73000186'; NAME='First Congregational Church of Bennington'; GERS='c63a1347-8caf-43ef-8e6a-dcf482fd6ec9'
ANG=12.9; EAVE=8.4; TOTAL=23.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.21270985,42.883471175)
FOOTPRINTS=[{"gersId":'c63a1347-8caf-43ef-8e6a-dcf482fd6ec9',"version":2,"outline":[[-73.2126057, 42.8835634], [-73.2128586, 42.8835206], [-73.212814, 42.883379], [-73.2125611, 42.8834217], [-73.2126057, 42.8835634]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000050000005d1cf0549b4d52c0a678019b18714540086bad799f4d52c0d02bf9331771454061889cbe9e4d52c0917c259012714540b739df999a4d52c0d20957f6137145405d1cf0549b4d52c0a678019b18714540',-73.21270985,42.883471175)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-7.21,9.96,-7.08,7.08,0,8.4,mat='wall')
    s.roof_gable(-7.21,9.96,-7.08,7.08,8.4,11.6,axis="u")
    s.walls(-10.39,-6.78,-4.5,4.5,0,8.4,mat='wall')
    s.roof_gable(-10.39,-6.78,-4.5,4.5,8.4,11.2,axis="u")
def _stage2(s):
    s.win(((-7.21,-5.95),(-7.21,5.95)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-7.21,-5.95),(-7.21,5.95)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-7.21,-5.95),(-7.21,5.95)),0.167,1.05,4.8,8.0,kind='arch')
    s.win(((-7.21,-5.95),(-7.21,5.95)),0.5,1.05,4.8,8.0,kind='arch')
    s.win(((-7.21,-5.95),(-7.21,5.95)),0.833,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.1,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.3,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.7,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.9,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.1,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.3,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.5,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.7,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,-7.08),(8.59,-7.08)),0.9,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,7.08),(8.59,7.08)),0.1,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,7.08),(8.59,7.08)),0.3,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,7.08),(8.59,7.08)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,7.08),(8.59,7.08)),0.7,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,7.08),(8.59,7.08)),0.9,1.05,0.6,3.8,kind='rect')
    s.win(((-5.84,7.08),(8.59,7.08)),0.1,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,7.08),(8.59,7.08)),0.3,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,7.08),(8.59,7.08)),0.5,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,7.08),(8.59,7.08)),0.7,1.05,4.8,8.0,kind='arch')
    s.win(((-5.84,7.08),(8.59,7.08)),0.9,1.05,4.8,8.0,kind='arch')
    s.win(((9.96,-5.95),(9.96,5.95)),0.1,1.05,0.6,3.8,kind='rect')
    s.win(((9.96,-5.95),(9.96,5.95)),0.3,1.05,0.6,3.8,kind='rect')
    s.win(((9.96,-5.95),(9.96,5.95)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((9.96,-5.95),(9.96,5.95)),0.7,1.05,0.6,3.8,kind='rect')
    s.win(((9.96,-5.95),(9.96,5.95)),0.9,1.05,0.6,3.8,kind='rect')
    s.win(((9.96,-5.95),(9.96,5.95)),0.1,1.05,4.8,8.0,kind='arch')
    s.win(((9.96,-5.95),(9.96,5.95)),0.3,1.05,4.8,8.0,kind='arch')
    s.win(((9.96,-5.95),(9.96,5.95)),0.5,1.05,4.8,8.0,kind='arch')
    s.win(((9.96,-5.95),(9.96,5.95)),0.7,1.05,4.8,8.0,kind='arch')
    s.win(((9.96,-5.95),(9.96,5.95)),0.9,1.05,4.8,8.0,kind='arch')
    s.win(((-7.21,-6.23),(-7.21,6.23)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-7.21,9.96,-7.08,7.08,0,0.55,mat="accent",off=0.06)
    s.band(-7.21,9.96,-7.08,7.08,7.95,8.4,mat="trim",off=0.10)
    s.walls(-9.1,-5.3,-1.9,1.9,7.4,14.6,mat="trim")
    s.win(((-9.1,0.0),(-5.3,0.0)),0.5,1.3,11.4,14.0,kind="arch")
    s.band(-9.3,-5.1,-2.1,2.1,14.6,15.0,mat="trim",off=0.1)
    s.column(-8.5,-1.3,15.0,17.6,r=0.14,mat="trim")
    s.column(-5.9,-1.3,15.0,17.6,r=0.14,mat="trim")
    s.column(-5.9,1.3,15.0,17.6,r=0.14,mat="trim")
    s.column(-8.5,1.3,15.0,17.6,r=0.14,mat="trim")
    s.column(-7.2,-1.5,15.0,17.6,r=0.14,mat="trim")
    s.column(-7.2,1.5,15.0,17.6,r=0.14,mat="trim")
    s.column(-8.7,0.0,15.0,17.6,r=0.14,mat="trim")
    s.column(-5.7,0.0,15.0,17.6,r=0.14,mat="trim")
    s.cyl(-7.2,0.0,1.55,17.6,19.6,mat="trim")
    s.steps(((-7.21,-6.23),(-7.21,6.23)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: pedimented vestibule (3 round-headed doors, Palladian), three-stage tower, balustrade, 8-col belfry, octagonal lantern/dome, apse
    s.roof_gable(-10.55,-6.6,-4.75,4.75,8.4,10.35,axis="u",gable="trim")  # vestibule pediment
    s.win(((-10.39,-1.5),(-10.39,1.5)),0.5,1.45,8.65,9.8,kind="disc")     # tympanum semi-circular window
    for v in (-2.7,0.0,2.7): s.win(((-10.39,v-0.95),(-10.39,v+0.95)),0.5,1.35,0.1,3.35,kind="arch")  # round-headed doors
    s.win(((-10.39,-0.85),(-10.39,0.85)),0.5,1.3,5.1,7.9,kind="arch")     # Palladian window above
    for v in (-1.55,1.55): s.win(((-10.39,v-0.5),(-10.39,v+0.5)),0.5,0.8,5.1,7.0)
    for u,v in [(-7.21,-7.08),(-7.21,7.08),(9.96,-7.08),(9.96,7.08)]:      # wood quoins
        for z in [0.7,2.1,3.5,4.9,6.3]: s.box(u-0.34,u+0.34,v-0.34,v+0.34,z,z+0.62,mat="trim")
    for seg in [((-9.1,-1.9),(-5.3,-1.9)),((-9.1,1.9),(-5.3,1.9)),((-9.1,-1.9),(-9.1,1.9)),((-5.3,-1.9),(-5.3,1.9))]:
        s.win(seg,0.5,1.35,10.6,13.9,kind="arch")          # tower stage-1 Palladian windows, each face
        for t in (0.18,0.82): s.win(seg,t,0.75,10.6,12.9)
    s.band(-9.35,-5.05,-2.15,2.15,14.35,14.75,mat="trim",off=0.14)
    for a,b in [((-9.3,-2.1),(-5.1,-2.1)),((-9.3,2.1),(-5.1,2.1)),((-9.3,-2.1),(-9.3,2.1)),((-5.1,-2.1),(-5.1,2.1))]:
        s.rail((a,b),14.75,15.45,n=9)                      # balustrade
    for u,v in [(-8.5,-1.3),(-5.9,-1.3),(-5.9,1.3),(-8.5,1.3),(-7.2,-1.5),(-7.2,1.5),(-8.7,0.0),(-5.7,0.0)]:
        s.column(u,v,15.0,17.6,r=0.21,mat="trim")          # eight-column belfry, thickened
    s.band(-9.35,-5.05,-2.15,2.15,17.55,18.0,mat="trim",off=0.15)  # belfry entablature
    s.cyl(-7.2,0.0,1.62,18.0,19.85,mat="trim",seg=8)       # octagonal cupola/lantern
    for du,dv in [(1.62,0),(-1.62,0),(0,1.62),(0,-1.62)]:
        s.win(((-7.2+du-0.55*abs(dv)/1.62,-0.55*abs(du)/1.62+dv),(-7.2+du+0.55*abs(dv)/1.62,0.55*abs(du)/1.62+dv)),0.5,0.85,18.45,19.45,kind="disc")  # oval windows
    s.cone(-7.2,0.0,1.95,19.85,21.35,mat="roof"); s.cone(-7.2,0.0,1.25,21.35,22.55,mat="roof")  # dome tiers, not spire
    s.box(-7.28,-7.12,-0.08,0.08,22.5,23.45,mat="accent"); s.box(-7.55,-6.85,-0.05,0.05,23.15,23.3,mat="accent")  # weathervane
    s.cyl(9.96,0.0,3.25,0,6.6,mat="wall"); s.cone(9.96,0.0,3.6,6.6,8.3,mat="roof")  # rounded east apse
    s.win(((13.21,-1.0),(13.21,1.0)),0.5,1.45,1.6,5.9,kind="arch")  # east Palladian
    for seg in [((-5.84,-7.08),(8.59,-7.08)),((-5.84,7.08),(8.59,7.08))]:
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,1.4,0.7,3.85); s.win(seg,t,1.4,4.85,8.05,kind="arch")  # two-tier, upper round-headed
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m, total 23.0m; Overture height 6.196542739868164; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

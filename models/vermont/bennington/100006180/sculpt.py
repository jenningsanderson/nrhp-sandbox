""" Norton, Julius and Sophia, House (100006180), Bennington, Bennington County, VT.
1846 Greek Revival temple-front main block, 2.5-story 3x4-bay sidehall plan, flushboard, front-gable roof, monumental pedimented tetrastyle Doric portico (VT nomination Sec.7; NPS pdfhost not digitized).
Matching smaller Doric side porches, floor-length French windows, entablature windows, gabled dormers, corner brick chimneys; c.1880 Queen Anne cross-gabled rear section.
Match: matched score 39.0, nearest 1.0m, 300 Pleasant St. Footprint problem: footprint merges main block, side porches and rear section.
Frame u at -89.8 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='100006180'; NAME='Norton, Julius and Sophia, House'; GERS='b2915b47-994d-4b79-bfaa-7c42f263bae8'
ANG=-89.8; EAVE=8.6; TOTAL=11.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.192826325,42.879409824999996)
FOOTPRINTS=[{"gersId":'b2915b47-994d-4b79-bfaa-7c42f263bae8',"version":1,"outline":[[-73.1928023, 42.8792787], [-73.1928023, 42.8793927], [-73.1927404, 42.8793937], [-73.1927414, 42.8794427], [-73.1928123, 42.8794427], [-73.1928123, 42.8795247], [-73.1929503, 42.8795247], [-73.1929493, 42.8792787], [-73.1928023, 42.8792787]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000009000000fd4575df564c52c0e24856348c704540fd4575df564c52c0aa6ba3f08f7045408da7d4db554c52c07be706f98f704540756506e0554c52c05c9a1194917045400fb16609574c52c05c9a1194917045400fb16609574c52c01943ef43947045403810374c594c52c01943ef43947045404f520548594c52c0e24856348c704540fd4575df564c52c0e24856348c704540',-73.192826325,42.879409824999996)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-2.38,12.32,-8.7,5.63,0,8.6,mat='wall')
    s.roof_gable(-2.38,12.32,-8.7,5.63,8.6,11.8,axis="u")
    s.walls(-11.91,-2.38,-9.39,6.32,0,7.4,mat='trim')
    s.roof_gable(-11.91,-2.38,-9.39,6.32,7.4,10.0,axis="v")
def _stage2(s):
    s.win(((12.32,-7.55),(12.32,4.48)),0.167,1.05,0.6,4.2,kind='rect')
    s.win(((12.32,-7.55),(12.32,4.48)),0.833,1.05,0.6,4.2,kind='rect')
    s.win(((12.32,-7.55),(12.32,4.48)),0.167,1.05,5.2,8.2,kind='rect')
    s.win(((12.32,-7.55),(12.32,4.48)),0.5,1.05,5.2,8.2,kind='rect')
    s.win(((12.32,-7.55),(12.32,4.48)),0.833,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.125,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.375,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.625,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.875,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.125,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.375,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.625,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,-8.7),(11.14,-8.7)),0.875,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.125,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.375,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.625,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.875,1.05,0.6,4.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.125,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.375,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.625,1.05,5.2,8.2,kind='rect')
    s.win(((-1.2,5.63),(11.14,5.63)),0.875,1.05,5.2,8.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.125,1.05,0.6,4.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.375,1.05,0.6,4.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.625,1.05,0.6,4.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.875,1.05,0.6,4.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.125,1.05,5.2,8.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.375,1.05,5.2,8.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.625,1.05,5.2,8.2,kind='rect')
    s.win(((-2.38,-7.55),(-2.38,4.48)),0.875,1.05,5.2,8.2,kind='rect')
    s.win(((12.32,-7.84),(12.32,4.77)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-2.38,12.32,-8.7,5.63,0,0.55,mat="accent",off=0.06)
    s.band(-2.38,12.32,-8.7,5.63,8.15,8.6,mat="trim",off=0.10)
    s.box(12.32,14.92,-7.27,4.2,7.75,8.0,mat="trim")
    s.column(14.67,-6.98,0.0,7.75,r=0.16,mat="trim")
    s.column(14.67,-3.35,0.0,7.75,r=0.16,mat="trim")
    s.column(14.67,0.28,0.0,7.75,r=0.16,mat="trim")
    s.column(14.67,3.91,0.0,7.75,r=0.16,mat="trim")
    s.roof_gable(12.32,14.92,-7.27,4.2,8.0,9.6,axis="u",gable="trim")
    s.dormer(12.9,-5.8,"E",8.2,w=1.35,h=1.85)
    s.dormer(12.9,2.73,"E",8.2,w=1.35,h=1.85)
    s.chimney(0.88,-1.54,9.2,11.4,w=0.85)
    s.chimney(-6.74,-1.54,9.2,11.4,w=0.85)
    s.chimney(8.51,-1.54,9.2,11.4,w=0.85)
    s.chimney(-2.38,-1.54,9.2,11.4,w=0.85)
    s.steps(((12.32,-7.84),(12.32,4.77)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: monumental tetrastyle Doric portico (thick columns, entablature, pediment), side porches, French/entablature windows, rear cross-gable
    for v in (-6.98,-3.35,0.28,3.91): s.column(14.67,v,0,7.75,r=0.34,mat="trim")  # tetrastyle Doric, thickened
    s.box(12.25,15.05,-7.45,4.38,7.55,8.4,mat="trim")   # deep entablature
    s.roof_gable(12.25,15.05,-7.45,4.38,8.4,10.05,axis="u",gable="trim")  # pediment
    s.win(((15.05,-3.2),(15.05,0.1)),0.5,1.5,8.55,9.55,kind="disc")
    s.box(12.32,15.1,-7.45,4.38,0,0.5,mat="trim")        # portico podium
    s.steps(((12.32,-7.84),(12.32,4.77)),0.5,w=5.0,top=0.55,n=3)
    for v,sgn in [(-8.7,-1),(5.63,1)]:                    # matching smaller Doric side porches
        s.box(7.6,12.3,min(v,v+sgn*2.1),max(v,v+sgn*2.1),3.55,3.85,mat="trim")
        s.roof_hip(7.5,12.4,min(v,v+sgn*2.2),max(v,v+sgn*2.2),3.85,4.7,0.95)
        for u in (8.0,10.0,12.0): s.column(u,v+sgn*1.85,0,3.55,r=0.24,mat="trim")
        s.rail(((7.8,v+sgn*1.95),(12.2,v+sgn*1.95)),0.15,0.9,n=8)
        for u in (8.6,10.6): s.win(((u-1.0,v),(u+1.0,v)),0.5,1.45,0.35,3.45)  # floor-length French windows
    for u in (-0.5,3.0,6.5,10.0):                        # entablature windows
        s.win(((u-0.9,-8.7),(u+0.9,-8.7)),0.5,1.15,7.0,7.95); s.win(((u-0.9,5.63),(u+0.9,5.63)),0.5,1.15,7.0,7.95)
    for u in (0.5,4.5,8.5):                               # gabled dormers, both slopes
        s.dormer(u,-7.6,"S",7.9,w=1.3,h=1.8); s.dormer(u,4.55,"N",7.9,w=1.3,h=1.8)
    s.roof_gable(-11.91,-2.38,-9.39,6.32,7.4,10.2,axis="u",gable="wall")  # Queen Anne cross-gable, rear
    for seg in [((-11.0,-9.39),(-3.3,-9.39)),((-11.0,6.32),(-3.3,6.32)),((-11.91,-7.5),(-11.91,4.5))]:
        for t in (0.2,0.5,0.8):
            for z0,z1 in [(0.7,3.2),(4.1,6.6)]: s.win(seg,t,1.3,z0,z1)
    s.win(((-8.6,-9.39),(-5.7,-9.39)),0.5,1.4,7.7,9.2,kind="arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 11.8m; Overture height 8.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

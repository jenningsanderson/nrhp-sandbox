""" Squire, Frederick, House (92000964), Bennington, Bennington County, VT.
c.1887 Queen Anne house, large 2.5-story, irregular form, rich clapboard/decoratively cut shingle surfaces, two-story projecting bays (Sec.8; Sec.7 continuation not in PDF).
Only known Bennington house of period with half-timbering/stucco ornament; front and rear porches added c.1910; photo shows cross-gable, wraparound porch, bay windows, tall brick chimney.
Match: assumptive reassignment flagged; supplied weak score 33.3 was for rejected candidate. Footprint problem: top candidate (20.5x8.4m, h6.0) rejected as too low/thin for 2.5-story house; second candidate (16.2x12.8m, h10.1) reassigned by size/height at North/Gage corner.
Frame u at 0.0 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='92000964'; NAME='Squire, Frederick, House'; GERS='4ceed2ca-57b8-4ef8-81c9-a5d13d848e12'
ANG=0.0; EAVE=7.8; TOTAL=11.6
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.1966913,42.8825487)
FOOTPRINTS=[{"gersId":'4ceed2ca-57b8-4ef8-81c9-a5d13d848e12',"version":1,"outline":[[-73.1967903, 42.8824907], [-73.1965923, 42.8824907], [-73.1965923, 42.8826067], [-73.1967903, 42.8826067], [-73.1967903, 42.8824907]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000005000000e2aa5736984c52c017c38b74f57045404fc9def7944c52c017c38b74f57045404fc9def7944c52c080dd9f41f9704540e2aa5736984c52c080dd9f41f9704540e2aa5736984c52c017c38b74f5704540',-73.1966913,42.8825487)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-7.43,7.43,-5.9,5.9,0,7.8,mat='wall')
    s.roof_gable(-7.43,7.43,-5.9,5.9,7.8,11.6,axis="u")    # identity / openings
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((-7.43,-4.96),(-7.43,4.96)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,-5.9),(6.24,-5.9)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((-6.24,5.9),(6.24,5.9)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((7.43,-4.96),(7.43,4.96)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((-7.43,-5.19),(-7.43,5.19)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-7.43,7.43,-5.9,5.9,0,0.55,mat="accent",off=0.06)
    s.band(-7.43,7.43,-5.9,5.9,7.35,7.8,mat="trim",off=0.10)
    s.box(-9.63,-7.43,-4.72,4.72,3.35,3.6,mat="trim")
    s.column(-9.38,-4.48,0.0,3.35,r=0.16,mat="trim")
    s.column(-9.38,-2.24,0.0,3.35,r=0.16,mat="trim")
    s.column(-9.38,0.0,0.0,3.35,r=0.16,mat="trim")
    s.column(-9.38,2.24,0.0,3.35,r=0.16,mat="trim")
    s.column(-9.38,4.48,0.0,3.35,r=0.16,mat="trim")
    s.walls(-9.18,-8.08,2.31,4.87,0,7.0,mat="trim")
    s.box(-9.18,-8.08,2.31,4.87,7.0,7.35,mat="roof")
    s.dormer(-6.48,-3.21,"W",7.4)
    s.dormer(-6.48,3.21,"W",7.4)
    s.chimney(0.0,0.0,8.4,11.2,w=0.85)
    s.steps(((-7.43,-5.19),(-7.43,5.19)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: cross-gable, 2-story bays, half-timbering, cut shingles, wrap porch
    s.roof_gable(-7.9,0.5,-3.3,3.3,7.8,11.3,axis="u",gable="trim")  # cross-gable through main roof
    s.walls(-7.43,-6.9,-3.3,3.3,7.8,9.6,mat="trim")
    for v0,v1 in [(5.9,7.6),(-7.6,-5.9)]:  # two-story projecting bays
        s.walls(-3.4,1.4,v0,v1,0,7.4,mat="wall"); s.roof_hip(-3.4,1.4,v0,v1,7.4,9.2,1.8)
        for u in (-2.2,-0.9,0.4):
            for z0,z1 in [(0.9,3.5),(4.7,7.1)]: s.win(((u-0.8,v1),(u+0.8,v1)),0.5,0.95,z0,z1)
    for v in (-2.8,-1.4,0.0,1.4,2.8): s.box(-7.55,-7.38,v-0.11,v+0.11,7.9,9.55,mat="accent")  # half-timber uprights
    s.box(-7.55,-7.38,-3.3,3.3,8.65,8.9,mat="accent"); s.box(-7.55,-7.38,-3.3,3.3,7.85,8.1,mat="accent")
    for z in (5.0,5.55,6.1,6.65,7.2): s.band(-7.43,7.43,-5.9,5.9,z,z+0.22,mat="accent",off=0.05)  # cut-shingle courses
    s.box(-9.63,-3.0,5.9,7.9,3.35,3.6,mat="trim")  # wraparound porch return
    for u in (-9.38,-6.5,-3.4): s.column(u,7.65,0,3.35,r=0.16,mat="trim")
    s.chimney(2.8,0.0,8.4,12.0,w=1.0)  # tall brick chimney (photo)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, total 11.6m; Overture height 10.1; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

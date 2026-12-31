""" School Street Duplexes (07000162), Bennington, Bennington County, VT.
Pair of nearly identical c.1916 vernacular Queen Anne duplexes, each 2.5-story, 4 bays wide x 3 deep, 39x35 ft, clapboard, fieldstone foundations (Sec.7).
Hipped front porches spanning eaves facades with five turned posts, paired central entries, wide 1/1 windows with leaded transoms, polychromatic slate gable roofs, central brick chimneys.
Match: reassigned by corner-lot programme/size at School/County; supplied candidates 269m+ away are other houses, explicitly rejected. Footprint problem: both duplexes merged into one Overture footprint (292m2 vs 2x127m2 + porches); split into two masses; NRHP point lies south of footprint.
Frame u at 89.4 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='07000162'; NAME='School Street Duplexes'; GERS='a53cec0f-b591-458f-a9b3-7db4bc08d9bd'
ANG=89.4; EAVE=6.8; TOTAL=10.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.34, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.19351400000001,42.8864925)
FOOTPRINTS=[{"gersId":'a53cec0f-b591-458f-a9b3-7db4bc08d9bd',"version":1,"outline":[[-73.193535, 42.886513], [-73.193595, 42.886514], [-73.193597, 42.886384], [-73.193413, 42.886383], [-73.19341, 42.88658], [-73.193534, 42.886581], [-73.193535, 42.886513]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000700000068e89fe0624c52c04b3d0b4279714540d36a48dc634c52c01bb96e4a79714540a3e6abe4634c52c04dd9e90775714540c367ebe0604c52c07d5d86ff747145400a2e56d4604c52c0d3a414747b714540802a6edc624c52c0a320787c7b71454068e89fe0624c52c04b3d0b4279714540',-73.19351400000001,42.8864925)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-11.41,-1.81,-7.17,5.43,0,6.8,mat='wall')
    s.roof_gable(-11.41,-1.81,-7.17,5.43,6.8,10.2,axis="v")
    s.walls(-0.49,9.11,-7.17,5.43,0,6.8,mat='wall')
    s.roof_gable(-0.49,9.11,-7.17,5.43,6.8,10.2,axis="v")
def _stage2(s):
    s.win(((-10.64,5.43),(-2.58,5.43)),0.062,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.188,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.312,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.688,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.812,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.938,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.062,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.188,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.312,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.438,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.562,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.688,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.812,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,5.43),(-2.58,5.43)),0.938,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.167,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.5,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.833,1.05,0.6,3.0,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.167,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.5,1.05,3.8,6.4,kind='rect')
    s.win(((-10.64,-7.17),(-2.58,-7.17)),0.833,1.05,3.8,6.4,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.167,1.05,0.6,3.0,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.5,1.05,0.6,3.0,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.833,1.05,0.6,3.0,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.167,1.05,3.8,6.4,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.5,1.05,3.8,6.4,kind='rect')
    s.win(((-11.41,-6.16),(-11.41,4.42)),0.833,1.05,3.8,6.4,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.167,1.05,0.6,3.0,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.5,1.05,0.6,3.0,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.833,1.05,0.6,3.0,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.167,1.05,3.8,6.4,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.5,1.05,3.8,6.4,kind='rect')
    s.win(((-1.81,-6.16),(-1.81,4.42)),0.833,1.05,3.8,6.4,kind='rect')
    s.win(((-10.83,5.43),(-2.39,5.43)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-11.41,-1.81,-7.17,5.43,0,0.55,mat="accent",off=0.06)
    s.band(-11.41,-1.81,-7.17,5.43,6.35,6.8,mat="trim",off=0.10)
    s.box(-10.45,-2.77,5.43,7.63,3.35,3.6,mat="trim")
    s.column(-10.26,7.38,0.0,3.35,r=0.16,mat="trim")
    s.column(-8.43,7.38,0.0,3.35,r=0.16,mat="trim")
    s.column(-6.61,7.38,0.0,3.35,r=0.16,mat="trim")
    s.column(-4.79,7.38,0.0,3.35,r=0.16,mat="trim")
    s.column(-2.96,7.38,0.0,3.35,r=0.16,mat="trim")
    s.chimney(-6.61,-0.87,7.6,10.4,w=1.0)  # stage-5: central chimney, house 1
    s.chimney(4.31,-0.87,7.6,10.4,w=1.0)  # stage-5: central chimney, house 2
    s.steps(((-10.83,5.43),(-2.39,5.43)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: matching hipped porches x2 (5 turned posts, rails, paired entries), wide 1/1 + leaded transoms, gable attic, fieldstone
    for a,b in [(-11.41,-1.81),(-0.49,9.11)]:
        s.band(a,b,-7.17,5.43,0,0.95,mat="accent",off=0.04)  # fieldstone foundation
        s.band(a,b,-7.17,5.43,6.35,6.8,mat="trim",off=0.10)
        s.box(a+0.96,b-0.96,5.43,7.63,3.3,3.55,mat="trim")
        s.roof_hip(a+0.8,b-0.8,5.35,7.75,3.55,4.65,1.05)     # full-width hipped porch roof
        for i in range(5):
            u=a+1.15+(b-a-2.3)*i/4; s.column(u,7.38,0,3.3,r=0.19,mat="trim")
        s.rail(((a+1.15,7.45),(b-1.15,7.45)),0.15,0.95,n=11)
        c=(a+b)/2
        s.win(((c-1.6,5.43),(c+1.6,5.43)),0.32,1.25,0.1,2.95,kind="door")   # paired entries
        s.win(((c-1.6,5.43),(c+1.6,5.43)),0.68,1.25,0.1,2.95,kind="door")
        for du in (-3.4,-1.15,1.15,3.4):
            for z0,z1 in [(0.7,2.95),(3.85,6.35)]:
                s.win(((c+du-1.1,5.43),(c+du+1.1,5.43)),0.5,1.45,z0,z1)      # wide 1/1
                s.win(((c+du-1.1,5.43),(c+du+1.1,5.43)),0.5,1.45,z1+0.04,z1+0.34)  # leaded transom
            s.win(((c+du-1.1,-7.17),(c+du+1.1,-7.17)),0.5,1.3,0.7,2.95)
            s.win(((c+du-1.1,-7.17),(c+du+1.1,-7.17)),0.5,1.3,3.85,6.35)
        for u in (a,b):
            for v in (-4.6,-0.87,2.9):
                for z0,z1 in [(0.7,2.95),(3.85,6.35)]: s.win(((u,v-1.1),(u,v+1.1)),0.5,1.25,z0,z1)
        s.win(((c-1.4,5.43),(c+1.4,5.43)),0.5,1.25,7.15,8.75,kind="arch")  # gable-end attic
        s.win(((c-1.4,-7.17),(c+1.4,-7.17)),0.5,1.25,7.15,8.75,kind="arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, total 10.6m; Overture height 11.3; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

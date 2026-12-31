""" Lawrence, Amos, House (85001245), Manchester, Bennington County, VT.
c.1840 early Greek Revival farmhouse, 2.5-story wood-frame clapboard, Georgian plan, 5-bay eaves-front east facade, slate gable roof, marble-slab foundation (Sec.7).
Sidelighted central entrance with fretwork paneled pilasters/entablature, full eaves entablature returning on gable ends, 2/2 sash, interior chimney each ridge end; 1.5-story rear shed ell.
Match: matched score 52.9, 5.5m, exact name 'Amos Lawrence House'. Footprint problem: footprint (82m2) appears to cover main block only/understates house+ell; Overture height 4.9m disagrees with 2.5-story form.
Frame u at 44.7 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='85001245'; NAME='Lawrence, Amos, House'; GERS='4db4ee97-a7e6-4474-8048-9b200ffab44f'
ANG=44.7; EAVE=6.4; TOTAL=9.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.48, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.05241875,43.1652662)
FOOTPRINTS=[{"gersId":'4db4ee97-a7e6-4474-8048-9b200ffab44f',"version":2,"outline":[[-73.0524249, 43.1652084], [-73.0523395, 43.1652704], [-73.0524126, 43.165324], [-73.052498, 43.165262], [-73.0524249, 43.1652084]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000005000000c0bff7ed5a4352c02283818c259545407f32c687594352c0987f9994279545407eb960ba5a4352c0389f3a5629954540bf4692205c4352c0c2a2224e27954540c0bff7ed5a4352c02283818c25954540',-73.05241875,43.1652662)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-4.51,4.51,-3.85,3.85,0,6.4,mat='wall')
    s.roof_gable(-4.51,4.51,-3.85,3.85,6.4,9.0,axis="v")    # identity / openings
    s.win(((4.51,-3.23),(4.51,3.23)),0.1,1.05,0.6,3.4,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.3,1.05,0.6,3.4,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.7,1.05,0.6,3.4,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.9,1.05,0.6,3.4,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.1,1.05,4.2,6.2,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.3,1.05,4.2,6.2,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.5,1.05,4.2,6.2,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.7,1.05,4.2,6.2,kind='rect')
    s.win(((4.51,-3.23),(4.51,3.23)),0.9,1.05,4.2,6.2,kind='rect')
    s.win(((-3.79,-3.85),(3.79,-3.85)),0.25,1.05,0.6,3.4,kind='rect')
    s.win(((-3.79,-3.85),(3.79,-3.85)),0.75,1.05,0.6,3.4,kind='rect')
    s.win(((-3.79,-3.85),(3.79,-3.85)),0.25,1.05,4.2,6.2,kind='rect')
    s.win(((-3.79,-3.85),(3.79,-3.85)),0.75,1.05,4.2,6.2,kind='rect')
    s.win(((-3.79,3.85),(3.79,3.85)),0.25,1.05,0.6,3.4,kind='rect')
    s.win(((-3.79,3.85),(3.79,3.85)),0.75,1.05,0.6,3.4,kind='rect')
    s.win(((-3.79,3.85),(3.79,3.85)),0.25,1.05,4.2,6.2,kind='rect')
    s.win(((-3.79,3.85),(3.79,3.85)),0.75,1.05,4.2,6.2,kind='rect')
    s.win(((-4.51,-3.23),(-4.51,3.23)),0.25,1.05,0.6,3.4,kind='rect')
    s.win(((-4.51,-3.23),(-4.51,3.23)),0.75,1.05,0.6,3.4,kind='rect')
    s.win(((-4.51,-3.23),(-4.51,3.23)),0.25,1.05,4.2,6.2,kind='rect')
    s.win(((-4.51,-3.23),(-4.51,3.23)),0.75,1.05,4.2,6.2,kind='rect')
    s.win(((4.51,-3.39),(4.51,3.39)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-4.51,4.51,-3.85,3.85,0,0.55,mat="accent",off=0.06)
    s.band(-4.51,4.51,-3.85,3.85,5.95,6.4,mat="trim",off=0.10)
    s.chimney(0.0,3.15,7.0,9.3,w=0.85)
    s.chimney(0.0,-3.15,7.0,9.3,w=0.85)
    s.steps(((4.51,-3.39),(4.51,3.39)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: rear 1.5-story shed ell, ridge-end chimneys (above), entrance detail
    s.walls(-9.6,-4.51,-3.25,3.25,0,4.3,mat="wall")  # rear shed ell (beyond footprint, documented)
    s.roof_shed_u(-9.6,-4.51,-3.25,3.25,3.4,5.4)
    for v in (-2.0,0.0,2.0): s.win(((-9.6,v-1.2),(-9.6,v+1.2)),0.5,0.9,0.9,2.9)
    for v in (-3.25,3.25): s.win(((-9.0,v),(-5.2,v)),0.5,0.9,0.9,2.9)
    for v in (-1.05,1.05): s.box(4.45,4.72,v-0.22,v+0.22,0,3.35,mat="trim")  # fretwork pilasters
    s.box(4.45,4.75,-1.35,1.35,3.35,3.7,mat="trim")  # entrance entablature
    s.win(((4.51,-0.95),(4.51,-0.5)),0.5,0.4,0.2,2.9); s.win(((4.51,0.5),(4.51,0.95)),0.5,0.4,0.2,2.9)  # sidelights
    for v in (-3.85,3.85): s.box(-4.51,4.51,v-0.14,v+0.14,5.95,6.4,mat="trim")  # returning eaves entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, total 9.0m; Overture height 4.911486625671387; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

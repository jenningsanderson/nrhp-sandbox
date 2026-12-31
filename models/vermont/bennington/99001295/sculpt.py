""" Bradford, W.H., Hook and Ladder Fire House (99001295), Bennington, Bennington County, VT.
1893-94 fire house: 2-story 2-bay L-shaped flat-roofed brick block, north bay almost 3x as deep as south, rubble stone foundation, 18in parapet, corbeled brick cornice (Sec.7).
East facade symmetrical: two segmental-arched truck bay openings, paired triple round-arched windows above with lancet transoms, 3ft corbeled cornice; four attached wood sheds rear/sides.
Match: matched score 54.5, 7.9m, exact name. Footprint problem: L-plan + sheds merged in footprint (fill 0.38); modelled as north/south bays + shed.
Frame u at 88.5 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='99001295'; NAME='Bradford, W.H., Hook and Ladder Fire House'; GERS='62ba5e28-439e-4c43-948f-4d86fe456cea'
ANG=88.5; EAVE=8.2; TOTAL=9.4
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.188027725,42.8812142625)
FOOTPRINTS=[{"gersId":'62ba5e28-439e-4c43-948f-4d86fe456cea',"version":1,"outline":[[-73.1878291, 42.8812143], [-73.1881235, 42.8812198], [-73.1881184, 42.8813657], [-73.1882196, 42.8813676], [-73.1882262, 42.8811795], [-73.1879346, 42.881174], [-73.1879372, 42.8810976], [-73.1878332, 42.8810956], [-73.1878291, 42.8812143]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000090000002d6f5864054c52c03fa253a1cb704540fb0626370a4c52c038cb76cfcb704540a7f1c1210a4c52c078a85c97d0704540d69d38ca0b4c52c083e04ca7d07045400650e7e50b4c52c0ec33677dca7045405c32d81e074c52c0f20a444fca704540eaecbf29074c52c0c34a60cec770454098c68a75054c52c0235399bdc77045402d6f5864054c52c03fa253a1cb704540',-73.188027725,42.8812142625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(2.5,15.66,-14.91,14.8,0,8.2,mat='wall')
    s.box(2.5,15.66,-14.91,14.8,8.2,8.55,mat="roof")
    s.walls(-11.82,2.5,-1.67,14.8,0,8.2,mat='wall')
    s.box(-11.82,2.5,-1.67,14.8,8.2,8.55,mat="roof")
    s.walls(-11.82,-3.93,-14.91,-1.67,0,4.2,mat='trim')
    s.roof_shed_v(-11.82,-3.93,-14.91,-1.67,4.2,5.0)    # identity / openings
    s.win(((3.55,-14.91),(14.61,-14.91)),0.25,1.05,0.5,4.4,kind='rect')
    s.win(((3.55,-14.91),(14.61,-14.91)),0.75,1.05,0.5,4.4,kind='rect')
    s.win(((3.55,-14.91),(14.61,-14.91)),0.25,1.05,5.4,8.0,kind='rect')
    s.win(((3.55,-14.91),(14.61,-14.91)),0.75,1.05,5.4,8.0,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.167,1.05,0.5,4.4,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.5,1.05,0.5,4.4,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.833,1.05,0.5,4.4,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.167,1.05,5.4,8.0,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.5,1.05,5.4,8.0,kind='rect')
    s.win(((3.55,14.8),(14.61,14.8)),0.833,1.05,5.4,8.0,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.167,1.05,0.5,4.4,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.5,1.05,0.5,4.4,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.833,1.05,0.5,4.4,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.167,1.05,5.4,8.0,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.5,1.05,5.4,8.0,kind='rect')
    s.win(((2.5,-12.53),(2.5,12.42)),0.833,1.05,5.4,8.0,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.167,1.05,0.5,4.4,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.5,1.05,0.5,4.4,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.833,1.05,0.5,4.4,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.167,1.05,5.4,8.0,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.5,1.05,5.4,8.0,kind='rect')
    s.win(((15.66,-12.53),(15.66,12.42)),0.833,1.05,5.4,8.0,kind='rect')
    s.win(((3.29,-14.91),(14.87,-14.91)),0.28,3.4,0.15,4.3,kind="door",mat="trim")
    s.win(((3.29,-14.91),(14.87,-14.91)),0.72,3.4,0.15,4.3,kind="door",mat="trim")    # materials / refinement
    s.band(2.5,15.66,-14.91,14.8,0,0.55,mat="accent",off=0.06)
    s.band(2.5,15.66,-14.91,14.8,7.75,8.2,mat="trim",off=0.10)
    # stage-5: arched truck bays, triple round-arch windows, sheds, cornice
    for u in (6.2,12.4):  # segmental-arched truck bay openings, east facade
        s.win(((u-1.9,-14.91),(u+1.9,-14.91)),0.5,3.5,0.15,4.65,kind="arch",mat="trim")
        s.box(u-2.0,u+2.0,-15.05,-14.85,4.65,4.95,mat="wall")  # corbeled arch band
    for cu in (6.2,12.4):  # paired triple round-arched windows + lancet transoms
        for du in (-1.25,0.0,1.25):
            s.win(((cu+du-0.55,-14.91),(cu+du+0.55,-14.91)),0.5,0.85,5.3,7.55,kind="arch")
            s.win(((cu+du-0.4,-14.91),(cu+du+0.4,-14.91)),0.5,0.55,7.6,8.05,kind="arch")
    for (u0,u1,v0,v1) in [(-11.82,-4.0,14.8,18.6),(15.66,19.4,-12.0,-4.0),(-15.5,-11.82,-10.0,-2.0)]:  # remaining wood sheds
        s.walls(u0,u1,v0,v1,0,3.6,mat="trim"); s.roof_shed_v(u0,u1,v0,v1,3.6,4.3)
    s.band(2.5,15.66,-14.91,14.8,7.55,8.0,mat="wall",off=0.22)  # corbeled cornice, stepped
    s.band(2.5,15.66,-14.91,14.8,8.0,8.45,mat="wall",off=0.12)
    s.band(-11.82,2.5,-1.67,14.8,7.55,8.0,mat="wall",off=0.22)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m, total 9.4m; Overture height 8.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

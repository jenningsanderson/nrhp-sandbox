#!/usr/bin/env python3
"""Congregational Church of Chelsea (76000140), Chelsea, Orange County, VT.
Evidence: United/Congregational Church of Chelsea, two-story clapboard post-and-beam, granite foundation, shallow pedimented gable asphalt roof (Sec.7). West front: pedimented central entrance pavilion projecting ~3ft, paneled double door+sidelights recessed behind two fluted columns in antis, entablature, three large stained-glass windows above, paneled corner pilasters full height. Three-stage steeple from pavilion roof: square clock stage with balustrade, octagonal belfry louvered openings, octagonal louvered cupola bellcast roof+weathervane. Sides four 8/8 shuttered first + four large stained second; rear east 2-story gabled apse wing. Photos 1-2 viewed.
Match: REASSIGNED to detailed Esri footprint e26a8cdc score 19.6 dist 20.4m area 351m2 with main-block+apse-wing plan; named ML blob 190203fb (38.7, 26.3m, 558m2) explicitly rejected as merged/oversize, named a26239cf (72.3m, 102m2) rejected as partial/tower-only footprint south.
Footprint problem: chosen outline still merged westward (36.7m long incl. neighbouring massing); church modelled in eastern portion, internal offset inferred.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -90.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='76000140'; NAME='Congregational Church of Chelsea'; GERS='e26a8cdc-7904-4d62-8192-cb7d0a29ed9e'
ANG=-90.0; EAVE=7.8; TOTAL=20.5
WALL=[0.94, 0.93, 0.9]; ROOF=[0.36, 0.37, 0.4]; ACCENT=[0.2, 0.22, 0.24]; TEXTURE='clapboard'
ANCHOR=(-72.44573969375, 43.9887448125)
FOOTPRINTS=[
 {'gersId': 'e26a8cdc-7904-4d62-8192-cb7d0a29ed9e', 'version': 1, 'outline': [[-72.4457618, 43.988782], [-72.4457617, 43.9888135], [-72.4460609, 43.9888137], [-72.446061, 43.9886967], [-72.4458055, 43.9886966], [-72.4458054, 43.9887551], [-72.4457119, 43.988755], [-72.4457119, 43.9887235], [-72.4456247, 43.9887235], [-72.4456247, 43.9887219], [-72.4456247, 43.9886965], [-72.4456242, 43.9886965], [-72.4456185, 43.9886965], [-72.4456184, 43.988782], [-72.445661, 43.988782], [-72.4457588, 43.988782], [-72.4457618, 43.988782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000009733805c871c52c0ce6f986890fe4540cdd3145c871c52c0f12bd67091fe45408f6104438c1c52c01bab837291fe454059c16f438c1c52c0e1140c9d8dfe454020b8ca13881c52c04c55359c8dfe454055585f13881c52c06920f1868ffe4540097c348b861c52c0d4601a868ffe4540097c348b861c52c0b1a4dc7d8efe45408c32761d851c52c0b1a4dc7d8efe45408c32761d851c52c064ab70708efe45408c32761d851c52c0b8955e9b8dfe454098535d1b851c52c0b8955e9b8dfe454086ff7403851c52c0b8955e9b8dfe4540bc9f0903851c52c0ce6f986890fe45409206b7b5851c52c0ce6f986890fe4540def9ea4f871c52c0ce6f986890fe45409733805c871c52c0ce6f986890fe4540',-72.44573969375,43.9887448125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.5,6.5,-13,5,0,7.8)
    s.roof_gable(-6.5,6.5,-13,5,7.8,11.0,axis="v")
    s.walls(-3.2,3.2,-14.2,-13,0,7.8)
    s.roof_gable(-3.2,3.2,-14.2,-12.2,7.8,9.9,axis="v")
    s.walls(-3.4,3.4,5,9.5,0,6.8)
    s.roof_gable(-3.4,3.4,5,9.5,6.8,9.2,axis="v")
    s.walls(-1.9,1.9,-13.8,-10.2,9.2,13.4,mat="trim")
    s.win(((-3.2,-14.2),(3.2,-14.2)),0.5,1.8,0.15,3.0,"door")
    for u in (-1.9,0,1.9): s.win(((-3.2,-14.2),(3.2,-14.2)),(u+3.2)/6.4,1.15,4.3,7.0)
    for u in (-5.1,5.1):
        s.win(((-6.5,-13),(6.5,-13)),(u+6.5)/13,1.15,1.0,3.4); s.win(((-6.5,-13),(6.5,-13)),(u+6.5)/13,1.15,4.6,6.9)
    for x in (-6.5,6.5):
        for v in (-9.5,-5,-0.5,3.2):
            s.win(((x,-13),(x,5)),(v+13)/18,1.2,1.0,3.4)
            s.box(x-0.06,x+0.06,v-1.0,v-0.68,1.0,3.4,mat="accent"); s.box(x-0.06,x+0.06,v+0.68,v+1.0,1.0,3.4,mat="accent")
            s.win(((x,-13),(x,5)),(v+13)/18,1.35,4.4,7.1)
    s.win(((-3.4,9.5),(3.4,9.5)),0.5,1.5,3.6,6.2); s.win(((-3.4,9.5),(3.4,9.5)),0.5,1.1,0.15,2.5,"door")
    s.win(((-1.9,-13.8),(1.9,-13.8)),0.5,1.5,10.9,12.4,"disc")
    s.steps(((-3.2,-14.2),(3.2,-14.2)),0.5,w=2.6,top=0.55,n=3)

    s.band(-6.5,6.5,-13,5,0,0.7,mat="accent",off=0.06)
    s.band(-6.5,6.5,-13,5,7.25,7.8,mat="trim",off=0.13)
    for u in (-6.2,6.2): s.box(u-0.32,u+0.32,-13.15,-12.85,0,7.8,mat="trim")
    for u in (-1.35,1.35): s.column(u,-14.05,0.15,3.55,r=0.17)
    s.box(-3.1,3.1,-14.35,-13.9,3.55,3.95,mat="trim")
    s.rail(((-1.9,-13.8),(1.9,-13.8)),13.4,14.05,n=9); s.rail(((-1.9,-10.2),(-1.9,-13.8)),13.4,14.05,n=9); s.rail(((1.9,-13.8),(1.9,-10.2)),13.4,14.05,n=9)
    s.cyl(0,-12,1.65,13.4,16.2,mat="trim",seg=8)
    for i in range(8):
        a=i*math.pi/4; s.box(1.55*math.cos(a)-0.34,1.55*math.cos(a)+0.34,-12+1.55*math.sin(a)-0.1,-12+1.55*math.sin(a)+0.1,13.9,15.8,mat="accent")
    s.cyl(0,-12,1.15,16.2,17.9,mat="trim",seg=8)
    s.cone(0,-12,1.45,17.9,20.1,mat="roof",seg=8)
    s.box(-0.07,0.07,-12.07,-11.93,20.1,20.8,mat="accent")
    s.chimney(2.8,2.5,9.4,11.6,w=0.7,mat="accent")

    # --- stage-5 fix: pavilion in antis, stained glass, pilasters, apse ---
    for du in (-0.62,0.62): s.win(((-3.2,-14.2),(3.2,-14.2)),(du+3.2)/6.4,0.42,0.35,2.85)  # sidelights
    s.box(-0.06,0.06,-14.38,-14.22,0.15,3.0,mat="trim")  # paneled double-door stile
    for du in (-0.38,0.38):
        for h0,h1 in ((0.45,1.25),(1.5,2.7)): s.box(du-0.26,du+0.26,-14.38,-14.26,h0,h1,mat="trim")
    for u in (-2.75,2.75): s.box(u-0.24,u+0.24,-14.48,-14.2,0,7.8,mat="trim")  # pavilion pilasters
    s.box(-3.35,3.35,-14.52,-14.15,3.95,4.35,mat="trim")  # entablature over columns in antis
    for u in (-1.35,1.35): s.box(u-0.27,u+0.27,-14.32,-13.78,3.5,3.95,mat="trim"); s.box(u-0.27,u+0.27,-14.32,-13.78,0.05,0.42,mat="trim")
    for u in (-1.9,0,1.9):  # stained-glass tracery over pavilion
        s.box(u-0.04,u+0.04,-14.4,-14.26,4.3,7.0,mat="trim")
        for h in (5.1,5.95): s.box(u-0.58,u+0.58,-14.4,-14.26,h,h+0.08,mat="trim")
        s.box(u-0.72,u+0.72,-14.42,-14.24,7.0,7.22,mat="trim")
    for x in (-6.5,6.5):  # side stained glass tracery, shutter slats, peaked lintels, corner pilasters
        o=0.13 if x>0 else -0.13
        for v in (-9.5,-5,-0.5,3.2):
            s.box(x+o-0.05,x+o+0.05,v-0.04,v+0.04,4.4,7.1,mat="trim")
            for h in (5.25,6.15): s.box(x+o-0.05,x+o+0.05,v-0.68,v+0.68,h,h+0.08,mat="trim")
            s.box(x+o-0.09,x+o+0.09,v-0.85,v+0.85,7.1,7.34,mat="trim"); s.box(x+o-0.09,x+o+0.09,v-0.8,v+0.8,3.4,3.6,mat="trim")
            for dv in (-0.84,0.84):
                for i in range(6): s.box(x+o-0.06,x+o+0.06,v+dv-0.14,v+dv+0.14,1.25+i*0.36,1.32+i*0.36,mat="trim")
        for v in (-12.7,4.7): s.box(x+o-0.14,x+o+0.14,v-0.3,v+0.3,0,7.8,mat="trim")
    s.band(-6.5,6.5,-13,5,6.95,7.28,mat="trim",off=0.1)  # continuous entablature
    for u in (-3.15,3.15): s.box(u-0.26,u+0.26,9.2,9.72,0,6.8,mat="trim")  # apse corner pilasters
    s.band(-3.4,3.4,5,9.5,6.35,6.82,mat="trim",off=0.11)
    s.box(-0.04,0.04,9.56,9.7,3.6,6.2,mat="trim")
    for h in (4.45,5.3): s.box(-0.75,0.75,9.56,9.7,h,h+0.08,mat="trim")  # apse stained glass
    s.win(((-1.9,-13.8),(1.9,-13.8)),0.5,1.15,10.95,12.35,"disc",mat="trim")  # clock face
    s.box(-0.05,0.05,-13.98,-13.84,11.65,12.2,mat="accent"); s.box(0,0.42,-13.98,-13.84,11.6,11.7,mat="accent")  # clock hands
    s.rail(((-1.9,-10.2),(1.9,-10.2)),13.4,14.05,n=9)  # balustrade, fourth side
    for h in (14.35,14.85,15.35): s.box(-0.34,0.34,-13.72,-13.52,h,h+0.1,mat="trim")  # belfry louver slats
    for h in (16.7,17.15): s.box(-0.3,0.3,-13.32,-13.14,h,h+0.09,mat="trim")  # cupola louvers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, shallow pedimented gable ridge 11.0m, three-stage steeple/clock/octagonal belfry/cupola to 20.5m from photos; Overture height 10.2m near ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

"""Johnson Public School, 711 Warren Ave., Cheyenne (05000706).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-31 (east front, SW rear, entrance detail,
west rear+south side, front+south side; address in text 2810 House Ave.,
record address 711 Warren Ave.). 1923 2-1/2 story dark red brick
Collegiate Gothic, garden-level basement, T-plan original (185x60 ft
north-south bar, 67x45 ft west component), flat roof, terra-cotta-capped
parapet with balustrade-like indentations and incised signboard, terra-
cotta cornice/watertable/lintels/sills, full-height advanced quoin-
accented entrance with 1923 date lintel and moulded terra-cotta trim
(now panelled), triple double-hung window sets with transoms aligned on
both stories; 1953-54 west gymnasium/auditorium with pilasters, brick
diapering, high glass-block panels and small first-story windows;
1955-56 lower north/south wings advancing slightly east of the facade
with glass-block + vent windows and end entrances; one-story north
connector with overhead garage door. Overall incl. additions approx.
280 ft N-S x 250 ft E-W.
Match: top candidate 90995efa v2 named "Laramie County School District
1" (OSM+Microsoft ML, 4711.0 m2, height 8.91 m, 4 floors, score 90.0,
point-in-footprint); rotated outline is a near-solid 66x74 m rectangle
vs documented approx. 85x76 m overall, so components are rooted inside
the outline at reduced extent. footprintProblem: too-small. Frame
u NE / v NW (Cheyenne grid); origin = footprint ring vertex-mean,
never NRHP point. No arguments; writes rounds/stage-1..2.gltf and
candidate.gltf (= rounds/stage-3.gltf). No generic generator, no photo
textures. Stage 5 fix (judge HELD 3.3, footprint fit 2.5): composition
stretched to documented approx. 85 m N-S (v -42.5..42.5) x 76 m E-W
(u -33..43), accepting overshoot of the too-small 66x74 m outline
(east front kept on the outline's east edge, anchor/footprint
unchanged); gymnasium pilasters/diaper/glass-block on west, south and
north; raised sign parapet + balustrade indentations sharpened;
entrance doors pale-panelled. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '90995efa-528f-4c40-b7bd-1f1917b542d5', 'version': 2, 'outline': [[-104.8202493, 41.1448878], [-104.8202872, 41.1448724], [-104.8200627, 41.14453], [-104.8200161, 41.144541], [-104.8199286, 41.1444137], [-104.819267, 41.1446617], [-104.8194145, 41.1448768], [-104.8196721, 41.1452522], [-104.8203192, 41.1450063], [-104.8202493, 41.1448878]]}]
import sys
from pathlib import Path
REF="05000706"; NAME="Johnson Public School"
GERS="90995efa-528f-4c40-b7bd-1f1917b542d5"
ANG=26.6; EAVE=11.4; TOTAL=13.35
WALL=[0.5, 0.26, 0.19, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.32, 0.4, 0.44, 1]
TEXTURE="brick"
ANCHOR=(-104.819913, 41.1447824)
WKB="0103000000010000000a0000004884ebf67e345ac0714bf5ae8b924440f454e2957f345ac0e80bc62d8b924440d84a43e87b345ac03ca583f57f92444062ecce247b345ac02ff7c951809244408683ceb579345ac0144ceb257c9244404aecdade6e345ac0ec3d4b468492444090d7834971345ac07df9ae528b92444065bcf78175345ac00656c49f97924440fa111a1c80345ac0631b02918f9244404884ebf67e345ac0714bf5ae8b924440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(34,0)
    # Stage 1 massing: 1923 Collegiate Gothic east bar with full-height
    # advanced entrance and raised sign parapet; lower 1955-56 north and
    # south wings advancing slightly east; 1953-54 tall west gymnasium/
    # auditorium block; intervening classroom/cafeteria component and
    # one-story north connector. All flat roofs, terra-cotta-capped
    # brick parapets.
    # Stage-5 extent: documented 85x76 m overall (see docstring).
    s.prism([(24,-32),(42,-32),(42,32),(24,32)],0,11.4,mat="wall",cap="roof")
    s.prism([(42,-4.2),(43.3,-4.2),(43.3,4.2),(42,4.2)],0,11.9,mat="wall",cap="roof")
    s.box(42.2,43.45,-5.6,5.6,11.9,13.1,"wall")   # raised sign parapet
    s.prism([(24,32),(43,32),(43,42.5),(24,42.5)],0,8.8,mat="wall",cap="roof")
    s.prism([(24,-42.5),(43,-42.5),(43,-32),(24,-32)],0,8.8,mat="wall",cap="roof")
    s.prism([(-33,-27),(-12,-27),(-12,27),(-33,27)],0,11.0,mat="wall",cap="roof")
    s.prism([(-12,-20),(24,-20),(24,20),(-12,20)],0,8.2,mat="wall",cap="roof")
    s.prism([(-12,27),(24,27),(24,39),(-12,39)],0,4.5,mat="wall",cap="roof")
    if stage<2: return s
    # Stage 2 openings: triple double-hung sets with transoms aligned on
    # both stories of the east front, garden-level windows, panelled
    # entrance with date lintel and paired side windows, glass-block +
    # vent windows on the 1950s wings, high glass-block panels and small
    # first-story windows on the gymnasium, wing end entrances, garage
    # door in the north connector, chimney.
    for vc in (-27,-19,-11,11,19,27):
        for dv in (-1.7,0,1.7):
            v=vc+dv
            s.win(((42,v-0.55),(42,v+0.55)),0.5,1.0,3.9,6.5,"rect")
            s.win(((42,v-0.55),(42,v+0.55)),0.5,1.0,7.7,10.3,"rect")
            s.win(((42,v-0.5),(42,v+0.5)),0.5,0.9,1.0,2.5,"rect")
    s.win(((43.3,-1.7),(43.3,1.7)),0.5,3.1,0.35,4.6,"door")
    s.steps(((43.5,-2.2),(43.5,2.2)),0.5,w=4.4,top=0.35,n=2)
    for v in (-3.1,3.1):
        s.win(((43.3,v-0.75),(43.3,v+0.75)),0.5,1.4,3.9,6.5,"rect")
        s.win(((43.3,v-0.75),(43.3,v+0.75)),0.5,1.4,7.7,10.3,"rect")
    for v0,v1 in ((32,42.5),(-42.5,-32)):
        for k in range(3):
            v=v0+(v1-v0)*(k+0.5)/3
            for h0,h1 in ((3.2,5.6),(6.4,8.4)):
                s.win(((43,v-1.15),(43,v+1.15)),0.5,2.1,h0,h1,"rect")
                s.win(((43,v-1.15),(43,v+1.15)),0.5,2.1,h0-0.85,h0-0.15,"rect")
    for v,sgn in ((42.5,1),(-42.5,-1)):
        seg=((31,v),(37,v)) if sgn>0 else ((37,v),(31,v))
        s.win(seg,0.5,3.4,0.35,3.6,"door")
        for u in (27.5,40):
            seg2=((u-1.1,v),(u+1.1,v)) if sgn>0 else ((u+1.1,v),(u-1.1,v))
            s.win(seg2,0.5,2.0,4.6,7.6,"rect")
    s.B.c=s.T(-22,0)
    for k in range(7):
        v=-24+k*8
        s.win(((-33,v-2.1),(-33,v+2.1)),0.5,3.9,7.6,9.9,"rect")
        s.win(((-33,v-0.8),(-33,v+0.8)),0.5,1.4,1.6,3.2,"rect")
    for sgn in (1,-1):
        v=27*sgn
        for k in range(3):
            u=-29+k*7
            seg=((u-1.9,v),(u+1.9,v)) if sgn>0 else ((u+1.9,v),(u-1.9,v))
            s.win(seg,0.5,3.5,7.6,9.9,"rect")
            s.win(seg,0.5,1.4,1.6,3.2,"rect")
    s.B.c=s.T(6,33)
    s.win(((2,39),(8,39)),0.5,5.4,0.2,3.6,"rect",mat="trim")
    s.win(((14.5,39),(17.5,39)),0.5,2.2,0.3,3.2,"door")
    # Gymnasium north-end entrance with flat awning (Section 7).
    s.win(((-24,27),(-20,27)),0.5,3.4,0.3,3.6,"door")
    s.box(-24.6,-19.4,27,28.1,3.7,3.95,"trim")
    s.chimney(30,-37,8.6,12.8,w=1.2,mat="wall")
    if stage<3: return s
    # Stage 3 materials: terra-cotta cornice, watertable and sill string
    # courses, parapet caps, entrance quoins + moulded surround + date
    # panel, balustrade-like parapet indentations, gymnasium pilasters
    # with diapered brick panels between them.
    for (u0,u1,v0,v1,h) in ((24,42,-32,32,11.4),(24,43,32,42.5,8.8),
                             (24,43,-42.5,-32,8.8),(-33,-12,-27,27,11.0),
                             (-12,24,-20,20,8.2)):
        s.band(u0,u1,v0,v1,h-0.42,h-0.08,mat="trim",off=0.15)
        s.band(u0,u1,v0,v1,3.35,3.62,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,0,0.55,mat="trim",off=0.08)
    s.band(24,42,-32,32,7.35,7.58,mat="trim",off=0.09)
    s.box(43.28,43.55,-2.35,2.35,4.85,5.35,"trim")
    for v in (-2.15,2.15):
        s.box(43.25,43.55,v-0.28,v+0.28,0.3,4.9,"trim")
    for k in range(9):
        h=0.5+k*1.32; wdt=0.62 if k%2 else 0.42
        for v in (-4.2,4.2):
            s.box(42.9,43.5,v-wdt,v+wdt,h,h+0.68,"trim")
    # Balustrade-like parapet indentations: pale piers with dark
    # recessed slots between, full facade width (stage-5 sharpening).
    for k in range(17):
        v=-30+k*3.75
        if abs(v)>6.5:
            s.box(41.9,42.28,v-0.42,v+0.42,10.35,11.42,"trim")
            s.box(41.96,42.16,v+1.35,v+2.4,10.5,11.3,"accent")
    # Signboard: pale terra-cotta panel on the raised parapet with a
    # recessed lettering field (lettering abstracted, no text geometry).
    s.box(43.3,43.58,-4.9,4.9,12.05,13.0,"trim")
    s.box(43.52,43.64,-4.3,4.3,12.35,12.72,"accent")
    s.box(42.1,43.6,-5.75,5.75,13.08,13.35,"trim")
    # Pale panelled entrance doors in moulded terra-cotta surround,
    # with date-lintel panel above (stage-5; photo entrance detail).
    for v0,v1 in ((-1.65,-0.08),(0.08,1.65)):
        s.box(43.28,43.48,v0,v1,0.35,3.25,"trim")
        s.box(43.44,43.54,v0+0.28,v1-0.28,1.95,2.95,"accent")
        s.box(43.44,43.54,v0+0.28,v1-0.28,0.65,1.65,"trim")
    s.box(43.3,43.6,-1.5,1.5,4.92,5.42,"trim")
    s.box(43.56,43.66,-0.85,0.85,5.05,5.3,"accent")
    # Gymnasium pilasters + diapered panels on west, south and north
    # elevations (glass-block/small windows already on all three).
    for k in range(8):
        v=-28+k*8
        s.box(-33.38,-32.68,v-0.5,v+0.5,0,11.0,"wall")
        s.box(-33.48,-32.6,v-0.62,v+0.62,10.7,11.08,"trim")
        if k<7:
            s.box(-33.16,-32.94,v+2.0,v+6.0,4.0,7.3,"trim")
            s.box(-33.2,-33.02,v+3.4,v+4.6,5.15,6.15,"accent")
    for sgn in (1,-1):
        v=27*sgn; va,vb=(v-0.32,v+0.38) if sgn>0 else (v-0.38,v+0.32)
        for u in (-32.5,-25.5,-18.5,-12.5):
            s.box(u-0.5,u+0.5,va,vb,0,11.0,"wall")
            s.box(u-0.62,u+0.62,va-0.08,vb+0.08,10.7,11.08,"trim")
        for u in (-29,-22,-15.5):
            pa,pb=(v+0.02,v+0.2) if sgn>0 else (v-0.2,v-0.02)
            s.box(u-1.9,u+1.9,pa,pb,4.0,7.3,"trim")
    if stage<5: return s
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5: documented 85x76 m extent (overshoot of too-small outline), sign parapet 13.35 m, wings 8.8 m, gymnasium 11.0 m; pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

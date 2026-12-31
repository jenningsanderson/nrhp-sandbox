#!/usr/bin/env python3
"""Union Pacific Railroad Depot, 121 W. 15th St., Cheyenne (73001934).
Evidence: NPS nomination Section 7 + Photos fetched to shared Wyoming
NPS cache 2026-12-31 (north facade from the plaza, several views).
1886-87 Richardsonian Romanesque depot, Van Brunt & Howe: immense
three-storey centre block (122 ft) with six-storey clock tower
(118 ft, ~22 ft square, offset at the west end of the centre block,
pyramidal roof, weathervane, four clock faces, terra-cotta turrets
and arcade), single-storey west wing (98 ft) and 1922 east wing
(130 ft), overall 350 ft long x 53 ft wide; grey coursed quarry-faced
ashlar sandstone with red sandstone/terra-cotta beltcourses, voussoirs,
quoins and trim; round-arch street-level openings with paired sash;
steep side-gabled centre roof with cross gables and hipped dormers,
moderately pitched hipped wing roofs with shed dormers, slate tiles.
Match: top candidate 66448b10 v3 named 'Cheyenne Depot Museum'
(point-in-footprint, polygon-overlap 1.00, 1989.4 m2) -- identity
firm; outline 108 m long but ~18.9 m wide vs documented 53 ft
(16.2 m), absorbing projections/platform edge, so the model is built
to documented dimensions inset in the outline.
footprintProblem: too-big.
Local frame u ENE along the depot (east wing u>0), v NNW (north/
city facade v>0, tracks v<0); origin = footprint ring vertex-mean.
Stage 5 fix (judge HELD 2.8, features 2.5): wing-hip pitch raised
(ridge 9.2->10.5 m) and centre gable steepened (15.6->17.3 m);
cross gables deepened (projection to v +/-8.6) with red-stone
parapet copings and finials; tower shaft slimmed 6.7->6.0 m square,
pyramidal roof steepened/lengthened, clock faces enlarged to 3.0 m,
turrets and arcade enlarged on all faces; red-stone beltcourses,
voussoir strips and corner quoins strengthened. Inset verified
against outline in uv: outline u -47.0..61.2, v -11.7..9.1; model
u -45..59, v -9..7, so ~2 m inset at each end/side, with cross
gables (v 8.6) and dispatcher's bay (v -11) filling the projections
the oversize outline absorbed -- anchor/footprint unchanged.
No generic generator, no photo textures. Pending re-judge."""
FOOTPRINTS=[{'gersId': '66448b10-fca9-4766-bacd-42e302a2bed5', 'version': 3, 'outline': [[-104.8149393, 41.1314925], [-104.8137818, 41.1319208], [-104.8138809, 41.1320745], [-104.8148308, 41.1317136], [-104.8150304, 41.1316367], [-104.8149393, 41.1314925]]}]
import sys
from pathlib import Path
REF="73001934"; NAME="Union Pacific Railroad Depot"
GERS="66448b10-fca9-4766-bacd-42e302a2bed5"
ANG=25; EAVE=11.0; TOTAL=36.0
WALL=[0.73,0.64,0.51,1]; ROOF=[0.34,0.35,0.37,1]; ACCENT=[0.30,0.20,0.16,1]
TEXTURE="ashlar"
ANCHOR=(-104.8144926, 41.1317676)
WKB="01030000000100000006000000696e2af727345ac0ab9509bfd49044401f45420015345ac0c2d4e0c7e2904440b315ea9f16345ac05a1135d1e79044408171153026345ac01e38c2fddb904440bb4f447529345ac008baac78d9904440696e2af727345ac0ab9509bfd4904440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,3.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented 350x53 ft = 106.7x16.2 m, modelled u -45..59 (104 m,
# inset in the 108 m outline), v -9..7. West wing u -45..-17,
# centre u -17..20, east wing u 20..59. Tower u -17..-10.3,
# v -0.3..6.4 (22 ft square, north face near-flush).
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=3.0)
    s.B.c=s.T(7,-1)
    # Stage 1 massing: wings, centre block, cross gables, tower.
    for u0,u1 in ((-45,-17),(20,59)):
        s.prism([(u0,-9),(u1,-9),(u1,7),(u0,7)],0,6.2,mat="wall")
        s.roof_hip(u0,u1,-9,7,6.2,10.5,7.5,over=0.5)
    s.prism([(-17,-9),(20,-9),(20,7),(-17,7)],0,EAVE,mat="wall")
    s.roof_gable(-17,20,-9,7,EAVE,17.3,axis="u",over=0.5)
    for c in (-3.5,12.5):                                  # cross gables N+S, deepened
        s.box(c-3.8,c+3.8,5.8,8.6,0,13.0,"wall")
        s.roof_gable(c-3.8,c+3.8,5.8,8.6,13.0,16.9,axis="v",over=0.3)
        s.box(c-3.8,c+3.8,-10.6,-7.8,0,13.0,"wall")
        s.roof_gable(c-3.8,c+3.8,-10.6,-7.8,13.0,16.9,axis="v",over=0.3)
        s.cone(c,8.6,0.22,16.5,17.6,mat="accent",seg=6)   # gable finials
        s.cone(c,-10.6,0.22,16.5,17.6,mat="accent",seg=6)
    # Stage-5 tower: shaft slimmed to 6.0 m square (documented ~22 ft
    # incl. turrets), steep lengthened pyramid to documented 36 m.
    s.prism([(-16.65,0.05),(-10.65,0.05),(-10.65,6.05),(-16.65,6.05)],0,27.8,mat="wall")
    s.box(-17.0,-10.3,-0.3,6.4,27.8,28.7,"wall")           # arcade stage
    s.pyramid(-13.65,3.05,3.45,3.45,28.7,35.5,mat="roof")  # tower roof
    s.cone(-13.65,3.05,0.16,35.5,36.4,mat="accent",seg=6)  # weathervane
    for u,v in ((-16.65,0.05),(-10.65,0.05),(-16.65,6.05),(-10.65,6.05)):
        s.cyl(u,v,0.72,24.2,28.9,mat="wall",seg=10)        # turrets
        s.cone(u,v,0.92,28.9,30.9,mat="roof",seg=10)
    s.chimney(19.2,-1,13.8,17.2,w=1.6,mat="wall")          # E-end chimney
    if stage<2: return s
    # Stage 2 openings/features. Wing arcades: round-arch openings
    # north and south, linked rhythm per Section 7/photos.
    for u0,u1 in ((-45,-17),(20,59)):
        u=u0+3.2
        while u<u1-2.4:
            s.win(((u+0.95,7.0),(u-0.95,7.0)),0.5,1.8,0.7,5.2,"arch")
            s.win(((u-0.95,-9.0),(u+0.95,-9.0)),0.5,1.8,0.7,5.2,"arch")
            u+=4.6
    # Centre ground floor arches + upper paired windows, N and S.
    for u in (-7.5,-0.5,6.5,16.5):
        s.win(((u+1.0,7.0),(u-1.0,7.0)),0.5,1.9,0.6,5.0,"arch")
        s.win(((u-1.0,-9.0),(u+1.0,-9.0)),0.5,1.9,0.6,5.0,"arch")
    for u in (-7.5,-3.5,-0.5,3.5,6.5,12.5,16.5):
        for h0,h1 in ((6.0,8.3),(9.0,10.7)):
            s.win(((u+0.8,7.0),(u-0.8,7.0)),0.5,1.5,h0,h1,"rect")
            s.win(((u-0.8,-9.0),(u+0.8,-9.0)),0.5,1.5,h0,h1,"rect")
    for c in (-3.5,12.5):                                  # cross-gable windows
        s.win(((c+0.9,8.6),(c-0.9,8.6)),0.5,1.7,0.6,5.2,"arch")
        s.win(((c+0.75,8.6),(c-0.75,8.6)),0.5,1.4,8.8,12.2,"arch")
        s.win(((c-0.9,-10.6),(c+0.9,-10.6)),0.5,1.7,0.6,5.2,"arch")
        s.win(((c-0.75,-10.6),(c+0.75,-10.6)),0.5,1.4,8.8,12.2,"arch")
    # Tower: entry arch at base (enclosed breezeway), paired windows,
    # four clock faces, arcade arches below the roof.
    s.win(((-12.45,6.05),(-14.85,6.05)),0.5,2.25,0.4,5.4,"arch")
    for h0,h1 in ((7.0,9.6),(11.2,13.8),(15.8,18.4)):
        s.win(((-12.95,6.05),(-14.35,6.05)),0.5,1.3,h0,h1,"rect")
        s.win(((-10.65,3.75),(-10.65,2.35)),0.5,1.3,h0,h1,"rect")
        s.win(((-16.65,2.35),(-16.65,3.75)),0.5,1.3,h0,h1,"rect")
    # Enlarged 3.0 m clock faces, all four sides.
    s.win(((-12.15,6.05),(-15.15,6.05)),0.5,3.0,20.3,23.9,"disc")
    s.win(((-12.15,0.05),(-15.15,0.05)),0.5,3.0,20.3,23.9,"disc")
    s.win(((-10.65,4.55),(-10.65,1.55)),0.5,3.0,20.3,23.9,"disc")
    s.win(((-16.65,1.55),(-16.65,4.55)),0.5,3.0,20.3,23.9,"disc")
    # Arcade arches below the roof, all four faces.
    for u in (-15.9,-13.65,-11.4):
        s.win(((u+0.65,6.4),(u-0.65,6.4)),0.5,1.2,25.0,27.7,"arch")
        s.win(((u-0.65,-0.3),(u+0.65,-0.3)),0.5,1.2,25.0,27.7,"arch")
    for v in (0.8,3.05,5.3):
        s.win(((-10.3,v+0.65),(-10.3,v-0.65)),0.5,1.2,25.0,27.7,"arch")
        s.win(((-17.0,v-0.65),(-17.0,v+0.65)),0.5,1.2,25.0,27.7,"arch")
    # Dormers: four small hipped on centre north slope; shed dormers
    # on wing roofs (hand-built, per Section 7).
    for u in (-12.5,1.5,8.0,17.5):
        s.box(u-0.85,u+0.85,4.0,6.2,11.9,13.8,"wall")
        s.pyramid(u,5.1,1.05,1.25,13.8,14.8,mat="roof")
        s.win(((u+0.45,6.2),(u-0.45,6.2)),0.5,0.85,12.2,13.6,"rect")
    for u in (-38,-30,30,42,52):
        s.box(u-1.3,u+1.3,3.2,6.4,7.0,8.5,"wall")
        s.roof_shed_v(u-1.3,u+1.3,3.2,6.4,9.1,8.4,over=0.2)
        s.win(((u+0.85,6.4),(u-0.85,6.4)),0.5,1.6,7.2,8.4,"rect")
    # Dispatcher's bay, south side of centre.
    s.prism([(1.0,-9),(8.0,-9),(7.2,-11.0),(1.8,-11.0)],0,6.8,mat="wall")
    s.roof_shed_v(1.0,8.0,-11.0,-9,6.8,8.2,over=0.3)
    for u in (3.0,4.5,6.0):
        s.win(((u-0.65,-11.0),(u+0.65,-11.0)),0.5,1.2,1.2,5.6,"arch")
    if stage<3: return s
    # Stage 3 materials/refinement: red-stone beltcourses/watertable,
    # corbelled sills, tower stage bands, cross-gable parapet copings.
    for u0,u1 in ((-45,-17),(20,59)):
        s.band(u0,u1,-9,7,0,1.15,mat="accent",off=0.2)
        s.band(u0,u1,-9,7,5.25,5.85,mat="accent",off=0.18)
        s.band(u0,u1,-9,7,5.95,6.25,mat="trim",off=0.26)
    s.band(-17,20,-9,7,0,1.25,mat="accent",off=0.2)
    s.band(-17,20,-9,7,5.2,5.85,mat="accent",off=0.19)
    s.band(-17,20,-9,7,8.45,8.95,mat="accent",off=0.17)
    s.band(-17,20,-9,7,EAVE-0.55,EAVE,mat="trim",off=0.28)
    s.band(-16.65,-10.65,0.05,6.05,19.85,20.45,mat="accent",off=0.22)
    s.band(-16.65,-10.65,0.05,6.05,24.05,24.65,mat="accent",off=0.22)
    s.band(-16.65,-10.65,0.05,6.05,0,1.25,mat="accent",off=0.2)
    s.band(-17.0,-10.3,-0.3,6.4,27.65,28.0,mat="accent",off=0.2)
    for c in (-3.5,12.5):  # cross-gable red-stone parapet copings
        s.box(c-4.05,c+4.05,8.35,8.85,12.8,13.3,"accent")
        s.box(c-4.05,c+4.05,-10.85,-10.35,12.8,13.3,"accent")
        s.box(c-4.05,c+4.05,8.35,8.85,5.35,5.8,"accent")
        s.box(c-4.05,c+4.05,-10.85,-10.35,5.35,5.8,"accent")
    # Corner quoins (alternating red-stone blocks) at centre/wing ends.
    for u,v,hmax in ((-17,7,10.6),(20,7,10.6),(-17,-9,10.6),(20,-9,10.6),
                     (-45,7,5.4),(59,7,5.4),(-45,-9,5.4),(59,-9,5.4)):
        for k in range(6):
            h=0.9+k*1.55; wdt=0.85 if k%2 else 0.6
            if h>hmax: break
            s.box(u-wdt/2,u+wdt/2,v-0.28,v+0.28,h,h+0.72,"accent")
    # Voussoir strips over the wing arcade arches, north and south.
    for u0,u1 in ((-45,-17),(20,59)):
        u=u0+3.2
        while u<u1-2.4:
            s.box(u-1.15,u+1.15,6.92,7.22,5.05,5.5,"accent")
            s.box(u-1.15,u+1.15,-9.22,-8.92,5.05,5.5,"accent")
            u+=4.6
    if stage<5: return s
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5: documented 350x53 ft inset ~2 m in oversize outline, centre ridge 17.3 m, wing ridge 10.5 m, slimmed tower 36 m with 3.0 m clocks (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

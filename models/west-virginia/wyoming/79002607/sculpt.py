#!/usr/bin/env python3
"""Wyoming County Courthouse and Jail (Main St., Pineville).
Evidence: 1916 Wyoming County Courthouse (and 1929 Jail): temple-form native cut-stone Neoclassical, central block with flanking wings, approx 120 ft front x 54 ft side, two stories, eleven bays front/rear, nine sides, massive 54x24 ft tetrastyle portico with triangular pediment and Roman Doric columns on south front, rock-faced ashlar with dressed quoins/trim, water tables/belt courses, centre block medium-pitch gable roof, wings flat roofs with balustrade, domed clock cupola with belfry of three open arches each side at front ridge, arched transomed first-floor windows, tall 12/12 courtroom windows above. Photos viewed: stone wings with balustrade, central gable block, clock cupola. Jail (94x50 ft, east) is the separate 433 m2 candidate: SCOPE FLAG (stage 5) - the Jail is a separate footprint/GERS and is explicitly NOT modelled in this candidate; footprints are not merged. A Jail model belongs in its own building directory on its own footprint.
MATCH: Top candidate score 35.7, Overture name 'Wyoming County Courthouse' (name-sim 0.85), 1030 m2, width 37.0 m = 121 ft matching nomination 120 ft front, portico protrusion on south in footprint. Second candidate score 33.7 / 433 m2 is the Jail (94x50 ft = 437 m2) 6.3 m away - close margin explained: complex split into two footprints, this is the courthouse. Identity verified, not merged.
Frame u at 6.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002607"; NAME='Wyoming County Courthouse and Jail'; GERS="f3d687de-e838-4c50-b0c1-b0931c809f85"
ANG=6.4; EAVE=10.0; TOTAL=18.4
WALL=[0.58, 0.53, 0.46, 1]; ROOF=[0.60, 0.57, 0.51, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-81.538036625, 37.583945783333334)
FOOTPRINTS=[
 {'gersId': 'f3d687de-e838-4c50-b0c1-b0931c809f85', 'version': 2, 'outline': [[-81.5381573, 37.5840525], [-81.538253, 37.5840441], [-81.5382212, 37.5838183], [-81.5381191, 37.5838273], [-81.5381133, 37.5837862], [-81.537924, 37.5838029], [-81.5379306, 37.5838499], [-81.5378053, 37.583861], [-81.5378365, 37.584083], [-81.537959, 37.5840721], [-81.5379608, 37.5840848], [-81.5381594, 37.5840673], [-81.5381573, 37.5840525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a2e6502b716254c0d252793bc2ca424054feb5bc726254c0fc7502f5c1ca4240e3005537726254c035a7dc8ebaca424097f6178b706254c089015cdabaca4240bb42c472706254c0956d9681b9ca4240f2eec8586d6254c0ad67ad0dbaca424021a177746d6254c0ed22f197bbca424064c7eb666b6254c076340ef5bbca42401686c8e96b6254c02593533bc3ca4240b0e595eb6d6254c0c600e4dfc2ca4240eba122f36d6254c09c0b6d4ac3ca42403dc21f34716254c0de14a0b7c2ca4240a2e6502b716254c0d252793bc2ca4240",-81.538036625,37.583945783333334)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
    # Stage-5 fix (largest first): Jail explicitly scoped out above (separate
    # footprint, not merged); remove invented third front tier (tall 12/12
    # courtroom windows ARE the centre second floor); 11 rear / 9 side bays;
    # portico deepened to documented 24 ft (7.3 m); cupola raised clear.
    s.walls(-17.8,19.2,-12.2,13.1,0,7.6)  # stone wings + central block base, 11-bay south front at v-
    for u0,u1 in [(-17.8,-8.7),(8.4,19.2)]:  # flat wing roofs behind balustrades
        s.box(u0,u1,-12.2,13.1,7.6,7.78,mat='roof')  # thin flat roof slab, light tin
        s.walls(u0,u1,-12.2,13.1,7.78,8.05,sides='SW' if u0<0 else 'SE')  # balustrade parapet base front/side
        s.rail(((u0,-12.2),(u1,-12.2)),7.9,8.45,n=14)  # balustrade rail, front
        s.rail(((u1,13.1),(u0,13.1)),7.9,8.45,n=14)  # balustrade rail, rear
    s.rail(((-17.8,13.1),(-17.8,-12.2)),7.9,8.45,n=16); s.rail(((19.2,-12.2),(19.2,13.1)),7.9,8.45,n=16)  # side balustrades
    s.walls(-8.7,8.4,-12.2,13.1,7.6,10.0)  # raised central block
    s.roof_gable(-8.7,8.4,-12.2,13.1,10.0,13.2,axis='v',over=0.35)  # medium-pitch centre gable, ridge front-back
    # Massive tetrastyle portico, 54 ft wide x 24 ft deep: entablature front
    # at v=-19.5, 7.3 m in front of the v=-12.2 front wall.
    s.box(-8.7,8.1,-19.5,-12.2,9.55,10.05,mat='trim')  # portico entablature
    s.roof_gable(-8.7,8.1,-19.5,-12.2,10.05,12.45,axis='v',over=0.18,mat='trim',gable='trim')  # triangular pediment
    for u in (-7.5,-2.7,2.1,6.9):
        s.column(u,-18.7,0,9.55,r=0.62)  # heavy Roman Doric (Tuscan) columns
        s.box(u-0.5,u+0.5,-12.5,-12.18,0,9.55,mat='trim')  # matching dressed limestone pilaster
    s.box(-8.7,8.1,-19.5,-12.2,0,0.55,mat='trim')  # portico terrace/stylobate
    # Domed clock cupola at front ridge, raised clear of pediment/ridge:
    # belfry with three open arches per side, clock stage, hemispherical dome.
    s.box(-2.5,1.9,-12.3,-8.1,11.6,13.0,mat='wall')  # cupola pedestal astride ridge
    s.box(-2.3,1.7,-12.1,-8.3,13.0,15.05,mat='trim')  # belfry
    s.box(-2.55,1.95,-12.35,-8.05,15.05,15.4,mat='trim')  # belfry cornice/frieze
    s.cyl(-0.3,-10.2,1.85,15.4,16.85,mat='trim',seg=16)  # clock stage
    for r,h0,h1 in [(1.95,16.85,17.45),(1.7,17.45,17.95),(1.25,17.95,18.3),(0.65,18.3,18.4)]:
        s.cyl(-0.3,-10.2,r,h0,h1,mat='roof',seg=16)  # stepped dome
    # openings/features
    front=((-17.8,-12.2),(19.2,-12.2)); rear=((19.2,13.1),(-17.8,13.1))
    bays11=[(i+0.5)/11 for i in range(11)]; bays9=[(i+0.5)/9 for i in range(9)]
    W(front,[0.5],2.4,0.55,4.4,'arch')  # arched transomed main entry (centre bay)
    W(front,[t for t in bays11 if abs(t-0.5)>0.01],1.25,0.9,4.3,'arch')  # eleven-bay front, arched 1st floor
    W(front,[bays11[i] for i in (0,1,2,3,7,8,9,10)],1.25,5.0,7.2)  # wing second-floor sash
    W(front,[bays11[i] for i in (4,5,6)],1.55,4.85,7.45)  # tall 12/12 courtroom windows = centre 2nd floor (no third tier)
    W(rear,bays11,1.25,0.9,4.3,'arch')  # rear eleven bays, 1st floor
    W(rear,[bays11[i] for i in (0,1,2,3,7,8,9,10)],1.25,5.0,7.2)
    W(rear,[bays11[i] for i in (4,5,6)],1.55,4.85,7.45)  # rear courtroom windows, same tier
    for seg in [((-17.8,13.1),(-17.8,-12.2)),((19.2,-12.2),(19.2,13.1))]:
        W(seg,bays9,1.2,0.9,4.3,'arch'); W(seg,bays9,1.2,5.0,7.2)  # nine-bay sides
    for seg in [((-2.3,-12.1),(1.7,-12.1)),((1.7,-8.3),(-2.3,-8.3)),((1.7,-12.1),(1.7,-8.3)),((-2.3,-8.3),(-2.3,-12.1))]:
        W(seg,[0.22,0.5,0.78],0.68,13.35,14.8,'arch')  # belfry three open arches, every side
    for seg in [((-2.15,-12.05),(1.55,-12.05)),((1.55,-8.35),(-2.15,-8.35)),((1.55,-12.05),(1.55,-8.35)),((-2.15,-8.35),(-2.15,-12.05))]:
        W(seg,[0.5],1.25,15.55,16.7,'disc')  # clock faces, all sides
    # Smaller west entrance portico: one-bay likeness of the larger
    W(((-17.8,-3.0),(-17.8,3.0)),[0.5],1.9,0,3.6,'door')  # west double doors with transom
    for v in (-1.9,1.9): s.column(-19.7,v,0,4.7,r=0.36)
    s.box(-20.1,-17.8,-2.7,2.7,4.7,5.05,mat='trim')
    s.roof_gable(-20.1,-17.8,-2.7,2.7,5.05,5.95,axis='u',over=0.15,mat='trim',gable='trim')
    s.chimney(5.5,8.0,11.2,14.4,w=0.9,mat='wall')  # single brick chimney, corbelled cap
    # Dressed quoins at the four corners: alternating long/short stones
    for cu,cv in [(-17.8,-12.2),(19.2,-12.2),(19.2,13.1),(-17.8,13.1)]:
        for i in range(8):
            ln=1.15 if i%2==0 else 0.75
            s.box(cu-0.14 if cu<0 else cu-ln, cu+ln if cu<0 else cu+0.14, cv-0.14, cv+0.14, i*0.95,(i+1)*0.95,mat='trim')
            s.box(cu-0.14, cu+0.14, cv-0.14 if cv<0 else cv-ln, cv+ln if cv<0 else cv+0.14, i*0.95,(i+1)*0.95,mat='trim')
    # materials/refinement
    s.band(-17.8,19.2,-12.2,13.1,0.55,0.9,mat='trim',off=0.09)  # water table
    s.band(-17.8,19.2,-12.2,13.1,4.6,4.9,mat='trim',off=0.07)  # belt course
    s.band(-17.8,19.2,-12.2,13.1,7.25,7.6,mat='trim',off=0.10)  # wing cornice
    s.steps(((-8.7,-19.5),(8.1,-19.5)),0.5,w=7.0,top=0.55,n=4)  # portico steps at terrace front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wing eave 7.6 m, centre eave 10.0 m, ridge 13.6 m, total 18.4 m (clock cupola) from two stories + portico/cupola in Section 7/photos; Overture height 8.25 m consistent with wing eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

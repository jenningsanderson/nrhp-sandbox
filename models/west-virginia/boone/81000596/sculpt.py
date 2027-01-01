#!/usr/bin/env python3
"""Boone County Courthouse (State St., Madison).
Evidence: 1921 Boone County Courthouse: three-story gray limestone Neo-Classical Revival rectangle, tetrastyle two-story portico with triangular pediment on entrance elevation and near-identical south portico, north pavilion with engaged columns and blind bays, Corinthian capitals, dentiled/modillioned cornice, arched first-floor windows with keystones, near-square second-floor casements, square third-floor attic windows above main cornice, domed open Renaissance belvedere with eight arched openings and colonettes (dome gold-leafed 1977). Photo 1 viewed: portico with Corinthian columns, arched ground floor, belvedere dome above.
MATCH: Top candidate score 55.3, Overture name exactly 'Boone County Courthouse', 1001 m2 stepped plan 47.3x28.6 m (portico/pavilion protrusions in footprint), dist 9.7 m; 2nd is Boone County Courthouse Annex 738 m2 - separate. Identity verified; footprint includes portico projections, not merged with annex.
Frame u at 64.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000596"; NAME='Boone County Courthouse'; GERS="5ca678da-b856-4c1d-bc1f-19a1c793f2f1"
ANG=64.3; EAVE=11.6; TOTAL=19.0
WALL=[0.66, 0.63, 0.57, 1]; ROOF=[0.72, 0.55, 0.22, 1]  # gilded copper belvedere dome (roof mat)
ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-81.819097978125, 38.066510665625)
FOOTPRINTS=[
 {'gersId': '5ca678da-b856-4c1d-bc1f-19a1c793f2f1', 'version': 1, 'outline': [[-81.8190916, 38.0666744], [-81.8191098, 38.0666812], [-81.8191584, 38.0666012], [-81.8191699, 38.0666055], [-81.8191754, 38.0665966], [-81.8192145, 38.0666113], [-81.8192666, 38.0665255], [-81.819228, 38.066511], [-81.819233, 38.0665027], [-81.8192186, 38.0664972], [-81.8192755, 38.0664036], [-81.8192437, 38.0663916], [-81.8192619, 38.0663618], [-81.8192362, 38.0663521], [-81.8192489, 38.0663312], [-81.8191492, 38.0662937], [-81.8191349, 38.0663174], [-81.8191008, 38.0663045], [-81.8190842, 38.0663319], [-81.8190576, 38.0663219], [-81.8190046, 38.0664091], [-81.8189805, 38.0664001], [-81.8189185, 38.0665023], [-81.8189397, 38.0665102], [-81.8188863, 38.0665982], [-81.8188999, 38.0666033], [-81.8188786, 38.0666383], [-81.8189229, 38.066655], [-81.8189099, 38.0666764], [-81.8190271, 38.0667205], [-81.8190394, 38.0667002], [-81.8190692, 38.0667114], [-81.8190916, 38.0666744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000021000000699b2cff6b7454c07ebd67c98808434052b5824b6c7454c007a1720289084340998f5a176d7454c0ebef5b6386084340879796476d7454c0eb1d6e8786084340042ca85e6d7454c02c83c53c860843402d7aa7026e7454c0a38515b886084340216d2ddd6e7454c0ce6c57e883084340ebfd463b6e7454c081e9b46e8308434074b33f506e7454c040cc14298308434098d1d9136e7454c046a3f1fa8208434080ba81026f7454c0182bc5e97f0843400fbd207d6e7454c0545d1b857f084340f7d676c96e7454c0135a208b7e084340c2acab5d6e7454c0aec2c1397e0843402d32f0926e7454c02b5a6f8a7d084340da22c4f06c7454c026b7dc4f7c084340c8a0c9b46c7454c0f013ac167d0843402808c3256c7454c0f08975aa7c084340e7ea22e06b7454c03d974e907d084340936291706b7454c019c16b3c7d084340821145926a7454c01254e81780084340f3e32f2d6a7454c0bff968cc7f084340b8e52329697454c0edcdb9258308434059390f82697454c0dbecfe67830843401e6915a2687454c07a7c314a86084340a74c20db687454c020a7f974860843403c99c981687454c09d94939a87084340835c983b697454c0b48eaa2688084340b8b71105697454c01fb52eda880843406a42a4f06a7454c084bc1e4c8a084340ab483b246b7454c07ed1d4a1890843404cca38a16b7454c09ca2c8ff89084340699b2cff6b7454c07ebd67c988084340",-81.819097978125,38.066510665625)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-23.6,21.1,-12.5,9.1,0,11.6)  # three-story limestone rectangle EXTENDED west to footprint u=-23.6
    s.walls(-6.6,6.0,-14.6,-12.5,9.2,11.6)  # south portico entablature zone (columns below, openings stage)
    s.roof_gable(-6.6,6.0,-14.8,-12.3,11.6,13.4,axis='v',over=0.15,mat='trim',gable='trim')  # south pediment
    s.walls(21.1,23.7,-6.9,4.5,9.2,11.6)  # entrance (NE) portico entablature zone
    s.roof_gable(20.9,23.9,-6.9,4.5,11.6,13.4,axis='u',over=0.15,mat='trim',gable='trim')  # entrance pediment
    s.walls(-4.9,5.6,9.1,14.0,0,11.6)  # north pavilion, engaged columns, blind bays
    for _i in range(9): s.box(-23.6+_i*4.97,-23.6+(_i+1)*4.97,-12.5,14.0,11.45,11.62,mat='wall')  # flat roof in segments (limestone tone, no single-quad mis-sort over attic)
    s.walls(-8.0,8.0,-5.5,4.5,11.6,13.0)  # attic mass SHRUNK/set back (was 20x13), square windows above cornice all sides
    s.cyl(0,-0.5,3.15,13.0,13.4,mat='trim',seg=8); s.cyl(0,-0.5,3.15,15.45,15.8,mat='trim',seg=8)  # belvedere base/entablature rings, OPEN drum between
    s.cyl(0,-0.5,3.3,15.8,16.35,mat='roof',seg=8); s.cone(0,-0.5,3.3,16.35,18.3,mat='roof',seg=8); s.cone(0,-0.5,1.55,17.7,19.0,mat='roof',seg=8)  # eight-segment BELL-profile gilded dome (stepped)
    # openings/features

    for u in (-5.2,-1.8,1.6,5.0): s.column(u,-14.1,0,9.2,r=0.42)  # south tetrastyle portico
    for v in (-5.7,-2.7,0.3,3.3): s.column(23.2,v,0,9.2,r=0.42); s.box(22.75,23.65,v-0.55,v+0.55,8.55,9.2,mat='trim')  # entrance tetrastyle, EQUAL 3.0m spacing + Corinthian capitals
    for u in (-5.2,-1.8,1.6,5.0): s.box(u-0.55,u+0.55,-14.55,-13.65,8.55,9.2,mat='trim')  # south capitals
    for u in (-4.2,-0.5,3.2): s.column(u,13.85,0,9.2,r=0.36)  # north engaged columns
    W(((-23.6,-12.5),(21.1,-12.5)),[0.06,0.16,0.26,0.36,0.64,0.74,0.84,0.94],1.3,0.9,4.4,'arch'); W(((-23.6,-12.5),(21.1,-12.5)),[0.06,0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95],1.35,5.4,8.4)  # south arched 1st (keystones/extrados via arch trim) / square 2nd, extended west
    W(((-6.6,-12.5),(6.0,-12.5)),[0.5],2.2,0,4.4,'door')  # south entrance door behind south portico
    W(((21.1,9.1),(-23.6,9.1)),[0.07,0.17,0.27,0.73,0.83,0.93],1.3,0.9,4.4,'arch'); W(((21.1,9.1),(-23.6,9.1)),[0.07,0.17,0.27,0.73,0.83,0.93],1.35,5.4,8.4)  # north windows flanking pavilion, extended west
    W(((-4.9,14.0),(5.6,14.0)),[0.5],1.4,0.9,4.4,'arch'); W(((-4.9,14.0),(5.6,14.0)),[0.5],1.4,5.4,8.4)  # pavilion centre openings, blind side bays
    W(((21.1,-12.5),(21.1,9.1)),[0.5],2.4,0,4.6,'door');  # entrance double door (was arch window) W(((21.1,-12.5),(21.1,9.1)),[0.2,0.8],1.3,0.9,4.4,'arch'); W(((21.1,-12.5),(21.1,9.1)),[0.2,0.5,0.8],1.35,5.4,8.4)  # entrance elevation behind portico
    W(((-23.6,9.1),(-23.6,-12.5)),[0.25,0.5,0.75],1.3,0.9,4.4,'arch'); W(((-23.6,9.1),(-23.6,-12.5)),[0.25,0.5,0.75],1.35,5.4,8.4)  # west end at footprint (fenestration INFERRED: nomination silent on west bays)
    W(((-8.0,-5.5),(8.0,-5.5)),[0.15,0.35,0.5,0.65,0.85],1.1,11.85,12.75); W(((8.0,4.5),(-8.0,4.5)),[0.15,0.35,0.5,0.65,0.85],1.1,11.85,12.75)
    W(((8.0,-5.5),(8.0,4.5)),[0.3,0.7],1.1,11.85,12.75); W(((-8.0,4.5),(-8.0,-5.5)),[0.3,0.7],1.1,11.85,12.75)  # square attic windows ALL sides
    for a in range(0,360,45):
        import math as _m; u,v=2.95*_m.sin(_m.radians(a)),-0.5+2.95*_m.cos(_m.radians(a))
        W(((u-0.55,v),(u+0.55,v)),[0.5],0.95,13.45,15.45,'arch')  # eight OPEN belvedere arches (dark openings, no solid drum)
        cu,cv=2.95*_m.sin(_m.radians(a+22.5)),-0.5+2.95*_m.cos(_m.radians(a+22.5))
        s.column(cu,cv,13.4,15.45,r=0.16); s.box(cu-0.22,cu+0.22,cv-0.22,cv+0.22,13.4,13.95,mat='trim')  # colonettes + urn blocks at arch bases
    # materials/refinement

    s.band(-23.6,21.1,-12.5,9.1,9.0,9.5,mat='trim',off=0.12)  # dentiled/modillioned main cornice, extended west
    s.band(-23.6,21.1,-12.5,9.1,4.75,5.05,mat='trim',off=0.07); s.band(-23.6,21.1,-12.5,9.1,0.5,0.85,mat='trim',off=0.08)
    for t in (0.06,0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95):
        u=-23.6+44.7*t; s.box(u-0.85,u+0.85,-12.72,-12.42,8.42,8.62,mat='trim'); s.box(u-0.85,u+0.85,-12.72,-12.42,5.18,5.4,mat='trim')  # 2nd-floor architrave trim + lugsills, south
    s.steps(((-6.6,-14.6),(6.0,-14.6)),0.5,w=6.0,top=0.7,n=5)  # monumental south steps
    s.steps(((23.7,-6.9),(23.7,4.5)),0.5,w=5.0,top=0.7,n=5)  # entrance steps
    s.brackets(((-23.6,-12.5),(21.1,-12.5)),9.0,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.6 m / total 19.0 m (belvedere dome) from three stories + attic above cornice + belvedere in Section 7/photo; no Overture height (floors 4 incl attic).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

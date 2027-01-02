#!/usr/bin/env python3
"""Graham County Courthouse (07000883), 12 N. Main St., Robbinsville.
Evidence: NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO nomination GH0039 Section 7 read in full via files.nc.gov, nomination photos listed but not viewed as images. 1941-42 one-story-over-lower-story Neoclassical Revival T-plan native-stone WPA courthouse facing west; irregularly coursed cut stone in red/orange/grey/light-brown shades; symmetrical five-bay facade (top of T) with partial-width pedimented portico on four square stuccoed masonry posts, clock in pediment (ca.2000, synthetic siding), double-leaf entrance with transom under flat arch/keystone, large 12/12 double-hung facade windows with concrete lintels/sills, lower windows partially below grade with light wells; front-block side elevations three bays deep, 12/12 both stories, slender louvered gable vents, cornice returns; two-story rear ell east housing courtroom over jail/jailer's quarters, ell sides seven bays, rear six bays 9/9 upper + 6/6 lower NE, interior stone chimney at rear, 1980s shed canopy/addition on south/rear (simplified/omitted as noncontributing). Asphalt roof.
MATCH: Named candidate 'Graham County Courthouse' score 41.2 chosen over nearer unnamed/'Lynns Place' candidate at 14.2m (score 25.8, 429.9m2): explicit rejection of wrong nearest by exact name + T-plan footprint (front block west, ell east) convergence. Margin 15.4. Chosen GERS 200df160-e0b5-4246-bcb0-405c4af4fd7a v2, score 41.2, dist 23.8m, area 716.1m2, margin 15.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, dimensions explicit in build() from footprint extents + evidence.
No procedural generator; individual specification."""
import math, sys
from pathlib import Path
REF="07000883"; NAME="Graham County Courthouse"; GERS="200df160-e0b5-4246-bcb0-405c4af4fd7a"
ANG=0; EAVE=7.4; TOTAL=10.0
WALL=[0.63, 0.53, 0.42, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-83.80676454166667, 35.32306388333333)
FOOTPRINTS=[{'gersId': '200df160-e0b5-4246-bcb0-405c4af4fd7a', 'version': 2, 'outline': [[-83.8067253, 35.3231857], [-83.8068577, 35.3231749], [-83.8068471, 35.3231008], [-83.8068759, 35.3230964], [-83.8068652, 35.3230543], [-83.8068625, 35.3230127], [-83.8068344, 35.3230165], [-83.8068239, 35.3229354], [-83.8067455, 35.3229415], [-83.8064965, 35.3229647], [-83.8065245, 35.3231476], [-83.806716, 35.3231361], [-83.8067253, 35.3231857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c5162763a1f354c0770426265ea94140a6817a8ea3f354c0ac318dcb5da94140d6d70462a3f354c0dda7f45d5ba941408e9bd0daa3f354c048ba0b395ba94140f491efada3f354c085aae2d759a941409a779ca2a3f354c0a958eb7a58a941406b52c02ca3f354c0c1c8cb9a58a941406508b600a3f354c03fdc7af255a941407eace0b7a1f354c0b682a62556a94140a9f57ea39df354c0982144e856a941400ebbef189ef354c0f4e38ae65ca941403c4a253ca1f354c018d412865ca94140c5162763a1f354c0770426265ea94140",-83.80676454166667,35.32306388333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage1 massing: west front block (facade -u) + east two-story ell, T-plan
    s.walls(-10,4,-14,13.5,0,EAVE)
    s.walls(4,23,-10.5,9,0,EAVE)
    s.roof_gable(-10,4,-14,13.5,EAVE,TOTAL,axis='v',over=0.45)
    s.roof_gable(4,23,-10.5,9,EAVE,9.7,axis='u',over=0.45)
    s.box(-12.6,-10,-6.2,6.2,6.55,7.15,mat='trim')  # portico entablature
    s.roof_gable(-12.6,-10,-6.2,6.2,7.15,8.55,axis='u',over=0.3)  # pedimented portico
    # STAGE2
    F=((-10,13.5),(-10,-14))
    for i in range(5):
        t=(i+0.5)/5
        if i!=2: s.win(F,t,1.45,3.15,6.45)  # large 12/12 facade windows
        s.win(F,t,1.15,0.55,2.15)  # lower story, partly below grade
    s.win(F,0.5,2.0,1.15,4.35,'door'); s.win(F,0.5,1.8,4.45,5.15)  # entrance + transom
    for v,sgn in ((13.5,1),(-14,-1)):
        seg=((-10,v),(4,v)) if sgn>0 else ((4,v),(-10,v))
        for i in range(3):
            t=(i+0.5)/3; s.win(seg,t,1.35,3.15,6.45); s.win(seg,t,1.15,0.55,2.15)
        s.win(seg,0.5,0.55,7.85,9.15)  # slender louvered gable vent
    for v in (9,-10.5):
        seg=((4,v),(23,v)) if v>0 else ((23,v),(4,v))
        for i in range(7):
            t=(i+0.5)/7; s.win(seg,t,1.3,3.15,6.45); s.win(seg,t,1.1,0.55,2.15)
    R=((23,9),(23,-10.5))
    for i in range(6):
        t=(i+0.5)/6; s.win(R,t,1.2,3.3,6.3); s.win(R,t,1.05,0.6,2.1)
    s.win(R,0.5,0.55,7.9,9.0)
    PF=((-12.6,6.2),(-12.6,-6.2)); s.win(PF,0.5,1.25,7.3,8.35,'disc')  # pediment clock
    # STAGE3
    for v in (-5.4,-1.8,1.8,5.4): s.box(-12.45,-11.85,v-0.32,v+0.32,0.9,6.55,mat='trim')  # square stuccoed posts
    s.box(-12.8,-9.9,-6.6,6.6,0,0.9,mat='trim'); s.steps(((-12.8,6.6),(-12.8,-6.6)),0.5,w=3.4,top=0.9,n=4)
    s.band(-10,4,-14,13.5,6.85,7.4,mat='trim',off=0.1)
    s.band(4,23,-10.5,9,6.85,7.4,mat='trim',off=0.1)
    s.band(-10,4,-14,13.5,2.55,2.85,mat='trim',off=0.07)  # concrete lintel/sill course level
    s.chimney(21.5,-0.75,7.4,10.35,w=1.0,mat='wall')  # interior stone chimney, rear ell
    s.box(8,20,-12.0,-10.5,2.55,2.8,mat='roof')  # 1980s south shed canopy, simplified
    for u in (9,13,17,19.5): s.column(u,-11.8,0,2.55,r=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m inferred from main story over lower story; ridge 10.0m inferred from gabled front block/ell; Overture height 4.64m inconsistent with two levels, not used.",photo_credit="NRHP nomination substitute text (NC HPO/NARA; NPS PDF not digitized, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

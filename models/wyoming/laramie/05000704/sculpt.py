"""Churchill Public School, 510 W. 29th St., Cheyenne (05000704).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-31 (SE front of original, NW rear, SW front of
1951 addition, front+NE side, entry detail). 1911 2-1/2 story tan brick
Prairie/Foursquare (95 ft E-W x 65 ft N-S), flat tar-and-gravel roof,
stepped brick parapet, tall central chimney, thin concrete cornice and
band below first-story windows, garden-level basement, three-segment
facade with recessed centre, segmental-arch entry with keystone,
twin-leaf doors/sidelights/transom, incised name panel, banks of six
windows in the advanced segments (garden fours), paired centre windows,
identical side entrances, rear banks + fire escape; 1951 one-story
flat-roof SW addition (140x50 ft) with glass-block upper walls, vent
windows below, gable-roofed auditorium at the south end.
Match: top candidate cbdf73fe v2 named "Peak Wellness Center for Youth
& Family" (OSM+Microsoft ML, 1655.0 m2, height 5.64 m, score 90.0,
point-in-footprint); rotated outline 70.5x53.2 m merges original,
addition and auditorium into a stepped blob whose front plane does not
match the documented 29x19.8 m original + 42.7x15.2 m addition, so
components are rooted inside the outline envelope at documented sizes.
footprintProblem: wrong-shape. Frame u NW / v SW (Cheyenne grid);
origin = footprint ring vertex-mean, never NRHP point. No arguments;
writes rounds/stage-1..2.gltf and candidate.gltf (= rounds/stage-3.gltf).
No generic generator, no photo textures. Stage 5 fix (judge HELD 3.1, wrong-shape): glass-block
upper panels with vent windows on BOTH long walls of the 1951
addition, articulated auditorium gable/sides, chimney raised well
clear of the parapet, deeper stepped parapet, stronger connector,
lighter tan brick. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'cbdf73fe-f617-427d-b0ec-006f3ed8191b', 'version': 2, 'outline': [[-104.8271479, 41.1431666], [-104.827306, 41.1431077], [-104.8274569, 41.1433374], [-104.8274395, 41.1433439], [-104.8274798, 41.1434053], [-104.8275305, 41.1433864], [-104.827527, 41.1433811], [-104.827622, 41.1433456], [-104.8273808, 41.142979], [-104.8273567, 41.142988], [-104.8272923, 41.1428902], [-104.8272361, 41.1429111], [-104.8271701, 41.1428109], [-104.8270186, 41.1428675], [-104.8271073, 41.1430022], [-104.8270758, 41.143014], [-104.8270704, 41.1430058], [-104.8269549, 41.1430489], [-104.8269591, 41.1430552], [-104.8268872, 41.143082], [-104.8268827, 41.1430752], [-104.8267647, 41.1431192], [-104.8268113, 41.1431902], [-104.826835, 41.1431814], [-104.8268932, 41.14327], [-104.8271524, 41.1431735], [-104.8271479, 41.1431666]]}]
import sys
from pathlib import Path
REF="05000704"; NAME="Churchill Public School"
GERS="cbdf73fe-f617-427d-b0ec-006f3ed8191b"
ANG=116.5; EAVE=11.2; TOTAL=14.8
WALL=[0.88, 0.76, 0.58, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.62, 0.70, 0.70, 1]
TEXTURE="brick"
ANCHOR=(-104.8271676, 41.1431207)
WKB="0103000000010000001b00000020ddbefdef345ac094707c48539244403672dd94f2345ac024a7655a519244405f16c90df5345ac097a542e158924440cafacdc4f4345ac0614ac9175992444071c6d56df5345ac05ac9d81a5b924440527c7c42f6345ac078584d7c5a924440a663ce33f6345ac0a8aed74f5a924440cfdc43c2f7345ac044030c2659924440a75599cef3345ac0e481c8224d92444018288469f3345ac038dc476e4d924440e32e675bf2345ac09ef5df394a92444084e4ae6ff1345ac0215e32e94a924440a9eedb5af0345ac09481a8a047924440c20b6cdfed345ac0a514747b499244401af27453ef345ac0c62066e54d924440091456cfee345ac0616f62484e92444056dfafb8ee345ac0b41199034e92444016b13ed4ec345ac0489d256d4f9244404b68dce5ec345ac0e9c2fea14f924440c95e4ab8eb345ac0b952cf825092444034886aa5eb345ac0306fc449509244402fff7cb6e9345ac000b7ddba51924440a65df179ea345ac0c90d750e549244400b0c59ddea345ac0a032a3c4539244403ad274d1eb345ac0bc3fdeab56924440b5b39e10f0345ac0b2135e825392444020ddbefdef345ac094707c4853924440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-4,-14)
    # Stage 1 massing: 1911 original (flat roof, stepped parapet, recessed
    # centre between advanced front segments), 1951 one-story flat-roof
    # addition to the SW extending NW, gable-roofed auditorium at its
    # SE (south) end projecting toward the street.
    s.prism([(-14,-29),(5,-29),(5,1),(-14,1)],0,11.2,mat="wall",cap="roof")
    for v0,v1 in ((-29,-19),(-9,1)):
        s.prism([(-14.6,v0),(-14,v0),(-14,v1),(-14.6,v1)],0,11.2,mat="wall",cap="roof")
    s.box(-14.35,-13.95,-19.5,-8.5,11.2,12.7,"wall")  # stage-5: deeper stepped parapet
    s.prism([(-8,11),(39,11),(39,22.5),(-8,22.5)],0,4.6,mat="wall",cap="roof")
    s.prism([(-15,1),(-8,1),(-8,16),(-15,16)],0,5.0,mat="wall",cap="roof")  # stage-5: stronger connector
    s.prism([(-29,2),(-15,2),(-15,14),(-29,14)],0,6.2,mat="wall")
    s.roof_gable(-29,-15,2,14,6.2,8.8,axis="u",over=0.35)
    if stage<2: return s
    # Stage 2 openings: banks of six front/rear, garden-level fours,
    # recessed-centre arched entry with sidelights/transom and paired
    # windows, side entrances, rear fire escape, glass-block addition
    # walls with vent windows below, tall central chimney.
    def bank(u,v0,v1,n,h0,h1,w=0.95):
        for k in range(n):
            v=v0+(v1-v0)*(k+0.5)/n
            s.win(((u,v-0.6),(u,v+0.6)),0.5,w,h0,h1,"rect")
    for v0,v1 in ((-28,-20),(-8,0)):
        bank(-14.6,v0,v1,6,3.7,6.3)
        bank(-14.6,v0,v1,6,7.5,10.1)
        bank(-14.6,v0+1,v1-1,4,0.9,2.3,w=0.85)
    s.win(((-14,-15.3),(-14,-12.7)),0.5,2.3,0.7,4.3,"arch")
    for v in (-17.5,-10.5):
        s.win(((-14,v-0.55),(-14,v+0.55)),0.5,1.0,3.9,6.2,"rect")
        s.win(((-14,v-0.55),(-14,v+0.55)),0.5,1.0,7.6,9.9,"rect")
    s.win(((-14,-15.4),(-14,-12.6)),0.5,2.4,7.6,9.9,"rect")
    s.steps(((-14.2,-16),(-14.2,-12)),0.5,w=3.0,top=0.7,n=3)
    for v0,v1 in ((-28,-20),(-8,0)):
        bank(5,v0,v1,6,3.7,6.3)
        bank(5,v0,v1,6,7.5,10.1)
    s.win(((5,-15.2),(5,-12.8)),0.5,2.0,7.4,10.0,"door")
    for k in range(7):
        s.box(5.3+k*0.02,6.4,-13.2-k*0.55,-12.4-k*0.55,7.2-k*0.95,7.38-k*0.95,"accent")
    s.rail(((6.3,-17.2),(6.3,-12.6)),6.2,7.3,n=7)
    for v,sgn in ((-29,-1),(1,1)):
        seg=((-11,v),(-6,v)) if sgn<0 else ((-6,v),(-11,v))
        s.win(seg,0.5,2.0,0.7,3.6,"door")
        s.win(seg,0.5,1.1,7.6,9.9,"rect")
        for k in range(4):
            u=-12+k*4.6
            seg2=((u-0.5,v),(u+0.5,v)) if sgn<0 else ((u+0.5,v),(u-0.5,v))
            s.win(seg2,0.5,0.9,0.9,2.2,"rect")
    s.B.c=s.T(15,16)
    for k in range(8):
        u=-3+k*5.6
        # stage-5: glass-block upper panel + vent window below on
        # BOTH long walls (SW v=22.5 and NE v=11), same rhythm
        s.win(((u-2.1,22.5),(u+2.1,22.5)),0.5,3.9,2.25,4.1,"rect")
        s.win(((u+2.1,11),(u-2.1,11)),0.5,3.9,2.25,4.1,"rect")
        s.win(((u-1.6,22.5),(u+1.6,22.5)),0.5,3.0,1.15,1.95,"rect",mat="roof")
        s.win(((u+1.6,11),(u-1.6,11)),0.5,3.0,1.15,1.95,"rect",mat="roof")
    s.win(((37.8,22.5),(39,22.5)),0.5,1.0,0.4,3.0,"door")
    s.B.c=s.T(-22,8)
    s.win(((-29,6.6),(-29,9.4)),0.5,1.2,5.4,6.6,"disc",mat="trim")
    s.win(((-24,14),(-19,14)),0.5,2.0,0.4,3.1,"door")
    s.chimney(-4,-14,11.0,14.8,w=1.6,mat="wall")  # stage-5: well clear of parapet
    if stage<3: return s
    # Stage 3 materials: thin concrete cornice + band below first-story
    # windows, stepped-parapet caps, incised name panel, addition parapet
    # cap and brick pilasters between glass-block panels.
    s.band(-14.6,5,-29,1,10.35,10.68,mat="trim",off=0.14)
    s.band(-14.6,5,-29,1,3.15,3.45,mat="trim",off=0.1)
    s.band(-14.6,5,-29,1,0,0.6,mat="trim",off=0.08)
    s.box(-14.5,-13.85,-19.6,-8.4,12.65,12.9,"trim")
    for v0,v1 in ((-29,-19),(-9,1)):
        s.box(-14.75,-14.45,v0,v1,11.15,11.42,"trim")
    s.box(-14.35,-14.02,-16.6,-11.4,4.75,5.35,"trim")
    s.band(-8,39,11,22.5,4.35,4.68,mat="trim",off=0.14)
    s.band(-29,-15,2,14,5.9,6.2,mat="trim",off=0.12)
    for k in range(9):
        u=-5.8+k*5.6
        if u<39:
            s.box(u-0.35,u+0.35,22.2,22.75,0,4.6,"wall")
            s.box(u-0.35,u+0.35,10.75,11.3,0,4.6,"wall")
    if stage<5: return s
    # Stage 5: glass-block grids (trim mullions) on both addition
    # walls so the panels read as multi-light glass block, not blank.
    for k in range(8):
        u=-3+k*5.6
        for v,sgn in ((22.5,1),(11,-1)):
            va,vb=(v,v+sgn*0.16) if sgn>0 else (v+sgn*0.16,v)
            for du in (-1.3,-0.43,0.43,1.3):
                s.box(u+du-0.045,u+du+0.045,va,vb,2.25,4.1,"trim")
            for h in (2.87,3.48):
                s.box(u-1.95,u+1.95,va,vb,h,h+0.09,"trim")
            s.box(u-1.6,u+1.6,va,vb,1.95,2.08,"trim")     # vent head
    # Auditorium articulation: glass-block panel + medallion + door
    # on the gable end (u=-29), tall segmented windows on both sides.
    s.box(-29.18,-29.0,4.6,11.4,2.1,5.3,"accent")
    for v in (6.3,8.0,9.7):
        s.box(-29.3,-29.14,v-0.05,v+0.05,2.1,5.3,"trim")
    for h in (3.15,4.2):
        s.box(-29.3,-29.14,4.6,11.4,h,h+0.1,"trim")
    s.win(((-29.2,6.8),(-29.2,9.2)),0.5,1.7,5.45,6.9,"disc",mat="trim")
    s.box(-29.18,-29.0,7.1,8.9,0.3,2.1,"roof")
    for v,sgn in ((14,1),(2,-1)):
        va,vb=(v,v+0.16) if sgn>0 else (v-0.16,v)
        for u in (-26.5,-22.0,-17.5):
            s.box(u-1.5,u+1.5,va,vb,2.2,5.4,"accent")
            s.box(u-0.05,u+0.05,va-(0.06 if sgn<0 else 0),vb+(0.06 if sgn>0 else 0),2.2,5.4,"trim")
            s.box(u-1.5,u+1.5,va-(0.06 if sgn<0 else 0),vb+(0.06 if sgn>0 else 0),3.75,3.85,"trim")
    # Deeper stepped parapet: intermediate steps + caps, name ticks.
    for v0,v1 in ((-21.5,-19.5),(-8.5,-6.5)):
        s.box(-14.5,-14.05,v0,v1,11.2,11.95,"wall")
        s.box(-14.6,-13.95,v0-0.1,v1+0.1,11.9,12.12,"trim")
    for i in range(9):                                   # CHURCHILL ticks
        v=-12.0-i*0.48
        s.box(-14.42,-14.3,v-0.09,v+0.09,4.92,5.18,"roof")
    # Connector reads attached: parapet cap + glass-block windows on
    # its exposed SE face (v=1) and a linking band to the original.
    s.band(-15,-8,1,16,4.72,5.02,mat="trim",off=0.14)
    for u in (-13.2,-10.0):
        s.box(u-1.1,u+1.1,0.84,1.0,2.3,4.1,"accent")
        s.box(u-0.05,u+0.05,0.78,0.94,2.3,4.1,"trim")
        s.box(u-1.1,u+1.1,0.78,0.94,3.15,3.25,"trim")
    s.box(-15.2,-13.9,0.8,16.2,4.55,4.85,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "2-1/2 story original parapet 11.2 m, stepped centre 12.9 m, chimney 14.8 m (stage-5, raised clear of parapet; footprint height 5.64 m is addition-weighted); pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

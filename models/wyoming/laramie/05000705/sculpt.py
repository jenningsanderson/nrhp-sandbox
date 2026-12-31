"""Hebard Public School, 413 Seymour Ave., Cheyenne (05000705).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-31 (SW main entrance/front, NW side, front+NW).
1945 one-story common-bond red brick Modern school (222 ft E-W x 250 ft
N-S overall), flat tar-and-gravel roof, low concrete/terra-cotta-capped
parapet, decorative geometric brick band above lintels, contrasting
concrete sill band, regularly spaced concrete-capped brick pilasters,
alternating brick segments and triple aluminum windows with light panels
above on west/north walls, recessed twin-leaf main entrance with
multi-light transom and aluminium name letters, secondary north/east
entrances; 1948 north wing and 1951 south wing made a U-plan open to the
east, south wing with high windows and arched-roof auditorium/gym at its
east end; two tall rectangular brick chimneys in the west component.
Match: top candidate a0bc7d4c v2 unnamed (OSM+Microsoft ML, 2970.7 m2,
height 5.56 m, score 38.1, 1.9 m from NRHP point); rotated outline
74.0x67.5 m vs documented 76.2x67.7 m and its U-plan with courtyard
tracks the nomination plan. footprintProblem: none. Frame u NW / v SW
(Cheyenne grid); origin = footprint ring vertex-mean, never NRHP point.
No arguments; writes rounds/stage-1..2.gltf and candidate.gltf
(= rounds/stage-3.gltf). No generic generator, no photo textures.
Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': 'a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59', 'version': 2, 'outline': [[-104.8007907, 41.1258417], [-104.8003995, 41.1252422], [-104.8002335, 41.1253037], [-104.8003246, 41.1254434], [-104.800026, 41.125554], [-104.799991, 41.1255004], [-104.7997424, 41.1255924], [-104.7998476, 41.1257536], [-104.8003889, 41.1255531], [-104.8005297, 41.1257688], [-104.8001706, 41.1259018], [-104.8001448, 41.1258622], [-104.7999521, 41.1259336], [-104.800067, 41.1261097], [-104.8007907, 41.1258417]]}]
import sys
from pathlib import Path
REF="05000705"; NAME="Hebard Public School"
GERS="a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59"
ANG=116.3; EAVE=5.2; TOTAL=9.2
WALL=[0.58, 0.32, 0.23, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.38, 0.42, 1]
TEXTURE="brick"
ANCHOR=(-104.8001863, 41.1256686)
WKB="0103000000010000000f00000038dca22740335ac08dfcb0941b904440060fd3be39335ac0208ab8ef0790444079ea910637335ac0aec89ef309904440cbcbab8438335ac0e13f82870e904440c87c40a033335ac0e5f04927129044400a86730d33335ac045d1a865109044405f4ebffa2e335ac026506969139044402ff2fcb330335ac059ada7b11890444036655d9239335ac0a934bd1f12904440823eece03b335ac0b86d293119904440208ebffe35335ac0f7c0d88c1d9044402004899235335ac0bc66a8401c90444075f74a6a32335ac0d9bb9a971e904440f7e6374c34335ac0ac9ad65c2490444038dca22740335ac08dfcb0941b904440"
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
    s.B.c=s.T(2,29)
    # Stage 1 massing: one-story U-plan -- 1945 west (SW) bar, 1948 north
    # (NW) wing and 1951 south (SE) wing extending east (NE), open
    # courtyard between them; arched-roof auditorium at the south
    # wing's east end; two tall chimneys in the west bar.
    s.prism([(-34,21),(39,21),(39,37),(-34,37)],0,5.2,mat="wall",cap="roof")
    s.prism([(23,-30),(39,-30),(39,21),(23,21)],0,5.0,mat="wall",cap="roof")
    s.prism([(-23,-13),(-5,-13),(-5,21),(-23,21)],0,5.0,mat="wall",cap="roof")
    s.prism([(-23,-29),(-5,-29),(-5,-13),(-23,-13)],0,5.0,mat="wall")
    s.roof_gable(-23,-5,-29,-13,5.0,7.1,axis="v",over=0.3)
    if stage<2: return s
    # Stage 2 openings: alternating brick piers and triple windows with
    # light panels above on SW/NW walls, recessed main entrance with
    # transom, north and east secondary entrances, high south-wing
    # windows, courtyard windows, chimneys.
    def triples(seg,n,w=4.3):
        a,b=seg
        for k in range(n):
            t=(k+0.5)/n
            s.win(seg,t,w,1.55,3.85,"rect")
            u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-w/2,u+w/2,v-0.09,v+0.09,3.92,4.28,"trim")
    triples(((-32,37),(-6,37)),4)
    triples(((8,37),(37,37)),4)
    s.B.c=s.T(31,-4)
    triples(((39,18),(39,-27)),6)
    triples(((23,-27),(23,18)),5)
    s.B.c=s.T(-14,4)
    triples(((-23,18),(-23,-10)),4,w=2.8)
    for k in range(5):
        v=14-k*7
        s.win(((-5,v-1.4),(-5,v+1.4)),0.5,2.4,2.5,4.1,"rect")
    s.B.c=s.T(2,29)
    s.win(((0.2,37),(3.8,37)),0.5,3.2,0.25,3.55,"door")
    s.steps(((0,37.2),(4,37.2)),0.5,w=4.2,top=0.25,n=2)
    s.rail(((-0.6,38.6),(4.6,38.6)),0.25,1.05,n=8)
    s.B.c=s.T(31,-4)
    s.win(((39,25.5),(39,28.5)),0.5,2.6,0.25,3.4,"door")
    s.win(((28,-30),(34,-30)),0.5,2.6,0.25,3.4,"door")
    s.B.c=s.T(-14,-21)
    s.win(((-17,-29),(-11,-29)),0.5,3.4,1.8,4.2,"rect")
    s.chimney(12,29,5.0,9.2,w=1.3,mat="wall")
    s.chimney(27,29,5.0,9.2,w=1.3,mat="wall")
    if stage<3: return s
    # Stage 3 materials: concrete-capped low parapet, decorative brick
    # band above the lintels, contrasting sill band, concrete-capped
    # brick pilasters dividing the bays, entrance sign panel.
    for (u0,u1,v0,v1,h) in ((-34,39,21,37,5.2),(23,39,-30,21,5.0),
                             (-23,-5,-29,21,5.0)):
        s.band(u0,u1,v0,v1,h-0.32,h+0.04,mat="trim",off=0.16)
        s.band(u0,u1,v0,v1,4.32,4.72,mat="trim",off=0.07)
        s.band(u0,u1,v0,v1,1.32,1.52,mat="trim",off=0.09)
        s.band(u0,u1,v0,v1,0,0.42,mat="trim",off=0.07)
    for k in range(11):
        u=-33+k*7.2
        if u<39 and abs(u-2)>3:
            s.box(u-0.38,u+0.38,36.75,37.28,0,5.2,"wall")
            s.box(u-0.46,u+0.46,36.7,37.34,5.05,5.32,"trim")
    for k in range(8):
        v=19-k*7.0
        s.box(38.75,39.28,v-0.38,v+0.38,0,5.0,"wall")
        s.box(38.7,39.34,v-0.46,v+0.46,4.85,5.12,"trim")
        if v>-12:
            s.box(-23.28,-22.75,v-0.38,v+0.38,0,5.0,"wall")
    s.box(-0.6,4.6,37.0,37.24,3.95,4.45,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story parapet 5.2 m, auditorium arch 7.1 m, chimneys 9.2 m estimated from photos (footprint height 5.56 m); pending judge (see README).")

if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")

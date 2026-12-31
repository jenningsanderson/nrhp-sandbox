#!/usr/bin/env python3
"""Jackson Park Town Site Addition Brick Row, 615/635/677 S. Third St., Lander
(03000083). Evidence read/seen: NPS nomination Section 7 + Photos PDF
(38 pp., contact sheet viewed), cached in shared Wyoming NPS cache 2026-12-30.
Five contributing buildings: three 1.5-story brick Arts & Crafts houses +
two detached frame garages. Modelled here (complex-partial): 615 (1917,
red brick, steep front gable, large sidewall dormers, full-width hipped-roof
porch, corner entry, front + north bays, sandstone lug sills, tall sidewall
chimney) on footprint 292e9986 (15.7x8.3 m, north end of row), and 677
(1919, brown brick, symmetrical facade, centre clipped/jerkinhead gable,
large side dormers, wraparound hipped porch on battered brick pedestals,
centre entry flanked by stained-glass cottage windows, north/south bays,
triangular gable windows) on footprint 36dca229 (south end; SE porch
protrusion in outline). NOT modelled: 635 house (side-gabled blonde brick;
only a 4.7x7.9 m fragment ac537918 at its row position, too small to root
scale) and both detached garages (no defensible footprints) + 677 attached
garage (not separable in outline). Local frame u east/front, v north along
row (angle -16 deg, footprint long axes); 677 centre v=-50.3 in this frame,
same u alignment as 615, confirming row assignment. Anchor = 615 footprint
ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf
beside itself. No generic generator, no photo textures. Stage 5 judge fix; pending-rejudge, still held complex-partial."""
FOOTPRINTS=[{'gersId': '292e9986-e815-42fa-8095-4aa4ec774023', 'version': 2, 'outline': [[-108.7329453, 42.8276036], [-108.7331305, 42.8276426], [-108.7331587, 42.8275704], [-108.7329736, 42.8275314], [-108.7329453, 42.8276036]]}, {'gersId': '36dca229-3be1-4b4f-9b6d-e13cf39225f7', 'version': 2, 'outline': [[-108.7331674, 42.827214], [-108.7332854, 42.8272393], [-108.7333416, 42.8270984], [-108.7332237, 42.8270731], [-108.7331924, 42.8270664], [-108.7331767, 42.8271055], [-108.733208, 42.8271123], [-108.7331674, 42.827214]]}]
import math, sys
from pathlib import Path
REF="03000083"; NAME="Jackson Park Town Site Addition Brick Row"
GERS="292e9986-e815-42fa-8095-4aa4ec774023"
ANG=-16; EAVE=4.6; TOTAL=8.4
# 615 red brick (stage 5: 677 brown brick via accent material)
WALL=[0.52,0.24,0.16,1]; ROOF=[0.30,0.27,0.25,1]; ACCENT=[0.16,0.18,0.20,1]; TEXTURE="brick"
ANCHOR=(-108.733052025,42.827587)
WKB="0103000000010000000500000071506793e82e5bc0a4062eeaee694540cf4c309ceb2e5bc061e35531f0694540c9d17712ec2e5bc09e91add3ed69454035351a0ae92e5bc0e0b4858cec69454071506793e82e5bc0a4062eeaee694540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    if stage>=5:
        # Stage 5 (judge fix): windows dark "roof" glass so "accent" can
        # carry 677's brown brick (post-edited in __main__); doors stay accent.
        _win=s.win
        s.win=lambda seg,t,w,h0,h1,kind="rect",mat="roof": _win(seg,t,w,h0,h1,kind,mat)
    # ---------- 615 South Third (1917): u -7.86..7.86 depth, v -4.15..4.15
    s.B.c=T(0,0)
    # Stage 1 massing: main block west of porch strip, steep front gable
    s.walls(-7.86,5.65,-4.15,4.15,0,4.45)
    s.roof_gable(-7.86,5.65,-4.15,4.15,4.45,8.4,axis="u",over=0.38,gable="wall")
    s.walls(5.65,7.86,-4.15,4.15,0,0.92)                    # enclosed porch base
    s.roof_hip(5.35,8.05,-4.32,4.32,3.12,3.95,inset=1.5,over=0.12)  # porch hip roof
    # ---------- 677 South Third (1919): centre v=-50.3, footprint
    # u -7.84..4.89 (SE porch protrusion), v -58.47..-42.2
    s.B.c=T(-1.5,-50.3)
    s.walls(-7.8,0.25,-58.4,-42.2,0,4.55)                   # main block
    # clipped (jerkinhead) centre gable: ridge along u (east-west), main
    # slopes north/south, small clipped slopes at east/west gable ends
    _e=[(-8.18,-58.78),(0.63,-58.78),(0.63,-41.82),(-8.18,-41.82)]
    _r=[(-5.6,-50.3),(-1.95,-50.3)]
    s.B.roof_quad("roof",(T(*_e[0]),4.55),(T(*_e[1]),4.55),(T(*_r[1]),8.05),(T(*_r[0]),8.05))
    s.B.roof_quad("roof",(T(*_e[2]),4.55),(T(*_e[3]),4.55),(T(*_r[0]),8.05),(T(*_r[1]),8.05))
    s.B.g.triangle("roof",P(T(*_e[1]),4.55),P(T(*_e[2]),4.55),P(T(*_r[1]),8.05))
    s.B.g.triangle("roof",P(T(*_e[3]),4.55),P(T(*_e[0]),4.55),P(T(*_r[0]),8.05))
    s.walls(0.25,2.55,-58.4,-42.2,0,0.92)                   # porch base, east
    s.walls(0.25,4.85,-58.4,-53.95,0,0.92)                  # SE wrap porch base
    s.roof_hip(-0.05,2.85,-58.55,-42.05,3.22,3.95,inset=2.2,over=0.12)
    s.roof_hip(0.1,5.0,-58.55,-53.8,3.22,3.8,inset=1.4,over=0.12)
    if stage>=2:
        # ---- 615 openings/features
        s.B.c=T(0,0)
        for v in (-3.85,-1.3,1.3,3.85):                      # boxed porch columns
            s.box(7.55,7.9,v-0.17,v+0.17,0.92,3.12,"trim")
        front=((5.65,4.15),(5.65,-4.15))
        s.win(front,0.88,1.05,0.92,3.0,"door")               # corner entry (south)
        s.box(5.65,6.35,0.35,2.75,0.92,3.05,"wall")          # front bay window block
        s.win(((6.35,2.75),(6.35,0.35)),0.5,1.9,1.25,2.85,"rect")
        s.roof_hip(5.55,6.5,0.2,2.9,3.05,3.45,inset=0.7,over=0.08)
        for v in (-1.15,0,1.15):                             # triple windows above porch
            s.win(front,(4.15-v)/8.3,0.85,4.75,6.35,"rect")
        north=((-7.86,4.15),(5.65,4.15))
        s.box(-1.6,1.9,4.15,4.85,0.75,3.0,"wall")            # north bay
        for u in (-0.85,0.15,1.15):
            s.win((( -1.6,4.85),(1.9,4.85)),(u+1.6)/3.5,0.8,1.2,2.8,"rect")
        s.roof_hip(-1.75,2.05,4.05,5.0,3.0,3.5,inset=0.8,over=0.08)
        s.win(north,0.12,0.9,1.2,2.8,"rect")
        s.win(north,0.5,2.2,4.7,6.2,"rect")                  # triple gang above bay
        south=((5.65,-4.15),(-7.86,-4.15))
        s.win(south,0.42,1.7,1.2,2.85,"rect")                # paired windows
        s.win(south,0.42,2.2,4.7,6.2,"rect")
        s.win(south,0.78,0.9,1.2,2.7,"rect")                 # enclosed back porch
        rear=((-7.86,-4.15),(-7.86,4.15))
        s.win(rear,0.45,0.9,1.2,2.8,"rect")
        for t in (0.42,0.58):
            s.win(rear,t,0.8,4.8,6.3,"rect")                 # rear gable pair
        s.dormer(-0.2,4.3,"N",4.35,w=3.6,h=1.9,depth=1.7)    # sidewall dormers
        s.dormer(-0.2,-4.3,"S",4.35,w=3.6,h=1.9,depth=1.7)
        s.chimney(2.6,4.05,4.2,9.0,w=0.85)                   # tall sidewall chimney
        s.steps(((7.86,-2.6),(7.86,-4.15)),0.5,w=1.4,top=0.92,n=4)
        # ---- 677 openings/features
        s.B.c=T(-1.5,-50.3)
        for v in (-57.6,-54.6,-51.6,-49.0,-46.0,-43.0):     # battered pedestals
            s.box(2.25,2.68,v-0.24,v+0.24,0.92,3.22,"wall")
            s.box(2.18,2.75,v-0.32,v+0.32,0.92,1.25,"trim")
        front677=((0.25,-42.2),(0.25,-58.4))
        s.win(front677,0.5,1.15,0.92,3.05,"door")            # centre entry
        for t in (0.27,0.73):                                # cottage windows
            s.win(front677,t,2.3,1.15,2.95,"rect")
        for t in (0.44,0.56):                                # gable pair 8-over-1
            s.win(((0.25,-42.2),(0.25,-58.4)),t,0.8,5.0,6.5,"rect")
        for v in (-44.6,-56.0):                              # triangular gable windows
            s.B.poly(T(0.25,-42.2),T(0.25,-58.4),(-42.2-v)/16.2,0.85,
                     [(-.5,5.0),(.5,5.0),(0,5.95)],"roof" if stage>=5 else "accent",0.09)
        # enclosed SE porch casements (c.1935 third of porch)
        s.win(((4.85,-53.95),(4.85,-58.4)),0.5,2.6,1.25,2.8,"rect")
        s.win(((0.25,-58.4),(4.85,-58.4)),0.62,2.2,1.25,2.8,"rect")
        for v,sgn in ((-42.2,1),(-58.4,-1)):                 # north/south bays
            s.box(-4.6,-1.4,min(v,v+sgn*0.7),max(v,v+sgn*0.7),0.8,3.0,"wall")
            seg=((-4.6,v+sgn*0.7),(-1.4,v+sgn*0.7))
            s.win(seg,0.5,2.2,1.2,2.85,"rect")
            s.roof_hip(-4.75,-1.25,min(v-0.1,v+sgn*0.85),max(v-0.1,v+sgn*0.85),
                       3.0,3.45,inset=0.8,over=0.06)
            s.win(((-7.8,v),(0.25,v)),0.82,1.6,1.2,2.85,"rect")
            s.win(((-7.8,v),(0.25,v)),0.5,1.7,4.85,6.25,"rect")  # dormer/gable pair
        s.dormer(-3.8,-42.05,"N",4.4,w=3.4,h=1.8,depth=1.6)  # large side dormers
        s.dormer(-3.8,-58.55,"S",4.4,w=3.4,h=1.8,depth=1.6)
        s.chimney(-0.6,-42.35,4.3,8.7,w=0.9)                 # north end-wall chimney
        rear677=((-7.8,-58.4),(-7.8,-42.2))
        for t in (0.3,0.5,0.7):
            s.win(rear677,t,0.95,1.25,2.85,"rect")           # enclosed rear porch
        s.win(rear677,0.5,1.5,4.9,6.4,"rect")                # rear picture window
        s.steps(((2.55,-49.2),(2.55,-51.4)),0.5,w=1.9,top=0.92,n=4)
    if stage>=3:
        # Stage 3 materials/refinement: water tables, porch caps, gable
        # shingle/stucco panels, foundation bands
        s.B.c=T(0,0)
        s.band(-7.86,5.65,-4.15,4.15,0.55,0.85,mat="accent" if stage>=5 else "trim",off=0.06)  # brown-brick water table
        s.band(5.65,7.86,-4.15,4.15,0.92,1.06,mat="trim",off=0.06)   # sandstone porch cap
        s.band(-7.86,7.86,-4.15,4.15,0.0,0.5,mat="trim",off=0.04)    # concrete foundation
        if stage>=5:  # shingle panel shrunk to upper gable trim, dark shingle tone
            s.B.g.triangle("roof",P(T(5.68,-2.0),6.45),P(T(5.68,2.0),6.45),P(T(5.68,0),8.3))
        else:
            s.B.g.triangle("trim",P(T(5.72,-3.4),5.2),P(T(5.72,3.4),5.2),P(T(5.72,0),8.25))  # wood-shingle gable
        s.B.c=T(-1.5,-50.3)
        s.band(-7.8,0.25,-58.4,-42.2,0.0,0.38,mat="trim",off=0.04)
        s.band(0.25,2.55,-58.4,-42.2,0.92,1.06,mat="trim",off=0.06)
        if stage>=5:  # stucco panel inset from gable edges, behind gable windows
            s.B.g.triangle("trim",P(T(0.29,-55.3),5.15),P(T(0.29,-45.3),5.15),P(T(0.29,-50.3),7.6))
            s.B.g.triangle("trim",P(T(-7.84,-55.3),5.15),P(T(-7.84,-45.3),5.15),P(T(-7.84,-50.3),7.6))
        else:
            s.B.g.triangle("trim",P(T(0.32,-56.5),5.1),P(T(0.32,-44.1),5.1),P(T(0.32,-50.3),7.85))  # stucco gable
            s.B.g.triangle("trim",P(T(-7.87,-56.5),5.1),P(T(-7.87,-44.1),5.1),P(T(-7.87,-50.3),7.85))
    if stage>=5:
        # Stage 5 judge fix. 635/garages re-checked 2026-12-30 against the
        # full local Overture extract (overture-wy-00039, 26 buildings near
        # the Row) + match candidates: still only the 4.6x7.8 m fragment
        # ac537918 at 635's row position (u 1.3..5.9, v -29.9..-22.1) and no
        # footprint at either detached-garage or 677 attached-garage
        # position; no documented 635 plan dimensions (only its 15x8 ft
        # 1989 kitchen extension). So 635 + all garages stay UNMODELLED and
        # flagged, not guessed. Fixes applied: red (615) vs brown (677)
        # brick separated, gable panels shrunk (above), lug-sill and
        # cottage-window header cues below.
        s.B.c=T(0,0)
        s.seg((5.65,-2.6),(5.65,2.6),4.55,4.72,"trim",off=0.10)   # continuous lug sill, triple windows
        s.seg((6.35,0.35),(6.35,2.75),1.05,1.22,"trim",off=0.10)  # front bay lug sill
        s.seg((-1.6,4.85),(1.9,4.85),1.0,1.17,"trim",off=0.10)    # north bay lug sill
        s.B.c=T(-1.5,-50.3)
        for vc in (-46.57,-54.03):                                # stained-glass cottage headers
            s.seg((0.25,vc-1.25),(0.25,vc+1.25),2.95,3.14,"trim",off=0.10)
        # Separate brick palettes: every "wall" triangle in 677's zone
        # (plan y < -30; 615 is y > -10) moves to "accent" = brown brick.
        g=s.B.g; wall=g.materials["wall"]; acc=g._bucket("accent")
        keep={"positions":[],"normals":[],"uvs":[],"indices":[]}
        for i in range(0,len(wall["indices"]),3):
            idx=wall["indices"][i:i+3]
            cz=sum(wall["positions"][j*3+2] for j in idx)/3  # glTF z = -plan y
            dst=acc if cz>30 else keep
            base=len(dst["positions"])//3
            for j in idx:
                dst["positions"].extend(wall["positions"][j*3:j*3+3])
                dst["normals"].extend(wall["normals"][j*3:j*3+3])
                dst["uvs"].extend(wall["uvs"][j*2:j*2+2])
            dst["indices"].extend([base,base+1,base+2])
        g.materials["wall"]=keep
    return s

EXTRAS={"held":True,"heldReason":"complex-partial: 615+677 modelled, 635 house and both detached garages unmodelled (fragment-only footprint, re-checked in local Overture extract stage 5); pending-rejudge"}
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave/ridge heights photo-estimated (1.5-story houses); see README.")
if __name__=="__main__":
    # Stage 5: coloured brick texture (no near-white texture x factor, so
    # red brick reads in render/glTF alike); accent post-edited to 677
    # brown brick. Candidate must equal rounds/stage-5.gltf.
    import json
    res=write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras=EXTRAS)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for _m in d["materials"]:
        if _m["name"]=="accent":
            _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.35,0.21,0.13,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print({**res,"bytes":p.stat().st_size,"stage":5})

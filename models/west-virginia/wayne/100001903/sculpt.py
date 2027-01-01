#!/usr/bin/env python3
"""Fort Gay High School (675 Court St., Fort Gay).
Evidence: 1931 Beaux-Arts (Levi Johnson Dean), blonde brick, two stories, 24 bays wide incl. 4-bay 1953/1957 side additions flanking original block, flat roof with parapet, two large stone-carved arched entrance portals equidistant on symmetrical facade with dentil cornice, stone obelisks on plinths, Palladian demilune transoms over double-leaf doors, obelisk pilasters dividing three-part steel-sash windows, brick banding; auditorium/gymnasium to rear of first floor. Nomination Text PDF read (Section 7); Photos PDF is 1965-byte not-digitized placeholder, but exterior photos embedded in Text PDF viewed (blonde brick, pilasters, tall steel sash, flat parapet, rear gym wing with tall blind panels).
MATCH: Top candidate score 90.0, point-in-footprint, 1261.9 m2, margin ~76 over next (14.1); address 675 Court St. and large institutional footprint with rear gym wing converge. Accepted, high confidence.
Frame u at 45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100001903"; NAME='Fort Gay High School'; GERS="6b325ef3-36c2-482d-855e-63fd8830a7c3"
ANG=45; EAVE=9.2; TOTAL=9.6
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.54, 0.53, 0.50, 1]; ACCENT=[0.16, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-82.59370762352943, 38.11673698235295)
FOOTPRINTS=[
 {'gersId': '6b325ef3-36c2-482d-855e-63fd8830a7c3', 'version': 2, 'outline': [[-82.593472, 38.1168333], [-82.5936703, 38.1169857], [-82.5937273, 38.1169397], [-82.5937006, 38.1169192], [-82.5939457, 38.1167218], [-82.5939693, 38.1167399], [-82.5940459, 38.1166783], [-82.5938439, 38.1165229], [-82.5937834, 38.1165716], [-82.5938278, 38.1165883], [-82.5937729, 38.1166361], [-82.5936435, 38.1165442], [-82.5934821, 38.1166849], [-82.593586, 38.1167587], [-82.5935538, 38.1167867], [-82.5935331, 38.1167841], [-82.593472, 38.1168333]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000dfc5fb71fba554c0b94ac164f40e4340d1c6b6b1fea554c0c2cc2d63f90e4340830fcaa0ffa554c0528d4de1f70e43406627cd30ffa554c022235635f70e43406446d33403a654c079dd6cbdf00e4340fe94cf9703a654c0b4514255f10e4340aa3418d904a654c091538550ef0e4340765bd88901a654c0175eee38ea0e434018fa168c00a654c03ad274d1eb0e4340291d514601a654c051cc8b5dec0e434012b00c6000a654c0398485eeed0e4340e97e4e41fea554c0edc49bebea0e4340bb90589cfba554c0f1b7e287ef0e434043572250fda554c00103f7f2f10e4340a8da13c9fca554c0cb8dd8ddf20e4340fc654172fca554c0ad1809c8f20e4340dfc5fb71fba554c0b94ac164f40e4340",-82.59370762352943,38.11673698235295)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # massing: main classroom block (u NE along facade, v NW to Court St front)
    s.walls(-25.5,22.1,-8.3,13.8,0,9.2)
    s.walls(-25.5,-16.0,13.8,16.4,0,9.2)  # SW 1950s addition front step
    s.walls(14.6,21.8,13.8,17.1,0,9.2)   # NE 1950s addition front step
    s.walls(-11.9,9.9,-19.0,-5.8,0,7.4)  # rear auditorium/gymnasium wing
    for _i in range(12): s.box(-25.3+3.93*_i,-21.37+3.93*_i,-8.1,13.5,9.2,9.32,mat='roof')  # thin flat roof inset behind parapet
    s.box(-25.3,-16.2,13.9,16.1,9.2,9.32,mat='roof'); s.box(14.8,21.9,13.9,16.8,9.2,9.32,mat='roof')
    s.box(-11.7,9.7,-18.7,-6.1,7.4,7.52,mat='roof')
    s.band(-25.5,22.1,-8.3,13.8,9.2,9.52,mat='wall',off=0.05)  # raised brick parapet above roof plane
    s.band(-25.5,-16.0,13.8,16.4,9.2,9.52,mat='wall',off=0.05); s.band(14.6,21.8,13.8,17.1,9.2,9.52,mat='wall',off=0.05)
    s.band(-25.5,22.1,-8.3,13.8,9.52,9.6,mat='trim',off=0.09)  # stone coping
    for cu in (-8.0,6.0):
        s.walls(cu-1.9,cu+1.9,13.8,14.7,0,9.6)  # two stone entrance portals
    # openings/features
    def strip(seg,t,w,h0,h1,mat='trim',off=0.13):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def win3(seg,ts,w,h0,h1):  # three-part steel sash: widened + two explicit mullions at the thirds
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for t in ts:
            s.win(seg,t,w,h0,h1)
            for d in (-w/6,w/6): strip(seg,t+d/L,0.13,h0,h1)
    # central 16-bay rhythm; bays i=4 (u=-7.39) and i=11 (u=5.99) fall inside the two
    # portal volumes (cu=-8/+6, +-1.9) and are suppressed both floors (stage-5 fix);
    # portals stay equidistant about facade centre u=-0.7 within 0.3 m, upper 1/1 sash over each portal.
    ts=[(i+0.5)/16 for i in range(16) if i not in (4,11)]
    win3(((-16.0,13.8),(14.6,13.8)),ts,1.55,1.5,4.1); win3(((-16.0,13.8),(14.6,13.8)),ts,1.55,5.1,8.3)
    # 1953/1957 additions: front step verified vs footprint outline (v=16.4/17.1 vs central 13.8)
    # and embedded front photo fg3-45 (pale additions step forward, small grid windows, not tall sash)
    for seg in [((-25.5,16.4),(-16.0,16.4)),((14.6,17.1),(21.8,17.1))]:
        win3(seg,[0.14,0.38,0.62,0.86],1.15,2.0,3.8); win3(seg,[0.14,0.38,0.62,0.86],1.15,5.9,7.7)
    for cu in (-8.0,6.0):
        seg=((cu-1.9,14.7),(cu+1.9,14.7))
        W(seg,[0.5],2.0,0.4,4.5,'arch')  # arched recessed entrance
        strip(seg,0.5,1.7,0.4,3.0,mat='accent',off=0.14)  # double-leaf doors
        strip(seg,0.5,0.09,0.4,3.0,off=0.16)  # meeting stile
        # demilune transom: true half-disc (flat sill at 3.05) over the doors, inside the arch
        half=[(0.5*math.cos(math.pi*i/12),3.05+0.85*math.sin(math.pi*i/12)) for i in range(13)]
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.7,half,'accent',0.14)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.86,[(u*1.86/1.7,h-0.07) for u,h in half],'trim',0.12)
        W(seg,[0.5],1.1,6.2,8.4)  # smaller 1/1 sash over portal (documented)
    win3(((-25.5,-8.3),(-11.9,-8.3)),[0.2,0.5,0.8],1.4,1.5,4.1); win3(((-25.5,-8.3),(-11.9,-8.3)),[0.2,0.5,0.8],1.4,5.1,8.3)
    win3(((9.9,-8.3),(22.1,-8.3)),[0.2,0.5,0.8],1.4,1.5,4.1); win3(((9.9,-8.3),(22.1,-8.3)),[0.2,0.5,0.8],1.4,5.1,8.3)
    for seg in [((-25.5,-8.3),(-25.5,16.4)),((22.1,17.1),(22.1,-8.3))]:
        win3(seg,[0.25,0.55,0.85],1.4,1.5,4.1); win3(seg,[0.25,0.55,0.85],1.4,5.1,8.3)
    W(((-11.9,-19.0),(9.9,-19.0)),[0.14,0.32,0.5,0.68,0.86],1.7,2.0,6.4)  # gym tall panels/windows
    W(((9.9,-19.0),(9.9,-5.8)),[0.3,0.7],1.5,2.0,6.4); W(((-11.9,-5.8),(-11.9,-19.0)),[0.3,0.7],1.5,2.0,6.4)
    # materials/refinement
    s.band(-25.5,22.1,-8.3,13.8,8.75,9.2,mat='trim',off=0.09)  # parapet cornice
    s.band(-25.5,22.1,-8.3,13.8,4.55,4.8,mat='trim',off=0.07)  # brick/stone banding between floors
    s.band(-11.9,9.9,-19.0,-5.8,7.0,7.4,mat='trim',off=0.08)
    for i in range(17):  # obelisk pilasters dividing central bays (skipped inside portal volumes)
        u=-16.0+30.6*i/16
        if any(abs(u-cu)<1.9 for cu in (-8.0,6.0)): continue
        s.box(u-0.28,u+0.28,13.8,14.18,0,9.2,mat='trim')
    for cu in (-8.0,6.0):
        for du in (-1.75,1.75):
            s.box(cu+du-0.3,cu+du+0.3,14.55,15.05,0,1.1,mat='trim')  # obelisk plinths
            s.box(cu+du-0.20,cu+du+0.20,14.60,15.0,1.1,5.2,mat='trim')  # stone obelisks, tapered in steps
            s.box(cu+du-0.13,cu+du+0.13,14.67,14.93,5.2,6.1,mat='trim')
            s.box(cu+du-0.06,cu+du+0.06,14.74,14.86,6.1,6.7,mat='trim')
        s.band(cu-1.9,cu+1.9,13.8,14.7,8.9,9.6,mat='trim',off=0.1)  # portal entablature
        s.steps(((cu-1.9,14.7),(cu+1.9,14.7)),0.5,w=2.4,top=0.4,n=3)
    s.brackets(((-16.0,13.95),(14.6,13.95)),8.75,n=24)  # dentil course read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2 m / total 9.6 m (parapet/portals) from two tall classroom stories + photo proportion; Overture height 4.31 m not used (implausibly low for 2-story school).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

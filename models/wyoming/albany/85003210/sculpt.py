#!/usr/bin/env python3
"""Woods Landing Dance Hall, 2731 WY 230, Woods Landing (85003210).
Evidence: nomination Section 7 + Photos viewed (2 exterior, 2 interior).
1932 hand-hewn log hall 40x67.5 ft (12.2x20.6 m), logs tongue-and-groove
no chinking; clipped-gable shingle roof with shed extension covering front
porch; porch clipped gablet over entry on log columns, log columns support
porch extension with simple log balustrade, porch covers 3/4 of front,
massive wooden door off-centre in front facade; large double-hung 6/6
windows, smaller six-light at opposite end, double bays on front, irregular
spacing elsewhere, log-trimmed plain surrounds, fitted-plank doors; stone/
cement foundation; large stone fireplace on west wall (exterior stack in
Photo 1). Kitchen addition rear 12x34.5 ft two years later, cinder-block
storage 8x8 ft later still, neither visible from front.
Match: top candidate db202c27 named exactly 'Woods Landing Dance Hall',
356.7 m2, 3.0 m from NRHP point. Footprint merges hall+porch/entry
protrusion north-centre+kitchen south-east as one solid outline
(footprintProblem in README); internal breaks from text/photos/dimensions.
u east along long axis, front (highway) north v>0, kitchen south-east.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'db202c27-9609-4046-9928-d4784f4bbe73', 'version': 1, 'outline': [[-106.0127217, 41.110483], [-106.0128414, 41.1104816], [-106.0128388, 41.1103633], [-106.0127077, 41.1103649], [-106.012707, 41.1103319], [-106.0125743, 41.1103335], [-106.0125775, 41.1104857], [-106.012648, 41.1104849], [-106.0126487, 41.1105191], [-106.0127225, 41.1105182], [-106.0127217, 41.110483]]},
]
import math, sys
from pathlib import Path
REF="85003210"; NAME="Woods Landing Dance Hall"
GERS="db202c27-9609-4046-9928-d4784f4bbe73"
ANG=0; EAVE=3.5; TOTAL=6.4
WALL=[0.42,0.30,0.20,1]; ROOF=[0.30,0.26,0.22,1]
ACCENT=[0.45,0.40,0.35,1]; TEXTURE="wood"  # accent=stone/block tone stage5
ANCHOR=(-106.01269876,41.11043661)
WKB="0103000000010000000b000000c55cad6ed0805ac0cae1934e248e44403b42bc64d2805ac0a667d542248e4440ac87d459d2805ac0de167662208e444013faf433d0805ac02b10e26f208e44408a5b0531d0805ac04f1a0f5b1f8e444049d16f04ce805ac09d137b681f8e444097cadb11ce805ac07c163a65248e444007978e39cf805ac0d619845e248e444090357e3ccf805ac0ab0a687d258e4440185b0872d0805ac0704edb75258e4440c55cad6ed0805ac0cae1934e248e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,0.75])  # fine panels: openings stay legible in painter renders
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T,_th=uv_transform(ANG)
def T(u,v): return _T(u,v)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: log hall (front wall set back for porch strip),
    # clipped-gable roof (hip inset = clipped ends), rear kitchen +
    # storage, front porch deck/roof with entry gablet in footprint
    # protrusion, exterior stone chimney on west wall.
    s.walls(-11.9,10.2,-8.0,3.2,0,EAVE)
    s.roof_hip(-11.9,10.2,-8.0,3.2,EAVE,6.4,inset=1.4,over=0.4)  # clipped gable
    s.walls(-0.7,10.4,-11.5,-8.0,0,2.9,mat="accent")     # kitchen, muted block tone (stage5)
    s.roof_shed_v(-0.7,10.4,-11.5,-8.0,2.9,3.5,over=0.25)
    # cinder-block storage: raised wood-clad box on posts (Photo 2), segmented
    # from kitchen by tone/height/corner strip (stage5, judge fix 3)
    s.box(-3.1,-0.7,-11.0,-8.6,0.75,2.6,"wall")
    for pu in (-2.9,-0.9):
        for pv in (-10.8,-8.8): s.box(pu-0.14,pu+0.14,pv-0.14,pv+0.14,0,0.75,"roof")
    s.roof_shed_v(-3.1,-0.7,-11.0,-8.6,2.6,3.0,over=0.2)
    s.box(-6.2,10.2,3.2,5.1,0,0.35,"wall")               # porch deck, 3/4 of front (stage5)
    s.roof_shed_v(-6.2,10.2,3.2,5.45,3.6,3.0,over=0.15) # shed porch extension
    s.box(-2.0,4.3,5.1,7.5,0,0.35,"wall")                # entry porch, shallower than footprint protrusion
    s.roof_hip(-0.6,2.9,4.4,7.7,3.2,4.55,inset=0.9,over=0.25)  # clipped gablet over entry, centred on door
    s.B.g.triangle("wall",P(s.T(-0.6,7.55),3.2),P(s.T(2.9,7.55),3.2),P(s.T(1.15,7.55),4.5))
    # massive stone fireplace chimney, west wall (stage5: wider, stone-toned,
    # stepped base, less tall/pale than stage 3)
    s.box(-12.75,-10.95,-3.15,-1.25,0,2.4,"accent")
    s.box(-12.6,-11.0,-3.0,-1.4,2.4,6.55,"accent")
    for hh in (1.2,2.4,3.6,4.8,5.9):
        s.box(-12.68,-10.92,-3.08,-1.32,hh,hh+0.08,"roof")
    s.box(-12.72,-10.88,-3.12,-1.28,6.55,6.72,"accent")
    s.box(-12.15,-11.45,-2.55,-1.85,6.75,7.0,"accent")
    # STAGE5-BEGIN openings/porch rebuilt clean (judge fixes 1-2): regular
    # rectangular 6/6 sash tiled from panes+mullions (no pinched fan
    # triangles), readable off-centre massive plank door, full 3/4-width
    # porch on log columns with log balustrade, shallower entry gablet.
    # face = (side, fixed coord); c = centre along face (u for N/S, v for E/W)
    def plate(face,c,w,h0,h1,mat,out=0.20):
        side,fixed=face
        if side=='N': s.box(c-w/2,c+w/2,fixed,fixed+out,h0,h1,mat)
        elif side=='S': s.box(c-w/2,c+w/2,fixed-out,fixed,h0,h1,mat)
        elif side=='E': s.box(fixed,fixed+out,c-w/2,c+w/2,h0,h1,mat)
        else: s.box(fixed-out,fixed,c-w/2,c+w/2,h0,h1,mat)
    def sash(face,c,w,h0,h1,cols=3,rows=6):
        # log-trimmed plain surround, adjacent (not backing) frame plates
        for sgn in (-1,1): plate(face,c+sgn*(w/2+0.07),0.14,h0-0.07,h1+0.07,"wall",0.24)
        plate(face,c,w+0.28,h1,h1+0.14,"wall",0.24)
        plate(face,c,w+0.34,h0-0.15,h0,"wall",0.28)               # sill
        mw,mh=0.055,0.05                                          # mullion widths
        pw=(w-mw*(cols-1))/cols; ph=(h1-h0-mh*(rows-1)-0.06)/rows
        for i in range(cols):
            cc=c-w/2+pw/2+i*(pw+mw)
            if i: plate(face,cc-pw/2-mw/2,mw,h0,h1,"trim",0.21)
            y=h0
            for j in range(rows):
                plate(face,cc,pw,y,y+ph,"roof",0.20)              # dark glass pane
                y+=ph
                if j<rows-1:
                    hh=0.11 if j==rows//2-1 else mh              # meeting rail
                    plate(face,c,w,y,y+hh,"trim",0.21); y+=hh
    def plankdoor(face,c,w,h0,h1):
        for sgn in (-1,1): plate(face,c+sgn*(w/2+0.09),0.18,h0,h1+0.16,"wall",0.26)
        plate(face,c,w+0.36,h1,h1+0.18,"wall",0.26)               # log head
        plate(face,c,w,h0,h1,"roof",0.20)                         # fitted-plank leaf, dark vs logs
        for i in range(1,5):                                      # plank grooves
            plate(face,c-w/2+i*w/5,0.045,h0+0.05,h1-0.05,"wall",0.225)
        plate(face,c,w-0.1,(h0+h1)/2-0.07,(h0+h1)/2+0.07,"wall",0.225)  # ledge
        plate(face,c+w/2-0.18,0.09,(h0+h1)/2-0.16,(h0+h1)/2+0.16,"accent",0.30)
    N=('N',3.2); S=('S',-8.0); W=('W',-11.9); E=('E',10.2)
    plankdoor(N,1.15,1.35,0.35,2.75)                              # massive off-centre door
    for u in (-8.6,-6.9): sash(N,u,1.25,1.0,2.7)                  # front double bay, west
    for u in (6.2,7.9): sash(N,u,1.25,1.0,2.7)                    # front double bay, east (under porch)
    sash(N,-10.6,0.95,1.2,2.5,cols=2,rows=3)                      # smaller six-light, west end
    for u in (-8.5,-4.5,3.5): sash(S,u,1.15,1.05,2.6)             # south, irregular
    plankdoor(S,-1.5,1.0,0.35,2.45)
    sash(W,0.8,1.0,1.15,2.55,cols=2,rows=3); sash(E,-2.4,1.1,1.05,2.6)
    sash(('S',-11.5),6.5,1.1,1.0,2.3,cols=2,rows=3)               # kitchen south window
    plankdoor(('E',10.4),-9.75,0.95,0.35,2.3)                     # kitchen east door
    # log porch columns (3/4-width porch + entry gablet)
    for u in (-6.0,-3.9,6.0,9.9): s.column(u,5.0,0.35,3.0,r=0.17,mat="wall")
    for u in (-0.4,2.7): s.column(u,7.3,0.35,3.15,r=0.17,mat="wall")
    def lograil_u(u0,u1,v):                                       # simple log balustrade
        s.box(u0,u1,v-0.07,v+0.07,1.02,1.16,"wall")
        s.box(u0,u1,v-0.05,v+0.05,0.62,0.72,"wall")
        n=max(2,int((u1-u0)/0.55))
        for i in range(n+1):
            uu=u0+(u1-u0)*i/n; s.box(uu-0.045,uu+0.045,v-0.045,v+0.045,0.35,1.05,"wall")
    def lograil_v(u,v0,v1):
        s.box(u-0.07,u+0.07,v0,v1,1.02,1.16,"wall")
        s.box(u-0.05,u+0.05,v0,v1,0.62,0.72,"wall")
        n=max(2,int((v1-v0)/0.55))
        for i in range(n+1):
            vv=v0+(v1-v0)*i/n; s.box(u-0.045,u+0.045,vv-0.045,vv+0.045,0.35,1.05,"wall")
    lograil_u(-6.1,-2.1,5.02); lograil_u(4.4,10.1,5.02)           # opening at entry
    lograil_v(-1.95,5.2,7.35); lograil_v(4.25,5.2,7.35)
    for i in range(2):                                            # entry steps
        s.box(0.05,2.25,7.5+i*0.34,7.84+i*0.34,0,0.35-i*0.17,"trim")
    # STAGE5-END
    # STAGE3-BEGIN materials/refinement
    s.band(-11.9,10.2,-8.0,3.2,0,0.35,mat="trim",off=0.08)  # stone/cement foundation
    for h in (0.85,1.35,1.85,2.35,2.85):                    # hand-hewn log courses
        s.band(-11.9,10.2,-8.0,3.2,h,h+0.08,mat="roof",off=0.04)
    s.band(-0.7,10.4,-11.5,-8.0,2.52,2.66,mat="trim",off=0.06)  # kitchen eave band
    s.box(-0.82,-0.58,-11.56,-7.94,0,2.9,"trim")            # kitchen/storage corner segment strip
    s.box(0.3,2.0,3.05,3.34,2.86,3.04,"wall")               # log door surround head
    # STAGE3-END
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-storey log hall eave 3.5 m, clipped-gable ridge 6.4 m, stone chimney 7.0 m; porch/entry gablet 4.6 m; kitchen/storage lower rear (photo/text-proportioned, no Overture height).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage-3 judge mean 3.00; stage-5 fix round pending-rejudge; exact-name match db202c27 merging hall+porch/entry+kitchen in one outline (footprintProblem: wrong-shape); anchor unverified","reviewStatus":"pending-rejudge"}))

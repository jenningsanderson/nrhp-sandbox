#!/usr/bin/env python3
"""US Post Office--Yellowstone Main, Mammoth, Yellowstone NP (87000789).
Evidence read/seen: NPS nomination Section 7 (Item 7 continuation) + Photos
(1984: views to south, southeast, east), fetched to shared Wyoming NPS
cache 2026-12-30. 1937 French Renaissance Moderne two-story (shortened
second story) concrete building on raised basement, stucco walls, random
ashlar sandstone facing grade-to-belt-course and framing three central
semicircular-arched bays, slate-clad steep hipped roof, seven flat-arched
second-floor bays breaking the eave as segmentally-arched dormers, stucco
quoins dividing five-bay centre from single-bay end wings, centered double
entry with fanlight flanked by Palladian-like arched windows (6-over-6 with
4-light sidelights, fanlights, granite panels below), 12-over-12 windows
between arches and quoins and at ends, six granite steps, square granite
buttresses with sculpted Indiana limestone grizzly bears, bronze lanterns.
Sides: sandstone base, stucco above, quoins, dormered second floor; west
centered entry portico and east south-corner portico, slate hipped roofs on
square sandstone pillars. Rear U-plan second floor, first-floor workroom
between wings, loading platform/double loading bay on east wing under flat
metal roof, four 20-over-20 workroom windows, square central chimney.
Match: wyoming-matches.json top candidate named 'Mammoth Springs Post
Office', score 31.6, dist 8.4 m; footprint 30.2x12.4 m rotated 38 deg with
rear U-notch between wings, as documented. Local frame u along front
(NE), v toward front (NW); origin = footprint ring vertex-mean, never the
NRHP point. No arguments; writes rounds/stage-1..3.gltf and
candidate.gltf byte-identical to stage 3. Stucco texture carries the pale
wall colour (no near-white texture wash). No generic generator, no photo
textures, no Mapillary. Pending judge."""
FOOTPRINTS=[
 {'gersId': '9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05', 'version': 2, 'outline': [[-110.6989597, 44.9769882], [-110.699093, 44.9769141], [-110.6990033, 44.9768323], [-110.698946, 44.976864], [-110.6989811, 44.9768957], [-110.698788, 44.9770025], [-110.6987465, 44.9769649], [-110.6986934, 44.9769943], [-110.6987902, 44.9770819], [-110.6989597, 44.9769882]]},
]
import math, sys
from pathlib import Path
REF="87000789"; NAME="US Post Office--Yellowstone Main"
GERS="9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05"
ANG=38; EAVE=6.9; TOTAL=10.6
WALL=[0.87,0.82,0.72,1]; ROOF=[0.36,0.38,0.40,1]; ACCENT=[0.18,0.20,0.23,1]; TEXTURE="stucco"
TRIM=[0.62,0.54,0.42,1]  # random ashlar sandstone base/arch frames/quoins
ANCHOR=(-110.698889,44.9769487)
WKB="0103000000010000000a000000352e77c1bbac5bc0f9c907f30d7d464034f790f0bdac5bc02a406f850b7d4640f3525678bcac5bc096163fd7087d4640e2ea0088bbac5bc0e3512ae1097d46406a41391bbcac5bc0308d15eb0a7d464095b54df1b8ac5bc01ccefc6a0e7d4640726c3d43b8ac5bc0826b932f0d7d464096bb8564b7ac5bc0707033260e7d4640fbf087fab8ac5bc0bc010b05117d4640352e77c1bbac5bc0f9c907f30d7d4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres (u NE along front, v NW to front): front v=6.85,
# u -15.0..15.2; rear wings v to -5.0, workroom recessed to v=-0.2.
U0,U1,VF,VR,VM=-15.0,15.2,6.85,-5.0,-0.2
FRONT=((U0,VF),(U1,VF)); WEST=((U0,VF),(U0,VR)); EAST=((U1,VR),(U1,VF))
REAR_W=((U0,VR),(-9.3,VR)); REAR_E=((9.95,VR),(U1,VR)); REAR_M=((-9.3,VM),(9.95,VM))
BAYS=[-12.9,-8.6,-4.3,0.1,4.5,8.8,13.1]  # seven front bays

def build(stage=3):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: main block to eave, steep slate hip, rear workroom
    # block lower between wings, entry landing.
    s.prism([(U0,VR),(U1,VR),(U1,VF),(U0,VF)],0,EAVE,mat="wall")
    s.roof_hip(U0,U1,VR,VF,EAVE,TOTAL,inset=5.6,over=0.45)
    s.box(-9.3,9.95,VM,VM+0.4,0,4.6,"wall")            # workroom rear face zone
    s.box(-2.6,2.8,VF,VF+1.7,0,0.95,"trim")            # granite landing
    if stage<2: return s
    # Stage 2 openings/features. Front: 3 arched central bays.
    s.win(FRONT,0.503,2.1,0.95,3.6,"door")             # centered double entry
    s.win(FRONT,0.503,2.1,3.6,4.75,"arch")             # fanlight
    for u in (-4.3,4.5):
        t=(u-U0)/(U1-U0)
        s.win(FRONT,t,2.3,1.35,3.6,"rect")             # 6/6 + sidelights
        s.win(FRONT,t,2.3,3.6,4.75,"arch")             # fanlight
    for u in (-12.9,-8.6,8.8,13.1):                    # 12-over-12 windows
        s.win(FRONT,(u-U0)/(U1-U0),1.5,1.5,4.1,"rect")
    # Seven dormered second-floor bays breaking the eave.
    for u in BAYS:
        s.box(u-0.85,u+0.85,VF-0.55,VF+0.12,5.15,7.35,"wall")
        s.roof_hip(u-0.85,u+0.85,VF-0.55,VF+0.12,7.35,7.85,inset=0.7,over=0.14)
        s.win(((u-0.85,VF+0.12),(u+0.85,VF+0.12)),0.5,1.05,5.45,7.1,"rect")
    # Sides: first-floor windows, dormered second floor, porticos.
    for seg,sgn in ((WEST,-1),(EAST,1)):
        for t in (0.28,0.72): s.win(seg,t,1.4,1.5,4.1,"rect")
        for t in (0.28,0.72):
            v=VF+(VR-VF)*t if seg is WEST else VR+(VF-VR)*t
            u=U0 if seg is WEST else U1
            s.box(min(u,u+sgn*0.12),max(u,u+sgn*0.12),v-0.85,v+0.85,5.15,7.35,"wall")
            s.win(((u+sgn*0.12,v-0.85),(u+sgn*0.12,v+0.85)),0.5,1.05,5.45,7.1,"rect")
    # West centered portico + east south-corner portico: sandstone pillars,
    # slate hipped roofs, doors.
    for u_face,sgn,vc in ((U0,-1,0.9),(U1,1,-3.4)):
        u_out=u_face+sgn*2.3
        for dv in (-1.7,1.7):
            s.box(min(u_out,u_out-sgn*0.55),max(u_out,u_out-sgn*0.55),
                  vc+dv-0.28,vc+dv+0.28,0,3.5,"trim")
        s.roof_hip(min(u_face,u_out),max(u_face,u_out),vc-2.1,vc+2.1,
                   3.5,4.7,inset=1.5,over=0.25)
        seg=((u_face,vc-1.7),(u_face,vc+1.7))
        s.win(seg,0.32,1.1,0.15,2.7,"door")
        s.win(seg,0.72,1.1,1.3,3.1,"rect")
    # Rear: workroom 4 windows, wing windows, loading bay east wing.
    for t in (0.16,0.39,0.62,0.85): s.win(REAR_M,t,1.7,1.2,3.6,"rect")
    s.win(REAR_W,0.5,1.4,1.5,4.1,"rect")
    s.win(REAR_E,0.5,2.4,0.9,3.4,"door")               # loading bay
    s.box(9.95,U1,VR-1.8,VR,0,0.9,"trim")              # loading platform
    s.box(9.8,U1+0.15,VR-1.95,VR+0.1,3.55,3.75,"roof") # flat metal roof
    # Entry steps, granite buttresses with bear silhouettes, lanterns.
    s.steps(((-1.7,VF+1.7),(1.9,VF+1.7)),0.5,w=3.6,top=0.95,n=6)
    for u in (-3.1,3.3):
        s.box(u-0.45,u+0.45,VF+0.6,VF+1.7,0,1.5,"trim")
        s.box(u-0.55,u+0.55,VF+0.75,VF+1.55,1.5,2.05,"trim")   # bear body
        s.box(u-0.3,u+0.3,VF+1.35,VF+1.8,1.95,2.45,"trim")     # bear head
    for u in (-2.2,2.4):
        s.cyl(u,VF+0.22,0.14,3.2,3.75,mat="accent")    # bronze lantern
    # Square central chimney on rear slope.
    s.chimney(0.1,1.2,8.6,11.0,w=1.0,mat="wall")
    if stage<3: return s
    # Stage 3 materials: ashlar sandstone base, belt/sill courses, arch
    # frames, quoins, granite panels under arched windows.
    s.band(U0,U1,VR,VF,0,1.35,mat="trim",off=0.1)      # sandstone base
    s.band(U0,U1,VR,VF,5.0,5.22,mat="trim",off=0.07)   # sill course
    s.band(U0,U1,VR,VF,6.68,6.92,mat="trim",off=0.14)  # eave cornice
    for u in (-4.3,0.1,4.5):                           # arch frames
        s.box(u-1.35,u-1.08,VF,VF+0.16,0.95,4.35,"trim")
        s.box(u+1.08,u+1.35,VF,VF+0.16,0.95,4.35,"trim")
        s.box(u-1.35,u+1.35,VF,VF+0.16,4.55,4.9,"trim")
    for u in (-4.3,4.5):                               # granite panels
        s.box(u-1.05,u+1.05,VF,VF+0.13,0.45,1.28,"trim")
    for u in (U0+0.35,-10.75,10.95,U1-0.35):           # quoins, front
        for z in (1.5,2.5,3.5,4.5,5.5):
            s.box(u-0.38,u+0.38,VF-0.05,VF+0.15,z,z+0.62,"trim")
    for u in (U0,U1):                                  # corner quoins sides
        for z in (1.5,2.5,3.5,4.5,5.5):
            s.box(min(u,u+0.15) if u==U1 else u-0.15,
                  max(u,u+0.15) if u==U1 else u,VF-0.75,VF-0.05,z,z+0.62,"trim")
    return s

def build5():
    # Stage 5 (judge fix): massing rebuilt on the actual footprint ring.
    # Front block v VM..VF to eave; rear wings step down (eave 6.2, hip
    # 8.4) with the U-notch OPEN behind the recessed first-floor workroom
    # rear wall at v=VM; square chimney centre of rear facade in notch.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    RW,RE=-4.6,-5.5                      # wing rear faces (ring vertices)
    RING=[(U0,VF),(U1,VF),(U1,RE),(9.95,RE),(9.95,VM),(-9.3,VM),(-9.3,RW),(U0,RW)]
    s.prism([(U0,VM),(U1,VM),(U1,VF),(U0,VF)],0,EAVE,mat="wall")   # front block
    s.prism([(U0,RW),(-9.3,RW),(-9.3,VM),(U0,VM)],0,6.2,mat="wall")  # west wing
    s.prism([(9.95,RE),(U1,RE),(U1,VM),(9.95,VM)],0,6.2,mat="wall")  # east wing
    s.roof_hip(U0,U1,VM,VF,EAVE,TOTAL,inset=3.4,over=0.45)          # main slate hip
    s.roof_hip(U0,-9.3,RW,0.6,6.2,8.4,inset=2.2,over=0.35)         # wing roofs step down
    s.roof_hip(9.95,U1,RE,0.6,6.2,8.4,inset=2.2,over=0.35)
    s.box(-2.6,2.8,VF,VF+1.7,0,0.95,"trim")            # granite landing
    # Coursed ashlar base around the ring: sandstone band + dark course
    # lines + staggered vertical joints on the front.
    for i in range(len(RING)):
        p,q=RING[i],RING[(i+1)%len(RING)]
        s.seg(p,q,0,1.35,mat="trim",off=0.035)
        for z in (0.34,0.68,1.02): s.seg(p,q,z,z+0.045,mat="roof",off=0.05)
        s.seg(p,q,1.35,1.5,mat="trim",off=0.055)       # belt course
        s.seg(p,q,5.0,5.2,mat="trim",off=0.04)         # sill course
    for row,z0 in enumerate((0.02,0.36,0.70,1.04)):
        u=U0+0.9+(0.85 if row%2 else 0)
        while u<U1-0.4:
            s.box(u-0.03,u+0.03,VF,VF+0.15,z0,z0+0.3,"roof"); u+=1.7
    s.seg((U0,VF),(U1,VF),6.66,6.92,mat="trim",off=0.07)   # front eave cornice
    # Front openings: centre entry + Palladian arched bays, separated
    # 6-over-6 centre sash, 4-light sidelights, radial fanlights.
    s.win(FRONT,0.503,1.9,0.95,3.55,"door")
    s.win(FRONT,0.503,1.9,3.55,4.5,"arch")
    for u in (-4.3,4.5):
        s.win(((u-0.65,VF),(u+0.65,VF)),0.5,1.25,1.35,3.55,"rect")
        for du in (-0.95,0.95):
            s.win(((u+du-0.2,VF),(u+du+0.2,VF)),0.5,0.36,1.35,3.55,"rect")
            for z in (1.9,2.45,3.0):                   # sidelight divisions
                s.box(u+du-0.2,u+du+0.2,VF+0.18,VF+0.26,z,z+0.05,"trim")
        s.win(((u-1.15,VF),(u+1.15,VF)),0.5,2.3,3.55,4.7,"arch")
        s.box(u-1.05,u+1.05,VF,VF+0.14,0.45,1.28,"trim")   # granite panel
        s.box(u-1.05,u+1.05,VF+0.14,VF+0.18,1.2,1.28,"roof")
    for u in (-4.3,0.1,4.5):
        # True semicircular arch surround: voussoir blocks on the arc,
        # coursed jamb blocks, radial fanlight divisions.
        for k in range(9):
            a=math.pi*k/8; cu=u+1.34*math.cos(a); cz=3.55+1.34*math.sin(a)
            s.box(cu-0.19,cu+0.19,VF,VF+0.3,cz-0.16,cz+0.16,"trim")
        for du in (-1.34,1.34):
            for z in (1.05,1.65,2.25,2.85):
                s.box(u+du-0.17,u+du+0.17,VF,VF+0.28,z,z+0.52,"trim")
        for k in range(1,6):
            a=math.pi*k/6; cu=u+0.82*math.cos(a); cz=3.55+0.82*math.sin(a)
            s.box(cu-0.035,cu+0.035,VF+0.16,VF+0.26,cz-0.3,cz+0.3,"trim")
    for u in (-12.9,-8.6,8.8,13.1):                    # 12-over-12 windows
        s.win(FRONT,(u-U0)/(U1-U0),1.5,1.5,4.1,"rect")
    # Seven eave dormers, shortened windows for the shortened 2nd story.
    for u in BAYS:
        s.box(u-0.85,u+0.85,VF-0.55,VF+0.12,5.15,7.15,"wall")
        s.roof_hip(u-0.85,u+0.85,VF-0.55,VF+0.12,7.15,7.62,inset=0.7,over=0.14)
        s.win(((u-0.85,VF+0.12),(u+0.85,VF+0.12)),0.5,1.0,5.5,6.92,"arch")
    # Subdued stucco quoins (wall material, slight projection, alternating
    # long/short) dividing centre from end wings + wrapped corners.
    for u in (-10.75,10.95):
        for i,z in enumerate((1.6,2.3,3.0,3.7,4.4,5.1,5.8)):
            w=0.42 if i%2 else 0.62
            s.box(u-w,u+w,VF-0.02,VF+0.12,z,z+0.55,"wall")
    for u,sgn in ((U0,1),(U1,-1)):
        for i,z in enumerate((1.6,2.3,3.0,3.7,4.4,5.1,5.8)):
            w=0.42 if i%2 else 0.62
            s.box(min(u,u+sgn*2*w),max(u,u+sgn*2*w),VF-0.02,VF+0.12,z,z+0.55,"wall")
            s.box(min(u,u-sgn*0.12),max(u,u-sgn*0.12),VF-2*w,VF,z,z+0.55,"wall")
    # Sides: windows, shortened dormers, firmly attached porticos
    # (landing, square sandstone pillars w/ base+capital, entablature,
    # hipped roof tied into wall, side rails, steps).
    for seg,sgn in ((((U0,VF),(U0,RW)),-1),(((U1,RE),(U1,VF)),1)):
        for t in (0.3,0.72): s.win(seg,t,1.4,1.5,4.1,"rect")
        for t in (0.3,0.72):
            a,b=seg; v=a[1]+(b[1]-a[1])*t; u=a[0]
            s.box(min(u,u+sgn*0.12),max(u,u+sgn*0.12),v-0.85,v+0.85,5.15,7.0,"wall")
            s.win(((u+sgn*0.12,v-0.85),(u+sgn*0.12,v+0.85)),0.5,1.0,5.5,6.8,"arch")
    for u_face,sgn,vc in ((U0,-1,0.9),(U1,1,-3.4)):
        u_out=u_face+sgn*2.3
        s.box(min(u_face,u_out+sgn*0.25),max(u_face,u_out+sgn*0.25),
              vc-2.05,vc+2.05,0,0.55,"trim")           # landing
        for dv in (-1.7,1.7):
            s.box(min(u_out,u_out-sgn*0.55),max(u_out,u_out-sgn*0.55),
                  vc+dv-0.28,vc+dv+0.28,0.55,3.4,"trim")       # pillar
            s.box(min(u_out+sgn*0.08,u_out-sgn*0.63),max(u_out+sgn*0.08,u_out-sgn*0.63),
                  vc+dv-0.36,vc+dv+0.36,0.55,0.85,"trim")      # base
            s.box(min(u_out+sgn*0.08,u_out-sgn*0.63),max(u_out+sgn*0.08,u_out-sgn*0.63),
                  vc+dv-0.36,vc+dv+0.36,3.1,3.4,"trim")        # capital
            s.rail(((u_face,vc+dv*1.12),(u_out,vc+dv*1.12)),0.55,1.45,n=7)
        s.box(min(u_out+sgn*0.15,u_out-sgn*0.7),max(u_out+sgn*0.15,u_out-sgn*0.7),
              vc-2.1,vc+2.1,3.4,3.68,"trim")           # entablature
        s.roof_hip(min(u_face,u_out),max(u_face,u_out),vc-2.1,vc+2.1,
                   3.68,4.8,inset=1.5,over=0.25)
        seg=((u_face,vc-1.7),(u_face,vc+1.7))
        s.win(seg,0.35,1.1,0.55,2.9,"door")
        s.win(seg,0.75,1.1,1.4,3.1,"rect")
        s.steps(((u_out,vc-1.2),(u_out,vc+1.2)),0.5,w=2.4,top=0.55,n=3)
    # Rear: four 20-over-20 workroom windows on the recessed wall (grid
    # bars over the sash), notch side-wall windows, wing rear windows,
    # loading platform + double bay on east wing rear, central chimney.
    for t in (0.16,0.39,0.62,0.85):
        s.win(REAR_M,t,1.7,1.2,3.6,"rect")
        u=-9.3+(9.95+9.3)*t
        for z in (1.8,2.4,3.0):
            s.box(u-0.85,u+0.85,VM-0.3,VM-0.22,z,z+0.05,"trim")
        for du in (-0.42,0.42):
            s.box(u+du-0.025,u+du+0.025,VM-0.3,VM-0.22,1.2,3.6,"trim")
    s.win(((-9.3,RW),(-9.3,VM)),0.5,1.2,4.9,6.0,"rect")
    s.win(((9.95,VM),(9.95,RE)),0.5,1.2,4.9,6.0,"rect")
    s.win(((U0,RW),(-9.3,RW)),0.5,1.4,1.5,4.1,"rect")
    s.win(((U0,RW),(-9.3,RW)),0.5,1.2,4.9,6.0,"rect")
    s.win(((9.95,RE),(U1,RE)),0.5,2.6,0.9,3.4,"door")  # double loading bay
    s.box(9.95,U1,RE-1.8,RE,0,0.9,"trim")              # loading platform
    s.box(9.8,U1+0.15,RE-1.95,RE+0.1,3.55,3.75,"roof") # flat metal roof
    for u in (10.15,U1-0.2):
        s.box(u-0.12,u+0.12,RE-1.85,RE-1.6,0.9,3.55,"trim")
    s.box(-0.45,0.65,VM-0.85,VM+0.25,0,10.9,"wall")    # square central chimney
    s.box(-0.58,0.78,VM-0.98,VM+0.38,10.55,10.9,"trim")
    s.box(-0.2,0.4,VM-0.6,VM,10.9,11.15,"accent")       # flue
    # Entry steps, granite buttresses with seated grizzly silhouettes
    # (haunches, tapered torso, forelegs, head/snout/ears), lanterns.
    s.steps(((-1.7,VF+1.7),(1.9,VF+1.7)),0.5,w=3.6,top=0.95,n=6)
    for u in (-3.1,3.3):
        s.box(u-0.5,u+0.5,VF+0.55,VF+1.75,0,1.35,"trim")        # buttress
        s.box(u-0.66,u+0.66,VF+0.65,VF+1.7,1.35,1.85,"trim")    # haunches
        s.box(u-0.5,u+0.5,VF+0.75,VF+1.6,1.85,2.45,"trim")      # torso
        s.box(u-0.38,u+0.38,VF+0.82,VF+1.52,2.45,2.82,"trim")   # shoulders
        for du in (-0.32,0.32):                                 # forelegs/paws
            s.box(u+du-0.14,u+du+0.14,VF+1.5,VF+1.9,1.35,2.35,"trim")
        s.box(u-0.32,u+0.32,VF+1.0,VF+1.66,2.78,3.3,"trim")     # head
        s.box(u-0.18,u+0.18,VF+1.6,VF+1.98,2.78,3.04,"trim")    # snout
        for du in (-0.26,0.26):                                 # ears
            s.box(u+du-0.1,u+du+0.1,VF+1.02,VF+1.28,3.24,3.48,"trim")
    for u in (-2.2,2.4):
        s.box(u-0.05,u+0.05,VF,VF+0.42,3.78,3.88,"accent")      # bracket
        s.cyl(u,VF+0.42,0.17,3.05,3.72,mat="accent")            # lantern
        s.cone(u,VF+0.42,0.26,3.72,3.95,mat="accent",seg=8)     # cap
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave 6.9 m, slate hip ridge 10.6 m (Overture height 5.54 m reads low); 30.2 m front, rear U-notch footprint.")
if __name__=="__main__":
    import json, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2,3,5):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"stage":st,"footprintProblem":"none",
                    "heldReason":("stage 5 judge fix: massing on footprint ring, open rear U-notch, recessed workroom" if st==5 else "stage 1-3 sculpt; pending independent judge")}))
        p=HERE/"rounds"/f"stage-{st}.gltf"; d=json.loads(p.read_text())
        for m in d["materials"]:
            if m["name"]=="trim":
                m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(HERE/"rounds"/"stage-5.gltf",HERE/"candidate.gltf")

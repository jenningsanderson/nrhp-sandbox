#!/usr/bin/env python3
"""Wyoming Territorial Penitentiary, Laramie (78002815), complex of main prison building + warden's residence + steam tunnel. Section 7 + photos viewed: main prison building is a massive light-grey broken-ashlar sandstone structure with contrasting reddish-brown dressed quoins/voussoirs, central 2.5-storey gabled section (1889, gabled front entrance centred on east side) flanked north and south by end wings; original 1872 north wing 40x70 ft with elongated arched window openings and mansard roof with segmental dormers (6/6); south wing roof pitched as north but south wall extends beyond roof as a parapet (parapetted gambrel), its dormers removed; stuccoed brick addition west of the original building under a hipped roof; two ceramic-block silos and connecting structure added along the east wall of the central section where the main entrance stood (nomination-era farm alteration, modelled as photographed and flagged); metal-sheet wing roofs, asphalt/wood-shingle central roof. Match decision: NRHP point falls in unnamed candidate 98a5bd68 (198.7 m2, 10.6x20.1 m, south of the prison) = the warden's residence (single-storey stuccoed stone, hip-and-valley roof, photo 6). The principal building is candidate 32070563 named exactly 'Wyoming Territorial Penitentiary' v2, 833.6 m2, 58.3x23.4 m envelope 57.9 m north of the point; that footprint is modelled and the warden's residence/tunnel are excluded. footprintProblem one-of-several (single value). Anchor footprint ring vertex-mean, never NRHP point. No generator, no photo textures. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': '32070563-83cf-4ad2-a5d0-02eb603f1a79', 'version': 2, 'outline': [[-105.6091925, 41.3124366], [-105.6091603, 41.3126935], [-105.6094308, 41.3127124], [-105.6094396, 41.3126423], [-105.6093282, 41.3126344], [-105.6093649, 41.3123422], [-105.6093832, 41.312196], [-105.6092228, 41.3121847], [-105.6091925, 41.3124366]]},
]
import math, sys
from pathlib import Path
REF="78002815"; NAME="Wyoming Territorial Penitentiary"
GERS="32070563-83cf-4ad2-a5d0-02eb603f1a79"
ANG=0; EAVE=7.0; TOTAL=12.2
WALL=[0.74, 0.7, 0.62, 1]; ROOF=[0.34, 0.34, 0.35, 1]; ACCENT=[0.43, 0.28, 0.21, 1]; TEXTURE="ashlar"
ANCHOR=(-105.6093152875, 41.3124802625)
WKB="01030000000100000009000000fc1d8a02fd665ac0668929ecfda7444061a17b7bfc665ac0fd15325706a8444035cb0aea00675ac0df86bdf506a84440cab8f30e01675ac051ecb2a904a84440f4e1b43bff665ac063cd6d6704a844402435a3d5ff665ac0921447d4faa74440d6ae642200675ac094f8dc09f6a74440907ea081fd665ac0e26712abf5a74440fc1d8a02fd665ac0668929ecfda74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local metres (anchor=ring vertex-mean of named prison footprint):
# outline x -10.4..13.0, y -32.7..25.7. Long axis N-S, east front x~8..13.
# South wing y -32.4..-13.5, central y -13.5..13.5, north (1872) wing
# y 13.5..25.4 (wider, 70 ft E-W), stuccoed west addition x -10.1..-4.2.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    def mansard(u0,u1,v0,v1):
        # Stage 5 true mansard/parapetted-gambrel profile: steep lower
        # slope, shallow upper slope, grey metal-sheet material (wall)
        # differentiated from the central dark shingle roof.
        s.roof_hip(u0,u1,v0,v1,7.0,9.2,inset=1.4,over=0.3,mat="wall")
        s.roof_hip(u0+1.4,u1-1.4,v0+1.4,v1-1.4,9.2,10.6,inset=1.6,over=0.05,mat="wall")
    s.walls(-5.5,8.3,-32.4,-13.5,0,7.0)                       # south wing
    if stage>=5:
        mansard(-5.5,8.3,-32.4,-13.5)
    else:
        s.roof_hip(-5.5,8.3,-32.4,-13.5,7.0,10.2,inset=3.2,over=0.3)  # parapetted gambrel/mansard
    s.box(-5.5,8.3,-32.75,-32.15,7.0,9.8 if stage>=5 else 9.55,"wall")  # south parapet wall beyond roof
    s.walls(-4.2,10.2,-13.5,13.5,0,8.6)                       # central 2.5-storey section
    s.roof_gable(-4.2,10.2,-13.5,13.5,8.6,12.2,axis="u",over=0.35)  # gabled front to east (dark shingle)
    s.walls(-9.6,12.7,13.5,25.4,0,7.0)                        # north (original 1872) wing 40x70 ft
    if stage>=5:
        mansard(-9.6,12.7,13.5,25.4)
        # Stuccoed brick addition west of the ORIGINAL (north) wing
        # (Photo #2): low block at its south-west end, not hanging off
        # the central section. The footprint outline steps in south of
        # y~17, so its southern part is an evidence-based protrusion
        # the outline omits -- disclosed in README Gaps.
        s.walls(-10.0,-4.6,12.8,17.6,0,5.2)
        s.roof_hip(-10.0,-4.6,12.8,17.6,5.2,6.9,inset=1.8,over=0.3,mat="wall")
        # Ceramic-block silos reduced/lightened to photo scale so the
        # central gabled entrance reads between them; pale domed caps.
        for v in (-4.2,4.2):
            s.cyl(10.4,v,1.95,0,9.6,mat="wall",seg=16)
            s.cone(10.4,v,2.05,9.6,10.55,mat="trim",seg=16)
            for z in (2.4,4.8,7.2):
                s.cyl(10.4,v,1.99,z,z+0.16,mat="accent",seg=16)  # block courses
        s.box(8.8,10.4,-3.4,3.4,0,5.4,"wall")                 # silo connecting structure
    else:
        s.roof_hip(-9.6,12.7,13.5,25.4,7.0,10.4,inset=3.4,over=0.3)    # mansard roof
        s.walls(-10.1,-4.2,4.0,17.5,0,5.6)                    # stuccoed brick west addition
        s.roof_hip(-10.1,-4.2,4.0,17.5,5.6,7.8,inset=2.0,over=0.3)
        for v in (-4.2,4.2):                                  # ceramic-block silos, east wall (nomination-era)
            s.cyl(11.3,v,2.7,0,10.2,mat="accent",seg=16)
            s.cone(11.3,v,2.88,10.2,11.35,mat="roof",seg=16)
        s.box(8.6,11.3,-4.2,4.2,0,6.2,"accent")               # silo connecting structure
    if stage<2: return s
    # Elongated arched openings lining the wing walls (Section 7).
    for seg,ts in ((((8.3,-32.4),(8.3,-13.5)),(0.16,0.38,0.60,0.82)),
                   (((12.7,13.5),(12.7,25.4)),(0.16,0.38,0.60,0.82)),
                   (((-5.5,-13.5),(-5.5,-32.4)),(0.18,0.42,0.66,0.88)),
                   (((-9.6,25.4),(-9.6,13.5)),(0.2,0.5,0.8))):
        for t in ts: s.win(seg,t,1.15,1.1,5.9,"arch")
    for t in (0.22,0.5,0.78):
        s.win(((-5.5,-32.4),(8.3,-32.4)),t,1.15,1.1,5.9,"arch")   # south end
        s.win(((12.7,25.4),(-9.6,25.4)),t,1.15,1.1,5.9,"arch")    # north end
    s.win(((10.2,-13.5),(10.2,13.5)),0.5,2.0,0.2,3.4,"door")      # central east entrance (behind silo link)
    for t in (0.14,0.86):
        s.win(((10.2,-13.5),(10.2,13.5)),t,1.15,1.2,4.6,"arch")
        s.win(((10.2,-13.5),(10.2,13.5)),t,1.15,5.2,8.0,"arch")
    s.win(((10.2,-13.5),(10.2,13.5)),0.5,1.2,5.4,8.1,"arch")      # above entrance
    s.win(((10.2,-13.5),(10.2,13.5)),0.5,1.0,9.3,11.0,"arch")     # east gable window
    for t in (0.18,0.5,0.82):
        s.win(((-4.2,13.5),(-4.2,-13.5)),t,1.15,1.2,5.2,"arch")   # central west wall
    if stage>=5:
        for t in (0.25,0.55,0.85):
            s.win(((-10.0,17.6),(-10.0,12.8)),t,1.0,1.1,3.9,"arch")  # west addition, west wall
        s.win(((-10.0,12.8),(-4.6,12.8)),0.5,1.1,0.1,3.4,"door")     # addition south door (Photo #2)
        s.win(((10.4,-3.4),(10.4,3.4)),0.5,1.9,0.1,3.6,"door")       # entrance between silos, photo 1
        for v in (16.2,19.45,22.7):                               # legible segmental 6/6 dormers, east slope
            s.dormer(12.25,v,"E",6.9,w=1.7,h=2.25,depth=2.5)
        for v in (16.2,19.45,22.7):                               # west slope dormers (photo 2)
            s.dormer(-9.15,v,"W",6.9,w=1.7,h=2.25,depth=2.5)
        # Reddish-brown voussoir blocks around the principal arched
        # openings (east fronts + ends), hand-placed along each arch.
        openings=[]  # (axis, fixed, centre, spring_z, radius)
        for v in (-29.4,-25.2,-21.1,-16.9): openings.append(("x",8.3,v,5.32,0.58))
        for v in (15.4,18.0,20.6,23.3): openings.append(("x",12.7,v,5.32,0.58))
        for u in (-2.5,1.4,5.3): openings.append(("y",-32.4,u,5.32,0.58))
        for u in (7.8,1.55,-4.7): openings.append(("y",25.4,u,5.32,0.58))
        for v in (-9.7,9.7):
            openings.append(("x",10.2,v,4.02,0.58)); openings.append(("x",10.2,v,7.42,0.58))
        openings.append(("x",10.2,0.0,7.5,0.6))
        for axis,fixed,c,z,r in openings:
            for deg in (20,55,90,125,160):
                a=math.radians(deg); dc=(r+0.18)*math.cos(a); dz=(r+0.18)*math.sin(a)
                if axis=="x":
                    s.box(fixed-0.1,fixed+0.1,c+dc-0.16,c+dc+0.16,z+dz-0.16,z+dz+0.16,"accent")
                else:
                    s.box(c+dc-0.16,c+dc+0.16,fixed-0.1,fixed+0.1,z+dz-0.16,z+dz+0.16,"accent")
    else:
        for t in (0.25,0.55,0.85):
            s.win(((-10.1,17.5),(-10.1,4.0)),t,1.1,1.2,4.2,"arch")    # west addition
        s.win(((11.3,-4.2),(11.3,4.2)),0.5,1.8,0.1,3.2,"door")        # silo-link door, photo 1
        for v in (16.2,19.45,22.7):                                   # segmental dormers, north wing east slope
            s.dormer(11.9,v,"E",7.15,w=1.15,h=1.45,depth=1.7)
        for v in (16.2,19.45,22.7):                                   # west slope dormers (photo 2)
            s.dormer(-8.8,v,"W",7.15,w=1.15,h=1.45,depth=1.7)
    if stage<3: return s
    # Stage 3: reddish-brown quoins, string courses, foundation, chimneys.
    q=0.22 if stage>=5 else 0.3
    for u,v,h in ((-5.5,-32.4,7.0),(8.3,-32.4,7.0),(8.3,-13.5,7.0),(-5.5,-13.5,7.0),
                  (-9.6,25.4,7.0),(12.7,25.4,7.0),(12.7,13.5,7.0),(-9.6,13.5,7.0),
                  (10.2,-13.5,8.6),(10.2,13.5,8.6),(-4.2,-13.5,8.6),(-4.2,13.5,8.6)):
        s.box(u-q,u+q,v-q,v+q,0,h,"accent")                   # contrasting dressed quoins
    for (u0,u1,v0,v1,h) in ((-5.5,8.3,-32.4,-13.5,7.0),(-9.6,12.7,13.5,25.4,7.0),
                            (-4.2,10.2,-13.5,13.5,8.6)):
        s.band(u0,u1,v0,v1,h-0.35,h,mat="accent",off=0.06)    # eave course
        if stage>=5:
            s.band(u0,u1,v0,v1,0,0.9,mat="wall",off=0.09)     # deteriorated grey stone base (~3 ft)
            s.band(u0,u1,v0,v1,0.9,1.05,mat="accent",off=0.07)
        else:
            s.band(u0,u1,v0,v1,0,0.9,mat="accent",off=0.07)   # deteriorated stone base
    if stage>=5:
        # Shortened massive stone stacks on the central ridge.
        for u in (-1.0,6.0):
            s.box(u-0.85,u+0.85,-0.85,0.85,10.6,12.95,"wall")
            s.box(u-0.98,u+0.98,-0.98,0.98,12.95,13.2,"accent")
    else:
        s.chimney(0.0,-8.0,10.4,13.0,1.2,"wall")              # massive stone chimneys (shortened)
        s.chimney(0.0,8.0,10.4,13.0,1.2,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Wing eave 7.0 m, central ridge 12.2 m from photo proportions; Overture ML height 5.20 m below eave, not used. Held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2,3):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'one-of-several',
                "heldReason":"pending-judge stage 3; complex: named main prison building modelled, warden's residence (point-in candidate 98a5bd68) and steam tunnel excluded; nomination-era silos modelled as photographed"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    # Stage 5 judge fix (stages 1-3 retained exactly as judged above):
    # west addition moved to the original north wing, silos reduced and
    # lightened, true mansard/parapetted-gambrel pale metal wing roofs
    # vs dark central shingle, larger dormers, reddish voussoirs, grey
    # stone base, massive shortened ridge chimneys. Pending re-judge.
    SPEC.wall=[0.78,0.74,0.66,1]; SPEC.roof=[0.30,0.30,0.32,1]; SPEC.accent=[0.50,0.30,0.22,1]
    SPEC.height_note+=" Stage 5 judge fix: addition at north wing, smaller pale silos, mansard metal wing roofs, dormers, voussoirs, grey base, massive chimneys; pending re-judge."
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'one-of-several',
                "heldReason":"stage-5 judge fix pending independent re-judge (stage-3 mean 3.10); complex: main prison building only, warden's residence and steam tunnel excluded"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

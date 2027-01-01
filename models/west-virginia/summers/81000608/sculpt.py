#!/usr/bin/env python3
"""Summers County Courthouse (Ballangee St. and 1st Ave., Hinton).
Evidence: Late Victorian red brick courthouse, rectangular mass six symmetrically placed octagonal nearly identical towers, dentiled/modillioned cornice, white full-entablature window heads, corbelled machicolation tower eaves, open-brick fretwork; orig 1875-76 48-ft square 2-story+attic hip, c.1897 corner octagonal towers slate roof, NE tower belfry extra height gabled dormers louvered belfry windows, c.1923 rear square with two towers, 1930s 32-ft flat-roof rear addition plain trim First Ave entrance; front double door scrolled segmental broken pediment, principal windows entablature pediments+transoms, round-arch + half-moon peacock grilles. Photo viewed front: two octagonal towers, hip roof, centre entrance.
MATCH: Top score 53.7 dist 11.3 m name exact, 831.8 m2 detailed 57-vertex polygon with tower bumps, 22.7x48.6 m frame. Accepted.
Frame u at 25 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="81000608"; NAME='Summers County Courthouse'; GERS="00a17756-0fb2-4143-9127-79c103aed838"
ANG=25; EAVE=9.0; TOTAL=13.8
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.42, 0.43, 0.45, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-80.89125872982456, 37.67226806666667)
FOOTPRINTS=[
 {'gersId': '00a17756-0fb2-4143-9127-79c103aed838', 'version': 1, 'outline': [[-80.8913889, 37.6724057], [-80.8913958, 37.6724033], [-80.8914064, 37.6724117], [-80.8914303, 37.6724187], [-80.8914569, 37.6724096], [-80.8914693, 37.6723892], [-80.8914551, 37.6723675], [-80.8914277, 37.6723612], [-80.8914144, 37.672364], [-80.8913684, 37.6722786], [-80.891379, 37.6722744], [-80.8913896, 37.6722541], [-80.891379, 37.6722324], [-80.8913525, 37.6722275], [-80.8913365, 37.6722317], [-80.8913172, 37.672195], [-80.8913111, 37.6721834], [-80.8913078, 37.6721771], [-80.8912923, 37.6721476], [-80.8913038, 37.672142], [-80.89131, 37.6721224], [-80.8912958, 37.6720986], [-80.8912684, 37.6720937], [-80.8912481, 37.6721007], [-80.8912397, 37.6720862], [-80.8912338, 37.6720759], [-80.8912231, 37.6720573], [-80.8912029, 37.6720223], [-80.8911535, 37.672041], [-80.8910998, 37.6720613], [-80.8910569, 37.6720776], [-80.8911012, 37.6721553], [-80.8910888, 37.6721595], [-80.8910773, 37.6721672], [-80.8910711, 37.6721869], [-80.891077, 37.6721957], [-80.8910819, 37.6722029], [-80.8910853, 37.6722079], [-80.8911038, 37.6722142], [-80.8911233, 37.6722135], [-80.8911684, 37.6722926], [-80.8911525, 37.6722989], [-80.8911463, 37.6723199], [-80.8911596, 37.6723416], [-80.891187, 37.6723486], [-80.8912012, 37.6723479], [-80.8912454, 37.6724229], [-80.891233, 37.6724285], [-80.8912242, 37.6724439], [-80.8912251, 37.6724544], [-80.891241, 37.6724782], [-80.8912658, 37.6724824], [-80.8912932, 37.672474], [-80.8913038, 37.6724474], [-80.8913003, 37.6724369], [-80.8913341, 37.672425], [-80.891343, 37.6724219], [-80.8913889, 37.6724057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003a0000001d6107840c3954c06e92d56311d64240ac32f8a00c3954c07a9cb34f11d642407cdc6dcd0c3954c050792a9611d64240764aac310d3954c003dce2d011d64240c9d23da10d3954c01bc28c8411d64240d53840d50d3954c080176cd910d642408e16b1990d3954c057b2632310d64240e78fc4260d3954c0b68c8aee0fd64240becbfbee0c3954c0fe80070610d6424006ac0b2e0c3954c07c66a4390dd64240d655815a0c3954c011f868160dd64240a6fff6860c3954c00c0d1f6c0cd64240d655815a0c3954c0e2a716b60bd642404d2d5beb0b3954c065fcfb8c0bd64240ca4e3fa80b3954c0d06a37b00bd6424030174c570b3954c072c45a7c0ad64240f443b63d0b3954c001f50b1b0ad64240ddeade2f0b3954c060cf32e609d642404eebdbee0a3954c0de0abcee08d642403cf3171f0b3954c04f22c2bf08d64240422619390b3954c05b74571b08d64240fa038afd0a3954c0fc57b15307d64240547d9d8a0a3954c07fac962a07d64240d18778350a3954c0320f4f6507d6424066193d120a3954c0e58baceb06d64240bf057ef9093954c00377459506d6424025fc9ccc093954c0df443ef905d642406c66e377093954c06357a4d304d64240d28db0a8083954c01b49827005d64240389e74c7073954c02134cc1a06d6424002188513073954c0e52f88a306d6424049db53cd073954c0a2aa532f09d642403e755199073954c00d198f5209d64240506d1569073954c0d1b8269309d642404a3a144f073954c05a2668380ad64240f04dd367073954c084013a820ad64240afa3607c073954c060e39fbe0ad64240915ca38a073954c0714e91e80ad64240d8953bd8073954c012746a1d0bd64240088d052a083954c000378b170bd64240a24e2fe7083954c0e12b15af0dd64240eacf7ea4083954c08251eee30dd64240e49c7d8a083954c0997917940ed642400d6146c2083954c0c3de1f4a0fd64240b4e73235093954c07541d8840fd64240fb09c270093954c06304f97e0fd64240786d252a0a3954c06e4a1ef411d642406c0723f6093954c0fd32182312d64240d7193ad1093954c0857247a412d64240f57700d5093954c091065cfc12d64240adf6b0170a3954c0f02202c413d64240c5c2b57f0a3954c05b913de713d642406c49a2f20a3954c085b4c6a013d642403cf3171f0b3954c0dfa3a3c112d642408fda69100b3954c0d30f8f6912d64240d0532e9e0b3954c0a301bc0512d6424030a182c30b3954c09ecebaeb11d642401d6107840c3954c06e92d56311d64240",-80.89125872982456,37.67226806666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: long axis v, front +v; two towered squares + flat rear addition
    s.walls(-8.5,8.5,-2.0,15.0,0,9.0)  # front towered square
    s.roof_hip(-8.5,8.5,-2.0,15.0,9.0,11.8,inset=6.0)
    s.walls(-8.5,8.5,-18.0,-2.0,0,9.0)  # c.1923 rear square
    s.roof_hip(-8.5,8.5,-18.0,-2.0,9.0,11.8,inset=6.0)
    s.walls(-7.5,7.5,-26.5,-18.0,0,7.6)  # 1930s flat-roof addition
    s.box(-7.7,7.7,-26.7,-17.8,7.6,7.85,mat='roof')
    TOWERS=[(-8.5,15.0,12.4),(8.5,15.0,13.8),(-8.5,-2.0,12.4),(8.5,-2.0,12.4),(-8.5,-18.0,12.4),(8.5,-18.0,12.4)]
    for (cu,cv,top) in TOWERS:
        belfry = (cu>0 and cv>0)  # NE tower: extra-height belfry stage
        eave_t = 11.8 if belfry else 10.4
        s.cyl(cu,cv,3.1,0,eave_t,seg=8)  # six octagonal towers
        # corbelled machicolation eave: flared octagonal trim ring + corbels
        s.cyl(cu,cv,3.32,eave_t-0.5,eave_t,mat='trim',seg=8)
        for k in range(8):
            a=math.radians(22.5+45*k)
            s.box(cu+3.15*math.cos(a)-0.14,cu+3.15*math.cos(a)+0.14,cv+3.15*math.sin(a)-0.14,cv+3.15*math.sin(a)+0.14,eave_t-0.95,eave_t-0.5,mat='trim')
        s.cone(cu,cv,3.55,eave_t,top,seg=8)
    # openings/features
    W(((-5.4,15.0),(5.4,15.0)),[0.22,0.78],1.25,1.6,4.2); W(((-5.4,15.0),(5.4,15.0)),[0.22,0.5,0.78],1.25,5.4,8.2)
    W(((-5.4,15.0),(5.4,15.0)),[0.5],2.1,0,3.9,'door')
    for (cu,cv) in [(-8.5,15.0),(8.5,15.0)]:
        W(((cu-2.2,cv+2.6),(cu+2.2,cv+2.6)),[0.5],1.0,1.8,4.4,'arch'); W(((cu-2.2,cv+2.6),(cu+2.2,cv+2.6)),[0.5],1.0,5.6,8.4,'arch')
    # tower-face windows on all six towers (outward + diagonal faces, both floors)
    def tower_win(cu,cv,dx,dy,h0,h1,w=0.95):
        cx,cy=cu+3.08*dx,cv+3.08*dy; px,py=-dy,dx
        W(((cx-px*1.1,cy-py*1.1),(cx+px*1.1,cy+py*1.1)),[0.5],w,h0,h1,'arch')
    for (cu,cv,top) in TOWERS:
        sx=1 if cu>0 else -1; sy=1 if cv==15.0 else (-1 if cv==-18.0 else 0)
        dirs=[(sx,0)]+([(0,sy),(sx*0.707,sy*0.707)] if sy else [(sx*0.707,0.707),(sx*0.707,-0.707)])
        for dx,dy in dirs:
            tower_win(cu,cv,dx,dy,1.8,4.4); tower_win(cu,cv,dx,dy,5.6,8.4)
    # NE belfry: louvered arched openings on belfry stage + gabled dormers in cone
    for dx,dy in [(1,0),(0,1),(0.707,0.707)]:
        tower_win(8.5,15.0,dx,dy,9.7,11.45,w=1.05)
    s.dormer(8.5,17.3,'N',11.15,w=1.25,h=1.25,depth=1.1)
    s.dormer(10.8,15.0,'E',11.15,w=1.25,h=1.25,depth=1.1)
    # side windows: t=0.5 suppressed (inside mid-tower cylinders at v=-2)
    for seg in [((-8.5,-18.0),(-8.5,15.0)),((8.5,15.0),(8.5,-18.0))]:
        W(seg,[0.14,0.32,0.68,0.86],1.2,1.6,4.2); W(seg,[0.14,0.32,0.68,0.86],1.2,5.4,8.2)
    W(((7.5,-26.5),(-7.5,-26.5)),[0.25,0.5,0.75],1.15,1.5,4.0); W(((7.5,-26.5),(-7.5,-26.5)),[0.25,0.5,0.75],1.15,4.8,6.9)
    s.dormer(0,15.0,'N',9.3,w=1.8,h=1.5)
    # materials/refinement
    s.band(-8.5,8.5,-18.0,15.0,8.55,9.0,mat='trim',off=0.1)  # dentiled cornice
    s.band(-8.5,8.5,-18.0,15.0,4.65,4.95,mat='trim',off=0.07)
    s.brackets(((-8.5,15.05),(8.5,15.05)),8.55,n=14)
    # white full-entablature window heads (trim) over principal front/side windows
    def head(u,v,h,along_u):
        if along_u: s.box(u-0.85,u+0.85,v-0.02,v+0.22,h,h+0.42,mat='trim')
        else: s.box(u-0.22 if u<0 else u-0.02,u+0.02 if u<0 else u+0.22,v-0.85,v+0.85,h,h+0.42,mat='trim')
    for u in (-2.38,2.38):
        head(u,15.0,4.2,True); head(u,15.0,8.2,True)
    head(0,15.0,8.2,True)
    for sx in (-8.5,8.5):
        for v in (-13.38,-7.44,4.44,10.38):
            head(sx,v,4.2,False); head(sx,v,8.2,False)
    # open-brick fretwork read: pierced trim panel row under front cornice
    for i in range(12):
        u=-7.7+i*1.4; s.box(u,u+0.7,15.02,15.2,8.05,8.5,mat='trim')
    s.box(-1.7,1.7,15.0,15.55,3.9,4.55,mat='trim')  # broken-pediment entrance head read
    s.steps(((-5.4,15.0),(5.4,15.0)),0.5,w=3.0,top=0.5,n=4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0/total 13.8 (belfry tower) from 2 tall stories+towers/photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

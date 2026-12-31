#!/usr/bin/env python3
"""Crippen, Henry J., House (83004204), 189--191 N. Main St. Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
c.1879 French Second Empire brick townhouse (double), 3-story 4x3-bay principal block + 2-story 6x6 rear west extension, raised granite foundation, black slate mansard with wall dormers per bay, double-bracketed denticulated cornices, east facade full-height north+south bay windows, entries 2nd/3rd bays under 2-bay flat porch on paneled piers, arched 2/2 sash segmental arches cast-iron keystones/hoods, elaborate central 3rd-story double round-arch window pedimented hood, south 5-sided 2-story engaged tower, 3 interior brick chimneys. Photo viewed: east facade + north elevation.
MATCH: Chosen e7004e10 v2 score90.0 dist0.0m (point in footprint) area325.9m2; confident. Main u-1.1..15.8/v-9.5..5.1, rear extension u-8.5..-0.1/v-5..7.8.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 25.9deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83004204'; NAME='Crippen, Henry J., House'; GERS='e7004e10-50a8-442f-a242-dc58c36396e5'
ANG=25.9; EAVE=8.6; TOTAL=11.8
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.22, 0.22, 0.25, 1]; ACCENT=[0.35, 0.24, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-71.54001622, 43.21270978)
FOOTPRINTS=[
 {'gersId': 'e7004e10-50a8-442f-a242-dc58c36396e5', 'version': 2, 'outline': [[-71.540059, 43.2127725], [-71.5401247, 43.2127491], [-71.5400913, 43.2126993], [-71.5401196, 43.2126892], [-71.5400835, 43.2126355], [-71.5400021, 43.2126645], [-71.5399776, 43.212628], [-71.53979, 43.2126949], [-71.5398696, 43.2128136], [-71.5400448, 43.2127512], [-71.540059, 43.2127725]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000045ba9f5390e251c07c7e18213c9b4540c290306791e251c07160cd5c3b9b4540aa9619db90e251c0e8b00cbb399b45406e7bcc5191e251c0301b5366399b4540fd6662ba90e251c0fb3bdba3379b45405dd1f7648fe251c096422097389b4540a52435fe8ee251c0611bf164379b45404d2d5beb8be251c054c32396399b4540b20639398de251c06f12de793d9b4540fe97101890e251c0a6176b6e3b9b454045ba9f5390e251c07c7e18213c9b4540',-71.54001622,43.21270978)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def mansard(u0,u1,v0,v1,eave,top,inset=1.7):
        # steep lower mansard slope (frustum) + shallow upper hip cap
        a,b,c,d=u0-0.35,u1+0.35,v0-0.35,v1+0.35
        e,f,g,h=u0+inset,u1-inset,v0+inset,v1-inset
        mid=eave+(top-eave)*0.72
        s.B.roof_quad('roof',(s.T(a,c),eave),(s.T(b,c),eave),(s.T(f,g),mid),(s.T(e,g),mid))
        s.B.roof_quad('roof',(s.T(b,d),eave),(s.T(a,d),eave),(s.T(e,h),mid),(s.T(f,h),mid))
        s.B.roof_quad('roof',(s.T(b,c),eave),(s.T(b,d),eave),(s.T(f,h),mid),(s.T(f,g),mid))
        s.B.roof_quad('roof',(s.T(a,d),eave),(s.T(a,c),eave),(s.T(e,g),mid),(s.T(e,h),mid))
        s.roof_hip(e,f,g,h,mid,top,2.4,over=0.12)
        s.band(e,f,g,h,mid-0.14,mid+0.02,mat='trim',off=0.1)
    s.walls(-1.1,15.8,-9.5,5.1,0.9,8.6)
    mansard(-1.1,15.8,-9.5,5.1,8.6,11.8)  # black slate mansard, not plain hip
    s.walls(-8.5,-0.1,-5.0,7.8,0.9,7.2)
    mansard(-8.5,-0.1,-5.0,7.8,7.2,9.6,inset=1.5)
    s.band(-1.1,15.8,-9.5,5.1,0,0.9,mat='accent',off=0.08)
    # south five-sided two-storey engaged tower with windows + mansard cap
    tower=[(10.6,-9.5),(11.2,-11.15),(14.0,-11.15),(15.2,-9.5)]
    s.prism(tower,0.9,7.6,mat='wall')
    s.prism([(10.45,-9.4),(11.05,-11.35),(14.15,-11.35),(15.35,-9.4)],7.6,7.85,mat='trim',cap='trim')
    s.pyramid(12.9,-10.35,1.9,0.95,7.85,9.0,mat='roof')
    for h0,h1 in ((1.6,4.1),(4.8,7.2)):
        s.win(((11.2,-11.15),(14.0,-11.15)),0.5,1.05,h0,h1,'arch')
        s.win(((10.6,-9.5),(11.2,-11.15)),0.5,0.65,h0,h1,'arch')
        s.win(((14.0,-11.15),(15.2,-9.5)),0.5,0.65,h0,h1,'arch')
    F=((15.8,-9.5),(15.8,5.1))
    # east full-height bay windows at north+south ends, entries between
    for vc in (-7.6,3.6):
        bay=[(15.8,vc-1.55),(16.75,vc-0.85),(16.75,vc+0.85),(15.8,vc+1.55)]
        s.prism(bay,0.9,8.35,mat='wall')
        s.prism([(15.7,vc-1.7),(16.9,vc-0.95),(16.9,vc+0.95),(15.7,vc+1.7)],8.35,8.6,mat='trim',cap='roof')
        for h0,h1 in ((1.6,4.2),(4.9,7.9)):
            s.win(((16.75,vc-0.85),(16.75,vc+0.85)),0.5,1.0,h0,h1,'arch')
            s.win(((15.8,vc-1.55),(16.75,vc-0.85)),0.5,0.6,h0,h1,'arch')
            s.win(((16.75,vc+0.85),(15.8,vc+1.55)),0.5,0.6,h0,h1,'arch')
    for vv in (-4.6,-0.9):
        tt=(vv+9.5)/14.6
        s.win(F,tt,1.35,0.9,4.0,'door'); s.win(F,tt,1.15,4.9,7.9,'arch')
    # wall dormers on every elevation of main mansard
    for vv in (-7.6,3.6): s.dormer(15.9,vv,'E',8.45,w=1.15,h=1.95,depth=1.35)
    for u in (1.5,5.2,8.9,12.6):
        s.dormer(u,5.2,'N',8.45,w=1.15,h=1.95,depth=1.35)
        s.dormer(u,-9.6,'S',8.45,w=1.15,h=1.95,depth=1.35)
    s.dormer(-1.2,-2.2,'W',8.45,w=1.15,h=1.95,depth=1.35)
    for tt in (0.18,0.42,0.66,0.88):
        s.win(((15.8,5.1),(-1.1,5.1)),tt,1.1,1.6,4.1,'arch'); s.win(((15.8,5.1),(-1.1,5.1)),tt,1.1,4.9,7.8,'arch')
        s.win(((-1.1,-9.5),(15.8,-9.5)),tt,1.1,1.6,4.1,'arch'); s.win(((-1.1,-9.5),(15.8,-9.5)),tt,1.1,4.9,7.8,'arch')
    for tt in (0.2,0.45,0.7,0.9):
        s.win(((-8.5,7.8),(-0.1,7.8)),tt,1.05,1.6,3.9,'arch'); s.win(((-8.5,7.8),(-0.1,7.8)),tt,1.05,4.6,6.8,'arch')
    s.band(-1.1,15.8,-9.5,5.1,8.15,8.6,mat='trim',off=0.18)
    s.brackets(((16.15,-9.5),(16.15,5.1)),8.15,n=16)
    s.box(15.8,17.6,-6.2,0.6,4.25,4.6,mat='trim')
    for vv in (-5.9,-2.75,0.3): s.column(17.3,vv,0.9,4.25,0.2)
    s.steps(F,0.335,w=2.0,top=0.9,n=4); s.steps(F,0.59,w=2.0,top=0.9,n=4)
    # elaborate central third-storey double round-arch window, pedimented hood
    s.box(15.75,16.35,-3.75,0.45,8.45,10.95,mat='wall')
    for vc in (-2.45,-0.85):
        s.win(((16.35,-3.75),(16.35,0.45)),(vc+3.75)/4.2,1.05,8.75,10.75,'arch')
    s.box(15.7,16.55,-3.95,0.65,10.95,11.2,mat='trim')
    s.pyramid(16.1,-1.65,0.55,2.45,11.2,11.85,mat='trim')
    # chimneys capped at/below stated 11.8m total
    s.chimney(4.0,3.6,10.2,11.75,0.9,mat='wall'); s.chimney(4.0,-8.0,10.2,11.75,0.9,mat='wall'); s.chimney(11.0,-2.2,10.8,11.8,0.9,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.8m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

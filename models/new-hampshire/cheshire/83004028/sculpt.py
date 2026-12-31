#!/usr/bin/env python3
"""Gowing, James, Farm (83004028), Page Rd., Dublin. Evidence: NPS Text Sec.18 + Photos viewed (view from road looking west). Original 1.5-storey late-18c Cape forms south side of roughly U-shaped Colonial Revival complex (1938 reconstruction/additions), varied rooflines, clapboard/shingle, 2 large bow windows, mostly 9/6 windows, stonewalls south/east; photo dark walls, white trim/picket, steep gables, bow window, gabled entry, chimney. MATCH confident: top GERS 6f7a9497 score34.6 dist5.4m area621m2 stepped U-complex footprint fits text; REJECTED 549733d9 (32.1,7.9m,257m2 north) as later school/farm building north of historic complex, and adfa0634 31.6m. Anchor=footprint ring vertex-mean. u=east v=north. No generator; explicit dimensions."""
import sys
from pathlib import Path
REF="83004028"; NAME="Gowing, James, Farm"; GERS="6f7a9497-8b49-41f4-a371-c49922b21beb"
ANG=0.0; EAVE=4.6; TOTAL=7.4
WALL=[0.24, 0.21, 0.19, 1]; ROOF=[0.32, 0.27, 0.24, 1]; ACCENT=[0.36, 0.43, 0.46, 1]; TEXTURE="shingle"
ANCHOR=(-72.036572100,42.878005817)
FOOTPRINTS=[{'gersId':'6f7a9497-8b49-41f4-a371-c49922b21beb','version':4,'outline':[[-72.036556, 42.8778359], [-72.0365574, 42.877887], [-72.0364073, 42.8778892], [-72.0364112, 42.8780365], [-72.0364445, 42.8780361], [-72.0364488, 42.8781972], [-72.0365721, 42.8781954], [-72.0365709, 42.8781502], [-72.0365966, 42.8781498], [-72.036595, 42.8780902], [-72.0365601, 42.8780907], [-72.0365586, 42.8780317], [-72.0367152, 42.8780295], [-72.0367124, 42.8779222], [-72.0366013, 42.8779237], [-72.0366008, 42.8779034], [-72.0366957, 42.877902], [-72.0366939, 42.877834], [-72.036556, 42.8778359]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000003f1efaee560252c09be040ed5c704540515bd9f4560252c0b24ae9995e7045407bb5487f540252c07cc15dac5e704540524da48f540252c0df180280637045409fe74f1b550252c08c1aa77c637045409ffe582d550252c02ab80ec4687045408c5c8132570252c0b33ff5b4687045400fdf782d570252c0e9fcca396770454044094499570252c096fe6f36677045409e0c8e92570252c014f8794265704540aa752c00570252c0fcb5ab4665704540ced8e1f9560252c0f72cbe576370454008d1b58a590252c02cb6494563704540e456f77e590252c058b730c15f7045406e9ffaac570252c010f1c5cd5f7045407ac0e1aa570252c00b067c235f704540d8d9eb38590252c0e78bbd175f7045409d1d5f31590252c08fa850dd5c7045403f1efaee560252c09be040ed5c704540",-72.036572100,42.878005817)
T,_th=uv_transform(ANG)


def _bow(s,cu,cv,r,ang0,ang1):
    # curved bow window: arc prism (7 facets), capped, sash on arc facets
    import math
    pts=[(cu+r*math.cos(math.radians(a)),cv+r*math.sin(math.radians(a)))
         for a in [ang0+(ang1-ang0)*i/6 for i in range(7)]]
    s.prism(pts,0.55,2.8,mat='wall',cap='roof')
    for i in (1,2,3,4):
        s.win((pts[i],pts[i+1]),0.5,0.75,0.85,2.55)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: perimeter bars around an OPEN U courtyard (was solid-filled
    # bars), varied eave/ridge heights + cross-gable, curved bow windows,
    # chimneys/foundation no longer white accent.
    # South original Cape bar
    s.walls(-9.9,1.3,-19.0,-12.4,0,3.3); s.roof_gable(-9.9,1.3,-19.0,-12.4,3.3,6.2,axis="u",over=0.35)
    # West wing (lower)
    s.walls(-11.6,-6.4,-12.4,7.0,0,4.0); s.roof_gable(-11.6,-6.4,-12.4,7.0,4.0,6.5,axis="v",over=0.35)
    # East wing (taller) + cross-gable projecting to courtyard
    s.walls(7.4,13.3,-12.9,9.0,0,4.6); s.roof_gable(7.4,13.3,-12.9,9.0,4.6,7.4,axis="v",over=0.35)
    s.walls(5.6,7.4,-2.0,2.0,0,4.2); s.roof_gable(5.6,7.4,-2.0,2.0,4.2,6.2,axis="u",over=0.3)
    # North wing closing the U (courtyard u[-6.4,7.4] x v[-12.4,13.8] open)
    s.walls(-6.4,10.3,13.8,21.1,0,4.3); s.roof_gable(-6.4,10.3,13.8,21.1,4.3,7.0,axis="u",over=0.35)
    s.walls(7.4,10.3,9.0,13.8,0,4.3); s.roof_gable(7.4,10.3,9.0,13.8,4.3,6.4,axis="v",over=0.3)
    # openings: regular 9/6 rhythm, outer + courtyard faces
    E=((13.3,-12.9),(13.3,9.0)); N=((10.3,21.1),(-6.4,21.1)); S=((-9.9,-19.0),(1.3,-19.0))
    W=((-11.6,7.0),(-11.6,-12.4))
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(E,t,0.9,1.0,2.6); s.win(E,t,0.9,3.1,4.4)
    for t in (0.18,0.42,0.66,0.88):
        s.win(N,t,0.9,1.0,2.6); s.win(N,t,0.9,3.0,4.1)
        s.win(W,t,0.9,1.0,2.6); s.win(W,t,0.9,2.9,3.8)
    # courtyard faces
    for t in (0.2,0.5,0.8):
        s.win(((-6.4,-12.4),(-6.4,7.0)),t,0.9,1.0,2.6)
        s.win(((7.4,9.0),(7.4,-12.9)),t,0.9,1.0,2.6)
        s.win(((-9.9,-12.4),(1.3,-12.4)),t,0.9,1.0,2.5)
        s.win(((-6.4,13.8),(10.3,13.8)),t,0.9,1.0,2.6)
    s.win(S,0.82,0.9,1.0,2.5)
    # two large CURVED bow windows: south Cape front, east wing
    _bow(s,-6.8,-19.0,1.75,180,360)
    _bow(s,13.3,-6.0,1.75,-90,90)
    # gabled entry vestibule south
    s.box(-5.0,-2.6,-19.85,-19.0,0,2.9,mat='wall')
    s.roof_gable(-5.0,-2.6,-19.85,-19.0,2.9,3.9,axis="v",over=0.18)
    s.win(((-5.0,-19.85),(-2.6,-19.85)),0.5,1.05,0.15,2.45,'door')
    s.band(-9.9,1.3,-19.0,-12.4,0,0.55,mat='roof',off=0.07)  # stone base
    s.band(7.4,13.3,-12.9,9.0,4.35,4.6,mat='trim',off=0.08)
    s.band(-6.4,10.3,13.8,21.1,4.05,4.3,mat='trim',off=0.08)
    s.chimney(-4.3,-15.7,5.0,6.9,w=0.95,mat='roof')
    s.chimney(10.3,-4.7,6.4,8.2,w=0.95,mat='roof')
    s.chimney(2.0,17.4,6.0,7.8,w=0.95,mat='roof')
    s.steps(((-5.0,-19.85),(-2.6,-19.85)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from 1.5-2 storey form in photo proportion; footprint 25x40m complex.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

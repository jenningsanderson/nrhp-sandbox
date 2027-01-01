#!/usr/bin/env python3
"""Nickel Ensor McClure House (10000623), 1301 Locust, Alva.
Evidence: Section 7 read; Photos PDF not digitized, Text-embedded photos viewed (east/north/west elevations, garage). 1909 three-storey+basement Romanesque Revival buff-brick George Barber kit house, clay-tile hipped roof with cross gables/gabled dormers and cast-stone cresting, cast-stone belt/rusticated base, east primary facade with central brick arch on squat Doric columns, wrap-around portico east+north with half-hip tile roof, brick floral balustrade, conical turret at NE end of portico, leaded-glass triple window behind arch, French doors both ends, 2nd-floor central balcony, 3rd-floor balconette under central dormer, 12/1 and 6/1 wood windows cast-stone sills/lintels, north porte-cochere/entry, slope brick chimneys. Contributing garage not modelled (matched building only).
MATCH: score 38.6 dist 1.4m area 357m2 margin 11.0; outline 15x29m incl wrap porch fits house+portico, point just west of footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -6.0..6.0m, v -11.0..15.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000623"; NAME='Nickel Ensor McClure House'; GERS="f56c2d2d-3e88-4f72-9e80-3f999af2341e"
ANG=0; EAVE=9.6; TOTAL=13.2
U0=-6.0; U1=6.0; V0=-11.0; V1=15.0
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.55, 0.3, 0.2, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.67841593,36.80213733)
FOOTPRINTS=[{'gersId': 'f56c2d2d-3e88-4f72-9e80-3f999af2341e', 'version': 4, 'outline': [[-98.6784608, 36.8021267], [-98.6784636, 36.8020293], [-98.678359, 36.8020274], [-98.6783574, 36.8020819], [-98.678328, 36.8020813], [-98.6783221, 36.8022831], [-98.678491, 36.8022862], [-98.6784945, 36.802166], [-98.6784409, 36.802165], [-98.678442, 36.8021264], [-98.6784608, 36.8021267]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008de7d8e66bab58c0ccdf7316ac664240b16197f26bab58c086f766e5a8664240a0fcdd3b6aab58c07abf76d5a8664240f9ff27356aab58c0559ba49eaa66424082fdd7b969ab58c0d81d9c99aa664240dce918a169ab58c016516e36b166424057e883656cab58c01c846f50b1664240040132746cab58c048fb1f60ad664240347161936bab58c0787fbc57ad664240e78efe976bab58c00da1ef13ac6642408de7d8e66bab58c0ccdf7316ac664240",-98.67841593,36.80213733)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=4.6,over=0.4)
    s.roof_hip(5.8,8.5,-1.2,15.2,3.4,4.6,inset=1.4,over=0.3)
    s.cyl(7.2,14.2,1.7,0,3.4,mat='wall'); s.cone(7.2,14.2,2.0,3.4,6.2)  # conical NE turret
    # Stage 2: openings/features
    # Stage 5 fix: real openings (placeholder removed), dark glass accent,
    # open portico (solid porch walls removed), central arch/triple window, cross gables
    for t in (0.115,0.27,0.58,0.73,0.88):
        s.win(Rt,t,1.05,4.0,6.05); s.win(Rt,t,1.05,7.0,8.95)
    s.win(Rt,0.423,2.5,0.9,3.15,'arch')  # leaded triple window behind central arch
    s.win(Rt,0.423,1.35,3.65,6.45,'door')  # 2nd-floor balcony door
    s.win(Rt,0.423,1.15,7.15,9.2,'arch')  # 3rd-floor balconette window
    s.win(Rt,0.115,1.3,0.25,3.0,'door'); s.win(Rt,0.88,1.3,0.25,3.0,'door')  # French doors
    for seg in (F,Bk):
        for t in (0.18,0.5,0.82):
            s.win(seg,t,1.05,1.0,3.0); s.win(seg,t,1.05,4.0,6.05); s.win(seg,t,1.05,7.0,8.95)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(Lf,t,1.05,1.0,3.0); s.win(Lf,t,1.05,4.0,6.05); s.win(Lf,t,1.05,7.0,8.95)
    s.win(((8.3,-1.0),(8.3,15.0)),0.0625,2.7,0.25,3.35,'arch')  # central portico arch
    s.rail(((8.3,1.6),(8.3,15.0)),0.55,1.45,n=16)
    s.box(6.0,8.3,-1.0,15.0,0,0.55,mat='trim')  # portico floor/balustrade base
    s.box(-6.0,6.0,15.0,16.4,0,0.55,mat='trim')
    for u in (-5,-2.5,0,2.5,5): s.column(u,16.25,0,3.4,0.2)  # north porte-cochere columns
    s.roof_gable(1.8,6.5,-2.3,2.3,9.55,11.9,axis='u',over=0.3)  # east cross gable
    s.roof_gable(-6.5,-1.8,-2.3,2.3,9.55,11.9,axis='u',over=0.3)  # west cross gable
    s.box(6.0,6.9,-1.0,1.0,6.95,7.15,mat='trim'); s.rail(((6.9,-1.0),(6.9,1.0)),7.15,7.95,n=7)  # balconette
    s.win(((8.9,12.5),(8.9,15.9)),0.5,0.8,1.2,2.8,'arch')  # turret window
    # Stage 3: materials/refinement
    s.dormer(0,V1-2.2,'N',9.8,w=1.6,h=1.7); s.dormer(0,V0+2.2,'S',9.8,w=1.6,h=1.7)
    s.box(6.0,7.4,-1.2,1.2,6.4,6.65,mat='trim'); s.rail(((7.4,-1.2),(7.4,1.2)),6.65,7.5,n=7)  # 2nd balcony E
    s.band(U0,U1,V0,V1,3.25,3.55,mat='trim',off=0.08); s.band(U0,U1,V0,V1,0,0.9,mat='trim',off=0.07)
    for u,v in ((-4,-8),(4,-4),(-4,10)): s.chimney(u,v,10.5,13.6,0.9)
    for v in (1,5,9,13): s.column(8.25,v,0,3.4,0.22)  # portico Doric columns
    s.steps(((8.3,-1.0),(8.3,15.0)),0.5,w=2.6,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 13.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

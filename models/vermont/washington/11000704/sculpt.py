#!/usr/bin/env python3
"""Smith, E.L., Roundhouse Granite Shed (11000704), Barre, Washington County, VT.
Evidence: 1889 sixteen-sided (roundhouse) granite cutting shed, two stories, each of 16 sides historically four window openings (two per floor), timber post-and-beam, vertical clapboard siding after 1968 fire (Section 7).
Evidence: Sixteen-sided conical hipped roof, facets 11.5-14.3ft, aluminium clad; original 16-sided cupola lost in fire (modelled as documented original feature, flagged).
Evidence: Footprint merges roundhouse with adjacent rectangular granite sheds; roundhouse modelled as 16-gon cylinder/cone inside footprint, sheds as side blocks. Photos PDF placeholder; text only.
Match: confident (point-in-footprint, score 90). Chosen d8865e73-54ae-4284-821e-cc144445593e score 90.0 dist 0.0m.
Footprint problem: merged footprint: roundhouse diameter inferred from footprint width; adjacent sheds simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -46.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="11000704"; NAME='Smith, E.L., Roundhouse Granite Shed'; GERS="d8865e73-54ae-4284-821e-cc144445593e"
ANG=-46.4; EAVE=4.6; TOTAL=7.4
WALL=[0.82, 0.8, 0.74]; ROOF=[0.56, 0.58, 0.59]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="clapboard"
ANCHOR=(-72.50510508571429, 44.19892265714286)
FOOTPRINTS=[
 {'gersId': 'd8865e73-54ae-4284-821e-cc144445593e', 'version': 1, 'outline': [[-72.5052966, 44.1991517], [-72.5053541, 44.1991127], [-72.5050765, 44.1989026], [-72.5050983, 44.1988901], [-72.5051277, 44.1988679], [-72.5049455, 44.1987299], [-72.5048369, 44.1988037], [-72.5052966, 44.1991517]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000ebf18cc7562052c0ae388bcd7d1946409219b9b8572052c0f05b63867c1946409a5e622c532052c0700bf1a375194640f9f0d187532052c0c47f153b7519464070f32103542052c0b35cdb8074194640cb30ee06512052c0619e3afb6f19464019d46d3f4f2052c072e94e6672194640ebf18cc7562052c0ae388bcd7d194640",-72.50510508571429,44.19892265714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-28.9,3.2,0.1,6.4,0,4.6)
    s.roof_gable(-28.9,3.2,0.1,6.4,4.6,7.4,axis='u')
    s.walls(3.1,24.3,-5.5,6.4,0,4.6)
    s.roof_gable(3.1,24.3,-5.5,6.4,4.6,7.4,axis='u')
    # stage-2 identity/openings
    W(((-28.9,0.1),(3.2,0.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.35,0.9,2.8)
    W(((3.2,6.4),(-28.9,6.4)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.35,0.9,2.8)
    W(((-28.9,6.4),(-28.9,0.1)),[0.25, 0.75],1.35,0.9,2.8)
    W(((3.2,0.1),(3.2,6.4)),[0.25, 0.75],1.35,0.9,2.8)
    W(((-28.9,0.1),(3.2,0.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.35,3.2,4.4)
    W(((3.2,6.4),(-28.9,6.4)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.35,3.2,4.4)
    W(((-28.9,6.4),(-28.9,0.1)),[0.25, 0.75],1.35,3.2,4.4)
    W(((3.2,0.1),(3.2,6.4)),[0.25, 0.75],1.35,3.2,4.4)
    W(((3.1,-5.5),(24.3,-5.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.35,0.9,2.8)
    W(((24.3,6.4),(3.1,6.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.35,0.9,2.8)
    W(((3.1,6.4),(3.1,-5.5)),[0.167, 0.5, 0.833],1.35,0.9,2.8)
    W(((24.3,-5.5),(24.3,6.4)),[0.167, 0.5, 0.833],1.35,0.9,2.8)
    W(((3.1,-5.5),(24.3,-5.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.35,3.2,4.4)
    W(((24.3,6.4),(3.1,6.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.35,3.2,4.4)
    W(((3.1,6.4),(3.1,-5.5)),[0.167, 0.5, 0.833],1.35,3.2,4.4)
    W(((24.3,-5.5),(24.3,6.4)),[0.167, 0.5, 0.833],1.35,3.2,4.4)
    s.win(((-28.9,0.1),(3.2,0.1)),0.5,1.25,0.25,2.85,'door')
    s.cyl(-13,3.2,10.5,0,5.2,mat='wall',seg=16); s.cone(-13,3.2,11.2,5.2,10.4,mat='roof',seg=16)
    s.cyl(-13,3.2,2.65,10.25,10.6,mat='roof',seg=16)  # cupola lost 1968: flat cap only
    for i in range(16):
        import math as _m; a=_m.radians(i*22.5+11)
        s.win(((-13+10.5*_m.cos(a-0.16),3.2+10.5*_m.sin(a-0.16)),(-13+10.5*_m.cos(a+0.16),3.2+10.5*_m.sin(a+0.16))),0.5,1.12,0.95,2.85)
        s.win(((-13+10.5*_m.cos(a-0.16),3.2+10.5*_m.sin(a-0.16)),(-13+10.5*_m.cos(a+0.16),3.2+10.5*_m.sin(a+0.16))),0.5,1.12,3.35,4.75)
    # stage-3 materials/refinement
    s.band(-28.9,24.3,-5.5,6.4,4.3,4.6,mat='trim',off=0.08)
    # stage-5 judge fix: extant state (no restored cupola), one opening per
    # floor per facet without overlap, ring courses, shed doors
    s.cyl(-13,3.2,10.68,2.95,3.22,mat='trim',seg=16)
    s.cyl(-13,3.2,11.05,4.98,5.32,mat='trim',seg=16)
    for t in (0.22,0.78):
        s.win(((-28.9,0.1),(3.2,0.1)),t,3.6,0.15,3.5,'door')
        s.win(((3.1,-5.5),(24.3,-5.5)),t,3.6,0.15,3.5,'door')
    s.band(-28.9,3.2,0.1,6.4,0,0.5,mat='trim',off=0.08)
    s.band(3.1,24.3,-5.5,6.4,0,0.5,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/cone top 10.4m, cupola to 12.8m; Overture height 8.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

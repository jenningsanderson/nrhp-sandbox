#!/usr/bin/env python3
"""Davis Brothers Store (93001543), E. Main St. north side, East Bend.
Evidence: NPS PDFs not digitized (placeholder); NARA nomination text read (Section 7):
1913 two-story brick commercial building, south front with intact storefronts/entrances,
shed-roofed canopy porch on six plain brick posts, five 2/2 sash on second-story front,
dentil cornice, west side blank, east side 1+4 sash and a door, rear 4 upper sash,
flat/gently sloped asphalt roof, one-story rear frame storeroom addition ca.1985.
MATCH: score 90.0 point-in-footprint, margin 57.2; stepped ML footprint includes south
porch strip and north-west rear addition, modelled as such. Anchor=footprint vertex-mean.
Frame: u east along Main St front, v north into lot, front at -v. ANG=4.0 derived
from footprint polygon edges (3.7-4.0 / 93.9-94.0 deg); main block u-6.15..6.34
v-8.44..10.40, porch u-7.83..5.14 v-12.26..-8.44, rear storeroom u-6.15..2.50
v10.40..18.52, all read off the polygon in that frame. Stage-5 fix (judge J1):
three large muntined storefront windows with transoms + wood-panelled bases,
recessed west entrance, shed canopy, frame rear storeroom, dentils front only."""
import math, sys
from pathlib import Path
REF="93001543"; NAME="Davis Brothers Store"; GERS="b370338f-8fb2-45db-9a33-3805ed15f85c"
ANG=4.0; EAVE=7.4; TOTAL=7.9
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-80.50733845, 36.21684718)
FOOTPRINTS=[{'gersId': 'b370338f-8fb2-45db-9a33-3805ed15f85c', 'version': 4, 'outline': [[-80.5074002, 36.2167671], [-80.5074189, 36.2167661], [-80.5074159, 36.2167316], [-80.5072718, 36.2167397], [-80.5072749, 36.2167763], [-80.5072616, 36.216777], [-80.5072761, 36.216945], [-80.5073188, 36.2169426], [-80.5073251, 36.2170159], [-80.5074212, 36.2170105], [-80.5074002, 36.2167671]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f83eb03e792054c0a4ac3a06bf1b4240d4371f8d792054c0d430d7fdbe1b42401bfe8980792054c040016fdcbd1b4240b7cb2324772054c0579f6120be1b42403a652431772054c021866753bf1b424011a15bf9762054c033c34659bf1b4240b7e22c36772054c0ef0390dac41b424057a945e9772054c0fb0d6ec6c41b4240283cb203782054c0239b502dc71b424003d3c496792054c0be310400c71b4240f83eb03e792054c0a4ac3a06bf1b4240",-80.50733845,36.21684718)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Massing rooted in polygon (see docstring): main block, frame rear
    # storeroom (trim = pale frame, distinct from brick wall), shed canopy.
    # South wall is split so the west entrance can be genuinely recessed.
    s.walls(-6.15,6.34,-8.44,10.40,0,EAVE,sides="NEW")
    s.seg((6.34,-8.44),(-3.75,-8.44),0,EAVE)          # front east of recess
    s.seg((-2.05,-8.44),(-6.15,-8.44),0,EAVE)         # front west of recess
    s.seg((-2.05,-8.44),(-3.75,-8.44),3.25,EAVE)      # header over recess
    s.seg((-3.75,-7.64),(-2.05,-7.64),0,3.25)         # recess back wall
    s.seg((-3.75,-8.44),(-3.75,-7.64),0,3.25)         # recess jambs
    s.seg((-2.05,-7.64),(-2.05,-8.44),0,3.25)
    s.roof_shed_v(-6.15,6.34,-8.44,10.40,TOTAL,EAVE,over=0.18)
    s.walls(-6.15,2.50,10.40,18.52,0,3.2,mat='trim')
    s.roof_shed_v(-6.15,2.50,10.40,18.52,3.55,3.2,over=0.15)
    s.roof_shed_v(-7.83,5.14,-12.26,-8.44,3.35,3.95,over=0.15)  # shed canopy
    # Stage 2: openings/features (documented bay rhythm)
    F=((6.34,-8.44),(-6.15,-8.44)); Bk=((-6.15,10.40),(6.34,10.40))
    E=((6.34,-8.44),(6.34,10.40))
    tf=lambda c:(6.34-c)/12.49                          # front centre-u -> t
    for c in (-4.9,-2.4,0.1,2.6,5.1):                  # five 2/2 sash, regular
        s.win(F,tf(c),0.95,4.35,6.55)
    # Section 7 storefront, six regular bays (centres every 2.0 m): large
    # muntined window / recessed entrance / large window | stair door |
    # flush double-leaf entrance / large window. Windows rest on wood-panelled
    # bases with transoms above; entrances have transoms too.
    for c in (-4.9,-0.9,5.1):
        s.win(F,tf(c),1.7,0.85,2.75)                   # muntined (mullions=2)
        s.win(F,tf(c),1.7,2.82,3.12)                   # transom
        s.box(c-0.85,c+0.85,-8.54,-8.44,0.15,0.85,mat='trim')  # panelled base
    R=((-2.05,-7.64),(-3.75,-7.64))                    # recessed west entrance
    s.win(R,0.5,1.7,0.15,2.75,'door'); s.win(R,0.5,1.7,2.82,3.12)
    s.win(F,tf(1.1),1.1,0.15,2.75,'door')              # stair door
    s.win(F,tf(1.1),1.1,2.82,3.12)
    s.win(F,tf(3.1),1.7,0.15,2.75,'door')              # east entrance, flush
    s.win(F,tf(3.1),1.7,2.82,3.12)
    for t in (0.18,0.40,0.62,0.84):
        s.win(E,t,0.9,4.35,6.55)
    s.win(E,0.30,0.9,1.15,2.95); s.win(E,0.62,1.05,0.15,2.7,'door')
    # Rear: storeroom hides the door, two of three lower windows and one
    # upper window (Section 7), so only three upper + one lower are shown.
    for t in (0.38,0.62,0.86):
        s.win(Bk,t,0.9,4.35,6.55)
    s.win(Bk,0.86,0.9,1.15,2.95)
    # Six plain brick porch posts + documented iron railing (gaps at entrances)
    for u in (-7.4,-4.9,-2.4,0.1,2.6,4.7):
        s.box(u-0.19,u+0.19,-12.14,-11.76,0,3.42,mat='wall')
    for a,b,n in ((-7.6,-3.9,10),(-1.9,2.1,11),(4.1,5.0,3)):
        s.rail(((a,-12.05),(b,-12.05)),0.15,0.95,n=n)
    # Dentil cornice at the front roofline only (no all-round/mid bands)
    s.box(-6.15,6.34,-8.56,-8.44,7.08,7.38,mat='trim')
    u=-5.95
    while u<6.2:
        s.box(u,u+0.18,-8.58,-8.44,6.82,7.08,mat='trim'); u+=0.45
    s.steps(F,tf(-2.9),w=2.0,top=0.22,n=2); s.steps(F,tf(3.1),w=2.0,top=0.22,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 7.9m inferred from two-story brick store form in NARA Section 7; no NPS photos digitized, Overture height 3.32m is ML roof-plane artefact not used.",photo_credit="NPS PDFs not digitized; NARA nomination text")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

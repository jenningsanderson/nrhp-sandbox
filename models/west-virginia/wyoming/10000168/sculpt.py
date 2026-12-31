#!/usr/bin/env python3
"""Wyco Church (DR 12/1 apx. 1 mile N. of CR 16, Mullens).
Evidence: c.1917 Late Gothic Revival Wyco Church, 34x47 ft: rectangular wood-clapboard building, front gable roof with cornice returns, cut sandstone foundation, lancet windows, prominent recessed arched entrance on south front with large staircase, lancet flanking each side, decorative gable vent; east elevation gable wall dormer + exterior brick chimney with two lancets each side; west elevation four lancets over basement windows with diamond dormer window; rear three lancets. Photos PDF is a not-digitized placeholder; form from Section 7 text only.
MATCH: Top candidate score 36.4, dist 3.6 m, no Overture name, next candidate 390 m away. Identity accepted on proximity/isolation, but footprint 17.6x13.8 m (243 m2) is oversize vs nomination 34x47 ft (10.4x14.3 m, 148 m2) - ML footprint inflated, possibly including entrance stair/hillside. Model rooted in footprint plan with proportions flagged; confidence medium.
Frame u at 73.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000168"; NAME='Wyco Church'; GERS="10285239-5f0a-41b4-bb9e-6b260048179d"
ANG=73.1; EAVE=4.6; TOTAL=7.6
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.40, 0.30, 0.25, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-81.343466, 37.600492)
FOOTPRINTS=[
 {'gersId': '10285239-5f0a-41b4-bb9e-6b260048179d', 'version': 4, 'outline': [[-81.343512, 37.600586], [-81.34357, 37.600434], [-81.34342, 37.600398], [-81.343362, 37.60055], [-81.343512, 37.600586]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002672c119fc5554c0bd378600e0cc4240c078060dfd5554c007b47405dbcc4240b532e197fa5554c0ba4a77d7d9cc42401b2c9ca4f95554c070ce88d2decc42402672c119fc5554c0bd378600e0cc4240",-81.343466,37.600492)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
    def Pwin(seg,t,w,outline,mat="accent",off=0.09):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,outline,mat,off)
    # Stage-5 fix (largest first): re-root to documented 34x47 ft
    # (10.4 x 14.3 m) centred in the oversize ML footprint; the surplus
    # footprint is stair/hillside overreach, flagged in README/JUDGE.
    # Front (south) gable end at u-, east v-, west v+, rear u+.
    s.box(-7.35,7.35,-5.4,5.4,0,1.5,mat='trim')  # cut sandstone foundation/full basement
    s.walls(-7.15,7.15,-5.2,5.2,1.5,4.6)  # clapboard sanctuary, documented plan
    s.roof_gable(-7.15,7.15,-5.2,5.2,4.6,7.6,axis='u',over=0.45)  # steep front gable, re-pitched to 10.4 m span
    for v in (-5.2,5.2):  # cornice returns at front gable corners
        s.box(-7.75,-6.9,v-0.18,v+0.18,4.35,4.62,mat='trim')
    s.band(-7.15,7.15,-5.2,5.2,4.35,4.6,mat='trim',off=0.09)  # eave/cornice band
    # Recessed south entrance: flanking piers make centre read recessed,
    # paneled double doors under a lancet tracery transom.
    for v0,v1 in [(-5.2,-1.55),(1.55,5.2)]: s.box(-7.55,-7.15,v0,v1,1.5,4.6,mat='wall')
    W(((-7.15,-5.2),(-7.15,5.2)),[0.5],1.9,1.5,3.75,'door')  # paneled double doors
    W(((-7.15,-5.2),(-7.15,5.2)),[0.5],1.25,3.85,4.95,'gothic')  # lancet transom with tracery mullion
    W(((-7.55,-5.2),(-7.55,5.2)),[0.18,0.82],1.1,1.9,4.3,'gothic')  # lancet flanking each side
    W(((-7.15,-5.2),(-7.15,5.2)),[0.5],0.8,5.6,6.7,'gothic')  # decorative gable vent
    # Large staircase: landing on sandstone base, steps approaching from
    # each side (along v), large concrete rail across the front.
    s.box(-8.8,-7.15,-2.3,2.3,0,1.5,mat='trim')  # stair landing/foundation, within footprint overreach
    for sgn in (-1,1):
        for i in range(5):  # side-approach treads descending outward
            v0=sgn*(2.3+i*0.62); v1=sgn*(2.3+(i+1)*0.62)
            s.box(-8.65,-7.3,min(v0,v1),max(v0,v1),0,1.5*(5-i)/5,mat='trim')
        for i in range(4):  # stepped concrete side rail
            v0=sgn*(2.3+i*0.8); v1=sgn*(2.3+(i+1)*0.8)
            s.box(-8.8,-8.5,min(v0,v1),max(v0,v1),1.5*(4-i)/4,1.5*(4-i)/4+0.75,mat='trim')
    s.box(-8.95,-8.62,-2.3,2.3,1.5,2.35,mat='trim')  # large concrete front rail (lettering not modelled)
    # West elevation (v+): four lancets over three basement windows + door
    W(((-7.15,5.2),(7.15,5.2)),[0.16,0.38,0.62,0.84],1.1,1.9,4.3,'gothic')
    W(((-7.15,5.4),(7.15,5.4)),[0.38,0.62,0.84],0.95,0.35,1.25)  # west basement windows, full height
    W(((-7.15,5.4),(7.15,5.4)),[0.10],1.0,0.05,1.45,'door')  # west basement entrance, south corner
    # East elevation (v-): two lancets each side of chimney, basement
    # entrance and square coal chute toward the south corner
    W(((7.15,-5.2),(-7.15,-5.2)),[0.14,0.34,0.66,0.86],1.1,1.9,4.3,'gothic')
    W(((7.15,-5.4),(-7.15,-5.4)),[0.90],1.0,0.05,1.45,'door')  # east basement entrance
    W(((7.15,-5.4),(-7.15,-5.4)),[0.78],0.95,0.35,1.3)  # square coal chute
    # Rear (north, u+): three lancets, two basement windows, boarded rect
    W(((7.15,5.2),(7.15,-5.2)),[0.25,0.5,0.75],1.1,1.9,4.3,'gothic')
    W(((7.35,5.4),(7.35,-5.4)),[0.30,0.70],0.95,0.35,1.25)  # rear basement pair
    W(((7.15,5.2),(7.15,-5.2)),[0.5],0.9,1.55,2.25)  # rectangular opening above ground level
    # Gable-wall dormers seated into the roof slopes (bodies inward)
    s.dormer(0,5.05,'N',4.55,w=1.7,h=1.55,depth=1.7)  # west dormer
    s.dormer(0,-5.05,'S',4.55,w=1.7,h=1.55,depth=1.7)  # east dormer
    # Diamond window in west dormer (over its plain sash)
    seg=((-0.85,5.08),(0.85,5.08))
    Pwin(seg,0.5,1.15,[(0,4.72),(0.5,5.42),(0,6.12),(-0.5,5.42)],mat='trim',off=0.10)
    Pwin(seg,0.5,0.95,[(0,4.82),(0.5,5.42),(0,6.02),(-0.5,5.42)],mat='accent',off=0.12)
    # Triangular decorative window in rear gable
    seg=((7.15,2.6),(7.15,-2.6))
    Pwin(seg,0.5,1.7,[(-0.5,5.35),(0.5,5.35),(0,6.55)],mat='trim',off=0.10)
    Pwin(seg,0.5,1.45,[(-0.5,5.45),(0.5,5.45),(0,6.42)],mat='accent',off=0.12)
    s.chimney(0,-5.55,0,7.15,w=0.95,mat='roof')  # exterior brick chimney, east elevation
    s.brackets(((-7.55,-5.2),(-7.55,5.2)),4.5,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 7.6 m from full basement + tall sanctuary story and steep front gable in Section 7; walls re-rooted to documented 34x47 ft centred in oversize ML footprint (stair/hillside overreach).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

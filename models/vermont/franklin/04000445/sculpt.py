#!/usr/bin/env python3
"""Wheeler, F.W., House (04000445), Richford, Franklin County, VT.
Evidence: 1904 wood-frame 2.5-story eaves-front Queen Anne duplex, asbestos shingle, standing-seam roof, twin chimneys (Section 7).
Evidence: Identical cross-gable projecting wings with two-story trapezoidal bay windows; shed porch between wings, twin entries.
Evidence: Rear six bays and small porches; photo confirms symmetrical duplex, cross gables, porches and bays.
Match: defensible weak match: nearest footprint 15.7m, plan wings/bays match duplex. Chosen e63d7f87-8357-490f-8b91-927ac2ccfd90 score 24.3 dist 15.7m.
Footprint problem: complex merged plan; bay windows simplified as side projections
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -1.8 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.60 HELD): two-story trapezoidal bay windows on cross-gable wings, shed porch with deck/rails between wings, twin entries, rear six bays and porches."""
import sys
from pathlib import Path
REF="04000445"; NAME='Wheeler, F.W., House'; GERS="e63d7f87-8357-490f-8b91-927ac2ccfd90"
ANG=-1.8; EAVE=7.2; TOTAL=11.2
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.52, 0.54, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.67515945714287, 44.993759835714286)
FOOTPRINTS=[
 {'gersId': 'e63d7f87-8357-490f-8b91-927ac2ccfd90', 'version': 1, 'outline': [[-72.6751821, 44.9938049], [-72.6752532, 44.9938066], [-72.6752549, 44.9937696], [-72.6752664, 44.9937699], [-72.6752687, 44.9937217], [-72.6752313, 44.9937208], [-72.6752318, 44.9937081], [-72.6750487, 44.9937039], [-72.675048, 44.9937192], [-72.6750324, 44.9937188], [-72.6750286, 44.9938014], [-72.6751017, 44.9938031], [-72.6751021, 44.9937939], [-72.6751825, 44.9937958], [-72.6751821, 44.9938049]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000000e96fb2e362b52c0620dbcff347f46403da13259372b52c044c6fe0d357f4640aefd5360372b52c027e19dd7337f46409c059090372b52c0e51f22da337f4640cca0359a372b52c0ab69cd45327f464013af57fd362b52c06fad403e327f4640088e70ff362b52c099a2b7d3317f4640456d76ff332b52c02e347cb0317f4640bcce86fc332b52c022b4d430327f4640636f18bb332b52c0cfb5792d327f4640573728ab332b52c009dc5fe2347f464056bec2dd342b52c0eb94a2f0347f4640803d70df342b52c06ebb75a3347f46403815a930362b52c07af365b3347f46400e96fb2e362b52c0620dbcff347f4640",-72.67515945714287,44.993759835714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-8.5,10.1,-5.9,4.9,0,6.6)
    s.roof_gable(-8.5,10.1,-5.9,4.9,6.6,10.0,axis='u')
    s.walls(-8.5,-4.5,-5.9,4.9,0,7.2)
    s.roof_gable(-8.5,-4.5,-5.9,4.9,7.2,10.4,axis='v')
    s.walls(6.1,10.1,-5.9,4.9,0,7.2)
    s.roof_gable(6.1,10.1,-5.9,4.9,7.2,10.4,axis='v')
    W(((-8.5,-5.9),(10.1,-5.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((10.1,4.9),(-8.5,4.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((-8.5,4.9),(-8.5,-5.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((10.1,-5.9),(10.1,4.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((-8.5,-5.9),(10.1,-5.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2,'rect')
    W(((10.1,4.9),(-8.5,4.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2,'rect')
    W(((-8.5,4.9),(-8.5,-5.9)),[0.167, 0.5, 0.833],1.05,4.2,6.2,'rect')
    W(((10.1,-5.9),(10.1,4.9)),[0.167, 0.5, 0.833],1.05,4.2,6.2,'rect')
    W(((-8.5,-5.9),(-4.5,-5.9)),[0.5],1.05,1.0,3.0,'rect')
    W(((-4.5,4.9),(-8.5,4.9)),[0.5],1.05,1.0,3.0,'rect')
    W(((-8.5,4.9),(-8.5,-5.9)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-4.5,-5.9),(-4.5,4.9)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((-8.5,-5.9),(-4.5,-5.9)),[0.5],1.05,4.2,6.4,'rect')
    W(((-4.5,4.9),(-8.5,4.9)),[0.5],1.05,4.2,6.4,'rect')
    W(((-8.5,4.9),(-8.5,-5.9)),[0.25, 0.75],1.05,4.2,6.4,'rect')
    W(((-4.5,-5.9),(-4.5,4.9)),[0.25, 0.75],1.05,4.2,6.4,'rect')
    W(((6.1,-5.9),(10.1,-5.9)),[0.5],1.05,1.0,3.0,'rect')
    W(((10.1,4.9),(6.1,4.9)),[0.5],1.05,1.0,3.0,'rect')
    W(((6.1,4.9),(6.1,-5.9)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((10.1,-5.9),(10.1,4.9)),[0.25, 0.75],1.05,1.0,3.0,'rect')
    W(((6.1,-5.9),(10.1,-5.9)),[0.5],1.05,4.2,6.4,'rect')
    W(((10.1,4.9),(6.1,4.9)),[0.5],1.05,4.2,6.4,'rect')
    W(((6.1,4.9),(6.1,-5.9)),[0.25, 0.75],1.05,4.2,6.4,'rect')
    W(((10.1,-5.9),(10.1,4.9)),[0.25, 0.75],1.05,4.2,6.4,'rect')
    s.win(((-8.5,-5.9),(10.1,-5.9)),0.44,1.25,0.25,2.85,'door')
    # shed porch between wings: deck, sloped roof, columns, rail
    s.box(-4.5,6.1,-7.3,-5.9,0,0.45,mat='trim')
    s.roof_shed_v(-4.5,6.1,-7.3,-5.9,2.8,3.4)
    for u in (-4.0,-1.0,2.0,5.6): s.column(u,-7.05,0.45,2.85,r=0.12)
    s.rail(((-4.3,-7.15),(5.9,-7.15)),0.45,1.3,n=23)
    s.win(((-8.5,-5.9),(10.1,-5.9)),0.56,1.25,0.25,2.85,'door')  # twin entries
    # two-story trapezoidal bay windows, wing fronts
    for cu in (-6.5,8.1):
        s.prism([(cu-1.55,-5.9),(cu+1.55,-5.9),(cu+1.05,-7.15),(cu-1.05,-7.15)],0,6.5,mat='wall',cap='roof')
        for h0,h1 in ((1.0,3.0),(4.2,6.3)):
            s.win(((cu-1.05,-7.15),(cu+1.05,-7.15)),0.5,1.25,h0,h1)
            s.win(((cu-1.55,-5.9),(cu-1.05,-7.15)),0.5,0.8,h0,h1)
            s.win(((cu+1.05,-7.15),(cu+1.55,-5.9)),0.5,0.8,h0,h1)
    for u in (-2.5,4.5): s.chimney(u,0,9.2,11.2,w=0.75,mat='wall')  # twin chimneys
    s.band(-8.5,10.1,-5.9,4.9,6.25,6.6,mat='trim',off=0.08)
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):  # rear six bays, both floors
        s.win(((10.1,4.9),(-8.5,4.9)),t,1.0,1.0,3.0); s.win(((10.1,4.9),(-8.5,4.9)),t,1.0,4.2,6.2)
    for cu in (-6.5,8.1):  # small rear porches
        s.box(cu-1.5,cu+1.5,4.9,6.2,0,0.4,mat='trim'); s.roof_shed_v(cu-1.5,cu+1.5,4.9,6.2,3.3,2.8)
        for u in (cu-1.25,cu+1.25): s.column(u,6.0,0.4,2.85,r=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.4m; Overture height 10.2m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

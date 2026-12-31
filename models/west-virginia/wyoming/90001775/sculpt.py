#!/usr/bin/env python3
"""Itmann Company Store and Office (WV 10/16, Itmann).
Evidence: 1923-25 Itmann Company Store and Office: rough-faced native sandstone Classical Revival, open courtyard plan of four sections - A (north) and C (south, ~20 ft longer) are 2.5-story parapeted gable-front blocks, B is 1-story flat-roofed rear section, D is 1-story parapeted half-gable loggia linking A/C at front over driveway arch; A 3-bay front/5-bay sides with lunettes in gable ends and three front doors (centre fanlight/pediment), C 3-bay gable end/7-bay sides with 3-section storefront, 1-story corner wing with rounded-arch windows in blind arches, industrial projecting windows, ceramic tile roof. Photos viewed: stone gable block with boarded windows, loggia arches, stepped parapet storefront gable.
MATCH: Top candidate score 90, point-in-footprint, 1406 m2, margin 90. Identity verified vs WV10/16 Itmann address and courtyard complex extent; footprint is the outer boundary including courtyard/loggia as solid - courtyard carved in model between sections, flagged merged-courtyard. No adjacent building merged.
Frame u at 76.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001775"; NAME='Itmann Company Store and Office'; GERS="3b28e9a8-2744-4fc2-84b3-7cc038e26e50"
ANG=76.2; EAVE=8.4; TOTAL=12.4
WALL=[0.6, 0.52, 0.42, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-81.41745905, 37.57396845)
FOOTPRINTS=[
 {'gersId': '3b28e9a8-2744-4fc2-84b3-7cc038e26e50', 'version': 1, 'outline': [[-81.4175748, 37.5741156], [-81.4176871, 37.5737505], [-81.4175519, 37.5737243], [-81.4175354, 37.5737779], [-81.4173222, 37.5737366], [-81.4172312, 37.5740322], [-81.417336, 37.5740524], [-81.4172991, 37.5741724], [-81.4175104, 37.5742132], [-81.4175424, 37.5741094], [-81.4175748, 37.5741156]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008f68a78bb95a54c0cc0fb79e7cc94240829dac62bb5a54c026c808a870c942407eb89a2bb95a54c0d3b540cc6fc9424007fb65e6b85a54c073d5e18d71c9424044392c68b55a54c055c26e3370c94240bcb77deab35a54c0ebec1ae379c9424062dc0da2b55a54c05c188e8c7ac942409dc94807b55a54c00722307b7ec942405a6f8a7db85a54c03c7771d17fc94240602cc203b95a54c0c0a9b46a7cc942408f68a78bb95a54c0cc0fb79e7cc94240",-81.41745905,37.57396845)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
    def Pwin(seg,t,w,outline,mat="accent",off=0.09):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,outline,mat,off)
    # Stage-5 fix (largest first): full stepped parapet gable walls across
    # A/C fronts (not posts); C lengthened c.20 ft (6 m) relative to A;
    # corner wing/blind arches, lunettes, fanlight/pediment/pilasters,
    # industrial projecting sash, seated loggia, loading docks, dormer.
    # A (north): front v=13.8, rear shortened to v=-11.8 (25.6 m long)
    s.walls(9.0,25.3,-11.8,13.8,0,8.4)
    s.roof_gable(9.0,25.3,-11.8,13.45,8.4,12.0,axis='v',over=0.3)  # ceramic tile, behind parapet
    # C (south): 31.6 m long, c.6 m longer than A, within footprint
    s.walls(-28.2,-9.0,-17.8,13.8,0,8.4)
    s.roof_gable(-28.2,-9.0,-17.8,13.45,8.4,12.0,axis='v',over=0.3)
    s.walls(-9.0,9.0,-17.8,-8.3,0,4.6)  # Section B 1-story flat-roof rear
    s.box(-9.0,9.0,-17.8,-8.3,4.6,4.8,mat='roof')
    s.walls(-9.0,9.0,-17.8,-8.3,4.8,5.15,sides='NESW')  # B parapet
    # Stepped parapet gable walls: stone steps following the roof slope,
    # standing proud of the roof across the full front width.
    for cu,half in [(17.15,8.15),(-18.6,9.6)]:
        n=11
        for i in range(n):
            u0=cu-half+2*half*i/n; u1=cu-half+2*half*(i+1)/n; uc=(u0+u1)/2
            h=12.4-3.6*abs(uc-cu)/half  # stepped silhouette, 12.4 apex to 8.8 eaves
            h=8.8+0.45*round((h-8.8)/0.45)  # quantise into visible steps
            s.box(u0,u1,13.55,14.1,8.4,h,mat='wall')
    # Loggia (D) seated on its arches: piers, parapet, half-gable roof
    for u in (-9.0,-3.0,3.0,9.0): s.box(u-0.65,u+0.65,13.25,13.85,0,4.6,mat='wall')  # loggia piers
    s.walls(-9.0,9.0,10.9,13.85,3.4,4.6,sides='N')  # arch band over openings
    s.box(-9.0,9.0,13.6,13.95,4.6,5.05,mat='wall')  # loggia front parapet
    s.walls(-9.0,9.0,8.3,13.85,0,4.6,sides='EW')  # loggia end walls tying A/C
    s.roof_shed_v(-9.0,9.0,8.3,13.85,5.75,5.05,over=0.25)  # half-gable roof seated on parapet/piers
    # C corner wing (southwest): 1-story, extends main roof line, blind arches
    s.walls(-28.7,-23.0,8.6,14.25,0,4.7)
    s.roof_shed_v(-28.7,-23.0,8.6,14.25,5.5,4.7,over=0.25)  # wing roof following main slope
    # openings/features
    for u in (-6.0,0.0,6.0): W(((u-2.2,13.85),(u+2.2,13.85)),[0.5],3.0,0,3.4,'arch')  # loggia arches over driveway
    # A front: three doors, centre fanlight + pediment + smooth pilasters
    W(((9.0,13.8),(25.3,13.8)),[0.5],2.2,0,3.3,'door')
    Pwin(((14.9,14.12),(19.4,14.12)),0.5,2.0,[(-0.5,3.35),(0.5,3.35),(0.35,3.95),(0,4.15),(-0.35,3.95)],mat='accent',off=0.10)  # centre fanlight
    for u in (15.35,18.95): s.box(u-0.28,u+0.28,13.8,14.12,0,4.35,mat='trim')  # smooth stone pilasters
    s.roof_gable(15.0,19.3,13.7,14.35,4.35,5.05,axis='v',over=0.1,mat='trim',gable='trim')  # triangular pediment
    W(((9.0,13.8),(25.3,13.8)),[0.18,0.82],1.7,0,3.2,'door')  # flanking company/post office doors
    W(((9.0,13.8),(25.3,13.8)),[0.18,0.5,0.82],1.25,4.6,7.4)  # A front sash
    # True lunettes (semicircular) in both parapet gable fronts
    for cu in (17.15,-18.6):
        seg=((cu-1.3,14.12),(cu+1.3,14.12))
        semi=[(0.5*math.cos(math.pi*i/8),10.15+1.05*math.sin(math.pi*i/8)) for i in range(9)]
        Pwin(seg,0.5,2.35,semi,mat='trim',off=0.10); Pwin(seg,0.5,2.05,semi,mat='accent',off=0.12)
    # C storefront (shifted clear of corner wing) + front windows
    W(((-23.0,13.8),(-9.0,13.8)),[1/6,0.5,5/6],3.9,0.4,3.8)  # three-section transomed storefront
    W(((-28.2,13.8),(-9.0,13.8)),[0.16,0.5,0.84],1.5,4.8,7.2)  # C front second floor
    # Corner-wing rounded-arch windows in blind arches to the ground:
    # one front, two on the side, blind arch duplicated at rear (no window)
    W(((-28.7,14.25),(-23.0,14.25)),[0.5],2.3,0,4.25,'arch',mat='trim')
    W(((-28.7,14.25),(-23.0,14.25)),[0.5],1.35,0.85,3.65,'arch')
    for t in (0.32,0.72):
        W(((-28.7,14.25),(-28.7,8.6)),[t],2.0,0,4.25,'arch',mat='trim')
        W(((-28.7,14.25),(-28.7,8.6)),[t],1.2,0.85,3.65,'arch')
    W(((-23.0,8.6),(-28.7,8.6)),[0.5],2.0,0,4.25,'arch',mat='trim')  # rear blind arch, no window
    # Side elevations with industrial projecting sash (proud frame boxes)
    def projecting(face_u,vs,h0,h1,sgn):
        for v in vs:
            s.box(min(face_u,face_u+sgn*0.22),max(face_u,face_u+sgn*0.22),v-0.78,v+0.78,h0-0.08,h0+0.08,mat='trim')
            s.box(min(face_u,face_u+sgn*0.22),max(face_u,face_u+sgn*0.22),v-0.78,v+0.78,h1-0.08,h1+0.08,mat='trim')
            s.box(min(face_u,face_u+sgn*0.22),max(face_u,face_u+sgn*0.22),v-0.78,v-0.62,h0,h1,mat='trim')
            s.box(min(face_u,face_u+sgn*0.22),max(face_u,face_u+sgn*0.22),v+0.62,v+0.78,h0,h1,mat='trim')
    a_vs=[10.5,5.4,0.3,-4.8,-9.9]  # A 5-bay side (shortened block)
    W(((25.3,13.8),(25.3,-11.8)),[(13.8-v)/25.6 for v in a_vs],1.35,1.2,3.8)
    W(((25.3,13.8),(25.3,-11.8)),[(13.8-v)/25.6 for v in a_vs],1.35,4.8,7.4)
    projecting(25.3,a_vs,1.2,3.8,1); projecting(25.3,a_vs,4.8,7.4,1)
    c_vs=[11.5,7.0,2.5,-2.0,-6.5,-11.0,-15.5]  # C 7-bay side
    W(((-28.2,-17.8),(-28.2,13.8)),[(v+17.8)/31.6 for v in c_vs],1.35,1.2,3.8)
    W(((-28.2,-17.8),(-28.2,13.8)),[(v+17.8)/31.6 for v in c_vs],1.35,4.8,7.4)
    projecting(-28.2,c_vs,1.2,3.8,-1); projecting(-28.2,c_vs,4.8,7.4,-1)
    # Courtyard elevations, B doors/windows (industrial sash throughout B)
    W(((-9.0,8.3),(-9.0,-8.3)),[0.18,0.42,0.66,0.88],1.4,1.2,3.8); W(((-9.0,8.3),(-9.0,-8.3)),[0.18,0.42,0.66,0.88],1.4,4.8,7.4)
    W(((9.0,-8.3),(9.0,8.3)),[0.15,0.4,0.65,0.88],1.4,1.2,3.8); W(((9.0,-8.3),(9.0,8.3)),[0.15,0.4,0.65,0.88],1.4,4.8,7.4)
    W(((-9.0,-8.3),(9.0,-8.3)),[0.18,0.5,0.82],2.8,0,3.4,'door')  # B courtyard roll-up/doors
    W(((-9.0,-8.3),(9.0,-8.3)),[0.34,0.66],1.5,1.4,3.6)  # B industrial projecting windows
    projecting(-9.0,[5.3,1.3,-2.7,-6.3],1.2,3.8,1)
    W(((25.3,-11.8),(9.0,-11.8)),[0.2,0.5,0.8],1.3,1.2,3.8); W(((25.3,-11.8),(9.0,-11.8)),[0.2,0.5,0.8],1.3,4.8,7.4)  # A rear
    W(((-9.0,-17.8),(-28.2,-17.8)),[0.15,0.38,0.62,0.85],1.3,1.2,3.8); W(((-9.0,-17.8),(-28.2,-17.8)),[0.15,0.38,0.62,0.85],1.3,4.8,7.4)  # C rear
    W(((9.0,-17.8),(-9.0,-17.8)),[0.25,0.5,0.75],2.4,0,3.4,'door')  # B rear doors
    # Parapeted gable-wall dormer + chimney on C courtyard side
    s.dormer(-9.6,-2.0,'E',8.55,w=1.9,h=1.7,depth=1.9)
    s.box(-9.85,-9.45,-3.05,-0.95,10.25,10.75,mat='wall')  # dormer parapet cap
    s.chimney(-14.0,-4.0,9.5,13.0,w=0.9,mat='wall')
    # Loading docks: long slab docks with flat slab roofs on posts,
    # both courtyard sides and at the rear of B
    for u0,u1 in [(-9.0,-7.3),(7.3,9.0)]:
        s.box(u0,u1,-7.5,7.5,0,0.95,mat='trim')  # stone/concrete slab dock
        s.box(u0-0.15,u1+0.15,-7.5,7.5,3.55,3.72,mat='roof')  # flat dock roof
        for v in (-7.0,-3.5,0,3.5,7.0): s.column((u0+u1)/2+(0.65 if u0<0 else -0.65),v,0.95,3.55,r=0.09)
    s.box(-7.5,7.5,-19.4,-17.8,0,0.95,mat='trim'); s.box(-7.5,7.5,-19.55,-17.8,3.55,3.72,mat='roof')  # B rear dock
    for u in (-7.0,-3.5,0,3.5,7.0): s.column(u,-19.1,0.95,3.55,r=0.09)
    # materials/refinement
    s.band(9.0,25.3,-11.8,13.8,8.05,8.4,mat='trim',off=0.09); s.band(-28.2,-9.0,-17.8,13.8,8.05,8.4,mat='trim',off=0.09)
    s.band(9.0,25.3,-11.8,13.8,0.5,0.85,mat='trim',off=0.07); s.band(-28.2,-9.0,-17.8,13.8,0.5,0.85,mat='trim',off=0.07)
    s.box(9.0,25.3,13.8,14.6,0,0.42,mat='trim'); s.box(-28.2,-9.0,13.8,14.6,0,0.42,mat='trim')  # front concrete slab
    s.rail(((-9.0,13.9),(9.0,13.9)),0.9,1.6,n=14)  # loggia arch railings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4 m / total 12.4 m (parapeted gables) from 2.5 stories in Section 7/photos; loggia/B 4.6 m. No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

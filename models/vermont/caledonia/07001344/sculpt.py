#!/usr/bin/env python3
"""Fairbanks Museum (07001344), St. Johnsbury, Caledonia County, VT.
Evidence: 1.5-story U-shaped Richardsonian Romanesque museum (1890-91), reddish-brown Longmeadow sandstone ashlar, grey-green/purple slate roof, parapeted gables (Section 7).
Evidence: Main gable block parallel to Main St; large west ell with tripartite windows both stories, elliptical tympanum carving, zigzag stone course; 3-bay arched entry loggia on south side of ell with Syrian-arch entrance.
Evidence: 1895 south wing completes U-plan. Photos show sandstone massing, loggia arches and parapeted gables.
Match: confident (point-in-footprint + name-sim, score 106.7). Chosen f0a2062a-f745-40ae-b3b8-203496468d21 score 106.7 dist 0.0m.
Footprint problem: complex U-plan footprint modelled as main block + west ell + south wing; curved loggia wall simplified to straight arcade
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -23.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="07001344"; NAME='Fairbanks Museum'; GERS="f0a2062a-f745-40ae-b3b8-203496468d21"
ANG=-23.1; EAVE=9.0; TOTAL=16.2
WALL=[0.56, 0.34, 0.26]; ROOF=[0.38, 0.42, 0.4]; ACCENT=[0.44, 0.29, 0.22]; TEXTURE="ashlar"
ANCHOR=(-72.01985739599999, 44.420081756)
FOOTPRINTS=[
 {'gersId': 'f0a2062a-f745-40ae-b3b8-203496468d21', 'version': 1, 'outline': [[-72.0196196, 44.4202003], [-72.0199197, 44.4202924], [-72.0199812, 44.4201901], [-72.0198843, 44.4201603], [-72.0198966, 44.420153], [-72.0199014, 44.4201447], [-72.0199014, 44.4201365], [-72.0198961, 44.4201255], [-72.0198867, 44.4201188], [-72.0198726, 44.420114], [-72.0198545, 44.4201121], [-72.0198367, 44.4201181], [-72.0198255, 44.4201147], [-72.0199028, 44.4199828], [-72.0199108, 44.4199852], [-72.0199199, 44.4199845], [-72.0199278, 44.4199822], [-72.0199313, 44.4199764], [-72.0200282, 44.4200062], [-72.0200692, 44.4199382], [-72.019824, 44.4198628], [-72.0197162, 44.4200417], [-72.0196691, 44.4200272], [-72.0196066, 44.420131], [-72.0196527, 44.4201452], [-72.0196196, 44.4202003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a00000014179172410152c07b22991fc9354640f402475d460152c0f1603024cc3546403b223a5f470152c02ecd08cac83546400c8dccc8450152c0edc90dd0c73546404d9363fc450152c07c28d192c735464041898510460152c03b0b314dc735464041898510460152c08ead6708c735464059b44afa450152c09a5b21acc63546400688ddd2450152c0a637ed73c635464089c5b997450152c0be4ba94bc63546406b0bcf4b450152c0b213b93bc6354640ad702601450152c095fa0d6ec63546401e882cd2440152c0d0888851c635464053c66416460152c0f67013ffc135464095b5f237460152c0ea663513c235464089c21d5e460152c0d829560dc23546400052407f460152c079f30afac1354640ac6aee8d460152c0c18b63c9c1354640dbff5b24480152c0028f5ec3c23546400a6a53d0480152c0a9abf188c035464042ebe1cb440152c04b677110be354640e48cbc07430152c0663a2aedc3354640794f2f42420152c019b78773c33546404a720a3c410152c0948444dac6354640ccf165fd410152c023c96251c735464014179172410152c07b22991fc9354640",-72.01985739599999,44.420081756)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: parapeted gables, tripartite ell front, real loggia arcade, tower at inside corner
    s.walls(1.0,12.2,-21.2,19.5,0,9.0); s.roof_gable(1.0,12.2,-21.2,19.5,9.0,13.0,axis='v')
    s.walls(-13.8,1.0,7.2,19.5,0,9.0); s.roof_gable(-13.8,1.0,7.2,19.5,9.0,13.0,axis='u')
    s.walls(-9.3,1.0,-21.2,-11.5,0,8.4); s.roof_gable(-9.3,1.0,-21.2,-11.5,8.4,12.2,axis='u')
    for v in (-21.2,19.5):  # parapeted gable ends, main block
        s.box(0.8,12.4,v-0.35,v+0.35,8.6,11.2,mat='wall'); s.box(3.4,9.8,v-0.35,v+0.35,11.2,13.55,mat='wall')
        s.box(0.65,12.55,v-0.5,v+0.5,11.05,11.35,mat='accent'); s.box(3.25,9.95,v-0.5,v+0.5,13.4,13.7,mat='accent')
    s.box(-14.15,-13.45,6.9,19.8,8.6,11.0,mat='wall'); s.box(-14.15,-13.45,9.6,17.1,11.0,13.55,mat='wall')
    s.box(-14.3,-13.3,9.45,17.25,13.4,13.7,mat='accent')
    # main block: tall arched groups + smaller upper row (not 7 small uniform)
    for seg in [((1.0,19.5),(1.0,-21.2)),((12.2,-21.2),(12.2,19.5))]:
        W(seg,[0.14,0.32,0.5,0.68,0.86],1.45,1.2,5.4,'arch',mat='roof')
        W(seg,[0.14,0.32,0.5,0.68,0.86],1.05,6.3,8.5,'arch',mat='roof')
        for t in (0.23,0.41,0.59,0.77): P(seg,t,0.55,0.6,8.9,mat='accent',off=0.08)  # colonnette piers
    for seg in [((1.0,-21.2),(12.2,-21.2)),((12.2,19.5),(1.0,19.5))]:
        W(seg,[0.3,0.7],1.3,1.4,5.2,'arch',mat='roof'); s.win(seg,0.5,1.0,6.4,8.6,'arch',mat='roof')
    # west ell front: centred tripartite windows both stories, elliptical tympanum, zigzag course
    ell=((-13.8,7.2),(-13.8,19.5))
    for h0,h1 in [(1.2,4.8),(5.6,8.6)]:
        W(ell,[0.38,0.5,0.62],1.05,h0,h1,'arch' if h0<2 else 'rect',mat='roof')
        P(ell,0.5,4.6,h1+0.08,h1+0.38,mat='accent',off=0.1)
    s.win(ell,0.5,3.9,9.3,11.3,'disc',mat='accent')   # elliptical tympanum panel
    s.win(ell,0.5,2.6,9.55,11.05,'disc',mat='roof')
    P(ell,0.5,11.6,5.05,5.45,mat='accent',off=0.09)   # zigzag stone course
    for seg in [((-13.8,7.2),(1.0,7.2)),((1.0,19.5),(-13.8,19.5))]:
        W(seg,[0.2,0.5,0.8],1.25,1.4,5.0,'arch',mat='roof'); W(seg,[0.2,0.5,0.8],1.0,6.2,8.5,mat='roof')
    # south wing
    for seg in [((-9.3,-21.2),(1.0,-21.2)),((1.0,-11.5),(-9.3,-11.5))]:
        W(seg,[0.25,0.55,0.85],1.25,1.3,4.8,'arch',mat='roof'); W(seg,[0.25,0.55,0.85],1.0,5.9,8.0,mat='roof')
    W(((-9.3,-11.5),(-9.3,-21.2)),[0.5],1.3,1.4,5.0,'arch',mat='roof')
    # three-bay loggia arcade on south side of ell
    s.box(-10.2,1.2,4.9,7.3,0,0.45,mat='accent')                    # stone slab floor
    for u in (-10.0,-6.3,-2.6,1.0): s.box(u-0.42,u+0.42,5.05,6.0,0.45,5.1,mat='wall')  # piers
    for u in (-8.15,-4.45,-0.8):
        s.win(((u-1.45,5.35),(u+1.45,5.35)),0.5,2.35,0.7,4.95,'arch',mat='roof')       # recessed arch
        s.rail(((u-1.35,5.15),(u+1.35,5.15)),0.5,1.45,n=9)                            # balustrade
    s.box(-10.35,1.35,4.95,6.1,5.1,5.65,mat='accent')               # entablature
    QUAD([(-10.5,4.8,5.65),(1.5,4.8,5.65),(1.5,7.6,8.6),(-10.5,7.6,8.6)],mat='roof')  # slate loggia roof
    s.win(((-10.2,4.9),(-10.2,7.3)),0.5,1.7,0.45,4.6,'arch',mat='roof')  # Syrian-arch entrance, west end
    s.steps(((-10.2,4.9),(-10.2,7.3)),0.5,w=2.4,top=0.45,n=4)
    # tower at loggia/main-block inside corner: octagonal -> cylindrical -> stepped cone
    s.cyl(1.6,5.4,2.15,0,9.2,mat='wall',seg=8)
    for h0,h1 in [(5.6,7.0),(7.6,9.0)]:
        for a in (200,245,290,335):
            import math as _m; dx,dy=_m.cos(_m.radians(a)),_m.sin(_m.radians(a))
            cx,cy=1.6+2.02*dx,5.4+2.02*dy
            s.win(((cx-0.5*dy,cy+0.5*dx),(cx+0.5*dy,cy-0.5*dx)),0.5,0.72,h0,h1,'arch',mat='roof')
    for a in (225,270,315):  # shallow gablets at octagon head
        import math as _m; dx,dy=_m.cos(_m.radians(a)),_m.sin(_m.radians(a))
        s.pyramid(1.6+1.85*dx,5.4+1.85*dy,0.75,0.75,9.2,10.15,mat='roof')
    s.cyl(1.6,5.4,1.5,9.2,12.7,mat='wall',seg=16)
    s.cyl(1.6,5.4,1.72,12.45,12.85,mat='accent',seg=16)
    s.cone(1.6,5.4,1.85,12.85,15.9,mat='accent',seg=16)
    s.column(1.6,5.4,15.85,16.7,r=0.09,mat='accent')
    s.cyl(-9.3,-16.5,1.35,0,8.6,mat='wall',seg=12)   # smaller south stair tower
    s.cyl(-9.3,-16.5,1.15,8.6,10.6,mat='wall',seg=8); s.cone(-9.3,-16.5,1.45,10.6,12.6,mat='accent',seg=8)
    s.chimney(6.0,-14.0,11.2,13.9,w=1.05,mat='accent')
    for a,b,c,d in [(1.0,12.2,-21.2,19.5),(-13.8,1.0,7.2,19.5),(-9.3,1.0,-21.2,-11.5)]:
        s.band(a,b,c,d,8.55,9.05,mat='accent',off=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m/ridge 13.0m from 1.5 tall stories + photos; Overture height 12.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

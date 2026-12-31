#!/usr/bin/env python3
"""Toll House (06000704), Burke, Caledonia County, VT.
Evidence: 2-story 2x3-bay Adirondack Rustic Toll House (1940-41) with flanking offset 1.5-story wings: NE toll-office wing by road, 1-story garage wing at SW end; central block offset NW (Section 7).
Evidence: Rusticated random-ashlar first story, dovetailed squared-log upper stories, wood-shingle roof with wide overhangs, moulded rafter tails and shaped purlins; slab-sawn clapboard garage gable.
Evidence: Segmental-arch stone principal entrance in NE gable, 8/8 iron casements with granite lintels, diagonal-board shutters, two gable dormers SE slope, wide ashlar chimney at NE end of centre block. Photos PDF is a single sheet; Text figures/plans used.
Match: reassigned-confident: named footprint 'Toll House' 07f3227b with offset-wing plan matching Section 7; NRHP point 224.3m north (point error). Chosen 07f3227b-c471-4193-aca8-7b888ed8ddfd score 25.0 dist 224.3m.
Footprint problem: none for chosen footprint; NRHP locator point erroneous
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 32.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="06000704"; NAME='Toll House'; GERS="07f3227b-c471-4193-aca8-7b888ed8ddfd"
ANG=32.1; EAVE=6.0; TOTAL=8.8
WALL=[0.42, 0.32, 0.24]; ROOF=[0.3, 0.24, 0.2]; ACCENT=[0.55, 0.52, 0.48]; TEXTURE="clapboard"
ANCHOR=(-71.90327873333332, 44.592044725)
FOOTPRINTS=[
 {'gersId': '07f3227b-c471-4193-aca8-7b888ed8ddfd', 'version': 1, 'outline': [[-71.9033612, 44.5920487], [-71.9034553, 44.5920063], [-71.9033918, 44.5919349], [-71.9032975, 44.5919774], [-71.9033159, 44.5919982], [-71.9032106, 44.5920457], [-71.9031921, 44.5920249], [-71.9030979, 44.5920673], [-71.9031613, 44.5921387], [-71.9032347, 44.5921057], [-71.90325, 44.5921229], [-71.9033765, 44.592066], [-71.9033612, 44.5920487]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006c9e7eabd0f951c0d5117640c84b464077b92d36d2f951c053c3c8dcc64b46405f1ed72bd1f951c0366ed685c44b4640bf4351a0cff951c04d7c5aeac54b46403c1d7eedcff951c03b25d698c64b4640a219d533cef951c0649e4b27c84b46405be03ce6cdf951c076f5cf78c74b46408665225bccf951c0f8437ddcc84b4640d2a00d65cdf951c015996f33cb4b46403147ea98cef951c039a39c1eca4b46402b8716d9cef951c0395be5aeca4b464065deaaebd0f951c06a8995d1c84b46406c9e7eabd0f951c0d5117640c84b4640",-71.90327873333332,44.592044725)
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
    # stage-5 (Section 7/plans only): ashlar first story, log upper, cantilever, arch entrance, NW garage
    blocks=[(6.5,13.5,-5.5,3.9,4.6,7.2),(-5.3,6.5,-2.8,6.1,6.0,8.8),(-14.0,-5.2,-5.5,3.8,3.4,5.8)]
    for u0,u1,v0,v1,eave,ridge in blocks:
        s.box(u0-0.06,u1+0.06,v0-0.06,v1+0.06,0,2.9,mat='accent')   # rusticated ashlar first story
        s.walls(u0,u1,v0,v1,2.9,eave)                               # squared-log upper story
        s.roof_gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.65)     # wide overhangs
        s.brackets(((u0,v0-0.55),(u1,v0-0.55)),eave-0.05,n=10)      # rafter tails
        s.brackets(((u1,v1+0.55),(u0,v1+0.55)),eave-0.05,n=10)
    # cantilevered log second story, centre block
    s.walls(-5.58,6.78,-3.08,6.38,2.9,6.0)
    s.box(-5.62,6.82,-3.12,6.42,2.72,2.95,mat='roof')
    # NE toll-office wing fenestration + segmental-arch principal entrance in NE gable
    W(((6.5,-5.5),(13.5,-5.5)),[0.25,0.75],0.95,1.0,2.7,mat='roof'); SH(((6.5,-5.5),(13.5,-5.5)),[0.25,0.75],0.95,1.0,2.7,mat='roof')
    W(((6.5,-5.5),(13.5,-5.5)),[0.25,0.75],0.9,3.5,4.45,mat='roof')
    W(((13.5,3.9),(6.5,3.9)),[0.3,0.7],0.95,1.0,2.7,mat='roof'); W(((13.5,3.9),(6.5,3.9)),[0.5],0.9,3.5,4.45,mat='roof')
    gable=((13.5,-5.5),(13.5,3.9))
    s.win(gable,0.5,1.95,0.15,3.15,'arch',mat='accent')   # stone arch surround
    s.win(gable,0.5,1.35,0.2,2.95,'arch',mat='roof')      # segmental-arch entrance
    for t in (0.32,0.68): s.win(gable,t,0.4,0.5,2.6,mat='roof')  # sidelights
    s.win(gable,0.5,0.95,3.6,4.9,mat='roof')
    s.steps(gable,0.5,w=2.2,top=0.4,n=3)
    # centre block: 3 casements SE, 2 NW, shutters, granite lintels
    for seg,low,ts in [(((-5.3,-3.08),(6.5,-3.08)),((-5.3,-2.86),(6.5,-2.86)),[0.2,0.5,0.8]),
                       (((6.5,6.38),(-5.3,6.38)),((6.5,6.16),(-5.3,6.16)),[0.3,0.7])]:
        W(low,ts,0.95,1.0,2.7,mat='roof'); SH(low,ts,0.95,1.0,2.7,mat='roof')
        W(seg,ts,0.9,4.0,5.55,mat='roof'); SH(seg,ts,0.9,4.0,5.55,mat='roof')
        for t in ts: P(low,t,1.35,2.72,2.92,mat='accent',off=0.12)
    W(((-5.3,6.38),(-5.3,-3.08)),[0.5],0.9,4.0,5.55,mat='roof')
    for u in (8.5,11.5): s.dormer(u,-5.0,'S',5.0,w=1.1,h=1.2,depth=1.3)  # two SE gable dormers
    # garage wing: doors on documented northwest face, windows SE
    nw=((-5.2,3.8),(-14.0,3.8))
    for t in (0.3,0.7): s.win(nw,t,2.3,0.15,2.7,'door')
    W(((-14.0,-5.5),(-5.2,-5.5)),[0.3,0.7],0.9,1.1,2.6,mat='roof')
    s.win(((-14.0,3.8),(-14.0,-5.5)),0.5,0.85,1.1,2.6,mat='roof')
    s.chimney(5.6,1.6,7.2,9.7,w=1.25,mat='accent')  # wide ashlar chimney, NE end of centre block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 8.8m centre block from 2 stories; Overture height 7.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Dickerman, Jerry E., House (01000732), Newport, Orleans County, VT.
Evidence: c.1875 2.5-story wood-frame clapboard Second Empire, 3x2-bay main block, mansard roof with flared eaves, denticulated cornice, two gable dormers per slope with segmental-arch 2/1 sash.
Evidence: 2.5-story gambrel-roof central pavilion with bargeboard, round-arch window, paired 1/1 below, one-bay mansard front porch, double door with round-arch windows.
Evidence: Two-story trapezoidal bay windows flank pavilion, each floor mansard-capped; contemporaneous 2-story hipped-roof rear wing 4x3 bays with north/south porches. Photos 2-3 front, 5-7 wing/sides.
Match: Chosen 63893fe7 score52 name Jerry E. Dickerman House dist4.3m; rejected nearer 9ba52f5d (3.5m, unnamed rectangle) as neighbouring tenement and 609de45c as Goodrich-side block.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 116 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="01000732"; NAME='Dickerman, Jerry E., House'; GERS="63893fe7-483d-4a44-b200-65d4a695322d"
ANG=116; EAVE=7.2; TOTAL=10.6
WALL=[0.62, 0.66, 0.62]; ROOF=[0.32, 0.3, 0.3]; ACCENT=[0.14, 0.17, 0.21]; TEXTURE="clapboard"
ANCHOR=(-72.21000537, 44.93605754)
FOOTPRINTS=[
 {'gersId': '63893fe7-483d-4a44-b200-65d4a695322d', 'version': 2, 'outline': [[-72.2100733, 44.9361164], [-72.2101762, 44.9360806], [-72.2100997, 44.9359703], [-72.2099909, 44.9360081], [-72.2099932, 44.9360114], [-72.2099265, 44.9360345], [-72.2099338, 44.9360449], [-72.2098725, 44.9360662], [-72.2099269, 44.9361447], [-72.2100607, 44.9360983], [-72.2100733, 44.9361164]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d25048d7710d52c0e89f85a9d27746407259e086730d52c0c4b5357dd177464090190346720d52c07f43f2dfcd77464049fdab7d700d52c04325091dcf77464079985187700d52c072d7b738cf77464014048f6f6f0d52c0bfb67efacf774640cd542d8e6f0d52c0368bbc51d07746401bf5108d6e0d52c00cf26904d17746403e833c716f0d52c07069eb96d3774640312b6fa2710d52c0ac2bb011d2774640d25048d7710d52c0e89f85a9d2774640",-72.21000537,44.93605754)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-5.4,8.2,1.4,11,0,7.2)
    # flared mansard: steep lower slope + shallow upper hip, denticulated eave
    s.box(-5.75,8.55,1.05,11.35,7.0,7.32,mat="trim")  # flared eave
    s.roof_hip(-5.4,8.2,1.4,11,7.25,9.35,inset=1.15,over=0.18)
    s.roof_hip(-4.25,7.05,2.55,9.85,9.35,10.6,inset=1.7,over=0.05)
    s.walls(-3.7,6,-9.8,1.4,0,6.2); s.roof_hip(-3.7,6,-9.8,1.4,6.2,8.6,inset=3.4)
    # deep central pavilion (2.7 m), gambrel in two pitches
    s.walls(6.6,9.3,4.2,8.6,0,8.2)
    s.roof_gable(6.6,9.3,3.95,8.85,8.2,9.35,axis="u",over=0.15)
    s.roof_gable(6.6,9.3,4.65,8.15,9.3,10.45,axis="u",over=0.12)
    # identity / openings
    for v0,v1 in ((1.8,3.9),(8.9,10.8)):  # trapezoidal 3-window bays
        s.prism([(8.2,v0),(9.2,v0+0.5),(9.2,v1-0.5),(8.2,v1)],0,6.55,mat="wall")
        s.band(8.2,9.2,v0,v1,3.25,3.6,mat="trim",off=0.07)  # floor band
        s.roof_hip(8.1,9.3,v0-0.1,v1+0.1,6.55,7.45,inset=0.62,over=0.12)  # mansard cap
        for h0 in (1.0,4.2):
            W(((9.2,v0+0.5),(9.2,v1-0.5)),(0.5,),0.95,h0,h0+2.15)
            W(((8.2,v0),(9.2,v0+0.5)),(0.55,),0.6,h0,h0+2.15)
            W(((9.2,v1-0.5),(8.2,v1)),(0.45,),0.6,h0,h0+2.15)
    W(((9.3,4.2),(9.3,8.6)),(0.38,0.62),0.85,4.4,6.7,"arch")  # paired 1/1
    W(((9.3,4.2),(9.3,8.6)),(0.5,),1.1,7.15,8.75,"arch")  # gambrel arch
    s.box(9.3,10.6,4.6,8.2,0,0.45,mat="trim"); s.box(9.3,10.7,4.5,8.3,3.5,3.85,mat="roof")
    for v in (4.8,8.0): s.column(10.4,v,0.45,3.5,r=0.12)
    s.box(10.45,10.65,4.6,8.2,0.45,1.35,mat="wall")  # closed porch railing
    s.win(((9.3,4.2),(9.3,8.6)),0.5,1.7,0.45,3.1,"door")
    for h0 in (1.1,4.3):
        W(((-5.4,1.4),(-5.4,11)),(0.22,0.5,0.78),1.1,h0,h0+2.1)
        # main-block sides: paired sash (two pairs per floor)
        W(((-5.4,11),(8.2,11)),(0.2,0.32,0.62,0.74),0.85,h0,h0+2.1)
        W(((-5.4,1.4),(8.2,1.4)),(0.2,0.32,0.62,0.74),0.85,h0,h0+2.1)
        # rear wing 4x3 bays: four south, three north/rear per floor
        W(((6,-9.8),(6,1.4)),(0.16,0.4,0.64,0.88),1.0,h0,h0+1.9)
        W(((-3.7,-9.8),(-3.7,1.4)),(0.22,0.5,0.78),1.0,h0,h0+1.9)
        W(((-3.7,-9.8),(6,-9.8)),(0.22,0.5,0.78),1.0,h0,h0+1.9)
    s.box(-3.7,6,-11.0,-9.8,0,0.4,mat="trim"); s.box(-3.7,6,-11.1,-9.7,3.1,3.4,mat="roof")
    for u in (-3,1,5.5): s.column(u,-10.8,0.4,3.1,r=0.11)
    # materials / refinement
    # segmental-arch gable dormers, two per mansard slope
    for u,v,face in ((8.35,2.85,"E"),(8.35,9.85,"E"),(-1,10.75,"N"),(3.5,10.75,"N"),
                     (-1,1.65,"S"),(3.5,1.65,"S")):
        s.dormer(u,v,face,7.45,w=1.05,h=1.55,depth=1.15)
    for v in (2.85,9.85):  # arch sash overlay on front dormers
        W(((8.35,v-0.52),(8.35,v+0.52)),(0.5,),0.62,7.7,8.85,"arch")
    s.band(-5.4,8.2,1.4,11,6.85,7.2,mat="trim",off=0.11); s.band(-3.7,6,-9.8,1.4,5.9,6.2,mat="trim",off=0.1)
    s.chimney(1,6,9.2,11.2,w=0.75,mat="accent")
    s.steps(((9.3,4.2),(9.3,8.6)),0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.6m from 2.5-story mansard main block in photos; Overture height 5.80m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

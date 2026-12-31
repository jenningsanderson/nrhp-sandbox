#!/usr/bin/env python3
"""Bank of Vernal (3 W. Main St., Vernal).
Evidence: Bank of Vernal (1916, Parcel Post Bank): two-story two-part commercial block, red pressed brick, concrete foundation/accents, flat built-up roof, decorative parapet overhang and metal cornice with entablature bands, dentils, circular elements over pilasters and geometric grille panels; bays ~16 ft, angled corner entrance bay ~12 ft at Main/Vernal Ave, three 1/1 windows per upper bay, storefronts ground floor; 1975 two-story concrete-block annex south with glass ATM/entry enclosures. Photos PDF not digitized; text Section 7 used.
MATCH: Point-in-footprint, score 90, 817 m2, 31.1x30.0 m vs nomination ~120x100 ft (36.6x30.5 m) incl. annex; convergent.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="08001155"; NAME='Bank of Vernal'; GERS="178ac209-712f-4919-9a4c-00062d9f33aa"
ANG=0; EAVE=8.2; TOTAL=9.0
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.75, 0.73, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-109.52892945714287, 40.45544642857143)
FOOTPRINTS=[
 {'gersId': '178ac209-712f-4919-9a4c-00062d9f33aa', 'version': 3, 'outline': [[-109.5290478, 40.4553927], [-109.5290945, 40.4553921], [-109.5290928, 40.4553116], [-109.5287294, 40.4553212], [-109.5287274, 40.4555488], [-109.5287624, 40.4555757], [-109.5290519, 40.4555829], [-109.5290478, 40.4553927]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000054c14debdb615bc027abd84e4a3a4440957f2dafdc615bc0aa2dd0494a3a444024230ca8dc615bc0a6be87a6473a4440c25bd6b3d6615bc076960ff7473a4440f1df72abd6615bc0b4dd4e6c4f3a4440b0d63f3ed7615bc0182df64d503a4440bf1880fcdb615bc0f50e5c8a503a444054c14debdb615bc027abd84e4a3a4440",-109.52892945714287,40.45544642857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(-13.6799,16.8152,-10.404,14.7856,0,8.2)  # 1916 bank block
    s.box(-13.6799,16.8152,-10.404,14.7856,8.2,8.45,mat='roof')  # flat built-up roof
    s.walls(-12.9,16.0,-14.604,-10.9,0,6.6,mat='accent')  # 1975 south annex, lower/set back from 1916 block
    s.box(-12.9,16.0,-14.604,-10.9,6.6,6.85,mat='roof'); s.box(-13.6799,16.8152,-10.9,-10.35,6.85,7.15,mat='trim')  # annex roof + separation band
    for t in (0.08,0.25,0.42,0.58,0.75,0.92): W((-13.6799,14.7856),(16.8152,14.7856),[t-0.032,t,t+0.032],0.82,4.65,7.45)  # three 1/1 per north bay
    for t in (0.15,0.38,0.62,0.85): W((16.8152,-10.404),(16.8152,14.7856),[t-0.04,t,t+0.04],0.82,4.65,7.45)  # three 1/1 per east bay
    for t in (0.12,0.32,0.52,0.72): W((-13.6799,14.7856),(16.8152,14.7856),[t],3.2,0.4,3.6)  # north storefronts
    for t in (0.25,0.55): W((16.8152,-10.404),(16.8152,14.7856),[t],3.0,0.4,3.6)  # east storefronts
    W((13.7152,14.7856),(16.8152,11.6856),[0.5],2.2,0.2,3.8,'door')  # angled corner entrance
    W((-12.9,-14.604),(16.0,-14.604),[0.2,0.45,0.7],2.4,3.9,6.1); W((-12.9,-14.604),(16.0,-14.604),[0.85],2.6,0.3,3.4,'door')  # annex south bays
    s.band(-13.6799,16.8152,-10.404,14.7856,7.62,8.72,mat='trim',off=0.3)  # decorative parapet/entablature, raised
    s.band(-13.6799,16.8152,-10.404,14.7856,4.05,4.45,mat='trim',off=0.12)  # stringcourse
    for u in (-11,-6,-1,4,9,14): s.box(u-0.45,u+0.45,14.5356,15.0356,0,7.7)  # north pilasters
    for v in (-6,-1,4,9): s.box(16.5652,17.0652,v-0.45,v+0.45,0,7.7)  # east pilasters
    s.brackets(((-13.6799,15.1),(16.8152,15.1)),7.62,n=24); s.brackets(((17.1,-10.404),(17.1,14.7856)),7.62,n=20)  # dentils north+east
    s.column(14.1152,-9.404,8.45,12.5,0.06,mat='trim')  # roof flagpole
    s.prism([(13.2,14.7856),(16.8152,14.7856),(16.8152,11.2),(14.9,12.9)],0,8.2,mat='wall')  # angled corner entrance bay massing
    for u in (-11,-6,-1,4,9,14): s.win(((u-0.7,15.12),(u+0.7,15.12)),0.5,0.72,7.82,8.52,'disc')  # circular grille panels over pilasters
    for u in (-9.5,-3.5,2.5,8.5): s.column(u,14.95,0.4,3.6,0.1,mat='trim')  # storefront mullions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 8.2-9.0 m, two tall commercial stories; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

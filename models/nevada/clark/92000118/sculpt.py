#!/usr/bin/env python3
"""Overton Gymnasium (N. West Thomas St. W of jct. with S. Anderson St., Overton).
Evidence: Overton Gymnasium (1930s PWA, N West Thomas St). NPS Text + Photos 1-2 viewed: symmetrical one/two-story cast concrete + tinted brick-sized concrete block, 60x130 ft, low-pitched hip roofs asphalt shingles, central entry frontispiece + inset end walls three-part north facade, sidewall pilasters five bays, tall round-arched steel windows sidewalls (covered), three steel sash windows central bay above entry separated by column pairs, terra-cotta frontispiece with four fluted Tuscan columns, round-arch door fanlight/keystone, porthole windows, tablets, entablature/cornice. Modelled ONLY gymnasium block at documented dimensions inside merged school-complex footprint.
MATCH: ACCEPT top with merged-complex flag: score 39.6, 0.4 m, margin 25.7, but 4438.2 m2 outline is whole school complex vs documented gym 60x130 ft=725 m2; no separate gym footprint in candidates (next 2362 m2 block west is other school building). Gym placed at NRHP-point side of merged outline; footprint fit low, anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000118"; NAME='Overton Gymnasium'; GERS="d37297aa-f93d-4283-b712-491dce1c2b96"
ANG=0; EAVE=6.4; TOTAL=8.4
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-114.44775792857142, 36.54195573214285)
FOOTPRINTS=[
 {'gersId': 'd37297aa-f93d-4283-b712-491dce1c2b96', 'version': 2, 'outline': [[-114.4477978, 36.5423205], [-114.4477974, 36.5423733], [-114.448003, 36.5423742], [-114.4480053, 36.5420371], [-114.4477997, 36.5420362], [-114.4477989, 36.5421459], [-114.4476458, 36.5421453], [-114.4476466, 36.5420285], [-114.4477512, 36.5420289], [-114.4477514, 36.5419929], [-114.4481039, 36.5419945], [-114.4481045, 36.5419067], [-114.4481874, 36.5419071], [-114.4481888, 36.5417023], [-114.4478434, 36.5417008], [-114.447843, 36.5417675], [-114.447585, 36.5417664], [-114.4475859, 36.5416281], [-114.4479324, 36.5416296], [-114.4479333, 36.5414951], [-114.4474366, 36.5414929], [-114.4474347, 36.5417688], [-114.4473819, 36.5417686], [-114.4473809, 36.5419108], [-114.4474337, 36.541911], [-114.447431, 36.5423031], [-114.4477093, 36.5423043], [-114.4477092, 36.5423201], [-114.4477978, 36.5423205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000218e1ab8a89c5cc0a6b915c26a454240f70e6db6a89c5cc09fdc007d6c454240a260c614ac9c5cc0da988d846c454240d2fb6b1eac9c5cc0fedbc0786145424027aa12c0a89c5cc0c21f347161454240d3abb7bca89c5cc08b146f096545424046cc913aa69c5cc00e9766046545424099caec3da69c5cc0fe7f9c3061454240aa2fa6f4a79c5cc0517ef733614542403fef7cf5a79c5cc00415fa056045424072edfabbad9c5cc0520e661360454240302c7fbead9c5cc0dcfde0325d454240ac5e341aaf9c5cc030fc3b365d454240be9b1320af9c5cc080553f8056454240af2e5d77a99c5cc0c81baa735645424086afaf75a99c5cc091442fa358454240884b8e3ba59c5cc02c09f59958454240a6a9543fa59c5cc01c0cd011544542406734a8ecaa9c5cc0d545651e5445424085926ef0aa9c5cc0ddb820b64f45424024021fcda29c5cc01342aca34f4542401ee626c5a29c5cc020ff16ae58454240a154b1e7a19c5cc0f67f69ac58454240b9967fe3a19c5cc0b2ac45555d4542403628f5c0a29c5cc0dc2bf3565d454240dc0da2b5a29c5cc07c821f306a4542405d67e844a79c5cc0767d303a6a45424093077d44a79c5cc052bbbabe6a454240218e1ab8a89c5cc0a6b915c26a454240",-114.44775792857142,36.54195573214285)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-33.2,7.2,-5.4,13.4,0,0.5,mat='trim')
    s.walls(-33.0,7.0,-5.2,12.8,0.5,6.4)  # 130x60 ft gym block (40x18 m)
    s.roof_hip(-33.0,7.0,-5.2,12.8,6.4,8.4,7.5,over=0.5)
    s.walls(-17.5,-8.5,12.8,14.6,0.5,7.6,sides='NESW')  # central frontispiece, N
    s.box(-17.9,-8.1,12.6,14.9,7.6,8.0,mat='trim')  # entablature/cornice
    W((-17.5,14.6),(-8.5,14.6),[0.5],2.6,0.5,3.8,'arch')  # round-arch entry + fanlight
    W((-17.5,14.6),(-8.5,14.6),[0.28,0.5,0.72],1.25,4.7,6.9)
    W((-17.5,14.6),(-8.5,14.6),[0.08,0.92],0.65,4.4,5.05,'disc')  # portholes
    W((-33.0,12.8),(-17.5,12.8),[0.25,0.6],1.5,1.6,4.9,'arch')
    W((-8.5,12.8),(7.0,12.8),[0.4,0.75],1.5,1.6,4.9,'arch')
    W((7.0,-5.2),(7.0,12.8),[0.2,0.4,0.6,0.8],1.6,1.6,5.1,'arch')  # tall arched side windows
    W((-33.0,12.8),(-33.0,-5.2),[0.2,0.4,0.6,0.8],1.6,1.6,5.1,'arch')
    W((-33.0,-5.2),(7.0,-5.2),[0.15,0.35,0.55,0.75,0.9],1.6,1.6,5.1,'arch')
    for u in (-16.6,-14.2,-11.8,-9.4): s.column(u,14.85,0.5,7.6,0.30)  # four Tuscan columns approx
    for i in range(6):
        v=-3.6+i*3.1; s.box(6.85,7.25,v-0.35,v+0.35,0.5,6.4,mat='accent')  # side pilasters
        s.box(-33.25,-32.85,v-0.35,v+0.35,0.5,6.4,mat='accent')
    s.band(-33.0,7.0,-5.2,12.8,5.95,6.4,mat='trim',off=0.08)
    s.steps(((-17.5,14.6),(-8.5,14.6)),0.5,w=3.4,top=0.5,n=3)

    # Stage-5 fix: terra-cotta frontispiece (Tuscan columns, fanlight, tablets,
    # portholes) and five-bay pilaster sidewalls. Merged-campus footprint flag
    # retained: the 60x130 ft gym stays placed inside the merged outline.
    for u in (-16.6,-14.2,-11.8,-9.4):
        s.column(u,14.9,0.5,7.6,0.38)
        s.box(u-0.5,u+0.5,14.45,15.35,7.05,7.6,mat='trim')  # Tuscan capitals
        s.box(u-0.5,u+0.5,14.45,15.35,0.5,1.0,mat='trim')
    W((-17.5,14.6),(-8.5,14.6),[0.5],1.7,3.85,4.75,'disc')  # fanlight over entry
    for u in (-16.9,-9.1):
        s.box(u-0.55,u+0.55,14.52,14.78,5.35,6.75,mat='trim')  # tablets
    s.box(-17.9,-8.1,12.6,14.9,7.95,8.25,mat='accent')  # frontispiece cornice cap
    for i in range(6):
        u=-33.0+i*8.0
        s.box(u-0.42,u+0.42,12.55,13.05,0.5,6.4,mat='accent')  # sidewall pilasters, N
        s.box(u-0.42,u+0.42,-5.45,-4.95,0.5,6.4,mat='accent')  # sidewall pilasters, S
    for u in (-29.0,-21.0,-13.0,-5.0,3.0):
        s.box(u-0.28,u+0.28,-5.42,-5.12,5.05,5.45,mat='trim')  # arch keystones, S
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, hip ridge 8.4 m (gym volume + two-story frontispiece) from photos; Overture merged height 5.45 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

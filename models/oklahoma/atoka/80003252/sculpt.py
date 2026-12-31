#!/usr/bin/env python3
"""Old Atoka State Bank (80003252), Court and Ohio Sts., Atoka.
Evidence: Section 7 read; Photos PDF viewed (front north, oblique). Two-storey red-brick Old Atoka State Bank approx 110x50ft, eyebrow windows both storeys except large plate glass east rear/west south, ornamental toriole-like brick cornice, cropped SE corner recessed entry with modified Tuscan columns supporting domed arch, inlaid date stone, porch-like brick above, large eyebrow windows flanking entry east/south, cut-stone horizontal lines below windows, apparent western/northern units with plate glass + entries, basement, 1950s aluminium facade/overhang south+east and pink paint (modelled brick with aluminium band).
MATCH: score 36.4 dist 3.6m area 2241m2 merged block margin 16.4; documented 33.5x15.2m modelled as sub-block at NRHP point, merged mass excluded, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u 8.0..41.5m, v -14.0..1.2m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003252"; NAME='Old Atoka State Bank'; GERS="4001ed9b-e682-4762-a462-adb734d90990"
ANG=-16; EAVE=7.8; TOTAL=8.7
U0=8.0; U1=41.5; V0=-14.0; V1=1.2
WALL=[0.48, 0.27, 0.21, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.12545037,34.38502922)
FOOTPRINTS=[{'gersId': '4001ed9b-e682-4762-a462-adb734d90990', 'version': 2, 'outline': [[-96.1247206, 34.3849697], [-96.1256189, 34.3852439], [-96.1256565, 34.3852417], [-96.1257533, 34.3850258], [-96.1256669, 34.3849994], [-96.1256512, 34.3850344], [-96.1255908, 34.3850159], [-96.1255677, 34.3850674], [-96.1254363, 34.3850273], [-96.1254721, 34.3849475], [-96.1248198, 34.3847484], [-96.1247206, 34.3849697]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000cd881c6cfb0758c0b8b9e7af463141409cd0da230a0858c0e3bd0fac4f314140e9818fc10a0858c019479b994f3141404db791570c0858c0e18e818648314140246c2eed0a0858c064fd0ba94731414000ad54ab0a0858c0e1eaa5ce483141406cabfead090858c05278753348314140c63b1b4d090858c0bce078e349314140cd8ef925070858c099c8169348314140de8321bc070858c0a796adf5453141402bb92f0cfd0758c01b98816f3f314140cd881c6cfb0758c0b8b9e7af46314140",-96.12545037,34.38502922)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.cyl(U1,V0,3.0,0,5.2,mat='wall')  # cropped SE corner entry drum
    # Stage 2: openings/features
    # Stage 5 fix: eyebrow windows both storeys, date stone, cornice dentils, entry
    for seg in (F,Bk):
        for i in range(7):
            t=(i+0.5)/7
            s.win(seg,t,1.55,4.95,6.95,'arch')  # eyebrow upper
            if not (seg is Bk and i in (5,6)): s.win(seg,t,1.55,1.15,3.35,'arch')
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,2.4,0.4,3.6); s.win(Lf,t,1.4,4.95,6.9,'arch')
    s.win(((U1+2.1,V0-2.1),(U1-0.5,V0-3.0)),0.5,1.55,0.1,3.9,'door')  # cropped-corner entry
    s.win(Bk,0.93,0.95,5.6,6.55,'disc',mat='trim')  # inlaid date stone
    s.brackets(F,7.65,n=16); s.brackets(Bk,7.65,n=16)  # ornamental brick cornice
    s.box(U0,U1,V0-0.28,V0,4.05,4.35,mat='accent')  # aluminium facade band S
    # Stage 3: materials/refinement
    for t in (0.3,0.55,0.8): s.win(Rt,t,2.6,0.4,3.6)  # plate glass E
    s.box(U0,U1,V0-1.3,V0,3.8,4.05,mat='accent')  # aluminium overhang
    s.band(U0,U1,V0,V1,4.35,4.6,mat='trim',off=0.08); s.band(U0,U1,V0,V1,7.8,8.65,mat='wall',off=0.10)  # stone line + cornice
    for a in (200,245,290,335):
        import math as _m; s.column(U1+3.3*_m.cos(_m.radians(a)),V0+3.3*_m.sin(_m.radians(a)),0,5.2,0.22)  # Tuscan entry columns
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

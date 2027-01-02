#!/usr/bin/env python3
"""Hooper, William, School (Former) (98000231), 410 Meares St., Wilmington.
Evidence: NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH1636): 1914 two-story Classical Revival brick school on raised basement, terra-cotta trimmings, front entrance on Meares St (south, +v), side entrances Fourth/Fifth, classically inspired central door surround, banks of windows, brick foundation, built-up tar roof; 1940 two-story east/west stair/bathroom additions. Detached auditorium/cafeteria not in footprint, not modelled.
MATCH: Chosen candidate 0: score 90.0 point-in-footprint, dist 0.0 m, area 917.9 m2; margin 79.9 over next candidate. 48.5x24.1 m extent fits school+side additions.
Frame: u width 48.5m at -174.1deg, v depth 24.1m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000231"; NAME='Hooper, William, School (Former)'; GERS="b55a26ea-bcb7-4401-a6d4-fb9384cacd71"
ANG=-174.1; EAVE=10.6; TOTAL=11.6; W=48.5; D=24.1
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.34, 0.38, 0.44, 1]; TEXTURE="brick"
ANCHOR=(-77.94234529375001,34.22151048125)
FOOTPRINTS=[{'gersId': 'b55a26ea-bcb7-4401-a6d4-fb9384cacd71', 'version': 2, 'outline': [[-77.9421672, 34.2216167], [-77.9421689, 34.2216302], [-77.9425435, 34.2215978], [-77.9425418, 34.2215844], [-77.9426183, 34.2215778], [-77.9426064, 34.2214842], [-77.9425301, 34.2214908], [-77.94252, 34.2214111], [-77.9424256, 34.2214192], [-77.9424217, 34.2213887], [-77.9422471, 34.2214038], [-77.9422509, 34.2214337], [-77.9421475, 34.2214426], [-77.9421584, 34.2215286], [-77.9420831, 34.2215351], [-77.9420942, 34.221623], [-77.9421672, 34.2216167]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000004ad7a7774c7c53c0ac5f9fef5d1c4140bb33c97e4c7c53c02967de605e1c4140ace3f8a1527c53c0caee13515d1c41403b87d79a527c53c0e2a6abe05c1c41401dc7b4db537c53c083424ea95c1c41400540cba9537c53c055ca2198591c4140b8bfc469527c53c0b42e7fcf591c4140dcf4673f527c53c056bcec32571c414072ba76b3507c53c06e5adf76571c41409b221ba3507c53c01b1a0577561c41400ed0c7c64d7c53c0e51ab0f5561c41401a08b8d64d7c53c0bbdd81f0571c4140862007254c7c53c07a782a3b581c4140b5e9be524c7c53c07810960c5b1c41405127ea164b7c53c042b51c435b1c414015b078454b7c53c04d8578245e1c41404ad7a7774c7c53c0ac5f9fef5d1c4140",-77.94234529375001,34.22151048125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing tiles the 917.9 m2 footprint polygon (u -24.3..24.2,
    # v -11.5..12.7), not its bounding rectangle: main block, projecting
    # central entrance bay, and the 1940 east/west side additions set back
    # from the front (their front faces at v~0.4/-0.2, main front v~9.3).
    MAIN=(-17.4,17.15,-11.49,9.3); PROJ=(-7.78,8.38,9.3,12.67)
    EADD=(17.15,24.22,-10.0,0.42); WADD=(-24.28,-17.33,-10.0,-0.23)
    for u0,u1,v0,v1 in (MAIN,PROJ,EADD,WADD):
        s.walls(u0,u1,v0,v1,0,EAVE)
        s.box(u0+0.3,u1-0.3,v0+0.3,v1-0.3,EAVE,10.85,mat='roof')  # tar roof
        s.band(u0,u1,v0,v1,0,1.5,mat='trim',off=0.07)  # raised basement
        s.band(u0,u1,v0,v1,10.05,10.6,mat='trim',off=0.16)  # terra-cotta cornice
        s.band(u0,u1,v0,v1,10.6,11.25,mat='trim',off=0.08)  # parapet
    for h0,h1 in ((0,1.5),(10.05,10.6),(10.6,11.25)):  # W addition front bands
        s.box(-24.28,-17.33,-0.23,-0.05,h0,h1,mat='trim')  # (band() flips there)
    def bank(seg,n,w=1.1):  # banks of windows, both floors
        for i in range(n):
            t=(i+0.5)/n
            s.win(seg,t,w,2.0,4.6); s.win(seg,t,w,6.2,9.4)
    bank(((-17.34,9.34),(-7.77,9.34)),4)  # main front, west of entrance bay
    bank(((8.39,9.28),(17.13,9.27)),4)  # main front, east of entrance bay
    CF=((-7.78,12.66),(8.38,12.67))  # central entrance bay front
    s.win(CF,0.5,2.0,0.25,3.5,'door')
    for t in (0.18,0.82):
        s.win(CF,t,1.3,2.0,4.6); s.win(CF,t,1.3,6.2,9.4)
    for t in (0.38,0.5,0.62):  # upper centre bank (rectangular, not arched)
        s.win(CF,t,1.0,6.2,9.4)
    for u in (-2.6,2.6):  # classical door surround pilasters + entablature
        s.column(u,12.85,0.3,4.6,0.26)
    s.box(-3.2,3.2,12.6,13.0,4.6,5.1,mat='trim')
    s.steps(CF,0.5,w=3.0,top=0.6,n=3)
    bank(((8.38,9.28),(8.38,12.67)),1); bank(((-7.78,12.66),(-7.78,9.34)),1)
    # east addition front: side entrance + windows; west addition front is
    # box-modelled (window offset flips on that face)
    EF=((17.14,0.42),(24.21,0.42))
    s.win(EF,0.5,1.4,0.25,3.2,'door')
    for t in (0.2,0.8):
        s.win(EF,t,1.2,2.0,4.6); s.win(EF,t,1.2,6.2,9.4)
    s.win(EF,0.5,1.2,6.2,9.4)
    s.box(-21.5,-20.1,-0.23,-0.05,0.2,3.3,mat='trim')  # west side entrance
    s.box(-21.35,-20.25,-0.10,0.0,0.25,3.2,mat='accent')
    for u in (-23.0,-18.6):
        for h0,h1 in ((2.0,4.6),(6.2,9.4)):
            s.box(u-0.66,u+0.66,-0.23,-0.05,h0-0.06,h1+0.06,mat='trim')
            s.box(u-0.6,u+0.6,-0.10,0.0,h0,h1,mat='accent')
    bank(((24.22,-10.0),(24.22,0.42)),3)  # addition outer ends
    bank(((-24.28,-0.23),(-24.28,-10.0)),3)
    bank(((17.13,0.42),(17.13,9.27)),3)  # main side walls above additions
    bank(((-17.32,9.34),(-17.32,-0.22)),3)
    bank(((17.16,-11.49),(-17.51,-11.49)),9)  # rear bank
    bank(((24.22,-10.0),(17.15,-10.0)),2); bank(((-17.33,-10.0),(-24.28,-10.0)),2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 11.6m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

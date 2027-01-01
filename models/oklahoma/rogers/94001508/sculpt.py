#!/usr/bin/env python3
"""Rogers, Will, Hotel (94001508), 524 W. Will Rogers Blvd., Claremore.
Evidence: Will Rogers Hotel, generally rectangular 84x135ft, basement, irregular 3-6 stories, flat concrete/asphalt roof, red brick with buff-brick/terra-cotta/stucco SW+NW faces, 1/1 windows grouped, wide buff cornice, storefronts, corner tower element in photos p1/p3.
Match: score90 point-in area3366; whole-block merged footprint vs ~1050m2 hotel, merged flagged, model massing scaled to footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 90.99m at -24.6deg, v depth 43.09m, front facade at +v, centre offset (-6.16,-11.39).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001508"; NAME='Rogers, Will, Hotel'; GERS="32972b47-3dad-4ca7-9583-7f068e4a0f42"
ANG=-24.6; EAVE=18.0; TOTAL=19.2; W=90.99; D=43.09; CU=-6.16; CV=-11.39
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-95.61519846,36.31267242)
FOOTPRINTS=[{"gersId": "32972b47-3dad-4ca7-9583-7f068e4a0f42", "version": 2, "outline": [[-95.6154056, 36.3128481], [-95.6156658, 36.3129518], [-95.6158723, 36.3126211], [-95.6149657, 36.3122537], [-95.6147592, 36.3125758], [-95.6148933, 36.3126298], [-95.6149121, 36.3125995], [-95.6149496, 36.3126147], [-95.6149845, 36.312552], [-95.6150944, 36.3125952], [-95.6150408, 36.3126925], [-95.6151293, 36.3127249], [-95.6151588, 36.3126773], [-95.6152822, 36.3127314], [-95.6152715, 36.3127551], [-95.6153412, 36.3127854], [-95.6153814, 36.3127292], [-95.6154646, 36.312766], [-95.6154056, 36.3128481]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000009e712bce62e757c0d00e13680b2842400111871167e757c0b71cf9cd0e284240cac0a6736ae757c01045dcf7032842405a6a18995be757c00ac7e2edf727424091baf83658e757c0b142db7b02284240e4816d695ae757c0a560d740042842408ada47b85ae757c07b9faa42032842400d2c91555be757c0da5f2cc20328424001c3f2e75be757c0522635b401284240fafce6b45de757c07b71981e032842402a6d16d45ce757c02c9ace4e06284240ee9348475ee757c08b12995e072842402ff603c35ee757c0cdd94ccf05284240e6b397c860e757c055b71f95072842404caab69b60e757c01f14ef5b0828424069780ec061e757c049d51b5a0928424045e4aa6862e757c08b40ab82072842402036a2c563e757c07fa65eb7082842409e712bce62e757c0d00e13680b284240",-95.61519846,36.31267242)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 1
        if abs(t-0.5)>0.6/20: s.win(F,t,2.2,0.35,2.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,0.35,2.45); s.win(Rt,t,0.95,0.35,2.45)  # sides floor 1
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,0.35,2.45)  # rear floor 1
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 2
        s.win(F,t,1.05,3.95,5.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,3.95,5.45); s.win(Rt,t,0.95,3.95,5.45)  # sides floor 2
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,3.95,5.45)  # rear floor 2
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 3
        s.win(F,t,1.05,6.95,8.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,6.95,8.45); s.win(Rt,t,0.95,6.95,8.45)  # sides floor 3
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,6.95,8.45)  # rear floor 3
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 4
        s.win(F,t,1.05,9.95,11.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,9.95,11.45); s.win(Rt,t,0.95,9.95,11.45)  # sides floor 4
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,9.95,11.45)  # rear floor 4
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 5
        s.win(F,t,1.05,12.95,14.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,12.95,14.45); s.win(Rt,t,0.95,12.95,14.45)  # sides floor 5
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,12.95,14.45)  # rear floor 5
    for t in [0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475, 0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975]:  # front floor 6
        s.win(F,t,1.05,15.95,17.45)
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Lf,t,0.95,15.95,17.45); s.win(Rt,t,0.95,15.95,17.45)  # sides floor 6
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(Bk,t,0.95,15.95,17.45)  # rear floor 6
    s.win(F,0.5,1.7,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,17.55,17.95,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,19.05,19.55,mat="trim",off=0.1)  # parapet coping
    s.box(CU-7.00,CU+7.00,V1,V1+0.22,16.95,17.7,mat="accent")  # sign/frieze band, lettering not modelled
    s.box(U1-3.4,U1,V1-3.4,V1,0,20.4,mat="wall")  # corner tower element
    s.pyramid(U1-1.7,V1-1.7,1.95,1.95,20.4,22.099999999999998,mat="roof")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 18.0m/total 19.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

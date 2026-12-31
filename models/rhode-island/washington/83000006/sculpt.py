#!/usr/bin/env python3
"""US Weather Bureau Station (83000006), New Shoreham, Washington County, RI.
Evidence: 1903 Neoclassical former Weather Bureau: stark white block on red brick base, projecting cornice and parapet, two storeys, three bays wide, flat roof, high basement, frame originally clapboard replaced white asbestos shingles 1947.
Evidence: Single-storey portico on paired Doric columns and shallow pedimented central pavilion across southerly facade; channeled corner pilasters, full entablature, eared tablet in frieze; 12/1 sash with cornice moldings; central paneled oak door with large window and transom. Instrument/signal towers removed, flagpole remains. Photo 1 viewed from southeast: portico front left, easterly elevation right, parapet/balustrade, brick base.
Match: No candidates in matches file (Block Island fetch cutoff, see 82000016). From re-fetched Overture Block Island: chosen 81058880 v2, area ~193 m2, ~11 m from published coords 41.17806,-71.57056, diagonal footprint matching Beach Avenue orientation; merged/oversize vs near-cubical block (porch/additions in footprint), identity provisional, held. Rejected c861215d southwest (255 m2) and smaller south cluster. Mapillary 300 m: 0 panoramas.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -38 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="83000006"; NAME="US Weather Bureau Station"; GERS="81058880-524f-410b-8630-bfef3aeb5b3f"
ANG=-38; EAVE=8.6; TOTAL=9.4
WALL=[0.96, 0.95, 0.92]; ROOF=[0.34, 0.34, 0.33]; ACCENT=[0.52, 0.24, 0.18]; TEXTURE="clapboard"  # stark white asbestos-shingle block / dark sash+shutters+roof / red brick base
ANCHOR=(-71.57065903333334, 41.1781467)
FOOTPRINTS=[
 {'gersId': '81058880-524f-410b-8630-bfef3aeb5b3f', 'version': 2, 'outline': [[-71.5707491, 41.178174], [-71.5707625, 41.1781605], [-71.5707186, 41.1781358], [-71.5707263, 41.1781281], [-71.5706878, 41.1781066], [-71.5706224, 41.1780698], [-71.5706156, 41.1780766], [-71.570583, 41.1780583], [-71.5705532, 41.1780885], [-71.5705202, 41.1781218], [-71.5705508, 41.178139], [-71.5705453, 41.1781445], [-71.5706498, 41.1782032], [-71.5706561, 41.1781969], [-71.5707027, 41.178223], [-71.5707163, 41.1782094], [-71.5707343, 41.1782196], [-71.5707686, 41.178185], [-71.5707491, 41.178174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000002cae3b2787e451c0ae7fd767ce96444020d26f5f87e451c0317898f6cd964440038e4ea786e451c0979f6527cd964440e55d9ac786e451c0d3ffcde6cc9644407a4e1f2686e451c0d3197332cc9644405d97d01385e451c0e0b3bffdca96444098254bf784e451c06897ca36cb964440d4298f6e84e451c003a4479dca96444034a891f183e451c098a59d9acb964440462d286783e451c032daf4b1cc9644403aad80e783e451c032923d42cd964440bd186fd083e451c02cbb6070cd964440031ebd8685e451c07205ca5ccf964440d3b029a185e451c0d2dff027cf9644404a0f9e6486e451c09032e202d0964440d3f2a89d86e451c07e6bcc90cf964440264d28e986e451c0cbc05ce6cf9644405ba5057987e451c0a2d11dc4ce9644402cae3b2787e451c0ae7fd767ce964440",-71.57065903333334,41.1781467)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=T(0,0)  # stage-5: openings proud of segmented walls, outward from block centre
    # stage-1 massing: near-cubical block, CLOSED flat roof inside cornice+parapet
    s.band(-6.0,6.0,-5.0,5.0,0,8.6,mat='wall',off=0.015)
    s.box(-6.12,6.12,-5.12,5.12,8.55,8.88,mat='roof')  # flat roof slab (no open courtyard)
    s.band(-6.0,6.0,-5.0,5.0,8.25,8.62,mat='trim',off=0.14)  # projecting cornice
    s.band(-5.85,5.85,-4.85,4.85,8.88,9.28,mat='trim',off=0.03)  # parapet
    s.band(-5.85,5.85,-4.85,4.85,9.42,9.56,mat='trim',off=0.07)  # balustrade top rail
    for _u in (-5.85,-2.95,0,2.95,5.85):
        s.box(_u-0.16,_u+0.16,-5.02,-4.68,8.88,9.62,mat='trim'); s.box(_u-0.16,_u+0.16,4.68,5.02,8.88,9.62,mat='trim')  # channeled parapet piers
    for _v in (-4.85,-1.65,1.65,4.85):
        s.box(-6.02,-5.68,_v-0.16,_v+0.16,8.88,9.62,mat='trim'); s.box(5.68,6.02,_v-0.16,_v+0.16,8.88,9.62,mat='trim')
    for i in range(17):  # square balusters, front+back
        _u=-5.6+0.7*i; s.box(_u,_u+0.13,-4.94,-4.8,9.28,9.44,mat='trim'); s.box(_u,_u+0.13,4.8,4.94,9.28,9.44,mat='trim')
    for i in range(13):
        _v=-4.55+0.72*i; s.box(-5.94,-5.8,_v,_v+0.13,9.28,9.44,mat='trim'); s.box(5.8,5.94,_v,_v+0.13,9.28,9.44,mat='trim')
    s.cyl(0,1.6,0.05,8.88,13.4,mat='trim',seg=6); s.cyl(0,1.6,0.11,13.4,13.58,mat='accent',seg=8)  # flagpole
    # stage-2 identity/openings
    for u in (-3.8,0,3.8):  # three-bay southerly facade, 12/1 sash, black shutters
        s.win(((u-0.65,-5.0),(u+0.65,-5.0)),0.5,1.12,5.0,7.5,mat='roof')
        s.box(u-1.06,u-0.66,-5.14,-5.0,5.0,7.5,mat='roof'); s.box(u+0.66,u+1.06,-5.14,-5.0,5.0,7.5,mat='roof')
        if u:
            s.win(((u-0.65,-5.0),(u+0.65,-5.0)),0.5,1.12,1.7,4.2,mat='roof')
            s.box(u-1.06,u-0.66,-5.14,-5.0,1.7,4.2,mat='roof'); s.box(u+0.66,u+1.06,-5.14,-5.0,1.7,4.2,mat='roof')
    s.win(((-0.72,-5.0),(0.72,-5.0)),0.5,1.32,0.7,3.55,'door')
    s.box(-0.58,0.58,-5.16,-5.0,0.72,3.5,mat='accent'); s.box(-0.4,0.4,-5.22,-5.14,2.15,3.3,mat='roof')  # paneled oak door, large window; transom above
    for v in (-3.0,0,3.0):  # six 12/1 windows easterly (3/floor), six westerly, three rear upper
        s.win(((6.0,v-0.62),(6.0,v+0.62)),0.5,1.08,1.7,4.2,mat='roof'); s.win(((6.0,v-0.62),(6.0,v+0.62)),0.5,1.08,5.0,7.5,mat='roof')
        s.win(((-6.0,v-0.62),(-6.0,v+0.62)),0.5,1.08,1.7,4.2,mat='roof'); s.win(((-6.0,v-0.62),(-6.0,v+0.62)),0.5,1.08,5.0,7.5,mat='roof')
        s.win(((v*1.25-0.62,5.0),(v*1.25+0.62,5.0)),0.5,1.08,5.0,7.5,mat='roof'); s.win(((v*1.25-0.62,5.0),(v*1.25+0.62,5.0)),0.5,1.08,1.7,4.2,mat='roof')
    for u in (-5.25,-4.45,-1.85,-1.05,1.05,1.85,4.45,5.25): s.column(u,-7.05,0.7,4.35,r=0.23,mat='trim')  # paired Doric columns
    s.box(-6.2,6.2,-7.45,-4.9,4.35,4.72,mat='trim'); s.pyramid(0,-6.15,2.65,1.32,4.72,5.62,mat='trim')  # entablature + shallow pedimented central pavilion
    s.box(-1.5,1.5,-5.35,-4.95,4.72,5.25,mat='trim')  # surviving central parapet section on portico roof
    # stage-3 materials/refinement
    s.band(-6.0,6.0,-5.0,5.0,0,1.25,mat='accent',off=0.04); s.band(-6.0,6.0,-5.0,5.0,7.85,8.28,mat='trim',off=0.09)  # red brick base; full entablature/frieze
    for _u,_v in ((-6.0,-5.0),(6.0,-5.0),(-6.0,5.0),(6.0,5.0)):  # channeled corner pilasters
        s.box(_u-0.24,_u+0.24,_v-0.24,_v+0.24,1.25,7.85,mat='trim')
        s.box(_u-0.07,_u+0.07,_v-0.3,_v+0.3,1.45,7.65,mat='wall')
    s.box(-0.95,0.95,-5.2,-5.0,7.92,8.32,mat='accent'); s.box(-1.25,-0.95,-5.18,-5.0,8.05,8.32,mat='trim'); s.box(0.95,1.25,-5.18,-5.0,8.05,8.32,mat='trim')  # eared frieze tablet
    for u in (-3.8,0,3.8): s.box(u-0.85,u+0.85,-5.18,-5.0,7.52,7.72,mat='trim')  # window cornice moldings
    s.box(-6.2,6.2,-7.45,-4.9,0,0.7,mat='accent')  # portico brick podium, attached
    s.steps(((-0.85,-7.45),(0.85,-7.45)),0.5,w=2.4,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 9.4m from documented storeys/form and nomination photos; Overture height 4.1281657218933105.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()

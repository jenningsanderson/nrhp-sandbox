#!/usr/bin/env python3
"""North Hampton Library (13001149), 237 Atlantic Ave., North Hampton, NH.
Evidence: Text+photos in Text PDF: 1907 library 44x24ft, fieldstone endwalls/foundation, south facade high fieldstone entry surround Tudor-arch double doors under projecting gable heavy timber brackets/vergeboards/beam lettering, stucco half-timber walls, leaded casement pairs, eyebrow dormers, stone corner buttresses through roof granite coins/caps, half-timber E/W gables vergeboards triple casements + square window above, rear shingle wall central gabled bay, 1955 gabled stucco addition NW, asphalt roof, brick chimney rear slope.
MATCH: REJECTED nearest 392415fd dist11.4m from offset NPS point: 10.7x21.3m transposed vs 44x24ft and 177m north of town hall, no convergence. Reassigned 1e3ca6d9 from state file (also town-hall tranche candidate): anchor = nomination Bing pin 42.973394,-70.830387, area186 merged original+rear bay+1955 addition, E-W extent fits 44ft facade. identity_held.
Identity: assumptive identity_held: reassigned by nomination/Bing pin, additions merged. Frame u at 0deg from east, explicit dimensions rooted in Overture footprint 1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53 v4 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="13001149"; NAME="North Hampton Library"; GERS="1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53"
ANG=0; EAVE=4.6; TOTAL=7.3
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.52, 0.47, 0.4, 1]; TEXTURE="stucco"  # accent=fieldstone (stage5)
ANCHOR=(-70.830401010,42.973394690)
FOOTPRINTS=[{'gersId': '1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53', 'version': 4, 'outline': [[-70.8304824, 42.9734305], [-70.8304969, 42.9733651], [-70.8304856, 42.9733637], [-70.8304888, 42.973349], [-70.8304369, 42.9733429], [-70.8304383, 42.9733368], [-70.8303785, 42.9733297], [-70.8303772, 42.9733358], [-70.8303241, 42.9733294], [-70.8303209, 42.9733442], [-70.8303152, 42.9733435], [-70.8303007, 42.9734089], [-70.830366, 42.9734166], [-70.8303607, 42.9734403], [-70.830368, 42.9734412], [-70.8303648, 42.9734559], [-70.8303946, 42.9734595], [-70.8303896, 42.9734816], [-70.8304588, 42.9734899], [-70.8304722, 42.9734293], [-70.8304824, 42.9734305]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000d4f9a69f26b551c0e736e15e997c45407b3b78dc26b551c0adc8433a977c454022f312ad26b551c0894e852e977c45406fec7eba26b551c0124c35b3967c454010b9cfe025b551c09ba50980967c454022f6aee625b551c024ffdd4c967c45404c33ddeb24b551c0dddc4e11967c4540055669e624b551c054837a44967c454029a5b10724b551c01e9eca0e967c4540dcab45fa23b551c02a60f18a967c4540ca575de223b551c018231285967c454023168ca523b551c05391afa9987c4540766d6fb724b551c0173147ea987c45408e9834a124b551c0e18d16b1997c454047e9d2bf24b551c01d4aa3b8997c4540f9ef66b224b551c0934cf3339a7c45409a71642f25b551c0813d26529a7c454011bc6b1a25b551c0fea0890b9b7c45403aabaa3c26b551c03fbe29519b7c45402ecfde7426b551c0ed3bd054997c4540d4f9a69f26b551c0e736e15e997c4540",-70.830401010,42.973394690)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.7,6.7,-6,1.3,0,4.6)
    s.roof_gable(-6.7,6.7,-6,1.3,4.6,7.3,axis='u',over=0.4)
    s.walls(-2,2,1.3,5,0,3.8)  # rear central gabled bay
    s.roof_gable(-2,2,1.3,5,3.8,5.6,axis='v',over=0.3)
    s.walls(-6.5,-2.3,1.3,8.6,0,3.3)  # 1955 addition, west of rear bay so roofs no longer tangle
    s.roof_gable(-6.5,-2.3,1.3,8.6,3.3,4.9,axis='v',over=0.3)
    s.walls(-1.9,1.9,-7.6,-6,0,4.9)
    s.roof_gable(-1.9,1.9,-7.6,-6,4.9,6.2,axis='v',over=0.3)
    # Openings/features
    F=((-6.7,-6),(6.7,-6))
    s.win(((-1.9,-7.6),(1.9,-7.6)),0.5,1.7,0.2,3.2,'arch')
    for t in (0.16,0.34,0.66,0.84): s.win(F,t,1.05,1.5,3.7,mat='roof')
    for seg in (((6.7,-6),(6.7,1.3)),((-6.7,1.3),(-6.7,-6))):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.85,1.4,3.6,mat='roof')
        s.win(seg,0.5,0.75,5.1,6.0,mat='roof')
    for t in (0.3,0.7): s.win(((-6.5,8.6),(-2.3,8.6)),t,0.9,1.2,2.9,mat='roof')
    s.dormer(-4.2,-4.9,'S',4.75,w=1.8,h=0.5,depth=0.9)  # eyebrow dormers: low/wide
    s.dormer(4.2,-4.9,'S',4.75,w=1.8,h=0.5,depth=0.9)
    # Materials/refinement
    # slim stepped stone corner buttresses (were oversize dark slabs)
    for u,v in ((-6.7,-6),(6.7,-6),(-6.7,1.3),(6.7,1.3)):
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,0,3.4,mat='accent')
        s.box(u-0.26,u+0.26,v-0.26,v+0.26,3.4,5.2,mat='accent')
    # thin fieldstone endwall skins
    s.box(-6.88,-6.66,-6,1.3,0,4.6,mat='accent'); s.box(6.66,6.88,-6,1.3,0,4.6,mat='accent')
    # half-timbering on stucco front/rear: dark rails + studs between casements
    for vv in (-6.06,1.36):
        s.box(-6.6,6.6,vv-0.05,vv+0.05,4.05,4.28,mat='roof')
        s.box(-6.6,6.6,vv-0.05,vv+0.05,1.15,1.34,mat='roof')
        for u in (-6.2,-4.5,-2.2,2.2,4.5,6.2): s.box(u-0.09,u+0.09,vv-0.05,vv+0.05,0.4,4.6,mat='roof')
    s.chimney(1.5,0.8,5.6,8.2,w=0.8,mat='accent')
    s.steps(((-1.9,-7.6),(1.9,-7.6)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.3m from nomination/web form + photo proportion; Overture height 5.579753875732422 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Peabody Library (84003466), Thetford, Orange County, VT.
Evidence: 1867 Peabody Library, Greek Revival temple form + Italianate overlay, diminutive wood-frame clapboard 1.5 stories, rectangular 3 bays eaves sides and 3 bays west gable facade, granite slab foundation, asphalt gable roof, interior chimney east ridge (Sec.7). West portico three bays beneath pedimented gable full entablatures, paneled chamfered pillars on pedestals, frieze library name raised letters (plain band modelled), clapboard tympanum oculus radiating muntins, oversized triple-hung 6/6/6 sash flanking double-leaf entrance, louvered shutters, quoins, footed sills, heavy entablatures; sides 6/6; rear two bays + furnace shed. White, black shutters. Photos 1-2 viewed.
Match: named 'George Peabody Library', score 55.4, 4.9m.
Footprint problem: none.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -104.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).
Sculptor pass only - pending independent judge, no score claimed."""
import math, sys
from pathlib import Path
REF='84003466'; NAME='Peabody Library'; GERS='c6a4db46-1c15-4970-8181-96538bc1c696'
ANG=-104.0; EAVE=5.2; TOTAL=8.8
WALL=[0.94, 0.93, 0.9]; ROOF=[0.3, 0.31, 0.35]; ACCENT=[0.12, 0.13, 0.14]; TEXTURE='clapboard'
ANCHOR=(-72.26071095, 43.8854266)
FOOTPRINTS=[
 {'gersId': 'c6a4db46-1c15-4970-8181-96538bc1c696', 'version': 1, 'outline': [[-72.2607795, 43.8854801], [-72.2608067, 43.8854033], [-72.2606424, 43.8853731], [-72.2606152, 43.8854499], [-72.2607795, 43.8854801]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e7fd7f9cb01052c02161736957f14540f9c4950eb11052c09fa234e554f14540dcfc755dae1052c00ba1dee753f14540cb3560ebad1052c08c5f1d6c56f14540e7fd7f9cb01052c02161736957f14540',-72.26071095,43.8854266)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.4,4.4,-5.2,6.8,0,5.2)
    s.roof_gable(-4.4,4.4,-6.8,6.8,5.2,8.4,axis="v")
    s.box(-4.4,4.4,-6.8,-5.2,0,0.4,mat="trim")
    # STAGE2-BEGIN
    s.win(((-4.4,-5.2),(4.4,-5.2)),0.5,1.55,0.4,3.15,"door")
    for u in (-2.9,2.9): s.win(((-4.4,-5.2),(4.4,-5.2)),(u+4.4)/8.8,1.2,0.85,4.15)
    for x in (-4.4,4.4):
        for v in (-2.6,0.8,4.2): s.win(((x,-5.2),(x,6.8)),(v+5.2)/12,1.1,1.15,3.65)
    for u in (-2.2,2.2):
        s.win(((-4.4,6.8),(4.4,6.8)),(u+4.4)/8.8,1.05,1.15,3.4); s.win(((-4.4,6.8),(4.4,6.8)),(u+4.4)/8.8,1.05,3.9,5.6)
    s.steps(((-4.4,-6.8),(4.4,-6.8)),0.5,w=2.2,top=0.4,n=3)
    # STAGE2-END
    # STAGE3-BEGIN
    s.band(-4.4,4.4,-5.2,6.8,0,0.4,mat="accent",off=0.05)
    s.band(-4.4,4.4,-6.8,6.8,4.75,5.2,mat="trim",off=0.12)
    for u in (-4.05,-1.45,1.45,4.05):
        s.box(u-0.34,u+0.34,-6.75,-6.4,0.4,1.05,mat="trim"); s.column(u,-6.55,1.05,4.75,r=0.19)
    s.box(-4.4,4.4,-6.85,-6.25,4.55,5.0,mat="trim")
    s.win(((-4.4,-6.8),(4.4,-6.8)),0.5,0.95,6.15,7.1,"disc")
    for u in (-2.9,2.9):
        s.box(u-0.98,u-0.68,-5.32,-5.12,0.85,4.15,mat="accent"); s.box(u+0.68,u+0.98,-5.32,-5.12,0.85,4.15,mat="accent")
    for x in (-4.4,4.4):
        for v in (-2.6,0.8,4.2):
            s.box(x-0.06,x+0.06,v-0.95,v-0.64,1.15,3.65,mat="accent"); s.box(x-0.06,x+0.06,v+0.64,v+0.95,1.15,3.65,mat="accent")
    s.chimney(0,5.9,7.4,8.8,w=0.65,mat="accent")
    # STAGE3-END
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, gable ridge 8.4m, east chimney 8.8m; Overture height 9.1m near ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

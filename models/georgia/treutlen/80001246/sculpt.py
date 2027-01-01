#!/usr/bin/env python3
"""Treutlen County Courthouse (80001246), Courthouse Sq., Soperton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1920 J.J. Baldwin, Neo-Classical, brick/stone trim, Doric amphiprostyle tetrastyle porticos projecting from main mass, entries with bracketed one-story pedimented doorway with cartouche in centre, cross plan all entrances open. Photos PDF 1-page not-digitized placeholder; Mapillary 300m returned 0. TEXT-ONLY: roof form, window arch rhythm and quoins inferred from Baldwin courthouse type and flagged; footprint stepped north strip only partly modelled as portico.
MATCH: score 37.9, dist 2.1m, margin 20.6 over Treutlen County Library candidate (68m, rejected by name/distance); main mass 27.0x12.5m in footprint frame with portico projections both long sides. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001246"; NAME="Treutlen County Courthouse"; GERS="86ea064a-7824-444f-b752-0622a8f98432"
ANCHOR=(-82.59330907,32.377164)
FOOTPRINTS=[{'gersId': '86ea064a-7824-444f-b752-0622a8f98432', 'version': 2, 'outline': [[-82.5932584, 32.3771394], [-82.5931785, 32.3772289], [-82.5932965, 32.3773041], [-82.5933385, 32.377257], [-82.5933608, 32.3772711], [-82.5934923, 32.3771237], [-82.593363, 32.3770415], [-82.5933153, 32.3770949], [-82.5932666, 32.377064], [-82.5932208, 32.3771154], [-82.5932584, 32.3771394]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f28414f2f7a554c03b84961a463040402e8cf4a2f6a554c0934d5e09493040403315e291f8a554c0c81231804b3040404b3d0b42f9a554c0f29716f5493040409eae939ff9a554c0ec1c5e6b4a30404061bb20c7fba554c0f405e3964530404003eacda8f9a554c00dde57e542304040da6dbce0f8a554c0847e4ba544304040c9337914f8a554c0dd3f16a243304040a5d35f54f7a554c0b3e8425145304040f28414f2f7a554c03b84961a46304040",-82.59330907,32.377164)
ANG=53; EAVE=8.0; TOTAL=10.5
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-13.9,13.1,-4.1,8.4
WALL=[0.55,0.3,0.23,1]; ROOF=[0.3,0.31,0.33,1]; ACCENT=[0.87,0.84,0.77,1]; TEXTURE="brick"
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: cross-plan main mass (offset in footprint frame) + amphiprostyle portico slabs front/back
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(-4.0,3.2,-9.9,V0,0,0.5,mat='trim'); s.box(-4.0,3.2,V1,11.0,0,0.5,mat='trim')  # stage-5: portico slabs centred on door/building centre u=-0.4
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.5,over=0.4)
    # === STAGE2 ===
    for seg in (F,Bk):
        for t in (0.08,0.2,0.32,0.68,0.8,0.92):
            s.win(seg,t,1.15,1.0,3.7,'arch'); s.win(seg,t,1.15,4.7,7.2)
        s.win(seg,0.5,1.9,0.2,3.9,'arch')  # bracketed pedimented doorway (pediment stage 3)
        s.win(seg,0.5,1.3,4.7,7.2)
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.15,1.0,3.7,'arch'); s.win(seg,t,1.15,4.7,7.2)
    # === STAGE3 ===
    for vface,vedge in ((V0,-9.5),(V1,10.6)):  # Doric tetrastyle porticos, 4 columns each, centred u=-0.4 on doorways (stage-5)
        for u in (-3.4,-1.4,0.6,2.6): s.column(u,vedge,0.5,7.1,0.34)
        vlo,vhi=min(vface,vedge)-0.35,max(vface,vedge)+0.35
        s.box(-4.3,3.5,vlo,vhi,7.1,7.75,mat='trim')
        s.roof_gable(-4.3,3.5,vlo,vhi,7.75,9.0,axis='v',over=0.1,mat='roof',gable='trim')  # pediment face + portico roof slopes (stage-5: was pyramid cap)
        # bracketed one-story pedimented doorway with cartouche in pediment centre, aligned u=-0.4
        sgn=-1 if vface==V0 else 1
        s.roof_gable(-1.7,0.9,min(vface,vface+0.5*sgn),max(vface,vface+0.5*sgn),4.0,4.55,axis='v',over=0.05,mat='trim',gable='trim')
        for u in (-1.45,0.65): s.box(u-0.12,u+0.12,min(vface,vface+0.4*sgn),max(vface,vface+0.4*sgn),3.55,4.0,mat='trim')  # brackets
        s.win(((-2.15,vface+0.62*sgn),(1.35,vface+0.62*sgn)),0.5,0.45,4.05,4.5,'disc')  # cartouche
    s.band(U0,U1,V0,V1,7.6,8.0,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,4.15,4.4,mat='trim',off=0.06)
    # stage-5: inferred corner quoins removed (no evidence in text-only nomination)
    s.steps(((-4.0,-9.9),(3.2,-9.9)),0.5,w=3.4,top=0.5,n=3)  # steps centred on portico/door
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.5m from two-story Baldwin form + footprint scale; Overture height 6.87m noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

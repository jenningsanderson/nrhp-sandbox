#!/usr/bin/env python3
"""Madison County Courthouse (87001587), E. Main St., Rexburg, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story courthouse rectangular + one-story west/rear addition set back, seven-bay front outset entrance, buff pressed brick, concrete foundation flat roof, balustraded entrance, pilasters terra-cotta Corinthian capitals, terra-cotta molding, attic grilled vents denticulated cornice. Photo from southeast.
MATCH: Chosen top candidate 16f4fdf8 named 'Madison County Courthouse' (2327.7 m2, 13.2 m) on E Main St: this is the historic courthouse merged with later county expansion, not a separate modern complex - the sculptor's rejection rested on the buggy 124.9 m distance. Historic seven-bay two-story block modelled at 34.0x22.0 m in the south/front (E Main) portion, offset within the merged envelope, west/rear one-story addition kept; expansion envelope left empty. Rejected 12eba745 (288.2 m2, 19.2 m, north fragment) and named Sheriff/Administration buildings. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `16f4fdf8-9ba8-4ff0-9436-d9933a70d6db` v2, score 51.8, dist 13.2 m, area 2327.7 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-111.778720233, 43.826454278), never the NRHP point.
Frame: u width 34.0m at 180deg, v depth 22.0m, front facade at +v; model centre offset OU=-12.0 OV=8.7 within footprint envelope.
Anchor = footprint ring vertex-mean (-111.778720233, 43.826454278), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001587"; NAME="Madison County Courthouse"; GERS="16f4fdf8-9ba8-4ff0-9436-d9933a70d6db"
ANG=180; EAVE=8.6; TOTAL=10.0; W=27.0; D=20.0  # stage-6 evidence-size block in merged envelope
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-111.778720233,43.826454278)
FOOTPRINTS=[
 {'gersId': '16f4fdf8-9ba8-4ff0-9436-d9933a70d6db', 'version': 2, 'outline': [[-111.7787469, 43.8266699], [-111.7791632, 43.8266704], [-111.7791635, 43.8265084], [-111.7791286, 43.8265084], [-111.7791287, 43.8264325], [-111.7788629, 43.8264322], [-111.7788631, 43.8263715], [-111.7787558, 43.8263713], [-111.7787559, 43.8262937], [-111.7786207, 43.8262936], [-111.7786208, 43.8262767], [-111.7784773, 43.8262765], [-111.7784773, 43.8262918], [-111.778351, 43.8262916], [-111.7783502, 43.8265494], [-111.7783759, 43.8265494], [-111.7783755, 43.8266946], [-111.7787469, 43.8266951], [-111.7787469, 43.8266699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000021d73cfdd6f15bc0368bbc51d0e94540ca8f53cfddf15bc01e49ee55d0e9454029af95d0ddf15bc045eff906cbe945403618343eddf15bc045eff906cbe9454000789f3eddf15bc0ffec478ac8e9454055e4c6e3d8f15bc040aec387c8e94540eaa39de4d8f15bc0596c938ac6e9454080249122d7f15bc02fede588c6e945404a84fc22d7f15bc00732f1fdc3e94540469feaebd4f15bc072721afdc3e9454010ff55ecd4f15bc031f9556fc3e945406b0b7492d2f15bc0077aa86dc3e945406b0b7492d2f15bc0fbf900eec3e94540c573b680d0f15bc0d17a53ecc3e9454072755b7dd0f15bc0a3c3e85ecce94540a79f26e9d0f15bc0a3c3e85ecce945407d2079e7d0f15bc0d163ef20d1e9454021d73cfdd6f15bc0b9212125d1e9454021d73cfdd6f15bc0368bbc51d0e94540",-111.778720233,43.826454278)
T,_th=uv_transform(ANG)
OU=-12.0; OV=8.7  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: historic block at evidence width (W=27) in merged envelope,
    # centred projecting entrance, parapet + inset hip, dark seven-bay front.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE-0.1,TOTAL-0.15,5.5,over=0.05)
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE+0.3,mat='trim',off=0.18)  # parapet/cornice
    s.brackets(((-W2,D2+0.26),(W2,D2+0.26)),EAVE-0.02,n=19)
    s.walls(W2,W2+5.0,-D2+3.0,0.5,0,3.6)  # one-storey addition, demoted/set back
    s.box(W2-0.15,W2+5.2,-D2+2.8,0.7,3.6,4.0,mat='roof')
    add=((W2+5.0,0.5),(W2+5.0,-D2+3.0))
    for t in (0.25,0.55,0.85): s.win(add,t,1.0,1.1,3.0,mat='roof')
    for i in range(7):
        t=(i+0.5)/7
        if i==3:
            s.win(F,t,1.45,4.7,7.2,mat='roof')
        else:
            s.win(F,t,1.3,1.2,3.6,mat='roof'); s.win(F,t,1.3,4.7,7.2,mat='roof')
        s.win(F,t,0.9,7.8,8.28,mat='roof')  # attic vent
    for i in range(8):  # pilasters with capitals
        u=-W2+W*i/7
        s.box(u-0.36,u+0.36,D2,D2+0.4,0.4,EAVE-0.4,mat='accent')
        s.box(u-0.52,u+0.52,D2,D2+0.52,EAVE-0.95,EAVE-0.4,mat='trim')
    for seg in (Lf,Rt):
        for t in (0.18,0.5,0.82):
            s.win(seg,t,1.15,1.2,3.6,mat='roof'); s.win(seg,t,1.15,4.7,7.2,mat='roof')
    for t in (0.18,0.38,0.62,0.82):
        s.win(Bk,t,1.15,1.2,3.6,mat='roof'); s.win(Bk,t,1.15,4.7,7.2,mat='roof')
    # Centred outset entrance: projecting bay, columns, balustraded entablature.
    s.walls(-2.9,2.9,D2,D2+1.7,0,4.35)
    s.win(((-2.9,D2+1.7),(2.9,D2+1.7)),0.5,2.0,0.45,3.75,'door')
    for t in (0.16,0.84): s.win(((-2.9,D2+1.7),(2.9,D2+1.7)),t,0.9,1.2,3.5,mat='roof')
    for u in (-2.55,2.55): s.column(u,D2+2.05,0.45,4.35,0.26)
    s.box(-3.1,3.1,D2,D2+2.35,4.35,4.68,mat='trim')
    s.rail(((-3.0,D2+2.25),(3.0,D2+2.25)),4.68,5.55,n=15)
    s.rail(((-3.0,D2+0.15),(-3.0,D2+2.25)),4.68,5.55,n=6)
    s.rail(((3.0,D2+2.25),(3.0,D2+0.15)),4.68,5.55,n=6)
    s.steps(((-2.9,D2+1.7),(2.9,D2+1.7)),0.5,w=3.6,top=0.45,n=4)
    s.band(-W2,W2,-D2,D2,7.45,7.8,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,0,0.75,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

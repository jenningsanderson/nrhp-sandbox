#!/usr/bin/env python3
"""Spori, Jacob, Building (89000329), 100 E. 2nd South, Rexburg, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Three-story hip-roof grey rhyolite stone academic building, massive rectangle, sandstone string courses, narrow square-headed windows, central projecting entrance, detached stone columns, projecting cornice, second-story recessed porch balustrade four columns, third-story round-headed pair, checkered panel, pedimented gable bracketed cornice, hipped dormers all sides. Photo looking south, front north.
MATCH: Name identity a4a812b9 'Jacob Spori Building' name-sim0.70 area1268.9m2 h10.9 dist109.3m point displaced; rejected nearest Riviera Apartments named 253.8m2 dist9.3m, other named campus buildings. GERS a4a812b9-3ac0-46a8-9a94-bfb31b6530ef v2, score 17.5, dist 109.3m, area 1268.9m2, Overture 2026-12-16.0.
Frame: u width 41.15m at 0.0deg, v depth 34.26m, front facade at +v; eave 11.4m total 15.2m from nomination form/photo proportion.
Anchor = footprint ring vertex-mean (-111.782446843,43.820846930), never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000329"; NAME="Spori, Jacob, Building"; GERS="a4a812b9-3ac0-46a8-9a94-bfb31b6530ef"
ANG=0.00; EAVE=11.4; TOTAL=15.2; W=41.15; D=34.26
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-111.782446843,43.820846930)
FOOTPRINTS=[
 {'gersId': 'a4a812b9-3ac0-46a8-9a94-bfb31b6530ef', 'version': 2, 'outline': [[-111.7826716, 43.8209584], [-111.782672, 43.8208531], [-111.782672, 43.8208304], [-111.7826718, 43.8208077], [-111.782671, 43.8207016], [-111.7825408, 43.8207021], [-111.7825407, 43.8206846], [-111.7824706, 43.8206849], [-111.7824208, 43.8206851], [-111.7823598, 43.8206851], [-111.7822864, 43.8206849], [-111.7822863, 43.8207042], [-111.7821609, 43.8207038], [-111.7821597, 43.8209565], [-111.7822815, 43.8209568], [-111.7822814, 43.8209846], [-111.7823536, 43.8209848], [-111.7823536, 43.8209943], [-111.7824081, 43.8209944], [-111.7824657, 43.8209945], [-111.7824658, 43.8209847], [-111.7825416, 43.8209848], [-111.7825417, 43.8209581], [-111.7826716, 43.8209584]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001800000083609f4a17f25bc031b0332a15e94540addf4c4c17f25bc0fda8e1b611e94540addf4c4c17f25bc003c875f810e945401820764b17f25bc00ae7093a10e94540c4211b4817f25bc02fe301c00ce9454049f2012615f25bc017a133c40ce945407e92962515f25bc059aa66310ce94540374591ff13f25bc018e9ea330ce9454073edb02e13f25bc0416898350ce9454020add62e12f25bc0416898350ce94540c206fafa10f25bc018e9ea330ce94540f7a68efa10f25bc04d58d1d50ce945406f6d97ec0ef25bc0f95976d20ce94540f2ef8ee70ef25bc02578431a15e9454003b16ce610f25bc0e3b6c71c15e94540395101e610f25bc084c2fb0516e945401a7ad51412f25bc0ad41a90716e945401a7ad51412f25bc0e9595a5716e9454008686cf912f25bc07d19315816e9454079ef03eb13f25bc012d9075916e94540434f6feb13f25bc01882d20616e945409cf05c2915f25bc0ad41a90716e945406650c82915f25bc07271af2715e9454083609f4a17f25bc031b0332a15e94540",-111.782446843,43.820846930)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6 ORIENTATION: entrance pavilion centred on the LONG north front
    # (38.1m u-axis), block centred in envelope depth, pavilion enlarged.
    FV=10.2; BV=FV-20.4
    s.walls(-19.05,19.05,BV,FV,0,EAVE)
    s.roof_hip(-19.05,19.05,BV,FV,EAVE,TOTAL-1.1,4.6,over=0.55)
    s.walls(-5.5,5.5,FV-1.2,FV+2.6,0,EAVE+0.35)  # central projecting entrance, long front
    s.roof_gable(-5.5,5.5,FV-1.2,FV+2.6,EAVE+0.35,TOTAL-0.1,axis='v',over=0.35)
    s.brackets(((-5.5,FV+2.85),(5.5,FV+2.85)),EAVE+0.3,n=11)
    fr=((-19.05,FV),(19.05,FV)); bk=((19.05,BV),(-19.05,BV))
    lf=((-19.05,BV),(-19.05,FV)); rt=((19.05,FV),(19.05,BV))
    for t in (0.055,0.12,0.185,0.25,0.315,0.685,0.75,0.815,0.88,0.945):
        for h0,h1 in ((1.25,3.35),(4.65,6.85),(8.15,10.25)):
            s.win(fr,t,1.05,h0,h1,mat='roof')  # square-headed sash, dark
    for seg in (lf,rt,bk):
        for t in (0.18,0.5,0.82):
            for h0,h1 in ((1.25,3.35),(4.65,6.85),(8.15,10.25)):
                s.win(seg,t,1.0,h0,h1,mat='roof')
    pav=((-5.5,FV+2.6),(5.5,FV+2.6))
    s.win(pav,0.5,2.4,0.35,3.6,'door')
    for t in (0.16,0.84): s.win(pav,t,0.95,1.0,3.45,mat='roof')
    for u in (-4.1,4.1): s.column(u,FV+3.45,0.35,4.65,0.42)  # detached stone columns
    s.box(-5.4,5.4,FV+2.4,FV+3.9,4.65,5.05,mat='trim')
    s.rail(((-5.25,FV+3.8),(5.25,FV+3.8)),5.05,5.95,n=17)  # porch balustrade
    for u in (-4.2,-1.4,1.4,4.2): s.column(u,FV+3.55,5.05,7.9,0.2)
    s.box(-5.4,5.4,FV+2.4,FV+3.9,7.9,8.22,mat='trim')
    for t in (0.36,0.64): s.win(pav,t,1.05,5.25,7.6,mat='roof')
    for t in (0.39,0.61): s.win(pav,t,1.05,8.6,10.8,'arch',mat='roof')
    for i in range(3):  # checkered panel
        for j in range(3):
            u=-0.36+i*0.24; h=8.65+j*0.62
            s.box(u,u+0.22,FV+2.6,FV+2.76,h,h+0.58,mat='trim' if (i+j)%2 else 'accent')
    s.steps(pav,0.5,w=5.4,top=0.35,n=3)
    for h in (3.62,7.12,10.62): s.band(-19.05,19.05,BV,FV,h,h+0.44,mat='trim',off=0.12)
    for h in (1.02,4.42,7.92): s.band(-19.05,19.05,BV,FV,h,h+0.2,mat='accent',off=0.09)
    s.band(-19.05,19.05,BV,FV,0,1.0,mat='accent',off=0.09)
    s.brackets(((-19.05,FV+0.45),(19.05,FV+0.45)),EAVE+0.05,n=25)
    for u in (-14.5,-8.5,8.5,14.5): s.dormer(u,FV-0.7,'N',EAVE+0.45,w=1.7,h=1.5,depth=1.8)
    for u in (-13.5,-4.5,4.5,13.5): s.dormer(u,BV+0.7,'S',EAVE+0.45,w=1.55,h=1.4,depth=1.7)
    for v in (BV+5.0,FV-5.0):
        s.dormer(18.35,v,'E',EAVE+0.45,w=1.55,h=1.4,depth=1.7)
        s.dormer(-18.35,v,'W',EAVE+0.45,w=1.55,h=1.4,depth=1.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 15.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

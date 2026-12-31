#!/usr/bin/env python3
"""Morrill, Justin Smith, Homestead (66000795), Strafford, Orange County, VT.
Evidence: 1848-51 Justin Smith Morrill Gothic Revival 1.5-story house, horizontal flush-boarding, steep slate gable roof, irregular plan projecting front bay + rear ell, lathe/bandsaw cut-out gable decoration, carved finials on gable peaks and two front dormers, later SE library + dining extension + front porch with crenelated parapets, low brick foundation (Sec.7). Photos viewed: front/south elevation with bay windows, porch arch, dormers, two chimneys; rear/northwest with ell. Carriage shed east and horse barn north are separate candidates, not modelled.
Match: REASSIGNED to named 'Justin Smith Morrill Homestead' 13e35269 score 55.3 dist 33.0m area 266m2; top candidate 66c90e7b (56.7, 13.3m, 106m2, unnamed) explicitly rejected - too small for house+ell, consistent with outbuilding; 3328dc70/338740ba/a0003459 rejected as barn/sheds/library site.
Footprint problem: irregular merged house+ell+library outline; internal partition inferred from photos; anchor from named footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -60.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='66000795'; NAME='Morrill, Justin Smith, Homestead'; GERS='13e35269-d4d6-47df-8fb8-5262a2a2608a'
ANG=-60.0; EAVE=4.8; TOTAL=10.6
WALL=[0.89, 0.84, 0.73]; ROOF=[0.32, 0.34, 0.38]; ACCENT=[0.5, 0.32, 0.24]; TEXTURE='clapboard'
ANCHOR=(-72.375146175, 43.863397875000004)
FOOTPRINTS=[
 {'gersId': '13e35269-d4d6-47df-8fb8-5262a2a2608a', 'version': 1, 'outline': [[-72.3752671, 43.8633723], [-72.3752075, 43.8632944], [-72.3750476, 43.863358], [-72.3750788, 43.8633988], [-72.3750161, 43.8634238], [-72.3750796, 43.8635067], [-72.3752539, 43.8634374], [-72.3752188, 43.8633916], [-72.3752671, 43.8633723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000f2704c60041852c0db62c8fb82ee4540b16d5166031852c0f4684f6e80ee45405f1ca6c7001852c0b75ed38382ee454011db824a011852c0ecb314da83ee45404d3e8743001852c045cbcbab84ee454065d9dd4d011852c03e30366387ee4540930cef28041852c05792e11d85ee45400ab6b695031852c010d2ae9d83ee4540f2704c60041852c0db62c8fb82ee4540',-72.375146175,43.863397875000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.5,3.5,-6,6,0,4.8)
    s.roof_gable(-6.5,3.5,-6,6,4.8,9.8,axis="v")
    s.walls(3.5,7.5,-1,6,0,4.2)
    s.roof_gable(3.5,7.5,-1,6,4.2,7.6,axis="v")
    s.walls(-5.5,-1.5,-8.2,-6,0,3.4)
    s.walls(0.5,5.5,-7.6,-5.2,0,3.1)
    s.win(((-6.5,-6),(3.5,-6)),0.32,1.3,0.15,2.6,"door")
    for u in (-5.2,-0.4,2.4): s.win(((-6.5,-6),(3.5,-6)),(u+6.5)/10,1.05,0.9,3.1,"arch")
    for u in (-4.55,-3.5,-2.45): s.win(((-5.5,-8.2),(-1.5,-8.2)),(u+5.5)/4,0.78,0.7,2.9,"arch")  # projecting bay windows
    for x in (-6.5,3.5):
        for v in (-3.5,0.5,4.2): s.win(((x,-6),(x,6)),(v+6)/12,1.0,0.9,3.0,"arch")
    for v in (1,3.8): s.win(((7.5,-1),(7.5,6)),(v+1)/7,1.0,0.9,2.9,"arch")
    s.win(((0.5,-7.6),(5.5,-7.6)),0.5,1.7,0.7,2.6,"arch")
    s.dormer(-4.2,-4.6,"S",5.6,w=1.15,h=1.6,depth=1.7); s.dormer(0.8,-4.6,"S",5.6,w=1.15,h=1.6,depth=1.7)
    s.steps(((-6.5,-6),(3.5,-6)),0.32,w=1.9,top=0.5,n=3)

    s.band(-6.5,3.5,-6,6,0,0.5,mat="accent",off=0.05)
    s.band(-6.5,3.5,-6,6,4.45,4.8,mat="trim",off=0.1)
    for u in (-5.5,-4.5,-3.5,-2.5,-1.5):
        s.box(u-0.28,u+0.28,-8.35,-8.05,3.4,3.85,mat="trim")
    s.box(-5.7,-1.3,-8.35,-8.05,3.3,3.45,mat="trim")
    for u in (0.7,1.7,2.7,3.7,4.7):
        s.box(u-0.28,u+0.28,-7.75,-7.45,3.1,3.55,mat="trim")
    s.box(0.3,5.7,-7.75,-7.45,3.0,3.15,mat="trim")
    s.cone(-1.5,-6.1,0.22,9.7,10.6,mat="trim",seg=6); s.cone(-1.5,6.1,0.22,9.7,10.6,mat="trim",seg=6)
    s.chimney(-4.2,0.5,7.6,10.4,w=0.85,mat="accent"); s.chimney(1.2,2.5,7.6,10.4,w=0.85,mat="accent")

    # --- stage-5 fix: Gothic cut-out gable trim, finials, bay/porch/library ---
    for v,sg in ((-6.18,-1),(6.18,1)):  # lathe/bandsaw bargeboard along main gable slopes + pendants
        for i in range(11):
            f=i/10; u=-6.5+5*f; h=4.85+4.95*f
            s.box(u-0.16,u+0.16,v-0.09,v+0.09,h-0.16,h+0.16,mat="trim"); s.box(u-0.07,u+0.07,v-0.07,v+0.07,h-0.55,h-0.18,mat="trim")
            u2=3.5-5*f; s.box(u2-0.16,u2+0.16,v-0.09,v+0.09,h-0.16,h+0.16,mat="trim"); s.box(u2-0.07,u2+0.07,v-0.07,v+0.07,h-0.55,h-0.18,mat="trim")
    for v in (-6.1,6.1):  # carved gable finials: stem + ball + spike
        s.cyl(-1.5,v,0.13,9.65,10.25,mat="trim",seg=6); s.cyl(-1.5,v,0.2,10.2,10.5,mat="trim",seg=6); s.cone(-1.5,v,0.14,10.45,11.05,mat="trim",seg=6)
    for u in (-4.2,0.8):  # dormer finials + pointed hood over dormer sash
        s.cone(u,-4.75,0.15,7.55,8.25,mat="trim",seg=6); s.win(((u-0.58,-4.6),(u+0.58,-4.6)),0.5,0.72,5.85,7.05,"gothic")
    s.box(-5.65,-1.35,-8.35,-5.95,3.32,3.55,mat="roof")  # bay/porch flat roof under crenellation
    s.box(0.35,5.65,-7.75,-5.05,3.02,3.25,mat="roof")  # library roof under crenellation
    for u in (-5.5,-1.5): s.win(((u,-8.2),(u,-6)),0.5,0.85,0.7,2.9,"arch")  # bay side windows
    for v in (-7.6,-5.2): s.win(((5.5,v),(0.5,v)),0.5,1.1,0.7,2.6,"arch") if v==-7.6 else None
    s.win(((5.5,-7.6),(5.5,-5.2)),0.5,0.95,0.7,2.6,"arch")  # library side window
    for u in (-5.2,-0.4,2.4):  # hood moldings over front Gothic windows
        s.box(u-0.68,u+0.68,-6.2,-6.02,3.08,3.28,mat="trim")
    for x in (-6.5,3.5):
        o=0.1 if x>0 else -0.1
        for v in (-3.5,0.5,4.2): s.box(x+o-0.09,x+o+0.09,v-0.65,v+0.65,2.98,3.18,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 4.8m, steep slate ridge 9.8m, finials/chimneys to 10.6m; Overture height 9.7m near ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

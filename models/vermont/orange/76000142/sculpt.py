#!/usr/bin/env python3
"""Well River Graded School (76000142), Wells River, Orange County, VT.
Evidence: Wells River Graded School, rectangular one-story+full basement+attic behind mansard, ~62x40ft, west front to US5, one-story mansard pavilion ~10ft projecting center front with pyramid cupola (Sec.7). Brick common bond, granite water table/ashlar basement front, quoins, brick frieze/corbels, dentilated mansard cornice on brackets, gray slate mansard with two red decorative bands (imbricated+diamond), pedimented dormers each elevation, front 5 bays, entrances either side of pavilion with mansard porches+canopies, paired pavilion windows, date plaque 1874. Sides 4 bays mirror. Photo 1 west facade viewed.
Match: score 35.8, 4.2m nearest; second candidate 6db24e98 (17.6, 22.4m, 210m2) considered for size but rejected - farther SE and L-shaped, while chosen contains NRHP point vicinity; identity held pending judge.
Footprint problem: merged/oversize ML outline 454m2 vs documented ~230m2; documented school modelled inside outline, offset inferred.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -121.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='76000142'; NAME='Well River Graded School'; GERS='66a644c2-7841-4af9-b044-01eabe6e0d92'
ANG=-121.0; EAVE=6.8; TOTAL=15.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.62, 0.3, 0.24]; TEXTURE='brick'
ANCHOR=(-72.0450381375, 44.1518187875)
FOOTPRINTS=[
 {'gersId': '66a644c2-7841-4af9-b044-01eabe6e0d92', 'version': 2, 'outline': [[-72.0447938, 44.1517567], [-72.0449252, 44.1519296], [-72.0452817, 44.15195], [-72.0452891, 44.1518828], [-72.0449788, 44.1518651], [-72.0449175, 44.1517841], [-72.0450816, 44.1517202], [-72.0450374, 44.1516618], [-72.0447938, 44.1517567]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000001184d0e6dd0252c075b977c36c1346400a31f20de00252c0aea5db6d72134640de2637e5e50252c04850fc187313464061d74004e60252c0976945e570134640dac0c2eee00252c0aff3ca50701346402861a6eddf0252c0c2c650a96d134640b069ef9de20252c0409248916b13464033068ce4e10252c0b88663a7691346401184d0e6dd0252c075b977c36c134640',-72.0450381375,44.1518187875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.45,9.45,-6.1,6.1,0,6.8)
    s.roof_hip(-9.45,9.45,-6.1,6.1,6.8,9.8,inset=1.6)  # steep slate mansard slope
    s.roof_hip(-7.9,7.9,-4.55,4.55,9.8,10.8,inset=3.2)  # shallow hip above mansard break
    s.walls(-2.6,2.6,-8.6,-6.1,0,7.6)
    s.roof_hip(-2.6,2.6,-8.6,-5.4,7.6,9.9,inset=0.85)  # pavilion mansard
    for u in (-5.2,5.2):
        s.win(((-9.45,-6.1),(9.45,-6.1)),(u+9.45)/18.9,1.7,0.4,3.2,"door")
        s.win(((-9.45,-6.1),(9.45,-6.1)),(u+9.45)/18.9,1.25,4.0,6.2)
    for u in (-8.2,8.2): s.win(((-9.45,-6.1),(9.45,-6.1)),(u+9.45)/18.9,1.25,1.2,4.6)
    s.win(((-2.6,-8.6),(2.6,-8.6)),0.38,0.95,1.2,4.8); s.win(((-2.6,-8.6),(2.6,-8.6)),0.62,0.95,1.2,4.8)
    for x in (-9.45,9.45):
        for v in (-3.8,-0.6,2.6,5.0):
            s.win(((x,-6.1),(x,6.1)),(v+6.1)/12.2,1.15,1.2,4.6); s.win(((x,-6.1),(x,6.1)),(v+6.1)/12.2,1.05,0.15,1.0)
    for u in (-6.5,-2.2,2.2,6.5): s.win(((-9.45,6.1),(9.45,6.1)),(u+9.45)/18.9,1.15,1.2,4.6)
    s.dormer(-5.6,-5.2,"S",7.3,w=1.5,h=1.9,depth=1.9); s.dormer(5.6,-5.2,"S",7.3,w=1.5,h=1.9,depth=1.9)
    s.dormer(0,-7.7,"S",8.1,w=2.0,h=1.9,depth=1.8)
    s.dormer(-8.6,0,"W",7.3,w=1.5,h=1.9,depth=1.9); s.dormer(8.6,0,"E",7.3,w=1.5,h=1.9,depth=1.9)
    s.steps(((-9.45,-6.1),(9.45,-6.1)),0.225,w=2.2,top=0.7,n=4); s.steps(((-9.45,-6.1),(9.45,-6.1)),0.775,w=2.2,top=0.7,n=4)

    s.band(-9.45,9.45,-6.1,6.1,0,1.15,mat="accent",off=0.07)
    s.band(-9.45,9.45,-6.1,6.1,6.25,6.8,mat="trim",off=0.14)
    s.brackets(((-9.45,-6.1),(9.45,-6.1)),6.25,n=14); s.brackets(((-9.45,6.1),(9.45,6.1)),6.25,n=14)
    for u in (-5.2,5.2):  # mansard entrance porches + gable canopies over steps
        s.roof_hip(u-1.4,u+1.4,-7.85,-6.0,3.8,4.75,inset=0.8)
        s.box(u-1.4,u+1.4,-7.85,-6.0,3.5,3.82,mat="trim")
        s.box(u-0.22,u+0.22,-7.85,-7.45,0.55,3.55,mat="trim")  # square column on pedestal
        s.box(u-0.36,u+0.36,-7.92,-7.38,0.35,0.72,mat="accent")
        for du in (-1.25,1.25): s.box(u+du-0.16,u+du+0.16,-7.75,-7.45,0.55,3.55,mat="trim")  # pilasters
        for du in (-1.32,1.32): s.box(u+du-0.07,u+du+0.07,-7.85,-6.1,0.7,1.65,mat="trim")  # solid wainscot railing
        s.roof_gable(u-1.05,u+1.05,-9.15,-7.75,3.15,3.95,axis="v")  # canopy over steps
    s.box(-0.85,0.85,-8.78,-8.58,5.15,5.75,mat="trim")
    s.walls(-0.95,0.95,-7.6,-6.4,9.7,12.3,mat="accent")  # open cupola core, arched openings
    for du in (-1.18,1.18):
        for dv in (-7.82,-6.18): s.box(du-0.17,du+0.17,dv-0.17,dv+0.17,9.7,12.3,mat="trim")  # corner columns
    for seg in (((-1.25,-7.9),(1.25,-7.9)),((-1.25,-6.1),(1.25,-6.1)),((-1.25,-7.9),(-1.25,-6.1)),((1.25,-7.9),(1.25,-6.1))):
        s.win(seg,0.5,1.25,10.2,12.0,"arch")
    s.pyramid(0,-7.0,1.65,1.35,12.3,15.0,mat="roof")
    s.box(-0.07,0.07,-7.07,-6.93,15.0,15.6,mat="accent")
    s.chimney(-7.8,3.8,8.6,11.2,w=0.85,mat="accent"); s.chimney(7.8,3.8,8.6,11.2,w=0.85,mat="accent")

    # --- stage-5 fix: mansard red bands, quoins/frieze/dentils, dormer ornament ---
    s.band(-8.92,8.92,-5.57,5.57,7.62,7.98,mat="accent",off=0.16)  # lower red imbricated band on mansard slope
    s.band(-8.42,8.42,-5.07,5.07,8.72,9.08,mat="accent",off=0.16)  # upper red diamond band
    for i in range(17):  # diamond motifs, front upper band; scallops, lower band
        u=-8+i*1.0; s.box(u-0.16,u+0.16,-5.42,-5.2,8.8,9.0,mat="trim"); s.box(u-0.2,u+0.2,-5.92,-5.7,7.68,7.9,mat="trim")
    s.band(-2.18,2.18,-8.18,-5.82,8.25,8.58,mat="accent",off=0.14)  # pavilion mansard red band
    s.band(-9.45,9.45,-6.1,6.1,5.78,6.28,mat="wall",off=0.1)  # brick frieze
    for i in range(19):  # corbels + dentils under mansard cornice, front/rear
        u=-8.6+i*0.95
        for v in (-6.32,6.32): s.box(u-0.14,u+0.14,v-0.1,v+0.1,5.82,6.28,mat="accent"); s.box(u-0.11,u+0.11,v-0.12,v+0.12,6.42,6.78,mat="trim")
    for u in (-9.45,9.45):  # staggered quoins at outside corners
        for v in (-6.1,6.1):
            for i in range(6): s.box(u-0.34,u+0.34,v-0.34,v+0.34,1.25+i*0.92,1.62+i*0.92,mat="trim" if i%2 else "accent")
    for u in (-5.6,5.6):  # pedimented front dormers: Tuscan pilasters + pediment + dentils
        for du in (-0.92,0.92): s.box(u+du-0.13,u+du+0.13,-5.55,-5.28,7.35,9.15,mat="trim")
        for i,w in enumerate((2.15,1.55,0.95)): s.box(u-w/2,u+w/2,-5.58,-5.3,9.18+i*0.26,9.4+i*0.26,mat="trim")
        for du in (-0.6,-0.2,0.2,0.6): s.box(u+du-0.09,u+du+0.09,-5.58,-5.32,8.92,9.16,mat="trim")
    for x,sg in ((-8.6,-1),(8.6,1)):  # side dormer pilasters/pediments
        for dv in (-0.92,0.92): s.box(x+sg*0.55,x+sg*0.82,dv-0.13,dv+0.13,7.35,9.15,mat="trim")
        for i,w in enumerate((2.15,1.55,0.95)): s.box(x+sg*0.55,x+sg*0.85,-w/2,w/2,9.18+i*0.26,9.4+i*0.26,mat="trim")
    for u in (-8.2,-5.2,5.2,8.2):  # granite lintels/sills + recessed brick panel below front windows
        s.box(u-0.85,u+0.85,-6.34,-6.12,4.62,4.9,mat="trim"); s.box(u-0.8,u+0.8,-6.34,-6.12,1.0,1.22,mat="trim")
    s.band(-1.5,1.5,-8.25,-5.75,11.15,11.45,mat="accent",off=0.12)  # cupola pyramid red band
    for v,sg in ((-8.62,-1),(-5.38,1)): s.box(-0.42,0.42,v-0.1,v+0.1,12.35,13.15,mat="trim")  # blind gablets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement+first story eave 6.8m, slate mansard to 9.8m, shallow hip 10.8m, pavilion cupola to 15.2m from photo; Overture height 3.2m is not usable.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

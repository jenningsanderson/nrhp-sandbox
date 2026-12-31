#!/usr/bin/env python3
"""Sacred Heart Catholic Church (98000855), 727 4th St., Alamosa.
Evidence (text+photos): 1928 Mission/Spanish Colonial Revival tan stuccoed-brick church 78x138ft two-story basement modified cruciform intersecting gables polygonal apse roof shed/hip extensions, unfinished twin towers, rectory+arcade excluded. Photo 1 viewed: twin-tower Mission front 3 arched doors.
MATCH: dist1.3m named score63.7; chosen GERS d60b7900-a0bb-4a6f-8004-10b3f9837983 v3 score63.7 dist1.3m area985.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.0m at 1.2deg, v depth 41.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='98000855'; NAME='Sacred Heart Catholic Church'; GERS='d60b7900-a0bb-4a6f-8004-10b3f9837983'
ANG=1.2; EAVE=9.0; TOTAL=12.5; W=32.0; D=41.9
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/brick'
ANCHOR=(-105.86819585789473, 37.46963814210526)
FOOTPRINTS=[{"gersId":'d60b7900-a0bb-4a6f-8004-10b3f9837983',"version":3,"outline":[[-105.8680377, 37.4696113], [-105.8680407, 37.4697246], [-105.8680421, 37.4697777], [-105.8680757, 37.4697771], [-105.8680764, 37.4698037], [-105.8683008, 37.4698], [-105.8683004, 37.4697854], [-105.8684042, 37.4697836], [-105.8684027, 37.4697253], [-105.8683369, 37.4697264], [-105.868334, 37.4696168], [-105.8683032, 37.4696174], [-105.8683004, 37.4695118], [-105.868298, 37.4694213], [-105.8681818, 37.4694233], [-105.8680469, 37.4694256], [-105.8680486, 37.4694919], [-105.8680938, 37.4694912], [-105.868097, 37.4696103], [-105.8680377, 37.4696113]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000140000007c4cffed8d775ac080aa1b391cbc4240348694fa8d775ac0379089ef1fbc424046c373008e775ac0eff1f8ac21bc4240f37c618d8e775ac07274f0a721bc42407c1b51908e775ac01885138722bc4240cdc5843d92775ac095d4096822bc4240a346d73b92775ac0b39190ed21bc424061ad35ef93775ac03c1977de21bc42408510ebe893775ac049cd68f51fbc42403edaeed492775ac0ae08a3fe1fbc42405000c5c892775ac07ad33e671cbc4240c7c0954792775ac0f750476c1cbc4240a346d73b92775ac0050b71f618bc4240a94bc63192775ac0ddc545ff15bc4240e07e654a90775ac07ebd0c1016bc42403ab995148e775ac0ddf3572316bc4240ab15b71b8e775ac0531e824f18bc424010374cd98e775ac041e1a24918bc42405e30b8e68e775ac0b02eb8301cbc42407c4cffed8d775ac080aa1b391cbc4240',-105.86819585789473,37.46963814210526)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,11.6,axis="v",over=0.4)
    s.prism([(-2.1,D2-2.4),(2.1,D2-2.4),(2.1,D2+0.35),(-2.1,D2+0.35)],0,12.5,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,2.4,1.65,10.9,12.5,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,4.05,"arch")
    s.win(F,0.31,1.25,0.9,4.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,4.05,"arch")
    s.win(F,0.88,1.25,0.9,4.05,"arch")
    s.win(Bk,0.12,1.05,0.9,4.05,"arch")
    s.win(Bk,0.373,1.05,0.9,4.05,"arch")
    s.win(Bk,0.627,1.05,0.9,4.05,"arch")
    s.win(Bk,0.88,1.05,0.9,4.05,"arch")
    s.win(Lf,0.18,1.0,0.9,4.05,"arch"); s.win(Rt,0.18,1.0,0.9,4.05,"arch")
    s.win(Lf,0.308,1.0,0.9,4.05,"arch"); s.win(Rt,0.308,1.0,0.9,4.05,"arch")
    s.win(Lf,0.436,1.0,0.9,4.05,"arch"); s.win(Rt,0.436,1.0,0.9,4.05,"arch")
    s.win(Lf,0.564,1.0,0.9,4.05,"arch"); s.win(Rt,0.564,1.0,0.9,4.05,"arch")
    s.win(Lf,0.692,1.0,0.9,4.05,"arch"); s.win(Rt,0.692,1.0,0.9,4.05,"arch")
    s.win(Lf,0.82,1.0,0.9,4.05,"arch"); s.win(Rt,0.82,1.0,0.9,4.05,"arch")
    s.win(F,0.12,1.25,5.5,8.55,"arch")
    s.win(F,0.31,1.25,5.5,8.55,"arch")
    s.win(F,0.5,1.25,5.5,8.55,"arch")
    s.win(F,0.69,1.25,5.5,8.55,"arch")
    s.win(F,0.88,1.25,5.5,8.55,"arch")
    s.win(Bk,0.12,1.05,5.5,8.55,"arch")
    s.win(Bk,0.373,1.05,5.5,8.55,"arch")
    s.win(Bk,0.627,1.05,5.5,8.55,"arch")
    s.win(Bk,0.88,1.05,5.5,8.55,"arch")
    s.win(Lf,0.18,1.0,5.5,8.55,"arch"); s.win(Rt,0.18,1.0,5.5,8.55,"arch")
    s.win(Lf,0.308,1.0,5.5,8.55,"arch"); s.win(Rt,0.308,1.0,5.5,8.55,"arch")
    s.win(Lf,0.436,1.0,5.5,8.55,"arch"); s.win(Rt,0.436,1.0,5.5,8.55,"arch")
    s.win(Lf,0.564,1.0,5.5,8.55,"arch"); s.win(Rt,0.564,1.0,5.5,8.55,"arch")
    s.win(Lf,0.692,1.0,5.5,8.55,"arch"); s.win(Rt,0.692,1.0,5.5,8.55,"arch")
    s.win(Lf,0.82,1.0,5.5,8.55,"arch"); s.win(Rt,0.82,1.0,5.5,8.55,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,7.9,10.3,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.32,4.55,mat="trim",off=0.06)
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],12.3,13.6,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],12.9,13.1,mat="trim",cap="trim")  # cross arm
    s.prism([(-16.0,D2-0.25),(-15.2,D2-0.25),(-15.2,D2+0.65),(-16.0,D2+0.65)],0,6.5,mat="wall",cap="wall")  # buttress
    s.prism([(15.2,D2-0.25),(16.0,D2-0.25),(16.0,D2+0.65),(15.2,D2+0.65)],0,6.5,mat="wall",cap="wall")  # buttress
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

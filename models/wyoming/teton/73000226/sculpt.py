#!/usr/bin/env python3
"""Old Faithful Inn, Yellowstone (73000226, NHL). Description + continuation sheets read, photos viewed 2026-12-31: nearly 700 ft log/wood-frame rustic inn facing north; 1903 Old House central core 7 stories, massive gable roof 6 of 7 stories, widow's walk with 5 flagstaffs, 3 stories of dormers, outlookers on gnarled brackets, porte-cochere + 2nd-story porch on battered log-cribbing piers, log 1st story/shingle upper, diamond-pattern shingle courses, multi-light casements; dining/kitchen S; 1913-14 east wing 3 stories flat roof shed extensions, cedar shingles, log-cribbing corners; 1927 west wing 4 stories Y-plan, flat roof mansard edge, shed dormers. Named point-in-footprint 8,412.5 m2. Stage-5 fix (judge mean 2.50): west mansard edge + shed dormers both faces + floor bands/log corners/stair bay, east floor bands/shed extensions/log corners/fire-escape stairs, original side-wing cross gables/dormers, enlarged Old House dormers/casements/outlookers/widow's-walk flagstaffs, battered log-cribbing porte piers + porch, log/shingle/stone differentiation, larger lobby glass/door. Pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'f9a3289a-1ac3-4dfb-baa1-28a546401788', 'version': 2, 'outline': [[-110.8305003, 44.4597896], [-110.8305516, 44.4597622], [-110.8305599, 44.459794], [-110.8305623, 44.4598031], [-110.8305642, 44.4598101], [-110.8305708, 44.4598353], [-110.8305342, 44.4598407], [-110.8305893, 44.460029], [-110.8307624, 44.4600007], [-110.8307528, 44.4599673], [-110.8308016, 44.4599602], [-110.8310091, 44.4599293], [-110.8310354, 44.4600198], [-110.831059, 44.4600163], [-110.8310783, 44.4600826], [-110.8314332, 44.4600301], [-110.8313863, 44.4598685], [-110.8315106, 44.4598501], [-110.8315209, 44.4598854], [-110.8316845, 44.4598612], [-110.8316699, 44.4598111], [-110.8317259, 44.4598028], [-110.8317536, 44.4598166], [-110.8317417, 44.4598342], [-110.8318128, 44.4598588], [-110.8318222, 44.4598449], [-110.8318373, 44.4598501], [-110.8318551, 44.4598238], [-110.8318731, 44.4598466], [-110.8319318, 44.4598616], [-110.8319945, 44.4598382], [-110.8324511, 44.4598726], [-110.8324743, 44.4598839], [-110.8326429, 44.4601725], [-110.8327125, 44.4601501], [-110.8327295, 44.460177], [-110.8327532, 44.4601694], [-110.8327761, 44.460162], [-110.8327591, 44.4601351], [-110.8328273, 44.4601131], [-110.832667, 44.4598375], [-110.8327971, 44.4597011], [-110.8327574, 44.4596799], [-110.8327911, 44.4596466], [-110.8327389, 44.4596196], [-110.8327051, 44.459653], [-110.8326308, 44.4596154], [-110.8325175, 44.4597365], [-110.832482, 44.4597499], [-110.8320199, 44.4597156], [-110.8320249, 44.4596768], [-110.8319439, 44.4596684], [-110.8319092, 44.4597459], [-110.8317022, 44.4596557], [-110.8315106, 44.4596784], [-110.8315045, 44.4596563], [-110.8316875, 44.4596308], [-110.8316621, 44.459538], [-110.8317583, 44.4595245], [-110.8317014, 44.4593166], [-110.8312271, 44.4593827], [-110.8312121, 44.4593278], [-110.8309751, 44.4593608], [-110.8310136, 44.4595015], [-110.8309807, 44.4595076], [-110.8309244, 44.4595291], [-110.8308875, 44.4595698], [-110.8308848, 44.4596201], [-110.830913, 44.4596674], [-110.8309673, 44.4596926], [-110.8309696, 44.4596799], [-110.8310092, 44.459682], [-110.8310072, 44.4597053], [-110.8309731, 44.4597068], [-110.8309722, 44.4597239], [-110.8309715, 44.4597372], [-110.8309705, 44.4597577], [-110.83097, 44.459767], [-110.8306763, 44.459812], [-110.8306663, 44.4597706], [-110.8306642, 44.4597617], [-110.8306625, 44.4597545], [-110.8306515, 44.4597088], [-110.8306911, 44.4596876], [-110.8303616, 44.4593737], [-110.8303472, 44.45936], [-110.8303329, 44.4593463], [-110.830054, 44.4590806], [-110.8300382, 44.4590656], [-110.8298475, 44.4591676], [-110.8298619, 44.4591813], [-110.8305003, 44.4597896]]},
]
import math, sys
from pathlib import Path
REF="73000226"; NAME="Old Faithful Inn"
GERS="f9a3289a-1ac3-4dfb-baa1-28a546401788"
ANG=0; EAVE=7.0; TOTAL=27.0
WALL=[0.52, 0.39, 0.27, 1]; ROOF=[0.43, 0.33, 0.27, 1]; ACCENT=[0.17, 0.21, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-110.83141545164835, 44.45973841648352)
WKB="0103000000010000005c0000005df4baea26b55bc03d85b762da3a4640fee8e5c127b55bc0f077de7cd93a46409ef7b5e427b55bc0d272a087da3a464098f2c6ee27b55bc0ba8cf6d3da3a46409e0ebff627b55bc06cefae0edb3a4640cec06d1228b55bc0ef8513e2db3a464069cdea7827b55bc054ef5f0fdc3a464015fa056028b55bc0151bf33ae23a4640c6af0e362bb55bc08d518d4de13a4640dec3ca0d2bb55bc05e5d5f35e03a4640ba5d79da2bb55bc0163bd0f9df3a46406bcbca402fb55bc070fc9af6de3a46405f341aaf2fb55bc09841c6ede13a4640f982161230b55bc03f106ad0e13a464094ba096330b55bc0b53a94fce33a4640c1b3983336b55bc07a562d44e23a4640eb35e26e35b55bc0f4fa93f8dc3a4640c0513c7837b55bc0fa473a5edc3a464031dc6fa337b55bc035745886dd3a4640c405a0513ab55bc0835957bbdc3a4640536463143ab55bc03d6b1217db3a46401def44ff3ab55bc0fb4d72d1da3a4640239573733bb55bc037943545db3a46400b0e8a413bb55bc08a4ad9d8db3a46403a19c16b3cb55bc08f6335a7dc3a46408e452e933cb55bc0bf5d9b32dc3a4640f3c583d23cb55bc0fa473a5edc3a4640b1602c1d3db55bc013769b81db3a464004bbab683db55bc0a116de40dc3a46402860e05e3eb55bc0d757b2bedc3a4640ebfcdb653fb55bc0cb3967fadb3a46403b81fae046b55bc0caa9f81add3a4640ac50494247b55bc07d3ac379dd3a4640c82f72054ab55bc06002b7eee63a46401b9e5e294bb55bc02560cf32e63a4640863aac704bb55bc08aaf7614e73a4640ebe813d44bb55bc05acfb5d4e63a4640fd9820344cb55bc0546ea296e63a464092fcd2ec4bb55bc0f01efbb4e53a4640d32de00a4db55bc0087b6efce43a4640575d876a4ab55bc0b9fc87f4db3a4640082d358c4cb55bc0b537537cd73a464021a0b1e54bb55bc074907ccad63a464097b90a734cb55bc0da5b25b3d53a4640d96619984bb55bc0e14ca7d0d43a464098ed540a4bb55bc01041d5e8d53a46401ce9b1d249b55bc075de6badd43a464040f67af747b55bc0852348a5d83a46408e20956247b55bc06d6bb015d93a4640c20765d03fb55bc003bbf5f5d73a46404abd5de53fb55bc06e5d7bb0d63a4640d4a6a0913eb55bc09880046ad63a464075cf15003eb55bc02c7c22f4d83a4640b840dd9b3ab55bc0c2757bffd53a4640c0513c7837b55bc0bc56e7bdd63a4640847ea65e37b55bc03ff38304d63a46407d3f355e3ab55bc0fe1d9b2ed53a4640a734acf339b55bc077a22424d23a46404d2b2a873bb55bc0fa9ae5b2d13a4640654282983ab55bc045c1e7e2ca3a4640228326d332b55bc0916c640dcd3a464087623c9432b55bc06292db40cb3a464095922fb22eb55bc03e88ae55cc3a464000a2aa532fb55bc0427bf5f1d03a4640dc86acc92eb55bc0b9212125d13a4640b3dc88dd2db55bc0b8077cd9d13a4640efc9c3422db55bc0589de62ed33a464096af70372db55bc0c90ad9d4d43a46408f34b8ad2db55bc0c804a161d63a4640e86278912eb55bc04a9b0535d73a464018fe1d9b2eb55bc074907ccad63a4640352b36412fb55bc0aa471adcd63a464065afd2382fb55bc021a68e9fd73a4640c416cca92eb55bc0d9df23acd73a4640a7b805a62eb55bc044d8953bd83a46401e1a16a32eb55bc0976027abd83a4640365ce49e2eb55bc0c6ca1e57d93a4640417dcb9c2eb55bc0d86322a5d93a4640fc83edcc29b55bc078279f1edb3a4640eb18fca229b55bc0c65455c3d93a4640503d2d9a29b55bc008baac78d93a4640dfe00b9329b55bc02cd8463cd93a4640e5b7e86429b55bc07ad7eabcd73a464002e5000b2ab55bc03930140bd73a4640acf6faa424b55bc03e12e5c1cc3a4640d014956824b55bc0978bf84ecc3a4640be929a2c24b55bc0f1040cdccb3a46407ffacf9a1fb55bc0319d3127c33a464091db8a581fb55bc0fc5b5da9c23a4640b64ab0381cb55bc000b10001c63a4640922c16751cb55bc0a637ed73c63a46405df4baea26b55bc03d85b762da3a4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m: building faces north (+v). Central Old House x -30..30,
# y -22..12, massive N-S gable (ridge 27 m, lobby 92 ft); dining S
# x -22..15, y -40..-22; west wing x -108..-40, y -10..14 + NW Y-arm
# x -108..-82, y 14..46; east wing diagonal SE prism to (124,-63).
EAST=[(35.0,5.0),(60.0,-3.0),(124.0,-63.0),(109.0,-74.0),(83.0,-40.0),(57.0,-6.0)]
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=3.0); s.B.c=s.T(0,0)
    s.box(-30,30,-22,12,0,7.0,"wall")                                # Old House core, log 1st story
    s.roof_gable(-30,30,-22,12,7.0,27.0,axis="v",over=1.6)           # massive main gable
    s.box(-22,15,-40,-22,0,6.5,"wall")                               # dining/kitchen S
    s.roof_gable(-22,15,-40,-22,6.5,12.5,axis="u",over=0.8)
    s.box(-46,-30,-8,12,0,10.5,"wall"); s.box(30,46,-8,12,0,10.5,"wall")  # original side wings
    s.roof_gable(-46,-30,-8,12,10.5,14.5,axis="v",over=0.7)
    s.roof_gable(30,46,-8,12,10.5,14.5,axis="v",over=0.7)
    for cx in (-38,38):                                              # side-wing cross gables (multiple gables)
        s.roof_gable(cx-7,cx+7,-2,12.5,10.5,14.2,axis="v",over=0.55)
        s.roof_gable(cx-7,cx+7,-8,4,10.5,13.8,axis="v",over=0.55)
    s.box(-108,-46,-10,14,0,12.0,"wall")                             # 1927 west wing, 4 stories
    s.box(-108,-82,14,46,0,12.0,"wall")                              # west Y-arm NW
    s.box(-110,-104,-12,16,0,12.6,"wall")                            # west log-corner stair bay
    # Mansard edge: stepped sloped bands under a flat roof cap (not a slab)
    s.box(-109,-45,-11,15,12.0,13.1,"roof"); s.box(-108.2,-45.8,-10.2,14.2,13.1,14.3,"roof")
    s.box(-109,-81,13,47,12.0,13.1,"roof"); s.box(-108.2,-81.8,13.8,46.2,13.1,14.3,"roof")
    s.box(-107,-47,-9,13,14.3,14.55,"roof")                          # flat roof cap / parapet line
    s.prism(EAST,0,10.0,mat="wall",cap="roof")                       # 1913-14 east wing, 3 stories
    s.box(-17,17,11.5,21.5,5.7,6.15,"roof")                          # porte-cochere roof, N
    s.box(-16,16,12,20.5,6.15,6.45,"trim")                           # 2nd-story porch deck above
    N=((-30,12),(30,12))
    s.win(N,0.5,3.2,0.1,4.2,"door")                                  # plank front door, enlarged
    for t in (0.14,0.29,0.71,0.86): s.win(N,t,4.6,0.7,5.2,"rect")    # lobby plate glass, enlarged
    for h0,n in ((8.2,5),(13.2,5),(18.2,3),(22.2,1)):               # gable-end casement tiers, enlarged
        for i in range(n):
            t=0.5 if n==1 else 0.26+0.48*i/(n-1)
            s.win(N,t,2.3,h0,h0+3.1,"rect")
    for face in ("E","W"):                                           # 3 stories of dormers, main slopes, enlarged
        for u in (-19,-9,1,11,21):
            if face=="E": s.dormer(25.5,u-2,"E",9.0,w=2.9,h=3.1,depth=3.0)
            else: s.dormer(-25.5,u-2,"W",9.0,w=2.9,h=3.1,depth=3.0)
        for u in (-14,2,16):
            if face=="E": s.dormer(18.0,u-2,"E",14.2,w=2.6,h=2.9,depth=2.8)
            else: s.dormer(-18.0,u-2,"W",14.2,w=2.6,h=2.9,depth=2.8)
        for u in (-8,8):                                             # third dormer tier
            if face=="E": s.dormer(10.5,u-2,"E",19.2,w=2.3,h=2.6,depth=2.5)
            else: s.dormer(-10.5,u-2,"W",19.2,w=2.3,h=2.6,depth=2.5)
    WN=((-108,14),(-46,14)); WS=((-46,-10),(-108,-10))
    for h0 in (1.1,4.3,7.5):                                         # west wing window rows, enlarged
        for i in range(14): s.win(WN,0.04+0.92*i/13,1.7,h0,h0+2.3,"rect")
        for i in range(14): s.win(WS,0.04+0.92*i/13,1.7,h0,h0+2.3,"rect")
    for i in range(11):                                              # 4th-floor shed dormers, W wing N+S
        s.dormer(-102+5.4*i,13.6,"N",11.9,w=2.3,h=2.3,depth=2.0)
        s.dormer(-102+5.4*i,-9.6,"S",11.9,w=2.3,h=2.3,depth=2.0)
    for h0 in (1.1,4.3,7.5):                                         # Y-arm + stair-bay windows
        for i in range(5): s.win(((-108,46),(-82,46)),0.1+0.8*i/4,1.7,h0,h0+2.3,"rect")
        s.win(((-110,-12),(-110,16)),0.5,2.0,h0,h0+2.4,"rect")
    for cx in (-38,38):                                              # side-wing dormers/windows N
        s.dormer(cx,11.8,"N",10.2,w=2.6,h=2.7,depth=2.6)
        for t in (0.2,0.5,0.8): s.win(((cx-8,12),(cx+8,12)),t,1.8,1.2,3.6,"rect")
        for t in (0.2,0.5,0.8): s.win(((cx-8,12),(cx+8,12)),t,1.8,5.2,7.6,"rect")
    EN=((60,-3),(124,-63)); ES=((109,-74),(57,-6))
    for h0 in (1.1,4.1,7.1):                                         # east wing 10-over-1 rows, enlarged
        for i in range(13): s.win(EN,0.05+0.9*i/12,1.7,h0,h0+2.3,"rect")
        for i in range(11): s.win(ES,0.06+0.88*i/10,1.7,h0,h0+2.3,"rect")
    SD=((-22,-40),(15,-40))
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(SD,t,1.8,1.2,4.2,"rect")
    for u in (-14,-5,5,14):                                          # battered log-cribbing piers (stacked, tapering)
        s.box(u-1.9,u+1.9,18.2,21.4,0,1.9,"trim")
        s.box(u-1.55,u+1.55,18.55,21.05,1.9,3.8,"wall")
        s.box(u-1.2,u+1.2,18.9,20.7,3.8,5.7,"trim")
        for h in (0.9,2.8,4.7): s.box(u-1.95,u+1.95,19.55,20.05,h,h+0.28,"wall")  # crib log ends
    s.rail(((-16,20.3),(16,20.3)),6.45,7.65,n=25)                    # porch rail
    s.rail(((-16,20.3),(-16,12.5)),6.45,7.65,n=8)
    s.rail(((16,12.5),(16,20.3)),6.45,7.65,n=8)
    for u in (-14,-5,5,14): s.column(u,20.0,6.45,8.6,r=0.32,mat="wall")  # porch log posts
    s.box(-17,17,11.8,21.2,8.6,8.95,"roof")                           # porch roof above
    for u in range(-28,29,4):                                        # outlookers on gnarled brackets, enlarged
        s.box(u-0.32,u+0.32,12.0,14.2,6.9,7.55,"wall")
        s.box(u-0.22,u+0.22,12.0,13.4,6.15,6.9,"trim")
    s.brackets(((30.6,-20),(30.6,10)),7.4,n=11)
    s.brackets(((-30.6,10),(-30.6,-20)),7.4,n=11)
    s.box(-2.6,2.6,-20,11,26.9,27.25,"trim")                         # widow's walk deck
    s.rail(((-2.4,-20),(-2.4,10.5)),27.25,28.45,n=16)
    s.rail(((2.4,10.5),(2.4,-20)),27.25,28.45,n=16)
    for v in (-18,-8,2,9):                                           # flagstaffs + flags (5th at N end)
        s.column(0,v,27.25,31.0,r=0.13,mat="trim")
        s.box(0,2.2,v-0.07,v+0.07,29.9,30.85,"trim")
    s.column(0,11,25.5,29.4,r=0.13,mat="trim")
    s.box(0,2.2,10.93,11.07,28.3,29.25,"trim")
    s.band(-30,30,-22,12,0,1.2,mat="trim",off=0.13)                  # stone foundation
    s.band(-108,-46,-10,14,0,1.1,mat="trim",off=0.11)
    s.band(-46,-30,-8,12,0,1.1,mat="trim",off=0.11)
    s.band(30,46,-8,12,0,1.1,mat="trim",off=0.11)
    for h in (1.6,2.8,4.0,5.2,6.4):                                  # log first-story courses, stronger
        s.band(-30,30,-22,12,h,h+0.3,mat="trim",off=0.07)
    for h,w in ((8.0,25),(11.0,20),(14.0,15),(17.0,10)):             # diamond shingle courses, N gable (abstract)
        s.seg((-w,12),(w,12),h,h+0.35,"trim",off=0.09)
    # Wing floor bands + shingle courses (blank-slab fix)
    for h in (3.55,6.75,9.95):
        s.band(-108,-46,-10,14,h,h+0.45,mat="trim",off=0.09)
        s.band(-108,-82,14,46,h,h+0.45,mat="trim",off=0.09)
        s.seg((60,-3),(124,-63),h-0.35,h+0.1,"trim",off=0.09)        # east wing N floor band
        s.seg((109,-74),(57,-6),h-0.35,h+0.1,"trim",off=0.09)        # east wing S floor band
    for h in (2.2,5.4,8.6):
        s.band(-46,-30,-8,12,h,h+0.35,mat="trim",off=0.08)
        s.band(30,46,-8,12,h,h+0.35,mat="trim",off=0.08)
    s.chimney(18,-16,19.5,29.8,w=3.1,mat="wall")                     # lobby stone chimney stack
    s.chimney(-4,-34,10.0,15.2,w=2.6,mat="wall")                     # dining fireplace chimney
    for (u,v) in ((-108,14),(-108,-10),(-46,14),(-82,46)):           # log-cribbing corners, W wing
        s.box(u-1.15,u+1.15,v-1.15,v+1.15,0,12.0,"wall")
        for h in (2.0,5.0,8.0,11.0): s.box(u-1.3,u+1.3,v-0.35,v+0.35,h,h+0.4,"trim")
    for (u,v) in ((124,-63),(109,-74),(60,-3)):                      # log-cribbing corners, E wing
        s.box(u-1.1,u+1.1,v-1.1,v+1.1,0,10.0,"wall")
    for i in range(4):                                               # E-wing shed extensions, S face
        u,v=96-i*11,-58+i*11
        s.box(u-3.2,u+3.2,v-3.2,v+3.2,0,3.4,"wall")
        s.box(u-3.6,u+3.6,v-3.6,v+3.6,3.4,3.75,"roof")
    for h in (3.3,6.5,9.6):                                          # E-wing fire-escape platforms + rails
        s.box(116.5,125.5,-71.5,-60.5,h,h+0.28,"trim")
        s.rail(((116.5,-71.5),(125.5,-71.5)),h+0.28,h+1.3,n=10)
    for i in range(6):                                               # fire-escape stair flights (stepped)
        s.box(117+i*1.3,118.3+i*1.3,-72.5,-71.2,0.6*i,0.6*i+0.35,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,"clapboard",7.0,27.0,
 "Lobby 92 ft; main ridge 27 m, Old House eave 7 m, wings 10-14.6 m; Overture height 6.11 m disregarded; stage-5 pending re-judge (judge mean 2.50).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge","footprintProblem":"none",
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 2.50); anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

#!/usr/bin/env python3
"""Grand Isle County Courthouse (95001523), North Hero, Grand Isle County, VT.
Evidence: 1824 Federal courthouse main block: 5x3-bay 2-story rectangle, slate hipped roof, random-coursed Isle La Motte limestone facades/foundation (east/south smooth).
Evidence: East main entry: Tuscan pilasters/in-antis columns, sidelights, one-story pedimented Colonial Revival portico (1903) with Tuscan columns, denticulated entablature/pediment lettered COURTHOUSE / 1824-1903, concrete steps.
Evidence: 1/1 windows with limestone sills/massive splayed lintels, four across second story east, Palladian window above portico with semicircular keystone arch; basement openings below end windows; surviving exterior brick chimney on south facade.
Evidence: Wooden octagonal cupola centre of hip: clapboard base, pilastered faces with paired louvered shutters, molded cornice, flared metal dome, round finial.
Evidence: Complex: 2.5-story flat-roof addition west of main block; 1-story gable ell south connecting 6x2-bay 2.5-story American foursquare clapboard house (hipped slate roof, dormer, flat-roof entry porch) with small west ell.
Match: Chosen 5b4d0b10 score52.7 name-sim 0.72 'Grand Isle County Sheriff', 5.2m; 442.7m2 outline = main block + west addition + ell + house complex. Rejected 597b72ff (10.9m, neighbouring rectangle). footprintProblem merged-complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="95001523"; NAME="Grand Isle County Courthouse"; GERS="5b4d0b10-7c45-4dad-9186-77b64ff7ffd2"
ANG=0; EAVE=7.6; TOTAL=14.6
WALL=[0.6, 0.57, 0.51]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.2, 0.25, 0.32]; TEXTURE="ashlar"
ANCHOR=(-73.28975999444444, 44.818674611111106)
FOOTPRINTS=[
 {'gersId': '5b4d0b10-7c45-4dad-9186-77b64ff7ffd2', 'version': 1, 'outline': [[-73.2895943, 44.8187944], [-73.2898596, 44.818851], [-73.2899078, 44.8187464], [-73.2897638, 44.8187089], [-73.2897729, 44.8186897], [-73.2897907, 44.8186939], [-73.2897972, 44.8186802], [-73.2898497, 44.8186928], [-73.2898724, 44.8186453], [-73.2898189, 44.8186324], [-73.2898372, 44.8185943], [-73.2897388, 44.8185706], [-73.2897278, 44.8185937], [-73.2896901, 44.8185847], [-73.2896622, 44.8186431], [-73.2896845, 44.8186484], [-73.2896652, 44.8186888], [-73.2896468, 44.8186844], [-73.2895943, 44.8187944]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000eae687b6885252c0f0124141ce684640a09b470f8d5252c001a60c1cd0684640bdf671d98d5252c0dfdb99aecc6846402424777d8b5252c0d9380774cb6846401831a2a38b5252c03989f7d2ca684640d6cb4aee8b5252c0a4f732f6ca6846403b1e8e098c5252c0fe704683ca6846405990c1e58c5252c03fbcf8ecca684640d580f7448d5252c01643835ec9684640d05092648c5252c016b94cf2c868464082ca53b18c5252c09498b1b2c768464077989b148b5252c0ca3be2ebc66846407d6f78e68a5252c0171ba9adc7684640665e58488a5252c0c4c02962c7684640cbf852d3895252c04ccc0e4cc96846401f6adb308a5252c01c768478c96846408432e8df895252c0fdcc6acbca6846400759bb92895252c069df81a6ca684640eae687b6885252c0f0124141ce684640",-73.28975999444444,44.818674611111106)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: portico a flat slab on two columns; house a generic
    # hip block): pedimented portico with entablature/dentils/inscription band
    # and Tuscan columns on plinths; house flat-roof entry porch + three east
    # entries; south/west-addition/basement openings. East upper count kept at
    # four identical windows + Palladian above the portico = five, per
    # nomination text and photo, respaced narrower (judge read four total).
    s.walls(-6.0,11.0,6.0,16.0,0,7.6); s.roof_hip(-6.0,11.0,6.0,16.0,7.6,10.4,inset=3.4)
    s.walls(-11.0,-6.0,7.0,14.5,0,7.8,mat="trim"); s.box(-11.2,-5.8,6.8,14.7,7.8,8.05,mat="roof")
    s.walls(0.0,6.0,1.0,6.0,0,3.4,mat="trim"); s.roof_gable(0.0,6.0,1.0,6.0,3.4,5.0,axis="v")
    s.walls(-4.0,8.0,-10.0,1.0,0,6.8,mat="trim"); s.roof_hip(-4.0,8.0,-10.0,1.0,6.8,9.6,inset=3.2)
    # octagonal cupola: clapboard base, louvered faces, flared dome, finial
    s.box(1.2,3.8,9.7,12.3,9.9,11.0,mat="trim"); s.cyl(2.5,11.0,1.25,11.0,13.1,mat="trim",seg=8)
    for dx,dy in ((1.18,0),(-1.18,0),(0,1.18),(0,-1.18)):
        s.box(2.5+dx-0.34,2.5+dx+0.34,11.0+dy-0.34,11.0+dy+0.34,11.35,12.8,mat="accent")
    s.cone(2.5,11.0,1.5,13.1,14.4,seg=8); s.cyl(2.5,11.0,0.1,14.4,14.9,mat="accent",seg=6)
    # pedimented portico: entablature, dentils, inscription band, sunburst
    s.box(11.0,13.2,9.4,12.6,3.3,3.62,mat="trim")
    s.roof_gable(11.0,13.2,9.4,12.6,3.62,4.72,axis="u",gable="trim",over=0.15)
    s.brackets(((13.2,9.4),(13.2,12.6)),3.62,n=9)
    s.box(13.2,13.27,9.85,12.15,3.38,3.54,mat="accent")  # COURTHOUSE frieze band
    s.win(((13.36,9.4),(13.36,12.6)),0.5,0.62,3.85,4.47,"disc")  # tympanum sunburst
    for y in (9.8,12.2):
        s.box(12.62,13.18,y-0.28,y+0.28,0,0.45,mat="trim")  # limestone plinth
        s.column(12.9,y,0.45,3.3,r=0.18,mat="trim")
        s.box(10.95,11.22,y-0.16,y+0.16,0.15,3.3,mat="trim")  # entry pilaster
    # east facade: door + flanking windows, basement openings, upper five
    seg=((11.0,6.0),(11.0,16.0))
    for y in (7.6,14.4):
        s.win(seg,(y-6.0)/10.0,1.1,1.2,3.4)
        s.win(seg,(y-6.0)/10.0,0.9,0.22,0.92)  # basement opening
    for y in (7.6,9.3,12.7,14.4): s.win(seg,(y-6.0)/10.0,0.95,4.6,6.9)
    s.win(seg,0.5,1.6,0.15,3.3,"door"); s.win(seg,0.5,1.25,4.5,7.1,"arch")  # Palladian
    # north facade: upper four; first story west end two smaller windows
    seg=((-6.0,16.0),(11.0,16.0))
    for x in (-3.5,0.5,4.5,8.5): s.win(seg,(x+6.0)/17.0,1.05,4.6,6.9)
    for x in (0.5,4.5,8.5): s.win(seg,(x+6.0)/17.0,1.05,1.2,3.4)
    for x in (-4.9,-3.7): s.win(seg,(x+6.0)/17.0,0.8,1.6,3.2)
    # south facade: upper four, east first-story window (ell obscures centre/west)
    seg=((-6.0,5.84),(11.0,5.84))  # shifted out: outward() flips on this face
    for x in (-3.5,0.5,4.5,8.5): s.win(seg,(x+6.0)/17.0,1.05,4.6,6.9)
    s.win(seg,(8.5+6.0)/17.0,1.05,1.2,3.4)
    # ell windows, offset as documented
    s.win(((6.0,1.0),(6.0,6.0)),(2.2-1.0)/5.0,0.9,1.2,2.8)
    s.win(((-0.16,1.0),(-0.16,6.0)),0.5,0.9,1.2,2.8)
    # house east: flat-roof porch over three entries, flanking windows
    s.box(8.0,9.6,-8.6,-0.4,3.15,3.42,mat="trim")
    for y in (-8.3,-5.9,-3.1,-0.7): s.cyl(9.35,y,0.09,0,3.15,mat="trim",seg=10)
    s.rail(((9.5,-8.6),(9.5,-5.3)),0.15,1.0,n=6); s.rail(((9.5,-3.7),(9.5,-0.4)),0.15,1.0,n=6)
    seg=((8.0,-10.0),(8.0,1.0))
    for y in (-7.2,-4.5,-1.8):
        s.win(seg,(y+10.0)/11.0,1.15,0.15,2.95,"door")
        s.win(seg,(y+10.0)/11.0,1.0,4.3,6.3)
    for y in (-9.2,-3.15,0.3): s.win(seg,(y+10.0)/11.0,0.95,1.1,3.0)
    s.win(seg,(-9.2+10.0)/11.0,0.85,0.25,0.85)  # basement window
    # house south: two irregularly spaced windows a story
    seg=((-4.0,-10.0),(8.0,-10.0))
    for x in (0.0,5.5):
        s.win(seg,(x+4.0)/12.0,1.0,1.1,3.1); s.win(seg,(x+4.0)/12.0,1.0,4.3,6.3)
    # west addition: west door + basement + triple windows; north entry + hood;
    # south two windows a story
    seg=((-11.0,7.0),(-11.0,14.5))
    s.win(seg,(8.2-7.0)/7.5,1.1,0.15,2.7,"door")
    for y in (10.5,12.5): s.win(seg,(y-7.0)/7.5,0.85,0.3,1.1)
    for y in (10.2,11.2,12.2):
        s.win(seg,(y-7.0)/7.5,0.8,1.5,3.3); s.win(seg,(y-7.0)/7.5,0.8,4.6,6.6)
    seg=((-11.0,14.5),(-6.0,14.5))
    s.win(seg,(-9.8+11.0)/5.0,1.1,0.15,2.7,"door"); s.win(seg,(-9.8+11.0)/5.0,0.95,4.6,6.6)
    s.box(-10.6,-9.0,14.5,15.3,2.85,3.05,mat="roof")
    seg=((-11.0,6.84),(-6.0,6.84))  # shifted out, as above
    for x in (-9.5,-7.5):
        s.win(seg,(x+11.0)/5.0,0.95,1.2,3.2); s.win(seg,(x+11.0)/5.0,0.95,4.6,6.6)
    s.band(-6.0,11.0,6.0,16.0,7.1,7.6,mat="trim",off=0.1)
    s.band(-6.0,11.0,6.0,16.0,0,0.7,mat="accent",off=0.06)
    s.chimney(7.0,5.8,4.0,9.2,w=0.8,mat="accent")  # between centre/east south windows
    s.dormer(8.0,-4.5,"E",6.9,w=1.5,h=1.5,depth=1.4)
    s.steps(((11.0,6.0),(11.0,16.0)),0.5,w=2.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.6m/hip 10.4m/cupola 14.6m (2 stories + octagonal cupola, photos); house eave 6.8m/hip 9.6m. Overture height 9.5m near main hip.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Atlas Theatre, 213 W. 16th St., Cheyenne (73001933).
Evidence: NPS nomination Section 7 + Photos fetched to shared Wyoming
NPS cache 2026-12-31 (1972 north/front exterior; c.1922 street view;
interiors). Three-storey brick block facing north, lots 48 ft frontage
x 132 ft depth (14.6x40.2 m): third storey over the north half and
over the rear stage, none over the centre; tin/tar-paper roof; metal-
and-glass marquee; 24 front windows (12 each on 2nd/3rd), two
protruding bay windows with four windows each side per storey,
cornice, decorative mouldings/panels, central 'A.D. Atlas 1887'
emblem; two front entrances (west shop, east theatre lobby).
Match: REASSIGNED. Supplied top candidate 8d730da5 (point-in-
footprint) is the unnamed middle lot of three identical 14.8x40.5 m
rectangles; named candidate fc6e3d37 'Atlas Theatre' v1 (602.5 m2,
12.7 m from NRHP point, name-sim 1.00) is the western lot, matching
the documented 48x132 ft plan and the photo's exposed west side wall
above a lower neighbour. footprintProblem: wrong-building.
Local frame u NE along the front, v NW (front v>0); origin =
footprint ring vertex-mean, never NRHP point.
Stage 5 fix (judge HELD 3.1, openings 2.5): front/bay openings
rebuilt as discrete plain windows separated by broad white piers
(central 4 + each bay 2 front + 1 per side = documented 12 per
upper storey), mullion/panelisation subdivision suppressed on the
glazing; decorative panel rhythm restored between storeys; marquee
fascia deepened; emblem lightened to a pale cartouche panel.
Reassignment/anchor/footprint unchanged. No generic generator, no
photo textures. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'fc6e3d37-78f5-4d8e-b45f-5426c7071b77', 'version': 1, 'outline': [[-104.8156905, 41.1324748], [-104.8158497, 41.1324138], [-104.8156302, 41.132087], [-104.8154747, 41.1321467], [-104.8156905, 41.1324748]]}]
import sys
from pathlib import Path
REF="73001933"; NAME="Atlas Theatre"
GERS="fc6e3d37-78f5-4d8e-b45f-5426c7071b77"
ANG=26.5; EAVE=11.5; TOTAL=12.7
WALL=[0.87,0.84,0.77,1]; ROOF=[0.32,0.31,0.30,1]; ACCENT=[0.15,0.16,0.19,1]
TEXTURE="brick"
ANCHOR=(-104.8156613, 41.1322806)
WKB="010300000001000000050000001b4aed4534345ac0a6c52aeff4904440e4fca8e136345ac0014576eff290444051a8024933345ac0069d103ae8904440c9cdcbbc30345ac01d63dd2eea9044401b4aed4534345ac0a6c52aeff4904440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.6])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# u -7.4..7.4, v -20.2 (rear/alley) .. 20.2 (north front).
# Front block v 0..20.2 three storeys; centre v -12..0 two storeys
# (theatre volume); rear stage block v -20.2..-12 three storeys.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6)
    s.B.c=s.T(0,0)
    # Stage 1 massing: stepped flat-roof volumes + front parapet.
    s.prism([(-7.4,0),(7.4,0),(7.4,20.2),(-7.4,20.2)],0,EAVE,mat="wall",cap="roof")
    s.prism([(-7.4,-12),(7.4,-12),(7.4,0),(-7.4,0)],0,8.6,mat="wall",cap="roof")
    s.prism([(-7.4,-20.2),(7.4,-20.2),(7.4,-12),(-7.4,-12)],0,10.6,mat="wall",cap="roof")
    s.box(-7.4,7.4,19.85,20.35,EAVE,12.7,"wall")          # parapet
    s.box(-7.55,7.55,19.8,20.45,11.15,11.55,"trim")       # cornice
    # Two-storey bay windows projecting from the front (floors 2-3).
    for c in (-4.9,4.9):
        s.prism([(c-1.9,20.2),(c+1.9,20.2),(c+1.45,21.15),(c-1.45,21.15)],
                3.9,11.1,mat="wall")
        s.box(c-1.75,c+1.75,20.1,21.25,3.55,3.95,"trim")  # bay sill slab
        s.box(c-1.75,c+1.75,20.1,21.25,11.1,11.45,"trim") # bay cap
    if stage<2: return s
    # Stage 2 openings/features. Central front windows: 4 arched on
    # the 2nd storey, 4 rectangular on the 3rd (12 per storey total
    # with the bays, per Section 7).
    # Stage-5 discrete windows: plain glazing with NO mullions (direct
    # rect primitive, mullions=0) and broad white piers between, as in
    # the 1972 front photo. Central 4 + bays 4 each = 12 per storey.
    def plain(seg,w,h0,h1):
        s.B.rect(s.T(*seg[0]),s.T(*seg[1]),0.5,w,h0,h1,"accent",mullions=0)
    for u in (-2.7,-0.9,0.9,2.7):
        s.win(((u+0.45,20.2),(u-0.45,20.2)),0.5,0.88,4.45,7.45,"arch")
        plain(((u+0.45,20.2),(u-0.45,20.2)),0.88,8.45,10.75)
    for c in (-4.9,4.9):                                  # bay windows
        for du in (-0.85,0.85):
            plain(((c+du+0.38,21.15),(c+du-0.38,21.15)),0.74,4.45,7.45)
            plain(((c+du+0.38,21.15),(c+du-0.38,21.15)),0.74,8.45,10.75)
        plain(((c+1.72,20.72),(c+1.45,21.15)),0.55,4.45,7.45)
        plain(((c-1.45,21.15),(c-1.72,20.72)),0.55,4.45,7.45)
        plain(((c+1.72,20.72),(c+1.45,21.15)),0.55,8.45,10.75)
        plain(((c-1.45,21.15),(c-1.72,20.72)),0.55,8.45,10.75)
    # Marquee across the front + sign fascia; two entrances and
    # storefront glazing below it.
    s.box(-7.4,7.4,20.2,22.3,3.35,3.8,"accent")          # marquee soffit
    s.box(-7.4,7.4,22.05,22.38,2.85,4.45,"trim")         # deep sign fascia
    s.box(-6.9,6.9,22.32,22.44,3.15,4.15,"accent")       # sign field (lettering abstracted)
    for u in (-7.15,7.15):
        s.box(u-0.18,u+0.18,22.05,22.42,2.8,4.5,"accent")
    for u in (-3.7,3.7):
        s.win(((u+0.85,20.2),(u-0.85,20.2)),0.5,1.6,0.15,3.1,"door")
    for u in (-6.2,-1.4,1.4,6.2):
        plain(((u+0.7,20.2),(u-0.7,20.2)),1.35,0.55,2.75)
    # Parapet emblem panel + round medallions (lettering abstracted).
    s.box(-2.3,2.3,20.32,20.52,11.72,12.58,"trim")       # pale cartouche
    s.box(-1.85,1.85,20.48,20.6,11.92,12.38,"accent")    # ornament field
    s.box(-0.55,0.55,20.56,20.66,12.02,12.3,"trim")
    for u in (-4.4,4.4):
        s.win(((u+0.36,20.4),(u-0.36,20.4)),0.5,0.68,11.86,12.54,"disc",mat="trim")
    # Rear alley elevation: plain windows + stage door (inferred).
    for u in (-4.5,0,4.5):
        s.win(((u-0.55,-20.2),(u+0.55,-20.2)),0.5,1.05,4.3,7.0,"rect")
        s.win(((u-0.55,-20.2),(u+0.55,-20.2)),0.5,1.05,8.0,10.2,"rect")
    s.win(((-0.8,-20.2),(0.8,-20.2)),0.5,1.5,0.15,3.0,"door")
    if stage<3: return s
    # Stage 3 materials/refinement: decorative panel row between
    # storeys, sill/lintel bands, parapet balustrade panels, bay
    # panel mouldings. Painted-white brick carries the colour.
    # Decorative panel rhythm between storeys (photo quatrefoils):
    # small dark panels centred under each upper window / bay pier,
    # on a pale string course -- discrete, never a continuous grid.
    s.box(-7.4,7.4,20.15,20.42,7.62,8.32,"trim")
    for u in (-5.75,-4.05,-2.7,-0.9,0.9,2.7,4.05,5.75):
        s.box(u-0.24,u+0.24,20.38,20.52,7.78,8.16,"accent")
        s.box(u-0.1,u+0.1,20.5,20.58,7.9,8.04,"trim")
    s.box(-7.4,7.4,20.15,20.4,10.88,11.12,"trim")
    for u in (-2.7,-0.9,0.9,2.7):                        # sill blocks
        s.box(u-0.58,u+0.58,20.18,20.44,4.28,4.46,"trim")
        s.box(u-0.58,u+0.58,20.18,20.44,8.28,8.46,"trim")
    for c in (-5.9,5.9):
        s.box(c-1.35,c+1.35,20.35,20.5,11.8,12.5,"accent")
        for k in range(5):
            s.box(c-1.2+k*0.55,c-0.95+k*0.55,20.48,20.56,11.85,12.45,"trim")
    for c in (-4.9,4.9):
        s.box(c-1.6,c+1.6,21.1,21.3,7.62,8.32,"trim")
        for du in (-0.85,0.85):
            s.box(c+du-0.22,c+du+0.22,21.26,21.4,7.8,8.14,"accent")
    if stage<5: return s
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5 discrete plain windows (12/storey), deep marquee fascia, pale emblem; documented 48x132 ft, parapet 12.7 m; reassigned western lot (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

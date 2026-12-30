# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'75695d69-242c-4138-8506-3a1170898fcf','version':2,
  'outline':[[-122.6827418,45.5177785],[-122.6827727,45.5177868],[-122.6827955,45.517745],[-122.6827631,45.5177362],[-122.6827968,45.5176747],[-122.6824208,45.5175737],[-122.682347,45.5177087],[-122.6827245,45.5178101],[-122.6827418,45.5177785]]},
]
footprints.use(FOOTPRINTS, name='Roosevelt Hotel')
from _oregon_tranche1_helpers import band, prism, cone, gable_prism
from _oregon_helpers import panels
from _oregon_finish import finish
REF="98000211"; AZ=115
# Text+photos: 1924 8-story reinforced-concrete, red comb-faced brick veneer,
# cream terra-cotta trim, 50x100ft lot built to lot lines; east primary
# facade (edge5, 3 bays, paired centre) + north Salmon facade (edge6,
# 6 bays); terra-cotta belt above 2nd on brick pilasters, metal belt above
# 7th, classical cornice; 10/1 windows above 2nd w/ terra-cotta sills,
# 8/8 at 2nd, elaborate ground floor w/ hooded windows, arched centre entry
# w/ fanlight + canopy, recessed brick panels at 8th, neon HOTEL ROOSEVELT
# blade sign NE corner, utilitarian south/west, west light court (jagged
# footprint west edge), fire escape (photo). Footprint main 31.4x16m.
b=B(REF, wall=(0.52,0.26,0.20), roof=(0.32,0.30,0.28), trim=(0.86,0.79,0.66), accent=(0.25,0.22,0.20))
b.colors["door"]=(0.30,0.20,0.13)
EAVE=26.0
b.walls(EAVE, mat="wall")
b.flat_roof(EAVE)
band(b,7.35,8.05,"trim",0.16)        # terra-cotta belt above 2nd
band(b,22.15,22.55,"trim",0.12)      # belt above 7th
band(b,25.35,26.35,"trim",0.30)      # classical cornice (prominent in photos)
# upper floors 3-8: north 6 bays (paired 2nd from ends -> 8 lights), east 3 bays paired centre
for f in range(6):
    h0=8.65+f*3.02; h1=h0+2.0
    panels(b,6,8,h0,h1,w=0.95,ts=[0.09,0.20,0.27,0.42,0.58,0.73,0.80,0.91])
    panels(b,5,4,h0,h1,w=0.95,ts=[0.18,0.42,0.58,0.82])
    panels(b,4,6,h0,h1,w=0.85,ts=[0.12,0.27,0.42,0.58,0.73,0.88])  # south utilitarian
# 2nd floor 8/8 + ground floor
panels(b,6,6,5.0,7.1,w=1.15,ts=[0.10,0.26,0.42,0.58,0.74,0.90])  # 8/8 2nd floor
panels(b,5,3,5.0,7.1,w=1.15,ts=[0.18,0.50,0.82])
panels(b,6,6,0.55,4.35,w=2.1,ts=[0.10,0.26,0.42,0.58,0.74,0.90])   # north storefronts/entries
panels(b,5,2,0.75,4.35,w=1.65,ts=[0.18,0.82])                      # east hooded windows
panels(b,5,1,0.05,4.15,w=1.85,mat="door",arch=True,ts=[0.50])       # arched centre entry
# pilasters east/north supporting belt, recessed 8th panels (trim insets)
for idx,ts in [(5,[0.04,0.33,0.67,0.96]),(6,[0.03,0.19,0.35,0.51,0.67,0.83,0.97])]:
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in ts:
        x=a[0]+(c[0]-a[0])*t+n[0]*0.14; y=a[1]+(c[1]-a[1])*t+n[1]*0.14
        b.box("wall",x,y,0,7.35,0.65,0.30,yaw=yaw)
        b.box("trim",x,y,7.05,7.45,0.80,0.36,yaw=yaw)               # capital
    if idx==5:  # recessed brick panels at 8th, EAST facade between bays only (text)
        for t in (0.34,0.66):
            x=a[0]+(c[0]-a[0])*t+n[0]*0.05; y=a[1]+(c[1]-a[1])*t+n[1]*0.05
            b.box("accent",x,y,24.30,25.20,0.90,0.10,yaw=yaw)
# entry canopy (east centre) + blade sign NE corner + fire escape east
a,c=b.edges()[5]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2+n[0]*0.85,(a[1]+c[1])/2+n[1]*0.85
b.box("accent",mx,my,4.35,4.62,3.0,1.8,yaw=yaw)
cx,cy=c[0]+n[0]*0.85,c[1]+n[1]*0.85
b.box("accent",cx,cy,11.5,20.5,1.25,0.32,yaw=yaw)                   # HOTEL blade sign projecting E at NE corner
b.box("trim",cx,cy,12.2,19.8,0.55,0.38,yaw=yaw)
for f in range(6):  # fire-escape platforms every floor, east bay (photos 1-2)
    t=0.18; x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55
    b.box("accent",x,y,8.55+f*3.02,8.70+f*3.02,2.0,1.0,yaw=yaw)
# fire escape also on NORTH facade (photos 1,3,4) at both ends
a6,c6=b.edges()[6]; n6,L6=b.outward(a6,c6); yaw6=math.atan2(c6[1]-a6[1],c6[0]-a6[0])
for t in (0.08,0.92):
    for f in range(6):
        x=a6[0]+(c6[0]-a6[0])*t+n6[0]*0.55; y=a6[1]+(c6[1]-a6[1])*t+n6[1]*0.55
        b.box("accent",x,y,8.55+f*3.02,8.70+f*3.02,1.9,1.0,yaw=yaw6)
panels(b,3,3,9.0,10.6,w=0.8,ts=[0.25,0.5,0.75])                     # west/light-court sparse
panels(b,1,2,12.0,13.6,w=0.8,ts=[0.35,0.7])
finish(b,EAVE,26.35,
 ["Text: 1924 8-story reinforced concrete, red comb-faced brick + cream terra cotta, 50x100ft built to lot lines; east 3-bay + north 6-bay facades, belt above 2nd on pilasters, belt above 7th, classical cornice; 10/1 windows above 2nd (paired centre east, paired 2nd bays north), 8/8 2nd, elaborate ground floor, arched centre entry w/ fanlight+canopy, recessed 8th panels, HOTEL ROOSEVELT blade sign NE corner, utilitarian south/west, south light court above 1st",
  "Photos viewed: 8-story dark red brick block, pale belt/cornice, regular window grid, fire escape on east, storefront ground floor north",
  "Footprint main block 31.4x16.0m vs text 100x50ft; jagged west edge = light-court side"],
 ["Overture height 11.9m contradicted by 8 stories in text/photo (floors=8 agrees) - height from story count, not Overture; light court modelled as footprint notch only, court interior not volumed; sign lettering as trim strip"],
 az=AZ, height_note="8 stories text/photo: ground+2nd taller, 6 upper at ~3.02m -> eave 26.0m, cornice 26.35m; Overture heightM 11.9 rejected as contradicted, floors=8 adopted")

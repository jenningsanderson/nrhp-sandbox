import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='93000450'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Malarkey 1909 Arts&Crafts/Georgian rough-cast stucco 2.5st+basement 71.5x28ft,medium gable 4 dormers 2 chimneys E/W ends,large stained-glass front,decorative entry portico,S front ivy,photo S elevation dormers
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.4; TOTAL=9.2; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,4,EAVE,TOTAL)
chimneys(b,2,TOTAL)
porch_front(b,FRONT,0.32,1.7,3.0,2)
# Independent review (separate agent, did not sculpt): DEMOTED held: footprint 116m2 9x13m queue height 4.7m/1 floor contradicts 71.5x28ft 2.5st nomination; NRHP point 16.4m and exact address 9.4m from footprint - rematch
finish(b,EAVE,TOTAL,['Malarkey 1909 Arts&Crafts/Georgian rough-cast stucco 2.5st+basement 71.5x28ft,medium gable 4 dormers 2 chimneys E/W ends,large stained-glass front,decorative entry portico,S front ivy,photo S elevation dormers','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: footprint 116m2 vs text 71.5x28ft=186m2;Overture polygon undersized,model rooted as given'],materials=None,held=True,held_reason='HELD independent review: footprint 116m2/9x13m, queue height 4.7m/1 floor vs nomination 71.5x28ft 2.5st; point 16.4m, address 9.4m from footprint - rematch',mismatch='footprint too small/low for nomination dimensions',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')

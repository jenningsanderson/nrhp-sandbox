#!/usr/bin/env python3
"""Baptist Building (100012199), 1141 N. Robinson Ave., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: four-story Art Deco Baptist Building built 1948-1950 in Bedford limestone/granite, strong vertical elements, stepped elevations, vertical ribbon bays, spandrels, geometric ornament and custom cast aluminum. MATCH: score 90.0, margin 80.2 over next coordinator candidate, dist 0.0 m, area 1176.8 m2; GERS ebcaadf2-1598-4eba-a9cc-9a94ad5d83ce v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=47.4 m D=28.9 m at -179.9 deg, footprint fill 0.80. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100012199'; NAME='Baptist Building'; GERS='ebcaadf2-1598-4eba-a9cc-9a94ad5d83ce'
ANG=-179.897; EAVE=17.5; TOTAL=19.5; W=47.420; D=28.946; CU=-7.598; CV=-5.012; PX=-7.143; PY=-11.362; BAYS=11; FLOORS=4
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.48, 0.46, 0.43, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE='stone'
ANCHOR=(-97.51655157,35.47973110)
FOOTPRINTS=[{'gersId':'ebcaadf2-1598-4eba-a9cc-9a94ad5d83ce','version':2,'outline':[[-97.5161968, 35.4799128], [-97.5167395, 35.479912], [-97.516739, 35.4797221], [-97.5167129, 35.4797222], [-97.5167129, 35.4796894], [-97.516683, 35.4796894], [-97.5166829, 35.4796685], [-97.516671, 35.4796685], [-97.5166709, 35.4796405], [-97.5164244, 35.4796408], [-97.5164246, 35.4797305], [-97.5164338, 35.4797305], [-97.5164338, 35.4797539], [-97.5161965, 35.4797543], [-97.5161968, 35.4799128]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f00000031934d5e096158c045775ac86dbd41404a438d42126158c09e7aa4c16dbd414056647440126158c08f55a58867bd4140f7bafbd2116158c024157c8967bd4140f7bafbd2116158c0729e567666bd41408cd99255116158c0729e567666bd4140c2792755116158c0f03504c765bd4140aaf23d23116158c0f03504c765bd4140df92d222116158c026ab22dc64bd4140d036ed180d6158c0e4e9a6de64bd414064f6c3190d6158c066321ccf67bd414023635a400d6158c066321ccf67bd414023635a400d6158c07150679368bd4140d2730b5d096158c0c54ec29668bd414031934d5e096158c045775ac86dbd4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    # Stage 5 fix (judge HELD 3.0): inset pyramidal roof slab + central tower box
    # removed; stepped Deco crown tiers, tall vertical ribbon bays with dark
    # spandrel panels between floors, continuous piers. Evidence still held.
    s=UVSculptor(PTS,T,_th)
    x0,x1,y0,y1=X0,X1,Y0,Y1
    s.walls(x0,x1,y0,y1,0,15.4)                                # 4-story main block
    s.walls(x0+3.5,x1-3.5,y0+2.5,y1-2.5,15.4,17.3)             # stepped upper tier
    s.box(x0+3.5,x1-3.5,y0+2.5,y1-2.5,17.3,17.55,mat='roof')   # thin flat cap, inset
    for du in (-7.5,-3.75,0.0,3.75,7.5):                       # crown fins, centre front
        s.box(CU+du-.55,CU+du+.55,y1-2.9,y1-2.2,17.3,TOTAL,mat='trim')
    s.box(CU-9.2,CU+9.2,y1-2.9,y1-2.2,17.3,17.85,mat='trim')   # crown beam
    # Ribbon bays: tall window + spandrel panel per floor, piers between bays
    def ribbons(seg,n):
        for i in range(n):
            t=(i+.5)/n
            for j in range(4):
                h0=1.0+j*3.65
                if not (seg is F and j==0 and i==n//2):
                    s.win(seg,t,1.75,h0,h0+2.55)
                s.win(seg,t,1.75,h0+2.62,h0+3.32,mat='trim')   # spandrel
    ribbons(F,BAYS); ribbons(Bk,BAYS-1); ribbons(Lf,6); ribbons(Rt,6)
    for i in range(BAYS+1):                                     # front piers
        u=x0+W*i/BAYS; s.box(u-.3,u+.3,y1,y1+.24,0,15.4,mat='trim')
    for i in range(7):                                          # side piers
        v=y0+D*i/6
        s.box(x0-.24,x0,v-.3,v+.3,0,15.4,mat='trim'); s.box(x1,x1+.24,v-.3,v+.3,0,15.4,mat='trim')
    s.band(x0,x1,y0,y1,14.9,15.4,mat='trim',off=.1)            # cornice below setback
    s.win(F,.5,2.3,.15,4.1,'arch')                              # entrance
    s.box(CU-2.2,CU+2.2,y1,y1+1.5,4.25,4.5,mat='accent')       # cast-aluminium canopy
    s.steps(F,.5,w=4.2,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.5 m/total 19.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()

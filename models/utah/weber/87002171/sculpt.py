#!/usr/bin/env python3
"""Ladywood Apartments (670--690 Twenty-sixth St., Odgen).
Evidence: 1926 Ladywood: 3-story eclectic/Period Revival flat roof brick, large horizontal block broad side to 26th, three projecting entrance vestibule/stairways, Spanish Colonial influences, multi-colored brick, sunray voussoirs, Spanish tile canopy roofs, plaster classical faces, curvilinear trim over Roman-arched entry windows, flat-arched casement gangs, garages behind (not modelled). Photo p.1: south broad facade, three entries, arched windows.
MATCH: Point-in-footprint score 90, 486 m2/43x16 m broad-side plan, 3 floors; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002171"; NAME='Ladywood Apartments'; GERS="7fb2f8a8-999f-4729-b3d3-1ed56099e958"
ANG=0; EAVE=11.2; TOTAL=12.7
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96257849,41.21866384)
FOOTPRINTS=[
 {'gersId': '7fb2f8a8-999f-4729-b3d3-1ed56099e958', 'version': 3, 'outline': [[-111.9626331, 41.218716], [-111.962696, 41.218717], [-111.9626959, 41.2187196], [-111.9627805, 41.2187209], [-111.9627797, 41.2187476], [-111.9628329, 41.2187484], [-111.9628336, 41.2187218], [-111.9628337, 41.2187192], [-111.9628364, 41.2186243], [-111.9627798, 41.2186234], [-111.96278, 41.2186164], [-111.9627627, 41.2186161], [-111.9627629, 41.2186087], [-111.9627288, 41.2186081], [-111.9627286, 41.2186156], [-111.9627124, 41.2186153], [-111.9627122, 41.2186224], [-111.9626227, 41.2186209], [-111.9626228, 41.2186148], [-111.9626048, 41.2186145], [-111.962605, 41.2186074], [-111.9625697, 41.2186069], [-111.9625695, 41.2186139], [-111.9625554, 41.2186137], [-111.9625552, 41.2186198], [-111.9624634, 41.2186184], [-111.9624635, 41.2186132], [-111.9624473, 41.218613], [-111.9624475, 41.2186059], [-111.9624139, 41.2186054], [-111.9624137, 41.2186124], [-111.9623978, 41.2186122], [-111.9623977, 41.2186173], [-111.9623444, 41.2186165], [-111.9623417, 41.2187113], [-111.9623417, 41.2187141], [-111.9623409, 41.2187409], [-111.9623912, 41.2187417], [-111.962392, 41.2187149], [-111.9624705, 41.2187162], [-111.9624704, 41.2187204], [-111.962481, 41.2187205], [-111.9624811, 41.2187163], [-111.962481, 41.2187163], [-111.9624811, 41.2187136], [-111.9625391, 41.2187145], [-111.962539, 41.2187175], [-111.9626331, 41.218719], [-111.9626331, 41.218716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003100000004a3dcc79bfd5bc0548ec9e2fe9b44405cffaecf9cfd5bc0240a2debfe9b4440929f43cf9cfd5bc0427ffc00ff9b44407f2e1a329efd5bc0d139e40bff9b44402c30bf2e9efd5bc00c0adeebff9b4440d240e20d9ffd5bc0b30694f2ff9b44405bdfd1109ffd5bc00cf67013ff9b4440263f3d119ffd5bc0ef80a1fdfe9b44407f59901c9ffd5bc0324e8de1fb9b4440f78f2a2f9efd5bc0f69100dafb9b44408b4f01309efd5bc0442f489ffb9b4440c19371e79dfd5bc085f0c39cfb9b4440565348e89dfd5bc07f8fb05efb9b4440b5ba41599dfd5bc00212a859fb9b444021fb6a589dfd5bc09d329298fb9b4440095d78149dfd5bc0dff30d96fb9b4440749da1139dfd5bc026169dd1fb9b4440c8b83d9c9bfd5bc06ddc07c5fb9b44409318a99c9bfd5bc0f635dc91fb9b44403fbe29519bfd5bc038f7578ffb9b4440d47d00529bfd5bc0f1d4c853fb9b4440b767f1bd9afd5bc00817974ffb9b444022a81abd9afd5bc0bb794f8afb9b4440a5e5f6819afd5bc091faa188fb9b4440102620819afd5bc008a1cdbbfb9b444035a6160099fd5bc0e4260fb0fb9b4440ff05820099fd5bc0a93c7084fb9b4440e7678fbc98fd5bc07fbdc282fb9b44407c2766bd98fd5bc0389b3347fb9b4440d06d783098fd5bc050dd0143fb9b44403baea12f98fd5bc00240ba7dfb9b4440832ff1ec97fd5bc0d9c00c7cfb9b4440b8cf85ec97fd5bc07febd4a6fb9b4440485ff70c97fd5bc0d9ee1ea0fb9b4440ee44a40197fd5bc001625cbbfe9b4440ee44a40197fd5bc04856d9d2fe9b44409b4649fe96fd5bc018e6a9b3ff9b4440537d42d197fd5bc0bfe25fbaff9b4440a67b9dd497fd5bc0ef528fd9fe9b44405837de1d99fd5bc07e0d77e4fe9b44408ed7721d99fd5bc0e97bb207ff9b44405e81e84999fd5bc07e3b8908ff9b444029e1534a99fd5bc012cd4de5fe9b44405e81e84999fd5bc012cd4de5fe9b444029e1534a99fd5bc06098a7cefe9b4440c3e7983d9afd5bc09b5434d6fe9b4440f9872d3d9afd5bc00cc85eeffe9b444004a3dcc79bfd5bc0c501f4fbfe9b444004a3dcc79bfd5bc0548ec9e2fe9b4440",-111.96257849,41.21866384)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.2)
     for i in range(3):
      u=U0+Wd*(0.16666666666666666+i/3)
      s.walls(u-2.1,u+2.1,min(V0+0.7,V0+0.7+-1*1.5),max(V0+0.7,V0+0.7+-1*1.5),0,11.2)
def openings(s):
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),9,1.6,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,1.5,3.3)
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),9,1.6,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,4.8,6.6)
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),9,1.6,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,8.1,9.9)
     s.win(((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),0.5,1.7,0.25,3.1,'door')
     for i in range(3):
      u=U0+Wd*(i+0.5)/3; s.win(((u-1,V0-0.8),(u+1,V0-0.8)),0.5,1.3,4.8,7.4,'arch'); s.box(u-1.9,u+1.9,V0-1.7,V0+0.7,3.3,3.6,mat='roof')  # tile canopy roofs
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.2,11.75,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.649999999999999,11.2,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.799999999999999,12.7,w=0.75)  # seated on flat roof
def stage5(s):
    # Ladywood: three entrance vestibules at full scale, south front
    for i in range(3):
        u=U0+Wd*(i+0.5)/3
        s.walls(u-2.5,u+2.5,V0-1.7,V0+0.7,0,11.2)  # projecting vestibule/stair tower
        s.box(u-2.85,u+2.85,V0-2.0,V0+0.7,11.2,11.65,mat='roof')
        for du in (-2.5,2.5): s.box(u+du-0.32,u+du+0.32,V0-1.95,V0-1.35,0,11.2,mat='trim')  # plaster piers
        s.win(((u-1.1,V0-1.7),(u+1.1,V0-1.7)),0.5,1.6,0.2,3.2,'door')
        s.steps(((u-1.4,V0-1.9),(u+1.4,V0-1.9)),0.5,w=2.4,top=0.45,n=3)
        s.roof_shed_v(u-2.7,u+2.7,V0-2.35,V0+0.55,3.45,4.25,over=0.15,mat='roof')  # Spanish tile canopy
        s.win(((u-1.0,V0-1.86),(u+1.0,V0-1.86)),0.5,1.3,4.9,7.55,'arch')
        s.win(((u-1.4,V0-1.7),(u+1.4,V0-1.7)),0.5,2.2,8.2,10.1)
        s.box(u-2.5,u+2.5,V0-1.85,V0-1.55,7.85,8.15,mat='trim')  # curvilinear spandrel band

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.2, cornice 11.75, chimney 12.7; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Coal House (2nd Ave. and Court St., Williamson).
Evidence: 1933 one-story rectangular building built entirely of bituminous coal blocks (65 tons, random range, varnished), all openings arched, front round compound-arch portal with coal voussoirs flanked by corner buttresses/pseudo-pilasters, large double door with fanlight and sidelights, masonry-block base on concrete footing, stone coping, parapet concealing shallow hipped roof (SAH), bronze plaques, TUG VALLEY CHAMBER OF COMMERCE lettering over portal. Photo 1 viewed: narrow front with colossal arch, long side with 5 tall arched windows, flat parapet, Mountaineer Hotel behind, courthouse at left. Secondary sources: about 1,600 sq ft, 32 ft wide, 18 ft tall.
MATCH: FLAGGED MERGED/OVERSIZE: chosen footprint 676.1 m2 (30.4x22.2 m) is about 4.5x the documented ~149 m2 Coal House and evidently merges the courthouse-square block/courthouse; NRHP point is 5.5 m NE of it, county index lists Coal House unmatched (no defensible footprint). Model is therefore the documented Coal House sub-volume (9.8x14.5 m) placed at the NE/street edge of the footprint nearest the NRHP point and 2nd Ave/Court corner, NOT an extrusion of the whole footprint. Anchor unverified; rematch/split needed.
Frame u at 28.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held pending independent judge."""
import math, sys
from pathlib import Path
REF="80004297"; NAME='Coal House'; GERS="6d342b2b-8fa7-48b8-beaf-9b9079752df8"
ANG=28.5; EAVE=5.5; TOTAL=5.9
WALL=[0.08, 0.075, 0.07, 1]; ROOF=[0.16, 0.15, 0.14, 1]; ACCENT=[0.09, 0.11, 0.13, 1]; TEXTURE="stone"
ANCHOR=(-82.27798042500001, 37.671953775)
FOOTPRINTS=[
 {'gersId': '6d342b2b-8fa7-48b8-beaf-9b9079752df8', 'version': 1, 'outline': [[-82.2778897, 37.6721071], [-82.2781925, 37.671976], [-82.2780712, 37.6718004], [-82.2777683, 37.6719316], [-82.2778897, 37.6721071]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004c59e1f1c89154c067f4fe9a07d64240855feae7cd9154c034d93f4f03d64240687d25ebcb9154c049b8358efdd542406517b1f4c69154c01193cbda01d642404c59e1f1c89154c067f4fe9a07d64240",-82.27798042500001,37.671953775)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m panels: bay rhythm, no single-quad mis-sort
def _W(s):
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    return W

def massing(s):
    # Documented sub-volume only (see README): 9.8 m front x 14.5 m deep at NE edge
    # of the merged 30.4x22.2 m footprint; whole footprint is NOT the Coal House.
    s.box(4.35,14.45,-3.65,11.15,0,0.45,mat='trim')  # masonry/concrete footing plinth
    s.walls(4.5,14.3,-3.5,11.0,0.45,5.5)  # one-story coal-block walls
    s.walls(4.5,14.3,-3.5,11.0,5.5,5.78,mat='wall')  # parapet concealing hip
    s.roof_hip(5.0,13.8,-3.0,10.5,5.35,5.62,inset=4.4,over=0.0)  # hip below parapet line
    for u in (4.9,13.9):  # strengthened stepped corner buttresses/pseudo-pilasters
        s.box(u-0.65,u+0.65,10.45,11.75,0,3.2,mat='wall')
        s.box(u-0.55,u+0.55,10.55,11.6,3.2,5.72,mat='wall')
        s.box(u-0.68,u+0.68,10.42,11.72,5.72,5.9,mat='trim')  # buttress caps


def openings(s):
    W=_W(s)
    F=((4.5,11.0),(14.3,11.0)); NW=((4.5,11.0),(4.5,-3.5)); SE=((14.3,-3.5),(14.3,11.0)); R=((14.3,-3.5),(4.5,-3.5))
    # Recessed compound-arch portal: light vaulted reveal, inner arch, set-back door
    s.win(F,0.5,4.6,0.25,4.9,'arch',mat='trim')  # light vaulted reveal
    s.win(F,0.5,3.7,0.25,4.55,'arch',mat='accent')  # dark inner arch / fanlight field
    W(F,[0.332,0.668],0.55,0.7,3.0)  # sidelights
    W(F,[0.5],2.2,0.25,3.2,'door')  # dark double door set back inside
    for i in range(13):  # coal voussoir ring over the light reveal
        ang=math.pi*i/12; u=9.4+2.42*math.cos(ang); h=2.62+2.42*math.sin(ang)
        s.box(u-0.21,u+0.21,10.98,11.16,h-0.27,h+0.27,mat='wall')
    for h in (0.7,1.35,2.0):  # voussoir jamb blocks
        for u in (6.98,11.82): s.box(u-0.21,u+0.21,10.98,11.16,h-0.3,h+0.3,mat='wall')
    W(NW,[0.12,0.31,0.5,0.69,0.88],1.15,1.15,4.25,'arch')  # 5 tall arched windows, long side
    W(SE,[0.12,0.31,0.5,0.69,0.88],1.15,1.15,4.25,'arch')  # 5 on far long side (mirrored, see README)
    W(R,[0.3,0.7],1.15,1.15,4.25,'arch')


def materials(s):
    s.band(4.5,14.3,-3.5,11.0,5.72,5.86,mat='trim',off=0.13)  # stone coping, flat parapet line
    s.box(6.0,12.8,10.98,11.12,5.02,5.34,mat='wall')  # lettering band over portal
    for i,u in enumerate([6.35,6.75,7.15,7.7,8.05,8.45,8.85,9.4,9.8,10.2,10.75,11.1,11.5,11.9,12.3]):
        s.box(u-0.11,u+0.11,11.1,11.18,5.09,5.27,mat='trim')  # lettering ticks (text not legible/modelled)
    s.box(12.55,13.25,10.98,11.14,2.1,3.45,mat='trim')  # single bronze plaque beside arch
    s.steps(((4.5,11.0),(14.3,11.0)),0.5,w=3.0,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 5.5 m (18 ft documented) / total 5.9 m shallow hip behind parapet; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

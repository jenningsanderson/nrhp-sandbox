#!/usr/bin/env python3
"""Lamoille County Courthouse (95001497), Hyde Park, Lamoille County, VT.
Evidence: 1911-12, 2.5-story 5x6-bay dark-red common-bond brick, hipped slate roof, large modillion cornice, faces north/NE to Main St (Sec.7, photo 1 viewed) 3.5-story hip-roofed clock tower offset at NE corner of front facade, clock faces under hipped dormers, paired round-arch louvers, 11ft weathervane; NW corner similar massing only 2 stories 1-story 3-bay front portico, four Tuscan columns on pedestals, union-jack balustrade repeated on porch roof deck; paired 1/1 windows, round-arch second-story with radiating transoms, splayed lintels Six hipped dormers (front wall dormer with terra-cotta panel, sides louvered, three rear); sandstone water table
Match: Chosen 56823779 score64.5 dist0.5m name-sim 1.00; 3d79d517 Sheriff Dept (6.7m) and 35ab22c9 (19.8m) rejected as separate buildings. Rotated plan: front short facade NE, tower at its east end.
Footprint: oversize/elongated footprint (757m2, ~33m deep) vs documented 5x6-bay main block; stage 5 reduces the footprint-driven rear annex to a low 1-story residual wing (form still inference, labelled), main block+NE tower at front (NE) end
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -31 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
refinement, stage-5 fix (tower carried to ground, NW 2-story corner, six
dormers, reduced rear annex). Pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF="95001497"; NAME="Lamoille County Courthouse"; GERS="56823779-bf9f-4b58-bcd8-f32ca32d38c1"
ANG=-31; EAVE=10.5; TOTAL=19.5
WALL=[0.48, 0.22, 0.17]; ROOF=[0.28, 0.3, 0.34]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="brick"
ANCHOR=(-72.6174849, 44.5929997125)
FOOTPRINTS=[
 {'gersId': '56823779-bf9f-4b58-bcd8-f32ca32d38c1', 'version': 2, 'outline': [[-72.6173772, 44.5932375], [-72.6175695, 44.5930078], [-72.6176345, 44.5930348], [-72.6177068, 44.5929437], [-72.617499, 44.5928472], [-72.6174635, 44.5928896], [-72.6174331, 44.5928767], [-72.6171956, 44.5931604], [-72.6173772, 44.5932375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f3d2a81b832752c062a1d634ef4b464074603942862752c0efa2f9ade74b46406798da52872752c0e8b17790e84b464013211a82882752c043ef4394e54b46400394861a852752c039c3c36ae24b464051bea085842752c0bb1171cee34b4640f2fd1e06842752c0bb873a62e34b46400c4ff921802752c022a413aeec4b4640f3d2a81b832752c062a1d634ef4b4640",-72.6174849,44.5929997125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.4,8.4,-7,16.5,0,10.5)  # main 5x6-bay block, front at v=16.5
    s.roof_hip(-8.4,8.4,-7,16.5,10.5,13.8,inset=6.0)
    # Stage 5: invented annex reduced -- was 15x9.5 m / 7 m + hip; now a low
    # 1-story residual wing (12x6.5 m, 4.2 m + shallow hip) acknowledging the
    # elongated footprint without asserting a documented rear block.
    s.walls(-6.0,6.0,-13.5,-7,0,4.2)
    s.roof_hip(-6.0,6.0,-13.5,-7,4.2,5.4,inset=4.0)
    # NE clock tower carried full height to the ground, projecting 0.2 m
    # proud of the front/east walls so it reads through the facade (stage 5;
    # was above-eave only). NW corner: similar massing, only 2 stories.
    s.walls(3.4,8.6,11.5,16.7,0,14.6)  # NE tower, ground to pyramid eave
    s.pyramid(6.0,14.1,2.9,2.9,14.6,17.5)
    s.walls(-8.6,-3.4,11.5,16.7,0,8.6)  # NW 2-story corner massing
    s.roof_hip(-8.6,-3.4,11.5,16.7,8.6,10.1,inset=1.9)
    F=((-8.4,16.5),(8.4,16.5))
    def paired(seg,t,w,h0,h1,kind="rect"):
        # documented paired 1/1 windows (was one wide unit per bay)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for du in (-0.46,0.46): s.win(seg,t+du/L,0.68,h0,h1,kind)
    # front bays: NW-corner pair and tower bay on their projecting faces,
    # centre bay + door on the main front wall
    NW=((-8.6,16.7),(-3.4,16.7)); TW=((3.4,16.7),(8.6,16.7))
    # stage-3 5-bay front rhythm kept (u=-6.7,-3.4,0,3.4,6.7): outer bays
    # move onto the projecting NW/tower faces, inner bays stay on main wall
    paired(NW,(-6.7+8.6)/5.2,1.6,1.4,4.4); paired(NW,(-6.7+8.6)/5.2,1.6,5.6,8.2,"arch")
    paired(TW,0.5,1.6,1.4,4.4); paired(TW,0.5,1.6,5.6,9.2,"arch")
    s.win(F,0.5,2.0,0.4,3.6,"door"); paired(F,0.5,1.6,5.6,9.2,"arch")
    for u in (-3.4,3.4):
        paired(F,(u+8.4)/16.8,1.6,1.4,4.4); paired(F,(u+8.4)/16.8,1.6,5.6,9.2,"arch")
    for x in (-8.4,8.4):
        for v in (-4,0,4,8):
            paired(((x,-7),(x,16.5)),(v+7)/23.5,1.6,1.4,4.4)
            paired(((x,-7),(x,16.5)),(v+7)/23.5,1.6,5.6,9.2,"arch")
    # tower east face through both main floors + paired round-arch louvers
    TE=((8.6,11.5),(8.6,16.7))
    paired(TE,0.5,1.6,1.4,4.4); paired(TE,0.5,1.6,5.6,9.2,"arch")
    for seg in (TW,TE,((3.4,11.5),(3.4,16.7))):
        paired(seg,0.5,1.3,10.9,12.85,"arch")  # paired louvers
    # NW corner west face + basement lights on the sandstone water table
    paired(((-8.6,11.5),(-8.6,16.7)),0.5,1.6,1.4,4.4)
    paired(((-8.6,11.5),(-8.6,16.7)),0.5,1.6,5.6,8.2,"arch")
    for u in (-6.7,-1.7,1.7,6.0): s.win(F,(u+8.4)/16.8,0.9,0.25,0.8)
    # reduced rear wing openings (inference, kept plain and few)
    for u in (-3.5,0,3.5): s.win(((-6,-13.5),(6,-13.5)),(u+6)/12,1.0,1.2,3.2)
    for x in (-6.0,6.0): s.win(((x,-13.5),(x,-7)),0.5,1.0,1.2,3.2)
    # front portico
    s.box(-3.8,3.8,16.5,19.4,0,0.5,mat="trim")
    for u in (-3.3,-1.1,1.1,3.3): s.column(u,19.0,0.5,4.3,r=0.24)
    s.box(-4.0,4.0,16.4,19.6,4.3,4.75,mat="trim")
    s.steps(((-8.4,19.4),(8.4,19.4)),0.5,w=3.0,top=0.5,n=3)
    # Six documented hipped dormers: front wall dormer, one louvered side
    # dormer each side, three rear (stage 5 adds the rear three).
    s.dormer(0,14.8,"N",10.5,w=2.2,h=1.8,depth=1.6)
    s.dormer(-6.8,4,"W",10.5,w=1.6,h=1.6,depth=1.4)
    s.dormer(6.8,4,"E",10.5,w=1.6,h=1.6,depth=1.4)
    for u in (-5.0,0,5.0): s.dormer(u,-6.2,"S",10.5,w=1.6,h=1.6,depth=1.4)
    s.band(-8.4,8.4,-7,16.5,0,1.0,mat="trim",off=0.07)
    s.band(-8.4,8.4,-7,16.5,9.9,10.5,mat="trim",off=0.14)
    s.brackets(F,9.9,n=14)
    s.rail(((-3.8,19.3),(3.8,19.3)),4.75,5.6,n=13)
    s.band(3.4,8.6,11.5,16.7,14.25,14.6,mat="trim",off=0.1)  # tower cornice
    s.band(-8.6,-3.4,11.5,16.7,8.25,8.6,mat="trim",off=0.1)  # NW cornice
    for seg in (TW,TE):
        s.win(seg,0.5,0.95,13.25,14.2,"disc")  # clock faces under pyramid eave
    s.cyl(6.0,14.1,0.07,17.5,19.5,mat="accent",seg=6)  # weathervane
    s.box(-1.6,1.6,16.35,16.55,9.3,10.0,mat="accent")  # terra-cotta panel (plain)
    s.chimney(6.5,-5.5,12.2,14.2,w=0.9,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m, main ridge 13.8m, tower roof 17.5m + weathervane to 19.5m from 2.5/3.5 stories+photo; Overture height 9.05m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

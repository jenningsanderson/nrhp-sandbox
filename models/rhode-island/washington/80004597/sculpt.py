#!/usr/bin/env python3
"""Theatre-By-the-Sea (80004597), South Kingstown, Washington County, RI.
Evidence: Complex of weathered-shingle buildings, barn-red trim: theatre (converted barn, expanded), workshop, costume shed, inn, ranch office; modelled building is the theatre only, other complex buildings flagged not modelled.
Evidence: Theatre: long shingled gable-roofed structure, open wrap-around porch front/road side, doors and dormer windows on each flank, huge rectangular proscenium/fly 'box' 50 ft tall attached at rear offset west (tan masonite squares), box office/lavatories flanking main double-leaf entrance; auditorium 55x110 ft. Photos viewed: theatre from west (lobby left, auditorium middle, box right) and rear box elevation.
Match: Candidate 05d54783 score 8.5, dist 31.5 m, area ~730 m2, height 6.78 m, L-shaped footprint at published theatre location 41.377078,-71.562806 (364 Cards Pond Rd) converging with long auditorium+fly box; reassigned/assumptive, held. Rejected 7fdc4c03 east (214.8 m2) and e49bd0c3 southwest (573.6 m2, inn/other complex building). Partial-complex: inn/workshop/costume shed/office not modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-9 final fix iteration (candidate)."""
import sys
from pathlib import Path
REF="80004597"; NAME="Theatre-By-the-Sea"; GERS="05d54783-c165-4a70-9545-c9146396c988"
ANG=-4; EAVE=7.0; TOTAL=15.2
WALL=[0.50, 0.43, 0.34]; ROOF=[0.32, 0.30, 0.27]; ACCENT=[0.45, 0.16, 0.12]; TEXTURE="shingle"  # weathered shingle / dark roof+glass / barn-red trim; trim=tan masonite fly box
ANCHOR=(-71.56286032, 41.37711046)
FOOTPRINTS=[
 {'gersId': '05d54783-c165-4a70-9545-c9146396c988', 'version': 2, 'outline': [[-71.5627108, 41.3769531], [-71.5627456, 41.3772521], [-71.5627584, 41.3772512], [-71.5627627, 41.3772883], [-71.5627701, 41.3772878], [-71.562772, 41.3773046], [-71.5628485, 41.3772996], [-71.5628465, 41.3772828], [-71.5628755, 41.3772809], [-71.5628683, 41.377219], [-71.5628774, 41.3772184], [-71.5628577, 41.3770487], [-71.5631276, 41.377031], [-71.563114, 41.3769135], [-71.5629907, 41.3769216], [-71.5629922, 41.3769347], [-71.5628949, 41.3769411], [-71.5628914, 41.3769106], [-71.5627493, 41.3769198], [-71.5627528, 41.3769504], [-71.5627108, 41.3769531]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000c9c6287403e451c01b50caff3fb04440f2fd1e0604e451c075ecfbcb49b0444028e3ce3b04e451c03a306fc449b0444027fad74d04e451c0ebd4a6fb4ab04440aaaae16c04e451c0031775f74ab04440b0c6d97404e451c0b0d062844bb044409206b7b505e451c09e65715a4bb04440c28a53ad05e451c0f2ab83cd4ab044400f0ef62606e451c0e67393bd4ab04440211dc30806e451c0043752b648b04440152aee2e06e451c087b949b148b0444050734ddc05e451c0eabfbd2143b04440665e58480ae451c0024a438d42b04440dd7a4d0f0ae451c0e0f599b33eb04440f01c250a08e451c0f8938cf73eb04440ccb96f1008e451c0219d70653fb0444074a5547806e451c05782209b3fb04440c78ca66906e451c00442469b3eb0444033d6a31504e451c0811b73e83eb04440e0ee512404e451c0681b24e93fb04440c9c6287403e451c01b50caff3fb04440",-71.56286032,41.37711046)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=3.0)
    s.B.c=T(4.5,-3.0)  # stage-5: openings proud; outward from auditorium centre (west flank was offset inside)
    # stage-1 massing: auditorium, flat-topped tan fly box, lobby
    s.band(-2.0,11.0,-18.0,11.0,0,7.0,mat='wall',off=0.015); s.roof_gable(-2.0,11.0,-18.0,11.0,7.0,10.2,axis='v',over=0.3)
    s.band(-4.0,11.0,11.0,20.5,0,15.2,mat='trim',off=0.015); s.box(-4.25,11.25,10.75,20.75,15.2,15.4,mat='trim')  # flat top, no hipped cap
    for _u in (-1.0,2.5,6.0,9.5): s.box(_u,_u+0.18,20.5,20.66,1.0,14.6,mat='accent')  # masonite-square joints, rear
    s.box(3.2,5.8,20.5,20.72,12.4,14.3,mat='accent'); s.cyl(8.5,16.0,0.32,15.4,16.1,mat='roof',seg=8)  # rear vent/louvre + roof vent
    s.band(-20.0,-2.0,-20.0,-9.0,0,4.6,mat='wall',off=0.015); s.roof_gable(-20.0,-2.0,-20.0,-9.0,4.6,6.6,axis='u',over=0.28)
    # stage-2 identity/openings
    s.win(((-12.2,-20.0),(-9.8,-20.0)),0.5,2.3,0.35,3.3,'door')
    s.box(-12.05,-9.95,-20.16,-20.0,0.38,3.28,mat='accent'); s.box(-11.06,-10.94,-20.2,-20.0,0.38,3.28,mat='trim')  # central double-leaf entrance, barn-red
    for _u0,_u1 in ((-17.6,-13.8),(-8.2,-4.4)):  # box office / lavatory volumes flanking entrance
        s.box(_u0,_u1,-20.55,-19.95,0.35,3.55,mat='wall'); s.box(_u0-0.12,_u1+0.12,-20.68,-19.9,3.55,3.78,mat='accent')
        s.win((((_u0+_u1)/2-0.65,-20.55),((_u0+_u1)/2+0.65,-20.55)),0.5,1.15,1.15,2.95,mat='roof')
    for u in (-18.8,-3.2): s.win(((u-0.6,-20.0),(u+0.6,-20.0)),0.5,1.05,1.1,3.1,mat='roof')
    for v in (-14.5,-7.5,-0.5,6.5):  # series of flank doors, each flank
        s.win(((11.0,v-0.6),(11.0,v+0.6)),0.5,1.15,0.15,2.75,'door'); s.win(((-2.0,v-0.6),(-2.0,v+0.6)),0.5,1.15,0.15,2.75,'door')
        s.box(11.0,11.16,v-0.52,v+0.52,0.18,2.72,mat='accent'); s.box(-2.16,-2.0,v-0.52,v+0.52,0.18,2.72,mat='accent')
    for v in (-11,-4,3,9.5):
        s.win(((11.0,v-0.65),(11.0,v+0.65)),0.5,1.3,1.2,3.7,mat='roof'); s.win(((-2.0,v-0.65),(-2.0,v+0.65)),0.5,1.3,1.2,3.7,mat='roof')  # stage-7: flank windows enlarged
    for v in (-12.5,-5.5,1.5,8.5):  # enlarged flank dormers
        s.dormer(9.35,v,'E',7.35,w=1.65,h=1.75,depth=2.0); s.dormer(-0.35,v,'W',7.35,w=1.65,h=1.75,depth=2.0)
    # stage-3 materials/refinement
    s.band(-2.0,11.0,-18.0,11.0,6.75,7.05,mat='accent',off=0.04); s.band(-20.0,-2.0,-20.0,-9.0,4.35,4.65,mat='accent',off=0.04)  # barn-red eaves trim
    s.band(-2.0,11.0,-18.0,11.0,0,0.5,mat='accent',off=0.03)
    # open wrap-around porch: front (road/south) + west return, barn-red posts
    # stage-9: porch/lobby tied into the auditorium as one composition --
    # (a) porch roof is one continuous plane with the lobby south slope
    #     (h=4.6+0.364*(v+20): 3.71 at the porch edge, 4.6 at the lobby
    #     eave, 5.33 where it meets the auditorium south wall) and runs
    #     east across the auditorium south gable to u=8.0, panelised in
    #     the same ~1.8 m bays, with no solid end cheek;
    # (b) one continuous barn-red fascia line along the whole porch front
    #     and its east return to the auditorium wall, plus a matching
    #     eaves-trim line carried from the lobby onto the auditorium
    #     south and west walls at the same height;
    # (c) one shared deck from the west return across the lobby front to
    #     the auditorium, posts continuing the same 2.6 m module east
    #     (-0.4, 2.2, 4.8, 7.4) with tie beams/pilasters, and a second
    #     flight of steps in the easternmost bay aligned with the first.
    s.box(-21.6,7.9,-22.3,-17.9,0,0.35,mat='trim'); s.box(-21.6,-19.85,-22.3,-8.6,0,0.35,mat='trim')  # shared deck, into lobby/auditorium walls
    s.box(-21.6,7.9,-22.38,-22.3,0.12,0.35,mat='accent')  # continuous deck-edge trim
    for u in (-21.2,-18.6,-16.0,-13.4,-10.8,-8.2,-5.6,-3.0,-0.4,2.2,4.8,7.4):
        s.column(u,-21.9,0.35,3.71,r=0.16,mat='accent')
        s.box(u-0.09,u+0.09,-21.9,-19.95 if u<-2 else -18.0,3.43,3.67,mat='accent')  # tie beam to wall
        s.column(u,-20.18 if u<-2 else -18.18,0.35,3.95 if u<-2 else 4.35,r=0.13,mat='accent')  # wall pilaster
    for v in (-19.5,-16.8,-14.1,-11.4,-8.9):
        s.column(-21.2,v,0.35,3.71,r=0.16,mat='accent')
        s.box(-21.2,-19.95,v-0.09,v+0.09,3.43,3.67,mat='accent'); s.column(-20.18,v,0.35,3.95,r=0.13,mat='accent')
    for _i in range(17):  # continuous porch roof plane, panelised bays
        _a=-21.7+29.7*_i/17; _b=-21.7+29.7*(_i+1)/17
        s.B.roof_quad('roof',(T(_a,-22.45),3.68),(T(_b,-22.45),3.68),(T(_b,-17.8),5.37),(T(_a,-17.8),5.37))  # 0.03 below lobby slope plane: continuous, not coplanar
    s.roof_shed_u(-21.7,-19.8,-22.45,-8.5,3.71,4.6,mat='roof')  # west return, front edge level with porch fascia
    s.box(-21.7,8.0,-22.5,-22.32,3.43,3.71,mat='accent'); s.box(-21.72,-21.54,-22.45,-8.5,3.43,3.71,mat='accent'); s.box(7.82,8.0,-22.45,-17.9,3.43,3.71,mat='accent')  # continuous fascia + east return into auditorium wall
    s.box(-21.6,-1.4,-20.14,-19.94,4.35,4.62,mat='accent'); s.box(-1.4,8.0,-18.14,-17.94,5.13,5.4,mat='accent')  # ledger beams where the plane meets lobby / auditorium
    s.box(-2.0,11.0,-18.14,-17.94,4.35,4.65,mat='accent'); s.box(-2.14,-1.94,-9.0,11.0,4.35,4.65,mat='accent')  # lobby eaves-trim line carried onto auditorium south + west walls
    s.steps(((-12.2,-22.3),(-9.8,-22.3)),0.5,w=3.2,top=0.35,n=2)
    s.steps(((4.8,-22.3),(7.4,-22.3)),0.5,w=3.0,top=0.35,n=2)  # shared-deck steps, eastern bay
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 15.2m from documented storeys/form and nomination photos; Overture height 6.777017116546631.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-9 (texture/colour from stage-5): explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()

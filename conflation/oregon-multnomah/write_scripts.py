#!/usr/bin/env python3
"""Write bespoke pipeline/manual/<ref>.py for Multnomah rematch tranche.
Each script literal: evidence, lobe decision, form. Builder only primitives."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
# ref: (name, evidence, decision, colors, body, judge_fix, az)
S={}
def add(ref,name,ev,dec,col,body,fix,az): S[ref]=(name,ev,dec,col,body,fix,az)

add('93000450','Malarkey, Daniel J., House',
 "2.5st rough-cast stucco Arts&Crafts/Georgian, 71.5x28ft, side-gable comp shingle, 4 gabled dormers, 2 chimneys, servants volume west, enclosed porch east, Doric entry porch south; photo south front",
 "REASSIGNED 1de3cd1f contains 2141 SW Hillcrest Pl, articulated E-W 25.4x13.6m/272m2, h7.9/2fl; old 2fc3f5b6 rectangle 116m2 h4.7/1fl rejected (place point inside but address 9.4m outside, fragment/garage-scale); a4d04f7a 320m2 no address rejected neighbour",
 "(0.82,0.78,0.68),(0.38,0.34,0.30),(0.93,0.90,0.84),(0.25,0.28,0.30)",
 """cx,cy,sx,sy,yaw=0,0.3,23.5,10.5,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',6,0.9+f*2.9,2.4+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',5,0.9+f*2.9,2.4+f*2.9)
openings_rect(b,cx,cy,sx,sy,yaw,'E',2,0.9,2.4,arch=True)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.28,2.9,1.9,4)
for dx in (-7,0,7): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE)
b.chimney(-4,0.3,TOTAL+0.7); b.chimney(5,0.3,TOTAL+0.7)""",
 "dormer_rect(b,cx,cy,yaw,'S',-3.5,EAVE,w=1.8); porch_rect(b,cx,cy,sx,sy,yaw,'S',0.34,3.1,2.2,4)  # JUDGE r1: south dormer rhythm + Doric porch too small vs photo",
 180)
add('88001312','Young, John Eben, House',
 "2.5st Colonial Revival stuccoed brick 40x34ft, intersecting hip, 4 dormers (west gambrel dormer), 2 corbelled chimneys, patterned frieze, rear east deck; photo west facade",
 "Old 4d44339d contains 916 SW King Ave but rectangle 17.3x10.8m/184m2 vs 12.2x10.4m house; delineated WEST lobe 12.2m deep, east 5m = rear deck/extra mass not modelled as house volume; 4b6c1ee0 840 King rejected neighbour",
 "(0.85,0.82,0.75),(0.34,0.32,0.30),(0.93,0.91,0.86),(0.25,0.28,0.30)",
 """cx,cy,sx,sy,yaw=-2.5,0,12.2,10.7,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'W',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'W',0.4,2.8,1.8,4)
dormer_rect(b,cx,cy,yaw,'W',0,EAVE,w=2.0)
for dx in (-3,3): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE)
b.chimney(-2.5,-1.5,TOTAL+0.7); b.chimney(-2.5,1.5,TOTAL+0.7)
b.box('stone',6.2,0,0,0.35,4.6,9.5)  # east rear deck, low""",
 "dormer_rect(b,cx,cy,yaw,'W',0,EAVE-0.3,w=2.4)  # JUDGE r1: west gambrel dormer buried/small vs photo",
 270)
add('91000137','Giesy--Failing House',
 "2.5st English Cottage brick 1st/stucco 2nd, double bellcast gable intersecting east front gable, shed dormers casements, hooded stained-glass entrance east, balconies, south brick terrace; photo east front; no plan dims in nomination",
 "Old 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m irregular incl terraces/decks/garage; no delineated main-block lobe articulates (east protrusion + south terrace + west mass merge), neighbours addressed 1987/1993 rejected",
 "(0.84,0.80,0.72),(0.33,0.31,0.29),(0.90,0.87,0.80),(0.25,0.28,0.30)",
 """volume(b,b.pts,3.3,mat='brick'); volume(b,b.pts,EAVE,mat='wall',h0=3.3)
roof_prism(b,0,0,22,17,EAVE,TOTAL,yaw=0.25)
roof_prism(b,8,2,9,8,EAVE,TOTAL-0.6,yaw=1.35)
for f in (0,1):
 openings_rect(b,0,0,22,17,0.25,'E',4,0.9+f*2.9,2.5+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,0,0,22,17,0.25,'S',5,0.9+f*2.9,2.5+f*2.9)
b.box('accent',11.5,2,0,2.9,1.2,2.2,yaw=0.25)  # hooded entrance
b.chimney(-2,2,TOTAL+0.6)""",
 "b.box('brick',4,-10.5,0,0.5,10,4,yaw=0.25)  # JUDGE r1: south terrace absent; still held, lobe not delineated",
 90)
add('89000084','Krouse, Nettie, Fourplex',
 "2.5st U-plan fourplex, low hip comp shingle, full-length front porch square columns, 2 corbelled brick chimneys, wings back with hip roofs, courtyard deck between wings, east garage; photo east/north looking SW",
 "Old 7f050316 rectangle 12.6x18.2m/230m2 contains 2110/2112 SE Main (2106 address at NW corner); rectangle is U outer bounds filling courtyard - model U void, not solid; 390848e1 2118/2120 rejected neighbour",
 "(0.85,0.82,0.74),(0.25,0.23,0.22),(0.92,0.90,0.84),(0.28,0.30,0.30)",
 """# U: north front bar + two south legs, courtyard void centre-south
vols=[(0,6.4,12.6,5.4),(-4.4,-2.6,3.8,12.8),(4.4,-2.6,3.8,12.8)]
for cx,cy,sx,sy in vols:
 volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True,yaw=math.pi/2 if sy>sx else 0)
for f in (0,1):
 openings_rect(b,0,6.4,12.6,5.4,0,'N',6,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,-4.4,-2.6,3.8,12.8,0,'W',4,0.9+f*2.9,2.5+f*2.9)
 openings_rect(b,4.4,-2.6,3.8,12.8,0,'E',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,0,6.4,12.6,5.4,0,'N',0.95,2.9,1.9,6)
b.chimney(-4.4,2,TOTAL+0.6); b.chimney(4.4,2,TOTAL+0.6)
b.box('stone',0,-3,0,0.3,5.0,10.0)  # courtyard deck""",
 "porch_rect(b,0,6.4,12.6,5.4,0,'N',0.98,3.1,2.2,7)  # JUDGE r1: full-length porch understated vs text/photo",
 0)
add('91000145','Murphy, Paul C., House',
 "2.5st Arts&Crafts stucco 50x26ft long front north, steep multi-gable jerkinhead, small gabled dormers, multi-light casements, glassed east porch, rear terrace; photo front camera south",
 "Old c2fd9152 contains 3574 E Burnside, rotated 27.7x19m/279m2 vs 15.2x7.9m house; delineated central main lobe along polygon long axis, east glass porch + west/terrace extra mass low; neighbours 3608/35 Laurelhurst rejected",
 "(0.86,0.82,0.74),(0.33,0.31,0.29),(0.92,0.89,0.85),(0.25,0.28,0.30)",
 """cx,cy,sx,sy,yaw=-1,0,15.2,7.9,0.28
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',6,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',5,0.9+f*2.9,2.5+f*2.9)
for dx in (-4,0,4): dormer_rect(b,cx,cy,yaw,'N',dx,EAVE)
b.box('glass',7.5,2.2,0,3.0,3.6,5.5,yaw=yaw)  # east glassed porch
b.box('roof',7.5,2.2,3.0,3.35,4.0,5.9,yaw=yaw)
b.chimney(2,1,TOTAL+0.6)""",
 "roof_prism(b,cx,cy,sx*0.55,sy,EAVE+0.4,TOTAL+0.3,yaw=yaw)  # JUDGE r1: multi-gable/jerkinhead read as single gable",
 0)
add('91000148','Grant, Henry M., House',
 "2.5st Queen Anne wood shingle/weatherboard, main mass 32ft E-W x46ft N-S, irregular roof, corbelled chimney, wrap porch/veranda north front semicircular NE swell, bracketed eaves; historic distant photos + text",
 "Old cb1eef5a contains 3114 NW Thurman, 13.3x21.6m/259m2 vs 9.8x14m main; north pts articulate porch swell, delineated main lobe + north porch, south extra mass excluded; claimed 2d887407 3115 Thurman excluded, neighbours rejected",
 "(0.78,0.70,0.58),(0.34,0.32,0.30),(0.92,0.89,0.82),(0.25,0.28,0.30)",
 """cx,cy,sx,sy,yaw=0,-1,9.8,14.0,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',5,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',5,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'N',0.95,3.0,2.2,5)
b.box('trim',4.2,7.8,0,3.0,2.6,2.6)  # NE semicircular swell approx
b.chimney(0,-3,TOTAL+0.8)""",
 "porch_rect(b,cx,cy,sx,sy,yaw,'E',0.45,3.0,2.0,4)  # JUDGE r1: wrap porch only on north vs text",
 0)
add('07001261','Pearson Mortuary',
 "1st/1.5st Neoclassical red brick white quoining, low hip symmetrical massed plan, Tuscan porch columns + balustrade railing south entrance, west weatherboard addition, detached hip garage NE; photo south facade",
 "Old e870f667 named Knott Street Dermatology contains 301 NE Knott, stepped 608m2: main south block 22.7x22.5m + north garage lobe + SW addition lobe articulate separately - model each at own height, not uniform volume",
 "(0.58,0.34,0.28),(0.34,0.32,0.30),(0.92,0.90,0.85),(0.25,0.28,0.30)",
 """cx,cy,sx,sy=0.2,-1.6,22.7,22.5
volume(b,rect_pts(cx,cy,sx,sy),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
openings_rect(b,cx,cy,sx,sy,0,'S',7,1.0,3.4,w=1.2,door_at=3)
openings_rect(b,cx,cy,sx,sy,0,'E',5,1.0,3.4,w=1.2)
openings_rect(b,cx,cy,sx,sy,0,'W',4,1.0,3.4,w=1.2)
porch_rect(b,cx,cy,sx,sy,0,'S',0.55,3.4,2.6,6)
volume(b,rect_pts(4,13.5,8.9,7.8),3.6,mat='brick'); roof_prism(b,4,13.5,8.9,7.8,3.6,5.6,hip=True)  # NE garage
volume(b,rect_pts(-13.2,-5.7,7.4,6.0),3.4,mat='trim'); flat_slab(b,rect_pts(-13.2,-5.7,7.4,6.0),3.4)  # west addition""",
 "porch_rect(b,cx,cy,sx,sy,0,'S',0.62,3.7,3.0,8)  # JUDGE r1: Tuscan porch too shallow/narrow vs south photo",
 180)
add('90000839','Ducey, Elizabeth, House',
 "English Cottage stucco 28x42ft, steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west",
 "Old 2a876780 contains 2773 NW Westover, articulated 193m2 vs 109m2 house+garage/towers; delineated main rotated lobe + SE garage low, neighbours 2763/2785 Westover rejected",
 "(0.88,0.84,0.76),(0.36,0.32,0.28),(0.70,0.62,0.52),(0.40,0.34,0.28)",
 """cx,cy,sx,sy,yaw=-1,0,12.8,8.5,-0.65
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'W',2,0.9+f*2.6,2.4+f*2.6,door_at=0 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.6,2.4+f*2.6)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.6,2.4+f*2.6)
roof_prism(b,-6.5,3.5,5,6,EAVE-0.4,TOTAL-0.8,yaw=yaw+1.57)  # front gable
b.box('wall',5.5,-4.5,0,2.8,5.5,5,yaw=yaw); b.box('roof',5.5,-4.5,2.8,3.2,6,5.5,yaw=yaw)  # garage notch
b.chimney(-3,2,TOTAL+0.7)""",
 "dormer_rect(b,cx,cy,yaw,'S',-3,EAVE-0.5,w=1.6); dormer_rect(b,cx,cy,yaw,'S',3,EAVE-0.5,w=1.6)  # JUDGE r1: dormers missing in steep hip",
 270)
add('90000287','Stettler, Frank C., House',
 "2.5st Craftsman stucco/cedar 40x47ft square formal plan, parallel gables, entry portico + porte-cochere, stucco chimneys; photo NW corner front",
 "Old 57775086 contains 2606 NW Lovejoy, 258m2 articulated: north main square lobe + south porte-cochere lobe; claimed 53990bc7 2582 Lovejoy excluded, neighbours rejected",
 "(0.78,0.70,0.58),(0.25,0.23,0.22),(0.92,0.90,0.84),(0.28,0.30,0.30)",
 """cx,cy,sx,sy,yaw=0.5,1.2,13.5,15.5,0.0
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy-3.8,sx,sy/2,EAVE,TOTAL,yaw=yaw)
roof_prism(b,cx,cy+3.8,sx,sy/2,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'N',4,0.9+f*2.9,2.5+f*2.9)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',5,0.9+f*2.9,2.5+f*2.9,door_at=2 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'W',0.4,3.0,2.0,4)
b.box('roof',-1.6,-8.8,2.9,3.25,8.3,4.2)  # porte-cochere south lobe
for dx in (-5,1.8): b.box('trim',dx,-10.4,0,2.9,0.25,0.25)
b.chimney(3,4,TOTAL+0.6); b.chimney(-3,-2,TOTAL+0.6)""",
 "roof_prism(b,cx,cy,sx*0.5,sy,EAVE+0.3,TOTAL+0.2,yaw=math.pi/2)  # JUDGE r1: parallel-gable read unclear",
 315)
add('87000886','Dosch, Henry E., Investment Property',
 "Elliston Apartments: joined structures 35x70ft, 2st Italianate wood front east with polygonal bays/porch + 3st rear, low-pitch hip, bracketed cornices; photo east elevation",
 "REASSIGNED a1acc8e4 named The Elliston contains 425 NW 18th Ave, 340.8m2/26.9x14.4m east bays articulate; old 598ada01 contains 325 NW 18th (wrong block south of Flanders) rejected; claimed Wickersham 410 excluded",
 "(0.72,0.66,0.58),(0.45,0.40,0.34),(0.94,0.92,0.86),(0.30,0.26,0.22)",
 """# east front section lower, west rear section taller (joined structures)
volume(b,rect_pts(7,0,13,11.5),6.6); roof_prism(b,7,0,13,11.5,6.6,8.4,hip=True)
volume(b,rect_pts(-6.5,0,14,12.5),9.0); roof_prism(b,-6.5,0,14,12.5,9.0,10.2,hip=True)
for f in (0,1):
 openings_rect(b,7,0,13,11.5,0,'E',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None,arch=True)
 openings_rect(b,0,0,26,12,0,'S',8,0.9+f*2.9,2.6+f*2.9,arch=True)
 openings_rect(b,0,0,26,12,0,'N',8,0.9+f*2.9,2.6+f*2.9,arch=True)
openings_rect(b,-6.5,0,14,12.5,0,'S',5,6.7,8.4,arch=True)
for dy in (-3.6,3.6): b.box('wall',13.8,dy,0,6.6,1.4,2.6)  # polygonal bays east
porch_rect(b,7,0,13,11.5,0,'E',0.35,3.0,1.8,4)""",
 "for dy in (-3.6,3.6): b.box('glass',14.6,dy,0.9,5.8,0.3,1.8)  # JUDGE r1: east bay glazing absent vs photo",
 90)
add('07000842','Costanzo Family House',
 "2.5st American Foursquare Craftsman, SE front two-tier full porch wrap NE, hip wide eaves hip dormers, concrete basement, hillside double garage NE contributing, oven/terrace; photos distant/garage wall",
 "Old 6bc212f2 contains 811 SW Broadway Dr, articulated 157m2 vs house ~89m2+garage; delineated SW house lobe + NE garage low concrete, neighbours 801/815 rejected",
 "(0.82,0.76,0.66),(0.38,0.35,0.32),(0.92,0.89,0.82),(0.40,0.35,0.30)",
 """cx,cy,sx,sy,yaw=-2,0,10.4,8.5,0.7
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',3,0.9+f*2.9,2.5+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',3,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,2.9,2.0,5)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,5.6,1.8,5)
dormer_rect(b,cx,cy,yaw,'S',0,EAVE)
b.box('stone',5.5,2.5,0,2.9,7.5,5.5,yaw=yaw); b.box('stone',5.5,2.5,2.9,3.25,8,6,yaw=yaw)  # hillside garage/terrace NE""",
 "dormer_rect(b,cx,cy,yaw,'E',0,EAVE,w=1.7)  # JUDGE r1: hip dormers only one face vs text",
 135)
add('02001484','Clarke--Mossman House',
 "c1893 Colonial Revival Classic Box 2st symmetrical square volume facing east, full-width/wraparound porch, hip dormers, entrance pediment, paired sash, weatherboard half-timber/stucco; photo porch+hip+dormer; later garage/master-suite addition west/south",
 "Old 6c458e43 contains 1625 NW 29th Ave (NRHP point 303m east, offset), articulated 305m2: east main-box lobe + west/north addition lobes; model main at full height, additions lower; claimed d28d082f excluded",
 "(0.86,0.82,0.72),(0.40,0.36,0.32),(0.94,0.92,0.86),(0.28,0.30,0.32)",
 """cx,cy,sx,sy=6.1,-0.9,12.4,13.0
volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'E',3,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,0,'S',4,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,0,'N',4,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'E',0.95,2.9,2.1,5)
porch_rect(b,cx,cy,sx,sy,0,'S',0.6,2.9,1.9,4)
dormer_rect(b,cx,cy,0,'E',0,EAVE,w=1.8)
volume(b,rect_pts(-4,3,9,14),5.2); roof_prism(b,-4,3,9,14,5.2,7.6,hip=True,yaw=math.pi/2)  # west addition lower
b.box('wall',-9,-6,0,2.9,6.8,6.1); b.box('roof',-9,-6,2.9,3.25,7.2,6.5)  # garage SW
b.chimney(6,0,TOTAL+0.6)""",
 "dormer_rect(b,cx,cy,0,'S',0,EAVE,w=1.6); dormer_rect(b,cx,cy,0,'N',0,EAVE,w=1.6)  # JUDGE r1: hip dormers missing side faces",
 90)
add('07001377','Bowman, John and Ellen, House',
 "2.5st Colonial Revival/Craftsman stucco hollow tile, essentially square ~50x50ft, south primary, terra cotta hip roof wide eaves, short 2st gabled ells north, east 1st wing, hipped porch pent roof; photo front",
 "Old 8025ac63 contains 1719 NE Knott, 374m2 articulated main + west ell + east semicircular bay; delineated main square lobe + ells, garage/adjacent extra excluded; neighbours 1700/1728 Knott rejected",
 "(0.90,0.87,0.80),(0.56,0.34,0.26),(0.95,0.93,0.88),(0.52,0.34,0.28)",
 """cx,cy,sx,sy=0.5,0.5,16.5,15.5
volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'S',4,0.9+f*2.9,2.6+f*2.9,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,0,'E',4,0.9+f*2.9,2.6+f*2.9)
 openings_rect(b,cx,cy,sx,sy,0,'W',4,0.9+f*2.9,2.6+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'S',0.7,3.0,2.2,5)
for dx in (-6,7):
 volume(b,rect_pts(dx,9.5,5,4),6.2); roof_prism(b,dx,9.5,5,4,6.2,8.6,yaw=math.pi/2)  # north ells
b.box('wall',10.8,-4,0,3.2,2.8,5.5)  # east semicircular bay approx
dormer_rect(b,cx,cy,0,'S',0,EAVE,w=1.8)""",
 "dormer_rect(b,cx,cy,0,'E',0,EAVE,w=1.6)  # JUDGE r1: roof dormer rhythm incomplete",
 180)
add('05000574','Pfunder, Louis, House',
 "2.5st wood-frame foursquare roughly square plan, 2770sqft/2 floors, east front asymmetric hip porch scroll brackets, wood shingles, detached garage Myrtle; photo east primary",
 "Old ab6ab669 contains 2211 SW Vista, elongated diagonal 273m2/23.3x19.7m bounds vs ~129m2 plan; polygon does not articulate square main lobe vs garage/patio/adjacent mass - delineation would be invented",
 "(0.74,0.66,0.56),(0.42,0.39,0.36),(0.92,0.89,0.83),(0.25,0.30,0.28)",
 """volume(b,b.pts,EAVE)
roof_prism(b,1,0,16,13,EAVE,TOTAL,yaw=-0.5,hip=True)
for f in (0,1):
 openings_rect(b,1,0,16,13,-0.5,'E',3,0.9+f*2.9,2.5+f*2.9,door_at=0 if f==0 else None)
 openings_rect(b,1,0,16,13,-0.5,'S',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,1,0,16,13,-0.5,'E',0.45,2.9,2.0,4)
dormer_rect(b,1,0,-0.5,'E',0,EAVE)""",
 "porch_rect(b,1,0,16,13,-0.5,'E',0.55,3.1,2.3,5)  # JUDGE r1: east porch understated; still held, lobe invented",
 90)
add('78002312','Dosch, Henry E., House',
 "Original 2st house 40x33ft wood frame brick foundation, main gable cedar, c1893 1st north wing + sunroom, full-width front porch flat roof chamfered posts, central entry vestibule; historic snapshot views",
 "Old b734988c place Henry E. Dosch House inside, contains 4825 SW Dosch Park Ln (renumbered from 5298 SW Dosch Rd), articulated diagonal 296m2 main+wings; delineated main lobe + wing low; neighbours Dosch Park Ln rejected",
 "(0.82,0.78,0.68),(0.42,0.38,0.34),(0.92,0.90,0.84),(0.30,0.26,0.22)",
 """cx,cy,sx,sy,yaw=0,0,12.2,10.0,0.6
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,yaw,'S',4,0.9+f*2.7,2.4+f*2.7,door_at=1 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,yaw,'E',3,0.9+f*2.7,2.4+f*2.7)
 openings_rect(b,cx,cy,sx,sy,yaw,'W',3,0.9+f*2.7,2.4+f*2.7)
porch_rect(b,cx,cy,sx,sy,yaw,'S',0.95,2.8,2.0,5)
b.box('wall',-5,7,0,3.2,8,5,yaw=yaw); b.box('roof',-5,7,3.2,4.4,8.5,5.5,yaw=yaw)  # north wing
dormer_rect(b,cx,cy,yaw,'S',-3,EAVE); dormer_rect(b,cx,cy,yaw,'S',3,EAVE)
b.chimney(0,0,TOTAL+0.6)""",
 "b.box('wall',0,-6.2,0,2.8,2.2,1.6,yaw=yaw)  # JUDGE r1: central entry vestibule projecting into porch absent",
 200)
add('100011447','Burkes-Belluschi House',
 "SUBSTITUTE (nomination not digitized, NPS returns PNG placeholder): Belluschi 1944-48 1st 2500sqft flat roof deep eaves ribbon windows east cedar/timber stone fireplace trellis entry",
 "Old b9a50f00 contains 700 NW Rapidan Ter, cross/T 422m2 vs original 232m2 + later addition/teahouse; substitute evidence cannot delineate original vs addition lobe confidently in latest polygon (unchanged)",
 "(0.62,0.48,0.34),(0.34,0.32,0.30),(0.82,0.74,0.62),(0.42,0.38,0.34)",
 """volume(b,rect_pts(-2,3,20,8),3.35,mat='wall'); flat_slab(b,rect_pts(-2,3,21,9),3.5)
volume(b,rect_pts(0,-7,8,13),3.0); flat_slab(b,rect_pts(0,-7,9,14),3.15)
openings_rect(b,-2,3,20,8,0,'S',6,0.8,2.9,w=2.4)
openings_rect(b,0,-7,8,13,0,'E',4,0.8,2.7,w=2.2)
b.box('stone',2,3,3.5,5.2,1.5,1.1)""",
 "openings_rect(b,-2,3,20,8,0,'N',5,0.8,2.9,w=2.2)  # JUDGE r1: ribbon windows one face only; still held",
 60)
add('89001970','Gedamke, William, House',
 "2st Queen Anne cottage tri-gabled ell 25x40ft L-plan, patterned shingles 2nd, beveled bays jetties brackets, porch in ell angle, central brick chimney octagonal window east; photo view south front on Powell",
 "Old 9477ef93 rectangle 704m2/21.3x34.8m contains Gresham Family Medicine place, exact 1304 E Powell point 56m SW outside polygon; no house-scale lobe, neighbours commercial 1294/1312 Powell - identity/siting not converged, house may be replaced",
 "(0.76,0.66,0.52),(0.40,0.36,0.32),(0.90,0.86,0.76),(0.28,0.30,0.32)",
 """# held form sculpt only, sited on SW lobe of merged polygon - NOT publishable siting
cx,cy,sx,sy=-3,-9,7.6,12.2
volume(b,rect_pts(cx,cy,sx,sy),EAVE); roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2)
volume(b,rect_pts(cx+4,cy-3,6,7),5.6); roof_prism(b,cx+4,cy-3,6,7,5.6,8.8)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'N',2,0.9+f*2.9,2.5+f*2.9,door_at=0 if f==0 else None)
 openings_rect(b,cx,cy,sx,sy,0,'E',4,0.9+f*2.9,2.5+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'N',0.6,2.8,1.8,3)
b.chimney(cx,cy,TOTAL+0.7)""",
 "b.box('glass',cx+sx/2+0.1,cy+2,4.2,5.2,0.25,0.9)  # JUDGE r1: octagonal east window absent; still held identity",
 0)
add('80003359','Buehner, Philip, House',
 "2.5st Colonial Revival wood 40x80ft west front 5 bays, 2st portico paired Corinthian columns deck balustrade, pedimented dormers round-arch, east pavilion + veranda, south pergola; photo west front; seminary buildings behind/north",
 "Old 104a4567 contains 5511 SE Hawthorne, 802m2/40.2x21m merges seminary east; delineated WEST lobe 12.2m deep x21m (house 12.2x24.4, N-S short), 513c4c6a north seminary block rejected (no address, behind/north per text)",
 "(0.90,0.87,0.80),(0.42,0.39,0.36),(0.96,0.94,0.90),(0.25,0.30,0.28)",
 """cx,cy,sx,sy=-14,0,12.2,21.0
volume(b,rect_pts(cx,cy,sx,sy),EAVE)
roof_prism(b,cx,cy,sy,sx,EAVE,TOTAL,yaw=math.pi/2,hip=True)
for f in (0,1):
 openings_rect(b,cx,cy,sx,sy,0,'W',5,0.9+f*2.9,2.7+f*2.9,door_at=2 if f==0 else None,arch=f==1)
 openings_rect(b,cx,cy,sx,sy,0,'S',3,0.9+f*2.9,2.7+f*2.9)
 openings_rect(b,cx,cy,sx,sy,0,'N',3,0.9+f*2.9,2.7+f*2.9)
porch_rect(b,cx,cy,sx,sy,0,'W',0.42,5.8,2.6,4)  # 2st portico
for dy in (-7,0,7): dormer_rect(b,cx,cy,0,'W',dy,EAVE,w=1.6)
b.box('wall',-6.5,0,0,6.4,3.6,9)  # east pavilion
b.chimney(-10,-6,TOTAL+0.6)""",
 "porch_rect(b,cx,cy,sx,sy,0,'W',0.5,6.2,3.0,6)  # JUDGE r1: portico columns/deck understated vs west photo",
 270)
add('00000801','Oregon State Bank Building',
 "1927 1st Renaissance Revival modified-wedge flat roof ~28ft, brick/terra cotta, east facade 83'2 south 50' west 50'11 NW 59'6, round-arched windows terra cotta pilasters, chamfered entrance; photo street elevations looking SE",
 "Old 49367861 triangle 1635m2 contains 4200 NE Sandy + 4218/1815 43rd merged adjoining; delineated SW wedge lobe by nomination facade dims along diagonal Sandy frontage, NE mass excluded",
 "(0.80,0.66,0.48),(0.42,0.40,0.38),(0.92,0.87,0.74),(0.55,0.38,0.26)",
 """wedge=[(-31.5,-21.1),(-16,-21.4),(-16,3.0),(-31.2,-6.0)]
volume(b,wedge,EAVE); flat_slab(b,wedge,EAVE)
# arched openings: west + south faces, diagonal NW face boxes
openings_rect(b,-23.7,-13.5,15.5,15,0,'W',4,1.2,6.8,w=1.6,arch=True)
openings_rect(b,-23.7,-13.5,15.5,15,0,'S',3,1.2,6.8,w=1.6,arch=True)
for t in (0.2,0.4,0.6,0.8):
 x=-31.2+15.2*t; y=-6+9*t
 b.box('trim',x,y,1.1,7.0,1.9,0.25,yaw=0.53); b.box('glass',x,y,1.2,6.8,1.6,0.3,yaw=0.53)
b.box('accent',-16.2,2.6,0,7.6,2.2,2.2,yaw=0.53)  # chamfered entrance approx""",
 "b.box('trim',-23.7,-21.6,7.4,8.4,15.5,0.35)  # JUDGE r1: terra cotta parapet band absent south",
 315)
add('86003175','Benson Hotel',
 "1913 12st French Renaissance red brick/off-white terra cotta, copper/green-tile mansard pedimented dormers, V-plan light court, Broadway entrance, 2st terra cotta base + 8st shaft + capital; 1913 rendering east/north. Parcel 100x200ft, 1913 block 100x100ft SW, 1959 southern addition",
 "Old 6b6bd3c3 named The Benson contains 309 SW Broadway + Benson places, rectangle 1834m2 = full 100x200 parcel (NRHP point 970m north offset); delineated NORTH/1913 half 100x100ft lobe only, 1959 addition not modelled; c00c25fa 310 Park Ave rejected",
 "(0.55,0.34,0.28),(0.30,0.42,0.36),(0.90,0.86,0.76),(0.28,0.30,0.32)",
 """cx,cy,sx,sy,yaw=10.5,13.5,30.5,30.5,0.91
volume(b,rect_pts(cx,cy,sx,sy,yaw),EAVE)
volume(b,rect_pts(cx,cy,sx+0.4,sy+0.4,yaw),7.0,mat='trim')  # terra cotta base
roof_prism(b,cx,cy,sx,sy,EAVE,TOTAL,yaw=yaw,hip=True)
for f in range(9):
 h0=8.5+f*3.1
 openings_rect(b,cx,cy,sx,sy,yaw,'E',7,h0,h0+1.9,w=1.3)
 openings_rect(b,cx,cy,sx,sy,yaw,'S',7,h0,h0+1.9,w=1.3)
 openings_rect(b,cx,cy,sx,sy,yaw,'N',5,h0,h0+1.9,w=1.3)
openings_rect(b,cx,cy,sx,sy,yaw,'E',5,0.5,5.5,w=2.2,arch=True,door_at=2)
for dx in (-10,-5,0,5,10): dormer_rect(b,cx,cy,yaw,'E',dx,EAVE,w=1.7)""",
 "for dx in (-10,-5,0,5,10): dormer_rect(b,cx,cy,yaw,'S',dx,EAVE,w=1.7)  # JUDGE r1: mansard dormers one face only vs rendering",
 125)

EAVE_TOTAL={'93000450':(6.4,9.2),'88001312':(7.0,11.0),'91000137':(6.6,9.8),'89000084':(6.6,9.2),'91000145':(6.8,11.2),'91000148':(7.0,10.4),'07001261':(4.6,7.4),'90000839':(5.6,9.0),'90000287':(6.8,9.8),'87000886':(6.6,9.2),'07000842':(7.0,9.6),'02001484':(6.4,9.6),'07001377':(7.4,11.0),'05000574':(6.8,9.8),'78002312':(6.0,8.8),'100011447':(3.5,5.2),'89001970':(6.4,11.0),'80003359':(7.6,10.4),'00000801':(8.4,9.2),'86003175':(38.0,47.0)}
for ref,(name,ev,dec,col,body,fix,az) in S.items():
    eave,total=EAVE_TOTAL[ref]
    txt=f'''#!/usr/bin/env python3
# {ref} {name} -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/{ref}-*.pdf; 100011447 not digitized, substitute labelled).
# {ev}
# Match: {dec}
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0,'pipeline/manual')
from _oregon_multnomah_builder import B, finish, ROOT, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='{ref}'; EAVE={eave}; TOTAL={total}; AZ={az}
b=B(REF,wall={col.split('),(')[0] if False else ''}wall=None) if False else None
'''
    # colors tuple string is "(wall),(roof),(trim),(accent)"
    parts=col.split('),(')
    wall='('+parts[0].strip('()')+')'; roof='('+parts[1]+')'; trim='('+parts[2]+')'; accent='('+parts[3].strip('()')+')'
    txt=f'''#!/usr/bin/env python3
# {ref} {name} -- MANUAL bespoke re-sculpt, Oregon Multnomah held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text Section 7 + Photos viewed
# (cache conflation/oregon-multnomah/cache/{ref}-*.pdf; 100011447 not digitized, substitute labelled).
# {ev}
# Match: {dec}
# Latest Overture 2026-12-16.0 per-target +1km (conflation/oregon-multnomah/phase1.json);
# claimed finished GERS excluded; no Overpass. Lobe coords UTM10N m rel chosen-polygon centroid.
import sys, math
sys.path.insert(0,'pipeline/manual')
from _oregon_multnomah_builder import B, finish, ROOT, volume, rect_pts, roof_prism, flat_slab, openings_rect, porch_rect, dormer_rect
REF='{ref}'; EAVE={eave}; TOTAL={total}; AZ={az}
b=B(REF,wall={wall},roof={roof},trim={trim},accent={accent})
b.colors['brick']=(0.55,0.32,0.26); b.colors['stone']=(0.60,0.57,0.52)
{body}
n=sys.argv[1] if len(sys.argv)>1 else '1'
if n in ('2','3'):
    {fix}
finish(b,ROOT/f"models/oregon/multnomah/models-by-gers/{{__import__('json').load(open(ROOT/'conflation/oregon-multnomah/phase1.json')) and ''}}" if False else ROOT/'models/oregon/multnomah/models-by-gers/PLACEHOLDER.gltf',f'{{REF}}-render{{n}}.png',az=AZ)
'''
    # fix finish path: use record gers
    txt=txt.replace("from _oregon_multnomah_builder import B, finish, ROOT,","from _oregon_multnomah_builder import B, finish, ROOT, record,")
    import re
    txt=re.sub(r"finish\(b,ROOT/f.*?az=AZ\)\n", "finish(b,ROOT/f\"models/oregon/multnomah/models-by-gers/{record(REF)['gers']}.gltf\",f'{REF}-render{n}.png',az=AZ)\n",txt,flags=re.S)
    (ROOT/f'pipeline/manual/{ref}.py').write_text(txt)
    print(ref,'written')

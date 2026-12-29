#!/usr/bin/env python3
"""MANUAL bespoke: Clark, Charles W., Mansion (76001128), Butte, 108 N Washington.
Read Section 7 + Photos p.1 (SW corner looking NE; p.2 caption).
Text: 2.5-story Chateauesque on elevated basement, NE corner Broadway/
Washington, long rectangular plan ~2600 sq ft/floor, large circular SW tower
+ 3-sided full-height bay at north end of west facade, both 3.5 stories,
steep conical (tower) / octagonal (bay) slate roofs, steep hip main roof
with dormers, checkerboard light/dark red brick, gray limestone enframements/
string courses/battlement course on tower+bay, arched main-level lintels,
stained/diamond glass, 2 very tall corbelled chimneys, 1-story square
enclosed entry porch at basement level on south facade east of tower with
semicircular arched iron gate. 1-story frame garage NW (not in footprint,
not modeled).
Photo: tower centre with balcony, arcaded band, diamond-pattern band,
conical roof w/ 2 gable dormers+finial, tall chimney behind; west facade
paired windows + dormer, bay far left; south facade right w/ arched entry
porch; adjacent wood house far right is NOT part of mansion.
Footprint: OSM rectangle 26.6x20.6m = ~545m2, irreconcilable with
2600sqft (241m2) floors and photo proportions: merged/oversized eastward.
Sculpt evidence form anchored on SW street corner (west+south edges):
main 12.5x20m. Flagged footprintMismatch. Overture height 8.13m approx
main eave; eave 9.6 (basement+2 tall floors), tower cone/finial 17.4.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P, render
from manual_lib import write_model, ROOT
REF,GERS="76001128","4eb84101-69b1-4c5e-97a8-6c5f7860cb28"
EAVE,TOTAL=9.6,17.4
NOTE="Manual from Sec.7+photo p.1 SW view. Footprint 26.6x20.6m merged/oversized vs 2600sqft floors: evidence form 12.5x20m anchored SW corner, flagged. Eave 9.6/tower 17.4 inferred (Overture 8.13 approx eave)."
REVIEW={"iterations":2,"photoPagesViewed":[1,2],
 "renders":[f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png"],
 "evidenceQuotes":["large two and one half story mansion on an elevated basement","large circular tower at the southwest corner and a three-sided full-height bay at the north end of the west facade","Both of these elements are three and one half stories on an elevated basement, the tower topped by a steep conical roof and the bay topped by a steep octagonal roof","brick bearing walls in checkerboard and other patterns of light and dark red brick","cut gray limestone window enframements, surrounds, and string courses, including a course in a battlement motif","A hip roof covers the main mass of the mansion, pierced by dormers","All roof plains are very steep and are of slate","Two very tall chimneys","one-story, square, projecting porch at basement level on the south facade, just east of the circular tower","semicircular, arched opening"],
 "gaps":["Footprint merged/oversized eastward (see footprintMismatch); east elevation inferred, garage NW not modeled (not in footprint).","Checkerboard brick/diamond band approximated with material bands, no photo textures; stained glass as dark accent glass.","Heights inferred from stories/photo; Overture 8.13m not total height."],
 "footprintMismatch":"Overture/OSM footprint is a 26.6x20.6m rectangle (~545 m2), more than double the nomination's ~2600 sq ft (241 m2) floors and far wider than photo proportions; it appears merged with/expanded over the adjacent building east. Sculpted evidence form (main 12.5x20m + SW tower + west bay) anchored on the SW street corner (west/south footprint edges); east portion of polygon left empty."}
def vol(B,x0,x1,y0,y1,h0,h1,mat="wall",top=False):
    c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]; ref=[(x0+x1)/2,(y0+y1)/2]
    for i in range(4): B.wall(c[i],c[(i+1)%4],h1,mat,h0,0.0,ref)
    if top: B.g.quad(mat,P(c[0],h1),P(c[3],h1),P(c[2],h1),P(c[1],h1),u=3,v=2)
def dormer(B,x,y,face):
    # small gabled dormer box on roof slope, face='W'/'E'/'S'
    vol(B,x-0.55,x+0.55,y-0.55,y+0.55,10.2,11.9,"wall")
    if face=="W":
        B.window([x-0.55,y-0.55],[x-0.55,y+0.55],0.5,0.65,10.6,11.6,"accent",ref=[x,y])
        B.g.triangle("roof",P([x-0.75,y-0.75],11.9),P([x-0.75,y+0.75],11.9),P([x-0.75,y],12.7))
        B.g.quad("roof",P([x-0.75,y-0.75],11.9),P([x+0.8,y-0.75],11.9),P([x+0.8,y],12.7),P([x-0.75,y],12.7))
        B.g.quad("roof",P([x+0.8,y+0.75],11.9),P([x-0.75,y+0.75],11.9),P([x-0.75,y],12.7),P([x+0.8,y],12.7))
    else:
        B.window([x+0.55,y+0.55],[x+0.55,y-0.55],0.5,0.65,10.6,11.6,"accent",ref=[x,y])
        B.g.triangle("roof",P([x+0.75,y+0.75],11.9),P([x+0.75,y-0.75],11.9),P([x+0.75,y],12.7))
        B.g.quad("roof",P([x+0.75,y+0.75],11.9),P([x-0.8,y+0.75],11.9),P([x-0.8,y],12.7),P([x+0.75,y],12.7))
        B.g.quad("roof",P([x-0.8,y-0.75],11.9),P([x+0.75,y-0.75],11.9),P([x+0.75,y],12.7),P([x-0.8,y],12.7))
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    X0,X1,Y0,Y1=-12.5,0.0,-10.0,10.0; ref=[-6.25,0]
    vol(B,X0,X1,Y0,Y1,0,EAVE)
    faces=[([X0,Y0],[X0,Y1]),([X0,Y1],[X1,Y1]),([X1,Y1],[X1,Y0]),([X1,Y0],[X0,Y0])]
    for a,b in faces:
        B.strip(a,b,0,1.6,"trim",0.10,ref)          # elevated basement stone
        B.strip(a,b,4.55,4.85,"trim",0.12,ref)      # limestone string courses
        B.strip(a,b,7.75,8.05,"trim",0.12,ref)
        B.strip(a,b,9.25,EAVE,"trim",0.20,ref)      # eaves course
    # steep hip roof, ridge N-S
    e=[[X0-0.35,Y0-0.35],[X1+0.35,Y0-0.35],[X1+0.35,Y1+0.35],[X0-0.35,Y1+0.35]]; r=[[-6.25,-5.2],[-6.25,5.2]]
    B.g.triangle("roof",P(e[0],EAVE),P(e[1],EAVE),P(r[0],14.2))
    B.g.triangle("roof",P(e[2],EAVE),P(e[3],EAVE),P(r[1],14.2))
    B.g.quad("roof",P(e[1],EAVE),P(e[2],EAVE),P(r[1],14.2),P(r[0],14.2),u=5,v=3)
    B.g.quad("roof",P(e[3],EAVE),P(e[0],EAVE),P(r[0],14.2),P(r[1],14.2),u=5,v=3)
    for y in (-3.5,0.5,4.0): dormer(B,-10.6,y,"W")
    for y in (-2.0,2.5): dormer(B,-1.9,y,"E")
    # west facade paired windows (photo) + south/east/north
    a,b=[X0,-5.5],[X0,5.8]
    for t in (0.18,0.45,0.72):
        B.arch(a,b,t,1.5,2.1,4.4,"accent",ref=ref); B.rect(a,b,t,0.09,2.1,4.1,"trim",0.10,ref)
        B.window(a,b,t,1.5,5.3,7.6,"accent",mullions=1,ref=ref)
        B.window(a,b,t,1.1,0.45,1.45,"accent",ref=ref)
    a,b=[X1,Y0],[X0,Y0]  # south, east of tower
    for t in (0.30,0.55,0.82):
        B.arch(a,b,t,1.25,2.1,4.4,"accent",ref=ref); B.window(a,b,t,1.25,5.3,7.6,"accent",mullions=1,ref=ref)
    a,b=[X1,Y1],[X1,Y0]
    for t in (0.18,0.42,0.66,0.88):
        B.window(a,b,t,1.2,2.2,4.4,"accent",mullions=1,ref=ref); B.window(a,b,t,1.2,5.3,7.6,"accent",mullions=1,ref=ref)
    a,b=[X0,Y1],[X1,Y1]
    for t in (0.35,0.65):
        B.window(a,b,t,1.2,2.2,4.4,"accent",mullions=1,ref=ref); B.window(a,b,t,1.2,5.3,7.6,"accent",mullions=1,ref=ref)
    # SW circular tower
    tc=[-11.3,-8.7]
    B.g.cylinder("wall",[tc[0],0,-tc[1]],3.35,11.7,segments=28)
    B.g.cylinder("trim",[tc[0],0,-tc[1]],3.48,1.6,segments=28)
    B.g.cylinder("trim",[tc[0],4.55,-tc[1]],3.46,0.3,segments=28)
    B.g.cylinder("trim",[tc[0],7.75,-tc[1]],3.46,0.3,segments=28)
    # battlement/arcaded band + diamond band (roof-slate colour)
    B.g.cylinder("trim",[tc[0],8.55,-tc[1]],3.52,0.75,segments=28)
    for i in range(20):
        ang=2*math.pi*i/20; x,y=tc[0]+3.56*math.cos(ang),tc[1]+3.56*math.sin(ang)
        B.g.box("accent",[x,8.92,-y],[0.34,0.62,0.12],yaw=-ang)
    B.g.cylinder("roof",[tc[0],9.3,-tc[1]],3.50,2.15,segments=28)
    B.g.cylinder("trim",[tc[0],11.45,-tc[1]],3.72,0.32,segments=28)  # flared eave
    B.g.cone("roof",[tc[0],11.7,-tc[1]],3.95,5.2,segments=28)
    B.g.cylinder("accent",[tc[0],16.85,-tc[1]],0.09,0.55,segments=8)
    B.g.sphere("accent",[tc[0],17.15,-tc[1]],0.22,segments=10,rings=6)
    # tower windows W/S/SW + dormers in cone
    for angdeg in (180,225,270):
        ang=math.radians(angdeg); n=[math.cos(ang),math.sin(ang)]; d=[-n[1],n[0]]
        c=[tc[0]+3.38*n[0],tc[1]+3.38*n[1]]
        a=[c[0]-d[0]*0.8,c[1]-d[1]*0.8]; b=[c[0]+d[0]*0.8,c[1]+d[1]*0.8]
        B.arch(a,b,0.5,1.05,2.2,4.4,"accent",ref=tc); B.window(a,b,0.5,1.05,5.4,7.6,"accent",mullions=1,ref=tc)
        B.window(a,b,0.5,0.7,9.9,11.0,"accent",ref=tc)
    for angdeg in (200,265):
        ang=math.radians(angdeg); x,y=tc[0]+2.55*math.cos(ang),tc[1]+2.55*math.sin(ang)
        vol(B,x-0.45,x+0.45,y-0.45,y+0.45,12.6,14.1,"wall")
        B.g.cone("roof",[x,14.1,-y],0.85,0.9,segments=4)
    # tower balcony (photo, west)
    B.g.box("accent",[tc[0]-3.75,4.55,-tc[1]],[1.1,0.16,2.2])
    for dz in (-1.0,-0.5,0,0.5,1.0): B.g.box("accent",[tc[0]-4.25,5.05,-tc[1]+dz],[0.07,0.9,0.07])
    B.g.box("accent",[tc[0]-4.25,5.5,-tc[1]],[0.08,0.09,2.2])
    # north-west 3-sided bay, octagonal roof
    bay=[[-12.5,5.6],[-14.1,6.9],[-14.1,9.6],[-12.5,10.4]]
    for i in range(3): B.wall(bay[i],bay[i+1],11.4,"wall",0,0,ref)
    for i in range(3):
        B.strip(bay[i],bay[i+1],0,1.6,"trim",0.10,ref); B.strip(bay[i],bay[i+1],8.55,9.3,"trim",0.12,ref)
        B.strip(bay[i],bay[i+1],9.3,11.15,"roof",0.10,ref)
        B.arch(bay[i],bay[i+1],0.5,0.95,2.2,4.4,"accent",ref=ref)
        B.window(bay[i],bay[i+1],0.5,0.95,5.4,7.6,"accent",mullions=1,ref=ref)
        B.window(bay[i],bay[i+1],0.5,0.65,9.7,10.8,"accent",ref=ref)
    B.g.cone("roof",[-13.15,11.4,-8.25],2.15,4.3,segments=8)
    B.g.cylinder("trim",[-13.15,15.55,-8.25],0.32,0.3,segments=8)
    B.g.cylinder("accent",[-13.15,15.8,-8.25],0.06,0.8,segments=6)
    # south entry porch, arched gate, balcony above
    vol(B,-4.2,-0.4,-11.5,Y0,0,3.5)
    vol(B,-4.45,-0.15,-11.75,Y0,3.5,3.75,"trim",top=True)
    a,b=[-0.4,-11.5],[-4.2,-11.5]
    B.arch(a,b,0.5,1.7,0.15,3.1,"accent",ref=[-2.3,-10.7])
    for x in (-4.1,-2.3,-0.5): B.g.box("accent",[x,4.25,11.55],[0.07,1.0,0.07])
    B.g.box("accent",[-2.3,4.78,11.55],[3.8,0.09,0.08])
    B.steps(a,b,0.5,w=2.2,top=0.3,nsteps=2,ref=[-2.3,-10.7])
    # two very tall chimneys, corbelled caps
    for x,y in ((-8.6,-4.2),(-3.8,4.8)):
        vol(B,x-0.55,x+0.55,y-0.55,y+0.55,10.5,16.2)
        vol(B,x-0.72,x+0.72,y-0.72,y+0.72,15.55,15.9,"trim")
        vol(B,x-0.62,x+0.62,y-0.62,y+0.62,16.2,16.45,"accent",top=True)
    return B
def main():
    result=write_model(REF,"Clark, Charles W., Mansion",GERS,build(),[0.55,0.30,0.24,1],[0.32,0.34,0.38,1],[0.14,0.18,0.20,1],EAVE,TOTAL,NOTE,texture="brick")
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][1],135,12,52,target=(-6,6,0),colors={"wall":(0.55,0.30,0.24),"roof":(0.32,0.34,0.38),"trim":(0.78,0.76,0.70),"accent":(0.14,0.18,0.20)})
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][2],180,12,52,target=(-6,6,0),colors={"wall":(0.55,0.30,0.24),"roof":(0.32,0.34,0.38),"trim":(0.78,0.76,0.70),"accent":(0.14,0.18,0.20)})
    out={"ref":REF,"name":"Clark, Charles W., Mansion","manual":True,"method":"manual-bespoke","script":f"models/montana/silver_bow/76001128/sculpt.py","model":f"public/models/montana/{REF}.gltf","bytes":result["bytes"],"triangles":result["triangles"],"eaveHeightM":EAVE,"totalHeightM":TOTAL,"iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],"review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md","renders":REVIEW["renders"],"footprintMismatch":REVIEW["footprintMismatch"],
     "materials":{"npsTextPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf","npsPhotosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf","nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}","textCache":f".cache-nrhp-text/{REF}.txt","photosCache":f".cache-nrhp-photos/{REF}.pdf","photoPagesViewed":REVIEW["photoPagesViewed"],"evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,"overtureRelease":"2026-11-18.0"}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result)
if __name__=="__main__": main()

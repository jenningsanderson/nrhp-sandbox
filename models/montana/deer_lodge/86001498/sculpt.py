#!/usr/bin/env python3
"""MANUAL bespoke: Club Moderne (86001498), Anaconda, 811 E Park.
Read Section 7 + Photos p.1 (NW elevation; pp.3,5,7 interiors, captions).
Text: 1-story rectangular Art Moderne 80x24ft at Park/Ash, main entrance
recessed in curved NW corner, carrara glass all short Park (north) facade +
portion facing Ash (west), lower half horizontal bands black/ivory/gray,
upper tan panels, two large aluminum fixed windows north facade, curving
black/tan canopy over entrance+corner front, aluminum trim, beyond corner
pale yellow asbestos siding with 2 wooden doors w/ circular windows + 5
smaller fixed windows, large CLUB MODERNE marquee + smaller BAR/LOUNGE
signs black with colored neon (modeled as blank sign panels, no lettering).
Photo: streamlined curved parapet, horizontal striping, big sign NW,
vertical BAR/LOUNGE blade signs on west, flat roof, lower rear wing right.
Footprint rotated rectangle 22.9x7.9m (75x26ft vs text 80x24) fits well;
local u=east across width, v=north along length. No Overture height
(area-default 5.0); parapet 4.4, signs to 6.4 by photo proportions.
Materials: wall=pale yellow siding, trim=ivory carrara, accent=black
carrara/signs/glass, roof=dark flat.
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
REF,GERS="86001498","da87f1dc-ae32-4cb7-aff9-a135a874b44a"
EAVE,TOTAL=4.4,6.4
NOTE="Manual from Sec.7+photo p.1 NW elevation. Footprint 22.9x7.9m vs text 80x24ft (24.4x7.3m) fits; curved NW corner sculpted inside polygon corner. Parapet 4.4/signs 6.4 inferred, no Overture height."
REVIEW={"iterations":2,"photoPagesViewed":[1,2,3,4,5,6,7,8],
 "renders":[f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png"],
 "evidenceQuotes":["one story, rectangular-shaped, Art Moderne style building measuring 80' long and 24' wide","main entrance, recessed in the curved northwest corner","carrara glass covering all of the short facade along Park St. and a portion of the building facing Ash St.","lower half of the corner front is divided by horizontal bands of black, ivory and gray carrara glass","Two large, aluminum frame fixed windows pierce the north facade","curving canopy of black and tan carrara glass covers the entrance","Beyond the corner front pale yellow asbestos siding covers the building, punctuated by two wooden doors with circular windows and five smaller, fixed windows","large CLUB MODERNE marquise in front with smaller BAR and LOUNGE signs over the side doors"],
 "gaps":["Signs modeled as blank black panels/blades without lettering or neon.","Interior photos (pp.3,5,7) not modeled; east/rear elevations inferred plain siding with small windows.","Heights inferred from photo (no Overture height); carrara band colors approximated with 4-material palette."],
 "footprintMismatch":None}
U=(0.975,-0.226); V=(0.230,0.973)
def T(u,v): return [u*U[0]+v*V[0],u*U[1]+v*V[1]]
def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1),T(0,0)
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    U0,U1,V0,V1=-3.95,3.95,-11.45,11.45; R=2.3; CU,CV=U0+R,V1-R  # curved NW centre
    # walls: east, south, west (to curve), north (from curve), curved corner
    walls=[(U1,V1,U1,V0),(U1,V0,U0,V0),(U0,V0,U0,CV),(CU,V1,U1,V1)]
    for u0,v0,u1,v1 in walls:
        a,b,ref=seg(u0,v0,u1,v1); B.wall(a,b,EAVE,"wall",0,0,ref)
    arc=[]
    for i in range(7):
        ang=math.pi/2+ (math.pi/2)*i/6  # from north point to west point in uv
        arc.append(T(CU+R*math.cos(ang),CV+R*math.sin(ang)))
    for i in range(6): B.wall(arc[i],arc[i+1],EAVE,"wall",0,0,T(0,0))
    # flat roof slab + parapet cap strips
    roof=[T(U0+0.15,V0+0.15),T(U1-0.15,V0+0.15),T(U1-0.15,V1-0.15),T(CU,V1-0.15)]+arc[1:-1]+[T(U0+0.15,CV)]
    # fan triangulate (convex-ish)
    c=T(0,0)
    for i in range(len(roof)): B.g.triangle("roof",P(c,4.32),P(roof[i],4.32),P(roof[(i+1)%len(roof)],4.32),normal=[0,1,0])
    for u0,v0,u1,v1 in walls:
        a,b,ref=seg(u0,v0,u1,v1); B.strip(a,b,4.18,EAVE,"trim",0.10,ref)
    for i in range(6): B.strip(arc[i],arc[i+1],4.18,EAVE,"trim",0.10,T(0,0))
    # carrara corner front: north facade + curve + west v>3.5
    def carrara(a,b,ref):
        B.strip(a,b,0,0.95,"accent",0.09,ref)       # black band base
        B.strip(a,b,0.95,1.15,"trim",0.10,ref)      # ivory stripe
        B.strip(a,b,1.15,2.55,"trim",0.07,ref)      # ivory/gray lower
        for h in (1.55,1.95,2.35): B.strip(a,b,h,h+0.09,"accent",0.11,ref)
        B.strip(a,b,2.62,2.82,"accent",0.12,ref)    # black speed stripe
        B.strip(a,b,2.82,4.18,"trim",0.06,ref)      # tan/ivory upper panels
    a,b,ref=seg(CU,V1,U1,V1); carrara(a,b,ref)
    for i in range(6): carrara(arc[i],arc[i+1],T(0,0))
    a,b,ref=seg(U0,1.5,U0,CV); carrara(a,b,ref)
    # north large fixed windows (2)
    a,b,ref=seg(CU,V1,U1,V1)
    for t in (0.30,0.72): B.window(a,b,t,1.9,1.25,2.5,"accent",mullions=2,ref=ref)
    # west carrara window + recessed curved-corner entrance (45deg arc seg)
    a,b,ref=seg(U0,1.5,U0,CV); B.window(a,b,0.45,1.5,1.25,2.5,"accent",mullions=1,ref=ref)
    B.door(arc[2],arc[3],0.5,w=1.15,h0=0.05,h1=2.5,mat="accent",ref=T(0,0))
    B.disc(arc[2],arc[3],0.5,0.85,1.65,"trim",0.10,ref=T(0,0))  # circular door motif (photo)
    # curving canopy over entrance/corner at h2.7, protruding segments
    for i in range(6):
        ang0=math.pi/2+(math.pi/2)*i/6; ang1=math.pi/2+(math.pi/2)*(i+1)/6
        p=[T(CU+(R+0.05)*math.cos(ang0),CV+(R+0.05)*math.sin(ang0)),T(CU+(R+0.05)*math.cos(ang1),CV+(R+0.05)*math.sin(ang1)),
           T(CU+(R+0.95)*math.cos(ang1),CV+(R+0.95)*math.sin(ang1)),T(CU+(R+0.95)*math.cos(ang0),CV+(R+0.95)*math.sin(ang0))]
        B.g.quad("accent",P(p[0],2.72),P(p[1],2.72),P(p[2],2.60),P(p[3],2.60),u=1,v=1)
        B.g.quad("trim",P(p[3],2.60),P(p[2],2.60),P(p[2],2.48),P(p[3],2.48),u=1,v=1)
    a,b,ref=seg(U0,1.5,U0,CV); B.strip(a,b,2.48,2.72,"accent",0.55,ref)
    # west pale-yellow siding beyond: 2 doors w/ circular windows, 5 small windows, speed lines
    a,b,ref=seg(U0,V0,U0,1.5)
    for h in (3.55,3.85): B.strip(a,b,h,h+0.08,"trim",0.06,ref)
    for t in (0.82,0.38):  # BAR / LOUNGE doors (t from south)
        B.door(a,b,t,w=1.0,h0=0.05,h1=2.45,mat="accent",ref=ref)
        B.disc(a,b,t,0.55,1.75,"trim",0.10,ref=ref)
    for t in (0.95,0.68,0.55,0.24,0.10): B.window(a,b,t,0.75,1.7,2.45,"accent",ref=ref)
    # east + south plain, small windows inferred
    a,b,ref=seg(U1,V1,U1,V0)
    for t in (0.2,0.45,0.7,0.9): B.window(a,b,t,0.8,1.7,2.45,"accent",ref=ref)
    a,b,ref=seg(U1,V0,U0,V0); B.door(a,b,0.5,w=1.0,h0=0.05,h1=2.4,mat="accent",ref=ref)
    # vertical blade signs BAR (v~4.6) / LOUNGE (v~-3.2), blank, no lettering
    yaw=math.atan2(-V[1],V[0])
    for v in (4.6,-3.2):
        p=T(U0-0.85,v); B.g.box("accent",[p[0],3.95,-p[1]],[1.5,2.9,0.20],yaw=yaw)
        p=T(U0-0.85,v); B.g.box("trim",[p[0],5.48,-p[1]],[1.6,0.18,0.28],yaw=yaw)
        p=T(U0-0.25,v); B.g.box("accent",[p[0],2.75,-p[1]],[0.7,0.14,0.9],yaw=yaw)  # canopy blade base
    # large marquee sign NW corner on fin/posts, blank panel facing NW
    p=T(U0-1.35,V1+0.75); B.g.box("accent",[p[0],5.35,-p[1]],[3.6,2.05,0.28],yaw=math.radians(-38))
    p=T(U0-0.35,V1-0.4); B.g.box("trim",[p[0],4.9,-p[1]],[0.35,2.6,0.35],yaw=math.radians(-38))  # fin
    for du in (-0.6,0.4):
        p=T(U0+du,V1-0.2); B.g.cylinder("accent",[p[0],4.3,-p[1]],0.07,1.4,segments=8)
    return B
def main():
    result=write_model(REF,"Club Moderne",GERS,build(),[0.88,0.80,0.55,1],[0.30,0.29,0.27,1],[0.10,0.10,0.11,1],EAVE,TOTAL,NOTE,texture="stucco")
    cols={"wall":(0.88,0.80,0.55),"roof":(0.30,0.29,0.27),"trim":(0.93,0.90,0.82),"accent":(0.10,0.10,0.11)}
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][1],-135,13,46,target=(0,2.4,0),colors=cols)
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][2],180,13,46,target=(0,2.4,0),colors=cols)
    out={"ref":REF,"name":"Club Moderne","manual":True,"method":"manual-bespoke","script":f"models/montana/deer_lodge/86001498/sculpt.py","model":f"public/models/montana/{REF}.gltf","bytes":result["bytes"],"triangles":result["triangles"],"eaveHeightM":EAVE,"totalHeightM":TOTAL,"iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],"review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md","renders":REVIEW["renders"],"footprintMismatch":REVIEW["footprintMismatch"],
     "materials":{"npsTextPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf","npsPhotosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf","nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}","textCache":f".cache-nrhp-text/{REF}.txt","photosCache":f".cache-nrhp-photos/{REF}.pdf","photoPagesViewed":REVIEW["photoPagesViewed"],"evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,"overtureRelease":"2026-11-18.0"}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result)
if __name__=="__main__": main()

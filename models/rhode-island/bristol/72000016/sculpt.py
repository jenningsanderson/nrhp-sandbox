#!/usr/bin/env python3
"""Longfield (72000016), Bristol, Bristol County, RI.
Evidence: 1848-50 wooden Gothic Revival (attrib. Russell Warren), faces west; front portion 44ft4in across by 25ft6in deep excluding porch, 26x38ft rear wing giving T plan, later low laundry/garage at rear.
Evidence: Two stories, crossed-gable roof of four gables plus fifth full-gable dormer south in rear wing; four chimneys, three internal, front pair with clusters of four pots.
Evidence: Symmetrical three-bay front, single-story Gothic porch across entire width with octagonal posts/caps, bracing, roof railing and octagonal pinnacles on raised centre pavilion; full gable over central entrance, sidelights and three-section transom.
Evidence: Narrow clapboards, wooden labels over doors/windows, long first-floor casements with transoms, second-floor double-hung, paired pointed Gothic windows over entrance, six attic windows (front and western south gable lancets). South porch similar, north porch simpler later. Photo p.1 from northwest pre-1907: steep crossed gables, bargeboard, finials, porch.
Match: Chosen 25a321b6 score 36.4 dist 3.6m area 287.6m2, T-shaped outline (west front block + east rear wing) matching Section 7 plan; all other candidates score 0 at 79-192m, rejected as neighbours/outbuildings. Identity confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="72000016"; NAME="Longfield"; GERS="25a321b6-6d45-46d6-92ae-3fc60712cc2c"
ANG=0; EAVE=6.2; TOTAL=11.0
WALL=[0.85, 0.82, 0.74]; ROOF=[0.30, 0.28, 0.26]; ACCENT=[0.20, 0.17, 0.14]; TEXTURE="clapboard"; TRIM=[0.92, 0.90, 0.84, 1]
ANCHOR=(-71.27898462499999, 41.69708575)
FOOTPRINTS=[
 {'gersId': '25a321b6-6d45-46d6-92ae-3fc60712cc2c', 'version': 1, 'outline': [[-71.2789985, 41.6971655], [-71.2791115, 41.6971635], [-71.2791055, 41.6970055], [-71.2789765, 41.6970075], [-71.2789775, 41.6970375], [-71.2788535, 41.6970405], [-71.2788565, 41.6971345], [-71.2789975, 41.6971315], [-71.2789985, 41.6971655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008448861cdbd151c0223317b83cd94440001c7bf6dcd151c0823b50a73cd944408fa850dddcd151c0ead0e97937d9444090f63fc0dad151c08ac8b08a37d9444078b471c4dad151c0f54a598638d9444002b859bcd8d151c066be839f38d94440bbf1eec8d8d151c0e7340bb43bd944409c8a5418dbd151c076c1e09a3bd944408448861cdbd151c0223317b83cd94440",-71.27898462499999,41.69708575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 judge fix: shrink T-plan to documented size inside the
    # footprint (front 13.5x7.8m = 44'4"x25'6" excl. porch, rear wing
    # 7.9x11.6m = 26x38ft); footprint excess east is the later low
    # laundry/garage ell. Front face rooted at footprint west edge.
    s.walls(-10.5,-2.7,-6.75,6.75,0,6.2); s.roof_gable(-10.5,-2.7,-6.75,6.75,6.2,9.6,axis="v")
    s.roof_gable(-10.65,-4.0,-2.6,2.6,6.2,9.0,axis="u")  # entrance cross gable
    s.walls(-2.7,8.9,-3.95,3.95,0,5.8); s.roof_gable(-2.7,8.9,-3.95,3.95,5.8,8.6,axis="u")
    s.walls(8.9,10.7,-3.2,2.2,0,2.6,mat="trim"); s.box(8.8,10.8,-3.3,2.3,2.6,2.85,mat="roof")
    s.win(((10.7,-3.2),(10.7,2.2)),0.5,2.2,0.1,2.3,"door")  # garage opening
    # front porch: pitched shingled roof, raised centre pavilion
    s.roof_shed_u(-12.3,-10.4,-6.9,6.9,3.15,3.8)
    s.roof_shed_u(-12.5,-10.4,-2.1,2.1,3.6,4.25)
    for v in (-6.3,-4.2,4.2,6.3):
        s.cyl(-12.05,v,0.15,0,3.15,mat="trim",seg=8)  # octagonal posts
        s.box(-12.28,-11.82,v-0.23,v+0.23,2.78,3.05,mat="trim")  # caps
    for v in (-1.9,1.9):
        s.cyl(-12.25,v,0.16,0,3.6,mat="trim",seg=8)
        s.box(-12.5,-12.0,v-0.25,v+0.25,3.2,3.5,mat="trim")
    s.brackets(((-12.05,-6.3),(-12.05,-2.4)),3.15,n=4)  # porch bracing
    s.brackets(((-12.05,2.4),(-12.05,6.3)),3.15,n=4)
    s.rail(((-12.15,-6.6),(-12.15,-2.3)),3.3,3.95,n=9)  # porch roof railing
    s.rail(((-12.15,2.3),(-12.15,6.6)),3.3,3.95,n=9)
    for v in (-2.0,2.0): s.cone(-12.35,v,0.2,4.05,4.95,mat="trim",seg=8)  # pavilion pinnacles
    # south porch (similar, Gothic rail) and simpler later north porch
    s.roof_shed_v(-10.3,-3.0,-8.05,-6.7,2.95,3.5)
    for u in (-9.8,-7.0,-4.2): s.cyl(u,-7.85,0.14,0,2.95,mat="trim",seg=8)
    s.rail(((-10.1,-7.9),(-3.4,-7.9)),0.45,1.15,n=13)
    s.roof_shed_v(-9.5,-4.5,6.7,7.75,3.35,2.95)
    for u in (-9.2,-7.0,-4.8): s.column(u,7.55,0,2.95,r=0.11)
    front=((-10.5,-6.75),(-10.5,6.75))
    def label(u_face,v,w,h): s.box(u_face-0.14,u_face+0.02,v-w/2,v+w/2,h,h+0.17,mat="trim")
    for v in (-4.3,4.3):  # long first-floor casements + transom, labels
        s.win(front,(v+6.75)/13.5,1.5,0.55,3.05)
        s.win(front,(v+6.75)/13.5,1.5,3.12,3.5)
        label(-10.5,v,1.9,3.56)
        s.win(front,(v+6.75)/13.5,1.15,3.95,5.85); label(-10.5,v,1.55,5.9)
    s.win(front,0.5,1.3,0.1,2.95,"door")
    for v in (-0.95,0.95): s.win(front,(v+6.75)/13.5,0.36,0.25,2.95)  # sidelights
    s.win(front,0.5,2.25,3.02,3.45)  # three-section transom (2 mullions)
    label(-10.5,0,2.65,3.5)
    for v in (-0.65,0.65): s.win(front,(v+6.75)/13.5,0.85,3.95,6.0,"gothic")
    s.win(((-10.65,-2.6),(-10.65,2.6)),0.5,0.7,7.0,8.6,"gothic")  # front attic lancet
    for vface,seg in ((-6.75,((-10.5,-6.75),(-2.7,-6.75))),(6.75,((-2.7,6.75),(-10.5,6.75)))):
        for u in (-8.6,-4.6):
            t=(u+10.5)/7.8 if vface<0 else (-2.7-u)/7.8
            s.win(seg,t,1.35,0.6,3.05); s.win(seg,t,1.05,3.9,5.8)
        # attic: lancet only in westernmost south gable, plain elsewhere
        s.win(seg,0.5,0.7,7.0,8.5,"gothic" if vface<0 else "rect")
    s.win(((-10.5,-6.75),(-2.7,-6.75)),(-7.0+10.5)/7.8,1.1,0.1,2.7,"door")  # south porch door
    for seg in (((-2.7,-3.95),(8.9,-3.95)),((8.9,3.95),(-2.7,3.95))):
        for t in (0.24,0.52,0.8): s.win(seg,t,1.05,0.9,2.9); s.win(seg,t,1.0,3.7,5.5)
    s.dormer(3.5,-3.9,"S",5.85,w=1.6,h=1.8,depth=1.5)  # fifth full-gable dormer, south rear wing
    s.win(((8.9,-3.95),(8.9,3.95)),0.5,0.75,6.5,7.9)  # east attic, plain
    # cut-out bargeboard: stepped trim along entrance + end gable slopes
    for i in range(7):
        f=i/6
        for sgn in (-1,1):
            s.box(-10.78,-10.6,sgn*(2.6-2.6*f)-0.16,sgn*(2.6-2.6*f)+0.16,6.2+2.8*f,6.48+2.8*f,mat="trim")
            s.box(-10.5+3.9*f-0.2,-10.5+3.9*f+0.2,sgn*6.75-0.09,sgn*6.75+0.09,6.2+3.4*f,6.48+3.4*f,mat="trim")
            s.box(-2.7-3.9*f-0.2,-2.7-3.9*f+0.2,sgn*6.75-0.09,sgn*6.75+0.09,6.2+3.4*f,6.48+3.4*f,mat="trim")
    s.band(-10.5,-2.7,-6.75,6.75,0,0.5,mat="accent",off=0.07)
    s.band(-2.7,8.9,-3.95,3.95,0,0.5,mat="accent",off=0.07)
    for v in (-4.4,4.4):  # front pair: clusters of four pots
        s.chimney(-6.6,v,7.4,10.25,w=0.85,mat="trim")
        for du,dv in ((-0.22,-0.22),(0.22,-0.22),(-0.22,0.22),(0.22,0.22)):
            s.cyl(-6.6+du,v+dv,0.11,10.25,10.75,mat="accent",seg=8)
    s.chimney(2.5,0,7.2,9.5,w=0.85,mat="accent")  # rear pair: plain brick Gothic, no pots
    s.chimney(8.2,0,7.2,9.5,w=0.85,mat="accent")
    for u,v,h in ((-10.75,0,9.0),(-6.6,6.9,9.6),(-6.6,-6.9,9.6),(9.0,0,8.6)):
        s.cone(u,v,0.13,h,h+1.15,mat="trim",seg=6)  # gable finials
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m (two stories), front ridge 10.2m, finials 11.0m from steep Gothic roof in photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light texture + wall baseColorFactor so wall colour actually
    # renders (texture-only wall fell back to beige); TRIM sets trim colour.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()

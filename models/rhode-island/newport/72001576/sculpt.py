#!/usr/bin/env python3
"""Tillinghast, Charles, House (72001576), Newport, Newport County, RI.
Evidence: Much altered two-and-one-half-story gable-roof house c.1710-1720, long facade on Thames St, clapboarded walls/timber framing on brick foundation, front roof overhang and plastered coved cornice now sheathed in wood; first story modern wood/plate-glass neo-Colonial storefront; second story single and paired 6/6 sash; two-story flat-roofed rear ell with loft opening; abuts Thames sidewalk on corner lot in solid street facade.
Match: Chosen 5a5f0dd8 v1 score36.2/3.8m area273m2, nearest with margin over 28.4; footprint is squarish merged house+rear ell, documented main house inset on Thames (west) side and ell modelled east within footprint. Flagged too-big.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="72001576"; NAME="Tillinghast, Charles, House"; GERS="5a5f0dd8-e889-4af9-816f-66edb10f186e"
ANG=-4; EAVE=7.2; TOTAL=11.2
WALL=[0.93, 0.91, 0.86]; ROOF=[0.47, 0.33, 0.25]; ACCENT=[0.14, 0.17, 0.2]; TRIM=[0.94, 0.92, 0.87]; TEXTURE="clapboard"
ANCHOR=(-71.31478195, 41.48681670)
FOOTPRINTS=[
 {'gersId': '5a5f0dd8-e889-4af9-816f-66edb10f186e', 'version': 1, 'outline': [[-71.3146729, 41.4868811], [-71.3148907, 41.4869028], [-71.3148728, 41.4867377], [-71.3146914, 41.4867452], [-71.3146729, 41.4868811]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000009ccd9923d451c02fc5b01e52be44402294522b27d451c0592ab9d452be444099993ee026d451c0799dc36b4dbe444047d565e723d451c014beadaa4dbe4440009ccd9923d451c02fc5b01e52be4440",-71.31478195,41.48681670)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-8,1,-8,8,0,7.2); s.roof_gable(-8,1,-8,8,7.2,11.2,axis="v",over=0.3)
    s.walls(1,8,-5,5,0,6.4); s.box(0.8,8.2,-5.2,5.2,6.4,6.65,mat="roof")
    # --- identity/openings ---
    # Thames facade photo-true: TWO plate-glass windows, off-centre recessed door, sign band
    for v in (-4.2,2.4):
        s.win(((-8,-8),(-8,8)),(v+8)/16,2.7,0.5,3.3,mat="accent")
    s.win(((-8,-8),(-8,8)),(-0.9+8)/16,1.25,0.25,3.3,mat="trim")
    s.win(((-8,-8),(-8,8)),(6.4+8)/16,1.0,0.25,2.9,"door",mat="trim")
    s.box(-8.44,-7.95,-8,8,3.5,4.0,mat="trim")  # sign band, deeper proud (stage-7)
    for v in (-7.7,-2.35,0.55,4.35,7.7):  # brick storefront piers
        s.box(-8.28,-7.92,v-0.3,v+0.3,0,3.5,mat="roof")
    for v in (-5.1,-3.5,1.5,3.1):  # two pairs of shuttered 6/6 sash, shutters outer only
        s.win(((-8,-8),(-8,8)),(v+8)/16,0.85,4.3,6.5)
    for v in (-5.95,-2.65,0.65,3.95):
        s.box(-8.22,-8.02,v-0.24,v+0.24,4.3,6.5,mat="accent")
    s.box(-8.48,-7.93,-8,8,3.42,3.54,mat="accent")  # sign-band shadow line
    s.box(-8.48,-7.93,-8,8,3.96,4.08,mat="accent")  # sign-band top rail
    # south gable end (photo right): attic pair, paired+single shuttered sash, storefront return
    for u in (-4.4,-2.8):
        s.win(((-8,-8),(1,-8)),(u+8)/9,0.9,8.3,9.7)
    for u in (-6.0,-4.7,-1.9,0.0):
        s.win(((-8,-8),(1,-8)),(u+8)/9,0.85,4.3,6.5)
    for u in (-6.85,-3.85,-2.75,0.85):
        s.box(u-0.24,u+0.24,-8.22,-8.02,4.3,6.5,mat="accent")
    s.win(((-8,-8),(1,-8)),(-6.2+8)/9,2.2,0.5,3.3,mat="accent")
    s.win(((-8,-8),(1,-8)),(-2.6+8)/9,1.1,0.25,2.9,"door",mat="trim")
    s.win(((-8,-8),(1,-8)),(0.0+8)/9,0.9,1.15,3.0)
    s.box(-8,1,-8.3,-7.95,3.5,4.0,mat="trim")
    for u in (-5.5,-2.5):  # north gable end
        s.win(((1,8),(-8,8)),(1-u)/9,1.0,4.3,6.5)
        s.win(((1,8),(-8,8)),(1-u)/9,1.0,1.15,3.3)
    s.win(((1,8),(-8,8)),0.5,0.9,8.3,9.7)
    for v in (-3,3):
        s.win(((8,-5),(8,5)),(v+5)/10,1.05,1.15,3.3)
        s.win(((8,-5),(8,5)),(v+5)/10,1.05,4.0,5.9)
    s.win(((8,-5),(8,5)),0.5,1.05,1.15,3.3)  # east centre, ground only
    for u in (2.5,5.5):
        s.win(((8,5),(1,5)),(8-u)/7,0.95,1.15,3.3)
        s.win(((8,5),(1,5)),(8-u)/7,0.95,4.0,5.9)  # north ell wall fenestrated
        s.win(((1,-5),(8,-5)),(u-1)/7,0.95,1.15,3.3)
        s.win(((1,-5),(8,-5)),(u-1)/7,0.95,4.0,5.9)
    # Stage-7 REAL ell loft opening (east): full-height loft door replacing
    # the centre upper window it used to overlap as a slit -- proud trim
    # frame, dark opening, ledged cross-bracing, hoist beam + pulley.
    s.box(7.98,8.18,-0.95,0.95,3.80,6.34,mat="accent")
    s.box(8.14,8.28,-0.78,0.78,3.98,6.16,mat="roof")  # ledged wooden loft door
    for h in (4.45,5.15,5.85):  # ledges
        s.box(8.26,8.34,-0.78,0.78,h,h+0.14,mat="trim")
    s.box(8.26,8.34,-0.08,0.08,4.02,6.12,mat="trim")  # centre stile
    s.box(7.85,9.10,-0.16,0.16,6.58,6.86,mat="roof")  # hoist beam, projecting above parapet
    s.box(8.74,8.96,-0.21,0.21,6.12,6.60,mat="accent")  # pulley block
    s.box(8.05,8.55,-0.11,0.11,6.16,6.38,mat="roof")  # beam brace step
    s.box(8.30,8.74,-0.11,0.11,6.38,6.60,mat="roof")
    # --- materials/refinement ---
    s.band(-8,1,-8,8,0,0.55,mat="roof",off=0.12)  # brick foundation
    s.band(1,8,-5,5,0,0.5,mat="roof",off=0.1)
    s.band(-8,1,-8,8,6.55,7.25,mat="trim",off=0.22)
    # Stage-7 roof/chimney polish (Thames facade unchanged): ridge cap,
    # eave gutters, ell parapet, corbelled chimney cap + flashing.
    s.box(-3.70,-3.30,-8.32,8.32,11.12,11.34,mat="roof")  # ridge cap
    s.box(-8.42,-8.18,-8.1,8.1,6.92,7.14,mat="accent")  # Thames gutter
    s.box(1.18,1.42,-8.1,8.1,6.92,7.14,mat="accent")  # rear gutter
    s.band(1,8,-5,5,6.42,6.72,mat="trim",off=0.14)  # ell parapet/cornice
    s.chimney(-3.5,-7.0,9.8,11.85,w=1.3,mat="roof")  # tall brick stack, south gable
    s.box(-4.32,-2.68,-7.82,-6.18,11.55,11.78,mat="roof")  # corbel course
    s.box(-4.05,-2.95,-7.55,-6.45,11.82,11.98,mat="trim")  # cap slab
    s.box(-4.25,-2.75,-7.75,-6.25,9.95,10.22,mat="accent")  # flashing band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 10.4m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

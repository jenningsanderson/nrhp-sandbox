#!/usr/bin/env python3
"""Touro Synagogue National Historic Site (66000927), Newport, Newport County, RI.
Evidence: Nomination: 'hipped slate roof, a modillion cornice, a center
pedimented portico with Ionic columns, and arched Palladian windows';
'exterior brick walls are painted yellow ochre; doors and window frames
painted brown'; 'attached ... two-story ell'; built 'on an acute angle to
the street' so the Ark faces east. Photo looking east: main block right
(south) with portico and tall arched windows, lower ell left (north),
chimney on ell. HABS overall: main about 45x39 ft with north wing 28x16 ft.
Match REMATCHED 2026-12-31 (judge wrong-building): previous GERS e19eadf8 is
the Levi H. Gale House (71000022, 89 Touro St, 50 ft square, grid-aligned
bearings 10/100 deg) and is NOT reused. Chosen GERS a70db198-7ffd-4756-8fc2-
147367f7501e (Overture 2026-12-16.0, version 3, area 248 m2), across Touro St
NE of Gale: cardinal plan (edges bearing ~89/179 deg, acute ~10 deg to the
10/100 street grid) = main block 15.3x13.2 m + north ell 5.8x8.1 m, matching
HABS 45x39 ft + 28x16 ft north wing; published synagogue coordinates
41.48944,-71.31194 fall inside the main block. NRHP locator point falls in
the Gale footprint and is a locator error, not identity evidence.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u east (0 deg).
No procedural generator; explicit dimensions from evidence above. Rounds
regenerated on the rematched footprint: stage-1 massing, stage-2
identity/openings, stage-3 materials/refinement candidate."""
import json, sys
from pathlib import Path
REF="66000927"; NAME="Touro Synagogue National Historic Site"; GERS="a70db198-7ffd-4756-8fc2-147367f7501e"
ANG=0; EAVE=8.6; TOTAL=11.0
WALL=[0.82, 0.66, 0.34]; ROOF=[0.28, 0.31, 0.36]; ACCENT=[0.12, 0.1, 0.08]; TRIM=[0.36, 0.24, 0.16]; TEXTURE="brick"
ANCHOR=(-71.31192263, 41.48948490)
FOOTPRINTS=[
 {'gersId': 'a70db198-7ffd-4756-8fc2-147367f7501e', 'version': 3, 'outline': [[-71.3118318, 41.489497], [-71.3118876, 41.4894966], [-71.3118885, 41.48957], [-71.3119576, 41.4895695], [-71.3119568, 41.4894962], [-71.3120149, 41.4894958], [-71.3120135, 41.4893764], [-71.3118303, 41.4893777], [-71.3118318, 41.489497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000900000094b65d0df5d351c0bc3e73d6a7be4440ca8168f7f5d351c0694018d3a7be4440e7df2efbf5d351c0268dd13aaabe4440466f021df7d351c03ecf9f36aabe4440f370a719f7d351c01542bdcfa7be444057d7570df8d351c0c24362cca7be4440469a7807f8d351c094b7c8e2a3be4440b8191307f5d351c02372b0eda3be444094b65d0df5d351c0bc3e73d6a7be4440",-71.31192263,41.48948490)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing (main u -7.7..7.7, v -12..1.3;
    # north ell u -2.9..2.9, v 1.3..9.4, from the rematched footprint)
    s.walls(-7.7,7.7,-12,1.3,0,8.6)          # main synagogue block
    s.roof_hip(-7.7,7.7,-12,1.3,8.6,11.0,4.6)  # hipped slate roof
    s.walls(-2.9,2.9,1.3,9.4,0,6.8)          # attached two-story north ell
    s.roof_hip(-2.9,2.9,1.3,9.4,6.8,8.6,2.4)
    s.chimney(0,8.3,7.4,10.6,w=0.85,mat="wall")  # ell chimney (photo)
    # stage 2: identity / openings / signature features
    # south front: centre portico, arched Palladian windows 3 over 2
    W(((-7.7,-12),(7.7,-12)),[0.18,0.82],1.3,1.1,3.9,"arch")
    W(((-7.7,-12),(7.7,-12)),[0.18,0.5,0.82],1.3,4.9,7.9,"arch")
    # east + west main faces: arched windows both rows (Ark east end)
    for face in [((7.7,-12),(7.7,1.3)),((-7.7,1.3),(-7.7,-12))]:
        W(face,[0.25,0.5,0.75],1.25,1.1,3.9,"arch")
        W(face,[0.25,0.5,0.75],1.25,4.9,7.9,"arch")
    # north main face exposed either side of the ell
    W(((-7.7,1.3),(-2.9,1.3)),[0.5],1.2,1.1,3.9,"arch")
    W(((-7.7,1.3),(-2.9,1.3)),[0.5],1.2,4.9,7.9,"arch")
    W(((2.9,1.3),(7.7,1.3)),[0.5],1.2,1.1,3.9,"arch")
    W(((2.9,1.3),(7.7,1.3)),[0.5],1.2,4.9,7.9,"arch")
    # ell: rectangular sash windows, door on west face (photo)
    for face in [((2.9,1.3),(2.9,9.4)),((-2.9,9.4),(-2.9,1.3))]:
        W(face,[0.30,0.62,0.88],0.95,0.9,2.9); W(face,[0.30,0.62,0.88],0.95,3.9,6.0)
    W(((-2.9,9.4),(2.9,9.4)),[0.3,0.7],0.95,0.9,2.9)
    W(((-2.9,9.4),(2.9,9.4)),[0.3,0.7],0.95,3.9,6.0)
    s.win(((-2.9,9.4),(-2.9,1.3)),0.88,1.15,0.15,2.75,"door",mat="trim")
    # centre pedimented Ionic portico, south front
    for du in (-1.6,-0.55,0.55,1.6): s.column(du,-13.25,0.25,4.55,r=0.17,mat="trim")
    s.box(-2.15,2.15,-13.6,-11.95,4.55,4.95,mat="trim")
    s.pyramid(0,-12.8,2.2,0.85,4.95,5.8,mat="trim")
    s.win(((-7.7,-12),(7.7,-12)),0.5,1.5,0.15,3.7,"arch",mat="trim")
    s.steps(((-7.7,-12),(7.7,-12)),0.5,w=3.6,top=0.3,n=3)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-7.7,7.7,-12,1.3,8.15,8.62,mat="trim",off=0.18)   # modillion cornice
    s.brackets(((-7.7,-12.25),(7.7,-12.25)),8.15,n=15)
    s.brackets(((7.95,-12),(7.95,1.3)),8.15,n=13)
    s.brackets(((-7.95,1.3),(-7.95,-12)),8.15,n=13)
    s.band(-7.7,7.7,-12,1.3,4.45,4.72,mat="trim",off=0.10)   # belt course (photo)
    s.band(-2.9,2.9,1.3,9.4,6.4,6.82,mat="trim",off=0.15)
    s.band(-2.9,2.9,1.3,9.4,3.35,3.58,mat="trim",off=0.09)
    s.band(-7.7,7.7,-12,1.3,0,0.55,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story synagogue + north ell from nomination/photo; Overture h6.4 low',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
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

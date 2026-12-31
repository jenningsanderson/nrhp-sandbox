#!/usr/bin/env python3
"""Kensington Social Library (100005160), 126 Amesbury Rd., Kensington, NH.
Evidence: Not-digitized at NPS (Text/Photos PNG placeholders); Mapillary 0 panoramas in 300m. Web: NH DHR via Business NH Magazine - 1895, 1.5-story brick, Classical Revival+Queen Anne, inset porch on brick piers screening center entrance, large sandstone panel inscribed name on facade, terra cotta trim, sandstone sills, original wood windows/doors, fireplaces at each end, 1974 rear addition. VAF: architect George T. Tilden, small brick building.
MATCH: Confident: 4cb8557c score59.3 dist0.7m area190 name 'Kensington Public Library' (same building), margin over fire dept/grange candidates rejected by name.
Identity: confident. Frame u at 20.7deg from east, explicit dimensions rooted in Overture footprint 4cb8557c-1995-49f0-b60e-7e70de63d96f v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100005160"; NAME="Kensington Social Library"; GERS="4cb8557c-1995-49f0-b60e-7e70de63d96f"
ANG=20.7; EAVE=5.4; TOTAL=8.0
WALL=[0.42, 0.20, 0.14, 1]; ROOF=[0.09, 0.10, 0.12, 1]; ACCENT=[0.035, 0.05, 0.07, 1]; TEXTURE="brick"
ANCHOR=(-70.943241720,42.928259910)
FOOTPRINTS=[{'gersId': '4cb8557c-1995-49f0-b60e-7e70de63d96f', 'version': 2, 'outline': [[-70.9432635, 42.9282741], [-70.9432761, 42.9283049], [-70.943382, 42.9282818], [-70.9433374, 42.9281723], [-70.9432315, 42.9281955], [-70.9432441, 42.9282265], [-70.943096, 42.9282588], [-70.9431189, 42.9283149], [-70.9432356, 42.9282894], [-70.9432321, 42.9282809], [-70.9432635, 42.9282741]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ac00df6d5ebc51c0a79c8aafd17645404d26b8a25ebc51c0b81be9b1d2764540a568e55e60bc51c06b3c22f0d1764540ff85d4a35fbc51c0ccc69459ce764540a643a7e75dbc51c0ae65321ccf7645404769801c5ebc51c0e9633e20d0764540423f53af5bbc51c0b31c322fd176454054ef5f0f5cbc51c0dbf1cb05d3764540119bd9f85dbc51c09a1ce32fd276454065822bea5dbc51c02f8095e8d1764540ac00df6d5ebc51c0a79c8aafd1764540",-70.943241720,42.928259910)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: main re-rooted on footprint west lobe (9.5x12.8 m), gable-front, ridge along v
    # through both end chimneys; invented dormers + upper facade row removed (no evidence)
    s.walls(-10.5,-1.0,-6.8,6.0,0,5.4)
    s.roof_gable(-10.5,-1.0,-6.8,6.0,5.4,8.0,axis='v',over=0.35)
    s.walls(-1,11.3,-4.2,2.6,0,4.2)  # 1974 rear/east addition on footprint east lobe
    s.roof_gable(-1,11.3,-4.2,2.6,4.2,5.9,axis='u',over=0.3)
    F=((-10.5,6.0),(-1.0,6.0))  # gable facade
    s.box(-7.3,-4.2,5.92,6.10,0,3.6,mat='accent')  # inset porch recess screening centre entrance
    s.win(F,0.5,1.4,0.2,3.0,'door')
    for t in (0.18,0.82): s.win(F,t,1.05,1.2,3.8,'arch')
    for seg in (((-10.5,6.0),(-10.5,-6.8)),((-1.0,-6.8),(-1.0,2.6))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.0,1.2,3.6,'arch')
    for t in (0.3,0.7): s.win(((-1.0,-6.8),(-10.5,-6.8)),t,1.0,1.2,3.6,'arch')
    for u in (2.0,5.0,8.0): s.win(((11.3,-4.2),(-1,-4.2)),(11.3-u)/12.3,0.95,1.2,3.2)
    for u in (3.0,7.0): s.win(((-1,2.6),(11.3,2.6)),(u+1)/12.3,0.95,1.2,3.2)
    s.win(((11.3,2.6),(11.3,-4.2)),0.5,0.95,1.2,3.2)
    # sandstone name panel above porch (lettering not modelled), terra-cotta/sandstone band
    s.box(-7.4,-4.1,6.02,6.28,4.05,4.95,mat='trim')
    s.box(-7.05,-4.45,6.28,6.33,4.38,4.62,mat='roof')
    s.band(-10.5,-1.0,-6.8,6.0,5.0,5.4,mat='trim',off=0.09)
    s.column(-7.15,6.55,0,3.55,0.27,mat='wall'); s.column(-4.35,6.55,0,3.55,0.27,mat='wall')  # brick piers
    s.box(-7.65,-3.85,5.9,6.95,3.55,3.80,mat='roof')  # porch roof between piers
    s.chimney(-5.75,-6.0,6.8,9.0,w=0.9,mat='wall'); s.chimney(-5.75,5.25,7.0,9.2,w=0.9,mat='wall')  # on ridge, both ends
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.0m from nomination/web form + photo proportion; Overture height 5.8012495040893555 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

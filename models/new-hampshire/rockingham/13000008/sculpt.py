#!/usr/bin/env python3
"""Union Meetinghouse--Universalist Church (13000008), 97 Amesbury Rd., Kensington, NH.
Evidence: Text+photos in Text PDF: 1839-40 Greek Revival 1.5-story clapboard gable-front, granite underpinnings, paneled corner pilasters/frieze/cornice, tall 20/20 sash shutters keystoned blind fanlights, 2 bays wide 3 deep, twin facade entries sidelights/entablature granite steps, 12/8 above doors, blind fan in pediment, panels between, ca.1860 2-stage belfry louvered openings Gothic pinnacles, rear pair 20/20 + attic 6/6, rear brick flue chimney.
MATCH: Confident reassigned: 63ed3663 exact name 'Union Meetinghouse-Universalist Church', area266, centroid 5m from nomination lat/lon 42.931302,-70.945312; tranche dist213.8m only because NPS locator point offset north. Town hall NE / Congregational E candidates rejected by name/layout in text.
Identity: confident reassigned exact-name + nomination coordinates. Frame u at -33.8deg from east, explicit dimensions rooted in Overture footprint 63ed3663-4ae9-4e62-8d3c-9202c0f6b87f v1 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="13000008"; NAME="Union Meetinghouse--Universalist Church"; GERS="63ed3663-4ae9-4e62-8d3c-9202c0f6b87f"
ANG=-33.8; EAVE=6.0; TOTAL=13.4
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.945334900,42.931338100)
FOOTPRINTS=[{'gersId': '63ed3663-4ae9-4e62-8d3c-9202c0f6b87f', 'version': 1, 'outline': [[-70.9454877, 42.9313459], [-70.9452686, 42.931237], [-70.9451821, 42.9313303], [-70.9454012, 42.9314392], [-70.9454877, 42.9313459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c91d7de82bc51c0c0e1aa5736774540e3bbde477fbc51c09fe925c632774540ef1010dd7dbc51c00e23ced43577454059e6087481bc51c0301b5366397745404c91d7de82bc51c0c0e1aa5736774540",-70.945334900,42.931338100)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10,10,-6,6,0,6.0)
    s.roof_gable(-10,10,-6,6,6.0,9.2,axis='u',over=0.35)
    s.walls(5.8,9.2,-1.9,1.9,7.6,10.2)
    s.walls(6.2,8.8,-1.5,1.5,10.2,12.2)
    s.pyramid(7.5,0,1.7,1.7,12.2,13.0,mat='roof')
    # Openings/features
    F=((10,-6),(10,6))
    for t in (0.28,0.72):
        s.win(F,t,1.35,0.2,3.1,'door'); s.win(F,t,1.0,3.9,5.6)
    s.win(F,0.5,1.5,6.9,8.0,'disc')
    for seg in (((-10,-6),(10,-6)),((10,6),(-10,6))):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.1,1.4,5.2,'arch')
    for t in (0.3,0.7): s.win(((-10,6),(-10,-6)),t,1.05,1.4,5.0)
    s.win(((-10,6),(-10,-6)),0.5,0.8,6.8,8.0)
    for seg in (((9.2,-1.9),(9.2,1.9)),((5.8,1.9),(5.8,-1.9)),((5.8,-1.9),(9.2,-1.9)),((9.2,1.9),(5.8,1.9))):
        s.win(seg,0.5,1.0,10.5,11.9,'arch')
    # Materials/refinement
    s.band(-10,10,-6,6,5.55,6.0,mat='trim',off=0.1)
    s.band(-10,10,-6,6,0,0.65,mat='accent',off=0.07)
    s.box(9.95,10.2,-1.1,1.1,3.6,5.2,mat='trim')
    for u,v in ((6.2,-1.5),(6.2,1.5),(8.8,-1.5),(8.8,1.5)):
        s.cone(u,v,0.32,12.2,13.4,mat='trim',seg=6)
    s.chimney(-10.3,0,0,9.8,w=0.8,mat='accent')
    s.steps(F,0.28,w=1.9,top=0.35,n=2); s.steps(F,0.72,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 13.4m from nomination/web form + photo proportion; Overture height None not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

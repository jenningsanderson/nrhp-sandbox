#!/usr/bin/env python3
"""Jones, Jedd, House (79000806), 242 N. Main St., Malad City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
Jedd Jones house, 242 N. Main, substantial two-story brick (now painted white) on cast stone foundation, Queen Anne late/restrained: asymmetrical elements, corner tower with tent roof, flared double eaves, bracketing and flame finial, projecting corner pavilion and tent-roofed polygonal corner bay, curved corner porch with Roman Doric columns, dentiled entablature, bracketed pediment over entrance, pedimented low gables with decorative shingle siding and scroll-and-stick work, square classical box with hipped roof as basic form, leaded glass first story, projecting header bricks delineating tower bay angles, raised walled terrace north. Photo 1 (view from west) viewed: front gable left (south), tower right (north), porch center.
MATCH: Chosen 23fb3c75 corrected score 37.0, dist 3.0 m, area 113.5 m2, 12.4x11.4 m; margin over 1d5d78cd north (score 23.3, dist 16.7 m, 190 m2). Size is small for 'very substantial' house and tower/porch may sit outside Overture outline - flagged; nearest/score rule followed, no evidence to reject nearest.
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: tower and porch brought inside the outline -- main box inset east, octagonal corner tower with flared double eaves, tent roof and flame finial at the NW corner inside the footprint, curved porch with Roman Doric columns, dentiled entablature and entrance pediment in the west strip; invented regular window grid on all faces replaced with documented west front plus sparse irregular openings elsewhere. Northern 190.3 m2 candidate 1d5d78cd checked: 16.7 m from the NRHP point (chosen 23fb3c75 is 3.0 m), 15.3x14.0 m L-shaped outline with ML height 3.83 m -- low for a 'very substantial' two-storey house -- and no address/parcel evidence in the nomination (242 N. Main; boundary only 'house and lots ... owned in 1978 by T. D. Jones') ties it to the Jones house, so it is not adopted; identity remains assumptive/flagged on size grounds and the model is fitted inside the chosen outline rather than enlarged beyond evidence.STAGE-6 (2026-12-30): N-S mirror inside the same outline per the view-from-west
photo (tower at the right/south end): corner tower moved NW->SW, pavilion
south->north, porch rebuilt grounded (deck, 4 Roman Doric columns, dentiled
entablature, hipped porch roof, gabled entrance pediment, scroll brackets)
instead of a floating tray, tent-roofed polygonal bay added on the north
pavilion, tower/front/side fenestration restored (no blank tower or faces).
Northern terrace kept north. Identity remains assumptive/flagged as stage-5.
"""
import math, sys
from pathlib import Path
REF="79000806"; NAME="Jones, Jedd, House"; GERS="23fb3c75-962a-4e02-9cd7-90f3caa70ed6"
ANG=0.0; EAVE=7.0; TOTAL=10.6
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.75, 0.7, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-112.24459365, 42.19068295)
FOOTPRINTS=[
 {'gersId': "23fb3c75-962a-4e02-9cd7-90f3caa70ed6", 'version': 1, 'outline': [[-112.2446533, 42.1907347], [-112.2446691, 42.1906441], [-112.244534, 42.1906312], [-112.2445182, 42.1907218], [-112.2446533, 42.1907347]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1965066a80f5cc02f5ba1fe69184540dfb595a8a80f5cc072569f0667184540a530ef71a60f5cc072cc689a66184540b711aa2fa60f5cc02fd16a9269184540f1965066a80f5cc02f5ba1fe69184540",-112.24459365,42.19068295)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.22,6.22,-5.72,5.72
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE-6 N-S mirror inside the chosen outline: tower SW (right/south end
    # in the view-from-west photo), pavilion north, porch between them on the
    # west front. Identity still assumptive/flagged (see README).
    s.walls(U0+2.7,U1,V0+0.4,V1-0.4,0,EAVE)
    s.roof_hip(U0+2.7,U1,V0+0.4,V1-0.4,EAVE,TOTAL,3.2,over=0.4)
    s.cyl(U0+2.7,V0+1.9,1.8,0,8.0,mat="wall",seg=8)         # SW corner tower
    s.cyl(U0+2.7,V0+1.9,2.05,7.55,8.0,mat="trim",seg=8)     # flared double eaves
    s.cone(U0+2.7,V0+1.9,1.95,8.0,12.3,mat="roof",seg=8)    # tent roof
    s.cyl(U0+2.7,V0+1.9,0.09,12.3,13.2,mat="trim",seg=6)    # flame finial
    s.walls(U0+2.7,U0+5.8,V1-4.6,V1-0.4,0,EAVE-0.5,sides="NW")  # north pavilion
    s.roof_gable(U0+2.5,U0+6.0,V1-4.6,V1-0.4,EAVE-0.5,TOTAL-0.9,axis="u",over=0.3)
    # Tent-roofed polygonal corner bay on the pavilion west face
    s.cyl(U0+2.7,V1-2.5,1.15,0,3.6,mat="wall",seg=6)
    s.cyl(U0+2.7,V1-2.5,1.3,3.6,3.85,mat="trim",seg=6)
    s.cone(U0+2.7,V1-2.5,1.25,3.85,5.3,mat="roof",seg=6)
    s.win(((U0+1.6,V1-3.1),(U0+1.6,V1-1.9)),0.5,0.8,1.15,3.3)
    # Grounded curved-plan porch in the west strip (deck/columns/entablature/
    # hipped roof/entrance pediment), all inside the outline
    s.box(U0+1.05,U0+2.75,-2.32,1.32,0,0.7,mat="accent")    # deck + skirt
    s.box(U0+0.95,U0+2.8,-2.42,1.42,3.3,3.65,mat="trim")    # entablature
    for i in range(9):                                       # dentils
        v=-2.25+i*0.42
        s.box(U0+0.9,U0+1.12,v,v+0.2,3.08,3.3,mat="trim")
    s.roof_hip(U0+0.95,U0+2.8,-2.42,1.42,3.65,4.5,0.85,over=0.12)
    s.roof_gable(U0+0.9,U0+2.8,-1.65,0.65,3.95,4.85,axis="u",over=0.1)  # entrance pediment
    for v in (-2.05,-1.05,0.05,1.05):
        s.column(U0+1.4,v,0.7,3.3,0.14)                     # Roman Doric columns
        s.box(U0+1.18,U0+1.62,v-0.09,v+0.09,2.85,3.12,mat="trim")  # scroll brackets
    s.win(((U0+2.7,-2.32),(U0+2.7,1.32)),0.5,1.25,0.7,3.3,"door")
    s.steps(((U0+1.05,-1.6),(U0+1.05,0.6)),0.5,w=1.6,top=0.7,n=2)
    # Fenestration: tower and every face populated, irregular (no grid)
    s.win(((U0+0.95,V0+1.2),(U0+0.95,V0+2.6)),0.5,0.85,1.2,3.4)   # tower west
    s.win(((U0+0.95,V0+1.2),(U0+0.95,V0+2.6)),0.5,0.8,4.6,6.6)
    s.win(((U0+2.0,V0+0.15),(U0+3.4,V0+0.15)),0.5,0.85,1.2,3.4)   # tower south
    s.win(((U0+2.0,V0+0.15),(U0+3.4,V0+0.15)),0.5,0.8,4.6,6.6)
    s.win(((U0+2.7,V1-4.6),(U0+2.7,V1-0.4)),0.82,1.0,4.5,6.5)     # pavilion upper
    s.win(((U0+2.7,V0+0.4),(U1,V0+0.4)),0.55,1.05,1.2,3.5)        # south
    s.win(((U0+2.7,V0+0.4),(U1,V0+0.4)),0.8,1.0,4.5,6.5)
    s.win(((U1,V1-0.4),(U0+2.7,V1-0.4)),0.35,1.05,1.2,3.5)        # north/terrace side
    s.win(((U1,V1-0.4),(U0+2.7,V1-0.4)),0.68,1.0,4.5,6.5)
    s.win(((U1,V0+0.4),(U1,V1-0.4)),0.28,1.05,1.2,3.5)            # east rear
    s.win(((U1,V0+0.4),(U1,V1-0.4)),0.55,1.0,4.5,6.5)
    s.win(((U1,V0+0.4),(U1,V1-0.4)),0.82,0.95,1.35,3.35)
    s.band(U0+2.7,U1,V0+0.4,V1-0.4,0,0.8,mat="accent",off=0.07)
    s.band(U0+2.7,U1,V0+0.4,V1-0.4,6.6,EAVE,mat="trim",off=0.08)
    s.box(U0+2.7,U1,V1-0.4,V1-0.05,0,0.9,mat="accent")      # raised walled terrace, north
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

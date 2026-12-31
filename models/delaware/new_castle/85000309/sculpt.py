#!/usr/bin/env python3
"""Howard High School (13th and Poplar Sts., Wilmington).
Evidence: 1927 Classical Revival (Betelle), filled-L, red brick Flemish veneer, concrete foundation; west front symmetrical: 3 arched institutional doors Tuscan half-columns, Ionic-column entry entablature dentils/rosettes, Howard High School nameplate, 8/12 windows above; banks windows both sides (1st recessed 6/9 under brick arches, 2nd 9/9), projected end sections brick pilasters + concrete tablets Lincoln (N) / O.O.Howard (S); concrete belt courses, plain cornice. South banks classroom windows, basement lit by slope; east rear copper bay 2nd level, open arcade connector to rear shop/annex; north alley irregular, auditorium opaque windows. Included: school + rear annex 1927 expanded 1940/54; EXCLUDED 1970s vocational building (walkway). Photos: south elevation+walkway to new bldg, rear+annex arcade arched windows.
MATCH: Two footprints both ~full NRHP-polygon overlap: main named 64112a6e score84.9 dist3.1 2613.8m2 + east annex 2a778aef score59.4 dist10.3 1959m2 height7.57; huge 11465m2 southern complex (1970s vocational) rejected/excluded per nomination. Anchor=main ring vertex-mean; annex offset in uv. Identity confident main, annex probable.
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000309"; NAME='Howard High School'; GERS="64112a6e-0c89-4533-872b-e7403d3c65e4"
ANG=-28; EAVE=10.2; TOTAL=11.0
# Stage-5 palette: ACCENT=dark glazing (was cream, washing out every opening);
# ROOF colour repurposed as copper for the rear bay, flat roof slabs in dark accent
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.58, 0.34, 0.2, 1]; ACCENT=[0.16, 0.2, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-75.54131855641026, 39.74653279230769)
FOOTPRINTS=[{'gersId': '64112a6e-0c89-4533-872b-e7403d3c65e4', 'version': 1, 'outline': [[-75.5409826, 39.746549], [-75.540979, 39.7465544], [-75.5413758, 39.7467116], [-75.5413672, 39.7467245], [-75.541319, 39.7467307], [-75.5412798, 39.7467913], [-75.5413519, 39.7468188], [-75.5413431, 39.7468325], [-75.5413965, 39.7468529], [-75.541404, 39.7468413], [-75.5414996, 39.746878], [-75.5415408, 39.7468144], [-75.541515, 39.7468045], [-75.5415636, 39.7467299], [-75.5415855, 39.7467383], [-75.5416397, 39.7466553], [-75.5416258, 39.74665], [-75.5416762, 39.7465733], [-75.5417, 39.7465825], [-75.5417446, 39.7465147], [-75.541651, 39.7464782], [-75.541659, 39.7464662], [-75.5416107, 39.7464473], [-75.5416017, 39.7464608], [-75.5414295, 39.7463931], [-75.5414373, 39.7463813], [-75.5412483, 39.7463067], [-75.5412415, 39.7463168], [-75.541069, 39.7462486], [-75.5410774, 39.746236], [-75.5410388, 39.7462207], [-75.5410307, 39.7462328], [-75.5409854, 39.7462149], [-75.5409292, 39.7461927], [-75.540883, 39.7462618], [-75.5408616, 39.7462938], [-75.5408316, 39.7463386], [-75.541014, 39.7464108], [-75.5409343, 39.7465299], [-75.5409826, 39.746549]]}, {'gersId': '2a778aef-05a0-4257-a258-de01b65b88c6', 'version': 3, 'outline': [[-75.540528, 39.7460311], [-75.5403464, 39.7459583], [-75.5401944, 39.7461823], [-75.5401352, 39.7461586], [-75.5400882, 39.7462278], [-75.5402244, 39.7462824], [-75.5402475, 39.7462482], [-75.5402559, 39.7462516], [-75.5403318, 39.746282], [-75.5402374, 39.7464211], [-75.5406508, 39.746587], [-75.5407053, 39.7465067], [-75.5405887, 39.7464599], [-75.5407357, 39.7462433], [-75.5408616, 39.7462938], [-75.540883, 39.7462618], [-75.5404809, 39.7461006], [-75.540528, 39.7460311]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000002800000020ad7b759fe252c046eee9ea8edf4340a83462669fe252c0ab5736188fdf434022f6aee6a5e252c09cc5e63e94df434022c89cc2a5e252c09c4f1dab94df4340056d72f8a4e252c0a8b51fdf94df434011bf0754a4e252c0fa3779db96df434028887082a5e252c0dc0429c297df4340949a875da5e252c0828b153598df4340cf6a813da6e252c01d3636e098df43401c7bf65ca6e252c0ac66e77e98df43400333f0eda7e252c00b0dc4b299df4340c85cbe9aa8e252c04717409d97df4340c8d2872ea8e252c0b900344a97df43400fad5ffaa8e252c001b969d894df4340389f3a56a9e252c0d795e01e95df4340c76d8f39aae252c04a719f6692df4340df6a42ffa9e252c07ac7293a92df43406101a7d2aae252c08dc8c1b68fdf4340910f7a36abe252c00aa2ee0390df434037f28af1abe252c0db3d2fcb8ddf434020b6f468aae252c0a61600998cdf434061a5828aaae252c0e24856348cdf43407aeaecbfa9e252c000d8ca958bdf4340503d2d9aa9e252c07ddf09078cdf4340bde5eac7a6e252c0e33a21cf89df43406915a2e8a6e252c049ec246c89df434000e1e8cfa3e252c091a45afa86df43403b6f63b3a3e252c04a3a144f87df434048f8dedfa0e252c0c8d7f91285df4340b4661a03a1e252c0878c47a984df43407ef73361a0e252c0930cef2884df434072a83a3fa0e252c0ec996f8e84df434043273a819fe252c0daa447f883df4340e4dc81959ee252c0c9810d3e83df434097fdbad39de252c086a0b48185df434062eaf8799de252c0911a248e86df43402da924fc9ce252c0085ff30588df4340672b2ff99fe252c0cbb09b638adf434038f2e5aa9ee252c03afeb04a8edf434020ad7b759fe252c046eee9ea8edf4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

# uv rel main anchor; annex footprint offset approx u+80,v+9 from its own ring
def massing(s):
    s.walls(-31.5,-10.0,-19.0,27.0,0,10.2)  # west front block (Poplar)
    s.walls(-10.0,29.0,0.5,16.0,0,10.2)  # north/auditorium arm of filled L
    s.walls(-10.0,47.0,-19.0,0.5,0,9.4)  # south classroom arm east
    s.box(-31.5,-10.0,-19.0,27.0,10.2,10.5,mat='accent'); s.box(-10.0,29.0,0.5,16.0,10.2,10.5,mat='accent')
    s.box(-10.0,47.0,-19.0,0.5,9.4,9.7,mat='accent')
    # Stage-5 annex fitted to its 1,959 m2 footprint polygon (rectangles sum ~1,938 m2,
    # was ~2,176 m2): central body, north arm, NE/SE blocks, west bridge
    s.walls(59.0,103.2,-8.7,11.0,0,8.6)    # annex central body
    s.walls(59.0,108.8,11.0,15.2,0,8.6)    # annex east upper strip
    s.walls(59.0,87.5,15.2,22.1,0,8.6)     # annex north-central
    s.walls(47.7,87.5,22.1,32.3,0,8.6)     # annex north arm
    s.walls(95.7,108.8,15.2,19.6,0,8.6)    # annex NE block
    s.walls(85.8,103.3,-17.2,-8.7,0,7.6)   # annex SE block, Overture h7.57
    for u0,u1,v0,v1,h in ((59,103.2,-8.7,11,8.6),(59,108.8,11,15.2,8.6),(59,87.5,15.2,22.1,8.6),
                          (47.7,87.5,22.1,32.3,8.6),(95.7,108.8,15.2,19.6,8.6),(85.8,103.3,-17.2,-8.7,7.6)):
        s.box(u0,u1,v0,v1,h,h+0.3,mat='accent')
    # Open arcade connector (was solid block): slab on columns, arched dark openings
    # on a recessed back wall, open south side
    s.box(40.0,59.0,-9.2,-4.6,4.6,5.2,mat='wall')
    s.box(40.0,59.0,-9.2,-4.6,5.2,5.45,mat='accent')
    s.walls(40.0,59.0,-5.4,-4.9,0,4.6)  # recessed back wall
    for u in (41.5,45.5,49.5,53.5,57.5): s.column(u,-8.8,0,4.6,0.28,mat='wall')
def openings(s):
    F=((-31.5,-19.0),(-31.5,27.0))  # west front
    for t in (0.46,0.52,0.58): s.win(F,t,1.7,0.2,3.8,"arch")
    for t in (0.12,0.24,0.36,0.68,0.8,0.92):
        s.win(F,t,2.6,1.6,4.6,"arch"); s.win(F,t,2.6,6.0,9.2)
    S=((-31.5,-19.0),(47.0,-19.0))  # south classroom banks
    for i in range(12):
        s.win(S,(i+0.5)/12,3.0,1.4,4.4); s.win(S,(i+0.5)/12,3.0,5.8,9.0)
    N=((29.0,16.0),(-31.5,27.0))
    for i in range(8): s.win(N,(i+0.5)/8,2.2,5.8,8.8)  # opaque auditorium windows approx
    # Stage-5: annex two floors of large rectangular banks (Photo 4), not arched
    A=((59.0,-8.7),(103.2,-8.7))  # annex south
    for i in range(6):
        s.win(A,(i+0.5)/6,4.6,1.3,3.9); s.win(A,(i+0.5)/6,4.6,5.1,7.7)
    B=((85.8,-17.2),(103.3,-17.2))  # annex SE south
    for i in range(3):
        s.win(B,(i+0.5)/3,3.6,1.2,3.5); s.win(B,(i+0.5)/3,3.6,4.6,6.9)
    E=((103.3,-17.2),(103.3,11.0))  # annex east, rectangular banks
    for i in range(4):
        s.win(E,(i+0.5)/4,3.4,1.3,3.9); s.win(E,(i+0.5)/4,3.4,5.1,7.7)
    G=((47.7,32.3),(87.5,32.3))  # annex north arm, regular rectangular
    for i in range(6): s.win(G,(i+0.5)/6,3.4,5.1,7.7)
    R=((40.0,-5.4),(59.0,-5.4))  # arcade arched openings on recessed back wall
    for i in range(4): s.win(R,(i+0.5)/4,2.6,0.2,4.3,"arch")
def refine(s):
    s.band(-31.5,-10.0,-19.0,27.0,4.9,5.25,mat='trim',off=0.1)  # belt courses
    s.band(-31.5,-10.0,-19.0,27.0,0.8,1.1,mat='trim',off=0.1)
    s.band(-31.5,-10.0,-19.0,27.0,9.7,10.2,mat='trim',off=0.14)  # plain cornice/entablature
    for v in (1.5,4.0,6.5): s.column(-32.3,v,0.2,5.6,0.3)  # Ionic entry columns (approx positions)
    s.box(-32.2,-31.4,-1.5,9.5,5.6,6.6,mat='trim')  # nameplate entablature block
    for v in (-16.5,24.5): s.box(-31.9,-31.3,v-2.2,v+2.2,6.2,9.0,mat='trim')  # Lincoln/Howard tablets
    # projected end sections with brick pilasters (stage-5 strengthening)
    for v0,v1 in ((-19.0,-14.0),(22.0,27.0)):
        s.box(-31.95,-31.45,v0,v1,0,10.2,mat='wall')
        s.box(-32.15,-31.45,(v0+v1)/2-0.4,(v0+v1)/2+0.4,0,9.7,mat='wall')
        s.box(-32.2,-31.4,(v0+v1)/2-0.55,(v0+v1)/2+0.55,9.7,10.2,mat='trim')
    # copper rear bay (Photo 3): copper body/cap/sill, dark glazing panels, trim frame
    s.box(45.5,48.5,-6.0,0.0,5.4,8.4,mat='roof')  # copper bay body
    s.box(45.3,48.7,-6.25,0.25,8.4,8.7,mat='roof')  # copper cap
    s.box(45.3,48.7,-6.25,0.25,5.05,5.4,mat='trim')  # panelled sill
    for t in (0.22,0.5,0.78): s.win(((48.5,-6.0),(48.5,0.0)),t,1.35,5.85,8.05)
    s.steps(((-31.5,-19.0),(-31.5,27.0)),0.52,w=6.0,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2 total 11.0 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

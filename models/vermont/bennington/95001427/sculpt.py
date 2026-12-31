""" Wilson House (95001427), East Dorset, Bennington County, VT.
Greek Revival hotel: main block, rear east ell and connected former barn, all 2.5-story post-and-beam clapboard gable-roofed; main block eaves-front 8x3 bays (Sec.7).
Continuous shed dormers both main roof slopes, multi-bay porch wrapping west/north/south facades, two entrances with sidelights/transom, 6/6 sash, corner pilasters/entablature; barn stone chimney north.
Match: matched score 90, point-in-footprint; Overture name 'Dorset Town Hall' is current use. Footprint problem: footprint merges main block, ell, barn and chicken coop.
Frame u at 83.1 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='95001427'; NAME='Wilson House'; GERS='de9d0d88-6fc1-4387-a7cf-96b97aa43283'
ANG=83.1; EAVE=7.2; TOTAL=9.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.00879758157895,43.239503326315784)
FOOTPRINTS=[{"gersId":'de9d0d88-6fc1-4387-a7cf-96b97aa43283',"version":1,"outline":[[-73.0084618, 43.2394748], [-73.0084583, 43.2394958], [-73.0084657, 43.2394964], [-73.0084706, 43.2394968], [-73.0086863, 43.2395158], [-73.0086794, 43.2395549], [-73.0086793, 43.2395558], [-73.0086999, 43.2395576], [-73.0087275, 43.2395601], [-73.0087517, 43.2395622], [-73.0087852, 43.2395652], [-73.0088034, 43.2395668], [-73.0088429, 43.2395704], [-73.0088626, 43.2395721], [-73.0089006, 43.2395755], [-73.0089143, 43.2395767], [-73.0089583, 43.2395807], [-73.0089661, 43.2395813], [-73.0089933, 43.2395838], [-73.0089955, 43.2395705], [-73.0089966, 43.2395643], [-73.0090026, 43.2395285], [-73.0090038, 43.239521], [-73.0090096, 43.2394865], [-73.0090111, 43.2394778], [-73.0090166, 43.2394445], [-73.0090183, 43.2394346], [-73.009021, 43.2394183], [-73.0090213, 43.2394168], [-73.0090152, 43.2394162], [-73.0088863, 43.2394048], [-73.0088743, 43.2394788], [-73.0087143, 43.2394648], [-73.0087233, 43.2394108], [-73.0084769, 43.2393898], [-73.0084763, 43.2393898], [-73.0084738, 43.2394046], [-73.0084641, 43.2394613], [-73.0084618, 43.2394748]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000027000000fb905ca38a4052c0ab1b391ca79e45404e78ae948a4052c0c24362cca79e4540d128b8b38a4052c03fc16ad1a79e45408f7e45c88a4052c092bfc5d4a79e4540169bfb508e4052c009f02774a89e454088c90a348e4052c05c8c26bca99e4540bd699f338e4052c09748b3c3a99e45409f7e068a8e4052c00ec1ccd2a99e4540dbc4c9fd8e4052c09776c5e7a99e454034524a638f4052c0cd2d63f9a99e454016acccef8f4052c03ea18d12aa9e4540fec5223c904052c08b9af91faa9e45405193cfe1904052c0798b2c3eaa9e4540154a7034914052c05b446f4caa9e45408c7ad2d3914052c020b6f468aa9e4540dfbd480d924052c01ab10573aa9e4540c761d5c5924052c05ba09394aa9e454073918ce6924052c0d81d9c99aa9e45408558a258934052c061d394aeaa9e4540ea93dc61934052c00e4b033faa9e45409db17966934052c002e5000baa9e45400e25a47f934052c0dffab0dea89e45408ba2ac84934052c045dac69fa89e45406756009d934052c0b0aa5e7ea79e454043f34aa3934052c01c8f6335a79e4540c0875cba934052c0815a0c1ea69e454031e47dc1934052c0f34300cba59e45408bfed0cc934052c02e484442a59e4540ea1d13ce934052c0760eaf35a59e4540ae4a7db4934052c0f990a630a59e45407af8d797914052c0b24005d1a49e454098118365914052c0ec0ac73da79e45407b606cc68e4052c0874556c8a69e4540a50d2cec8e4052c094275a03a59e45406011b2e28a4052c07cff3053a49e4540a1d22de08a4052c07cff3053a49e4540dd77b1d58a4052c088c157cfa49e45402a2c02ad8a4052c02e14faaaa69e4540fb905ca38a4052c0ab1b391ca79e4540',-73.00879758157895,43.239503326315784)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-10.95,6.18,1.81,15.53,0,7.2,mat='wall')
    s.roof_gable(-10.95,6.18,1.81,15.53,7.2,9.8,axis="u")
    s.walls(-9.08,4.31,-12.36,1.81,0,7.2,mat='wall')
    s.roof_gable(-9.08,4.31,-12.36,1.81,7.2,9.8,axis="v")
    s.walls(-9.83,5.06,-26.08,-12.36,0,7.2,mat='wall')
    s.roof_gable(-9.83,5.06,-26.08,-12.36,7.2,9.8,axis="v")    # identity / openings
    s.win(((-9.58,15.53),(4.81,15.53)),0.062,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.188,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.312,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.688,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.812,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.938,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.062,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.188,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.312,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.438,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.562,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.688,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.812,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,15.53),(4.81,15.53)),0.938,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.167,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.5,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.833,1.05,0.6,3.6,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.167,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.5,1.05,4.4,7.0,kind='rect')
    s.win(((-9.58,1.81),(4.81,1.81)),0.833,1.05,4.4,7.0,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.167,1.05,0.6,3.6,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.5,1.05,0.6,3.6,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.833,1.05,0.6,3.6,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.167,1.05,4.4,7.0,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.5,1.05,4.4,7.0,kind='rect')
    s.win(((-10.95,2.91),(-10.95,14.43)),0.833,1.05,4.4,7.0,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.167,1.05,0.6,3.6,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.5,1.05,0.6,3.6,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.833,1.05,0.6,3.6,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.167,1.05,4.4,7.0,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.5,1.05,4.4,7.0,kind='rect')
    s.win(((6.18,2.91),(6.18,14.43)),0.833,1.05,4.4,7.0,kind='rect')
    s.win(((-9.92,15.53),(5.15,15.53)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-10.95,6.18,1.81,15.53,0,0.55,mat="accent",off=0.06)
    s.band(-10.95,6.18,1.81,15.53,6.75,7.2,mat="trim",off=0.10)
    s.box(-9.24,4.47,15.53,17.73,3.35,3.6,mat="trim")
    s.column(-8.89,17.48,0.0,3.35,r=0.16,mat="trim")
    s.column(-5.64,17.48,0.0,3.35,r=0.16,mat="trim")
    s.column(-2.38,17.48,0.0,3.35,r=0.16,mat="trim")
    s.column(0.87,17.48,0.0,3.35,r=0.16,mat="trim")
    s.column(4.12,17.48,0.0,3.35,r=0.16,mat="trim")
    s.dormer(-7.04,15.26,"N",6.8)
    s.dormer(-2.38,15.26,"N",6.8)
    s.dormer(2.27,15.26,"N",6.8)
    s.chimney(-2.38,-5.28,7.8,9.4,w=0.85)
    s.steps(((-9.92,15.53),(5.15,15.53)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: wrap porch, continuous shed dormers both slopes, pilasters
    for u0,u1 in [(-13.15,-10.95),(6.18,8.38)]:  # porch returns wrapping both side facades
        s.box(u0,u1,1.81,15.53,3.35,3.6,mat="trim")
        for v in (2.4,5.8,9.2,12.6,15.0): s.column((u0+u1)/2+(0.95 if u0>0 else -0.95),v,0,3.35,r=0.16,mat="trim")
    for v0,v1 in [(12.9,15.53),(1.81,4.44)]:  # continuous shed dormers, both slopes
        s.walls(-9.6,4.9,v0,v1,6.1,8.15,mat="wall"); s.roof_shed_v(-9.6,4.9,v0,v1,8.15,8.55)
        for u in (-8,-5.5,-3,-0.5,2,4): s.win(((u-0.9,(v0+v1)/2+ (1.32 if v0>10 else -1.32)),(u+0.9,(v0+v1)/2+(1.32 if v0>10 else -1.32))),0.5,0.95,6.45,7.9)
    for u in (-10.95,6.18):
        for v in (1.95,15.4): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,7.2,mat="trim")  # corner pilasters
    s.band(-10.95,6.18,1.81,15.53,6.35,6.75,mat="trim",off=0.14)  # entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 9.8m; Overture height 9.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

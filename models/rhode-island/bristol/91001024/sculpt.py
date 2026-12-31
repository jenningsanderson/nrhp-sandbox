#!/usr/bin/env python3
"""St. Matthew's Episcopal Church (91001024), Bristol County, RI.
Evidence: 1891 Queen Anne/Gothic shingled church: tall 1-story end-gabled nave, hip-roofed polygonal apse at north, thin 3-story cylindrical corner tower with tall conical roof.
Evidence: Open entrance porch+vestibule east side under continuation of gable slope; secondary entrance at apse/tower junction.
Evidence: Nave 3 bays/side paired rectangular windows (vestibule bay triple); apse windows high with continuous sill band; tower narrow windows + louvered belfry, cornice bands.
Evidence: Parish hall west + 1960s connector south in same merged footprint: flagged, not modelled (church only). Photo 1 from NE.
Match: Chosen 4467b210 score55.9 dist6.5m name-sim0.90 'Saint Mathew Episcopal Church' (>=34 with margin over 27.1); merged complex footprint, church modelled in its east portion, parish hall/connector flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after independent judge HELD (see README)."""
import sys
from pathlib import Path
REF="91001024"; NAME="St. Matthew's Episcopal Church"; GERS="4467b210-cf2a-490f-a034-1a6cd3b195e3"
ANG=0; EAVE=5.6; TOTAL=16.0
WALL=[0.38, 0.3, 0.26, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.5, 0.27, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.34265486428572, 41.74311253571428)
FOOTPRINTS=[
 {'gersId': '4467b210-cf2a-490f-a034-1a6cd3b195e3', 'version': 2, 'outline': [[-71.3428724, 41.7430699], [-71.3428764, 41.7431466], [-71.3429972, 41.7431431], [-71.3429875, 41.7429538], [-71.3428585, 41.7429575], [-71.3428593, 41.742973], [-71.3424912, 41.7429832], [-71.3424979, 41.743117], [-71.3425198, 41.7431164], [-71.342521, 41.7431412], [-71.3425087, 41.7431481], [-71.3425078, 41.7431568], [-71.3425158, 41.7431648], [-71.3425247, 41.743169], [-71.3425314, 41.7431669], [-71.3425414, 41.7431575], [-71.342548, 41.7431577], [-71.3425439, 41.7431638], [-71.3425414, 41.7431724], [-71.3425621, 41.7431878], [-71.3425868, 41.7431885], [-71.3426056, 41.7431732], [-71.3426044, 41.7431508], [-71.342625, 41.7431502], [-71.3426199, 41.7430528], [-71.3428072, 41.7430474], [-71.3428085, 41.7430717], [-71.3428724, 41.7430699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c000000de2c149ff1d551c02d921bea1cdf44407e24dbaff1d551c01a91836d1fdf4440a72787aaf3d551c0c05f27501fdf4440f5dbd781f3d551c02fb8301c19df4440f629c764f1d551c0b2683a3b19df444049282268f1d551c0cf6740bd19df4440bdca3560ebd551c01cbdd0121adf4440b7dc4f7cebd551c0020d36751edf4440e1ce2ad8ebd551c0858f2d701edf44405e4c33ddebd551c0b42737401fdf44401c469ca9ebd551c0d2ca187a1fdf4440ffe7d5a5ebd551c067e613c31fdf444040d763c7ebd551c0eac42f0620df44409f24b8ecebd551c055336b2920df44409936d208ecd551c01f7ccd1720df4440aba1c332ecd551c07923f3c81fdf4440da53724eecd551c0a2a2a0ca1fdf44406ffc3f3decd551c01949ccfd1fdf4440aba1c332ecd551c019a5f04520df444057169689ecd551c0a2e41fc720df4440a5822ff1ecd551c0b421ffcc20df44404bdb0940edd551c0c0a1a64c20df4440ce5d013bedd551c085ffbe901fdf4440b0726891edd551c00882b68b1fdf44405d5d047cedd551c0c299a95a1cdf444055359c8df0d551c05d305d2d1cdf44409d121093f0d551c0a40a35f91cdf4440de2c149ff1d551c02d921bea1cdf4440",-71.34265486428572,41.74311253571428)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix round (judge HELD 3.10): brick accent (foundation/chimney),
    # dark flush louvers, white cross/trim, tower windows, true paired nave
    # windows + vestibule triple, apse sill band, shed hood, open porch,
    # brick nave chimney, parish hall + connector modelled in west/south
    # footprint. ACCENT is brick; windows use dark 'roof' material.
    import math as _m
    # church massing (east portion of merged footprint, unchanged)
    s.walls(2.9,11.1,-6.6,4.2,0,5.6); s.roof_gable(2.9,11.1,-6.6,4.2,5.6,9.6,axis='v',over=0.35)
    s.prism([(4.2,4.2),(9.4,4.2),(9.4,6.6),(7.7,8.3),(5.7,8.4),(4.1,6.7)],0,5.2,mat='wall',cap='roof')
    s.pyramid(6.8,6.3,2.9,2.3,5.2,7.8)
    s.cyl(10.8,5.2,1.45,0,11.0,mat='wall',seg=14); s.cone(10.8,5.2,1.85,11.0,16.0,seg=14)
    # parish hall (contributing, west) + 1960s connector (south): footprint masses
    s.walls(-27,-18.5,-4.5,3.5,0,4.2); s.roof_gable(-27,-18.5,-4.5,3.5,4.2,6.8,axis='u',over=0.3)
    s.walls(-25.5,-22.5,-5.2,4.2,0,4.2); s.roof_gable(-25.5,-22.5,-5.2,4.2,4.2,6.4,axis='v',over=0.3)
    s.walls(-28.3,-27,-2,2,0,3.6); s.roof_gable(-28.3,-27,-2,2,3.6,5.2,axis='v',over=0.25)
    s.walls(-18.5,2.9,-12,-6.6,0,3.4); s.roof_gable(-18.5,2.9,-12,-6.6,3.4,5.0,axis='u',over=0.3)
    # nave windows: true pairs; vestibule bay (east, v~-2) triple
    for v in (-5.2,1.8):
        for d in (-0.5,0.5): s.win(((11.1,-6.6),(11.1,4.2)),(v+d+6.6)/10.8,0.7,1.6,4.4,mat='roof')
    for d in (-0.75,0,0.75): s.win(((11.1,-6.6),(11.1,4.2)),(-2+d+6.6)/10.8,0.55,1.6,4.4,mat='roof')
    for v in (-5.2,-1.8,1.8):
        for d in (-0.5,0.5): s.win(((2.9,4.2),(2.9,-6.6)),(4.2-v-d)/10.8,0.7,1.6,4.4,mat='roof')
    # apse windows + continuous sill band
    for seg in [((4.1,6.7),(5.7,8.4)),((5.7,8.4),(7.7,8.3)),((7.7,8.3),(9.4,6.6))]:
        s.win(seg,0.5,1.0,2.6,4.7,mat='roof'); s.seg(seg[0],seg[1],2.42,2.62,'trim',0.09)
    s.seg((4.2,4.2),(4.1,6.7),2.42,2.62,'trim',0.09); s.seg((9.4,6.6),(9.4,4.2),2.42,2.62,'trim',0.09)
    # secondary door + shed hood; apse cross in white trim
    s.win(((9.4,4.2),(11.1,4.2)),0.5,0.9,0.15,2.5,'door')
    s.box(9.55,10.95,4.2,5.05,2.72,2.88,mat='roof')
    s.box(6.72,6.88,6.22,6.38,7.8,8.95,mat='trim'); s.box(6.5,7.1,6.22,6.38,8.45,8.61,mat='trim')
    # tower windows: narrow, first story larger than second, E/NE/N faces
    for a in (0,_m.pi/4,_m.pi/2):
        cx,cy=10.8+1.45*_m.cos(a),5.2+1.45*_m.sin(a); tx,ty=-_m.sin(a),_m.cos(a)
        seg=((cx-0.5*tx,cy-0.5*ty),(cx+0.5*tx,cy+0.5*ty))
        s.win(seg,0.5,0.6,1.4,3.2,mat='roof'); s.win(seg,0.5,0.48,4.6,6.2,mat='roof')
    # open east porch: deck, parapet, turned post, arch + key block, slope roof
    s.box(11.1,13.0,-4.5,0.5,0,0.6,mat='trim')
    s.box(12.72,13.0,-4.5,0.5,0.6,1.5,mat='wall')
    s.box(11.1,13.0,-4.5,-4.22,0.6,1.5,mat='wall'); s.box(11.1,13.0,0.22,0.5,0.6,1.5,mat='wall')
    s.column(12.86,-2.0,1.5,4.15,r=0.15)
    s.box(12.68,13.02,-4.5,0.5,4.05,4.5,mat='wall'); s.box(12.62,13.08,-2.18,-1.82,4.0,4.62,mat='trim')
    s.roof_shed_u(11.1,13.1,-4.7,0.7,5.5,4.45)
    s.win(((11.1,-4.5),(11.1,0.5)),0.5,1.2,0.15,2.7,'door')
    s.steps(((13.0,-4.5),(13.0,0.5)),0.5,w=1.8,top=0.6,n=3)
    # parish hall / connector openings (paired rhythm) + doors
    for v in (-3.2,-0.5,2.2):
        for d in (-0.45,0.45):
            s.win(((-18.5,-4.5),(-18.5,3.5)),(v+d+4.5)/8,0.65,1.3,3.3,mat='roof')
            s.win(((-27,3.5),(-27,-4.5)),(3.5-v-d)/8,0.65,1.3,3.3,mat='roof')
    for u in (-15,-11,-7,-3,0.5):
        for d in (-0.45,0.45): s.win(((-18.5,-12),(2.9,-12)),(u+d+18.5)/21.4,0.65,1.2,2.9,mat='roof')
    s.win(((-18.5,-12),(2.9,-12)),0.93,1.1,0.15,2.5,'door')
    # materials: brick foundations, white cornice/belfry bands, flush dark louvers
    s.band(2.9,11.1,-6.6,4.2,0,0.7,mat='accent',off=0.07)
    s.band(-27,-18.5,-4.5,3.5,0,0.6,mat='accent',off=0.07)
    s.band(-18.5,2.9,-12,-6.6,0,0.5,mat='accent',off=0.07)
    s.cyl(10.8,5.2,1.52,0,0.7,mat='accent',seg=14)
    s.band(2.9,11.1,-6.6,4.2,5.25,5.6,mat='trim',off=0.09)
    s.cyl(10.8,5.2,1.58,3.6,3.95,mat='trim',seg=14); s.cyl(10.8,5.2,1.58,7.2,7.55,mat='trim',seg=14)
    s.cyl(10.8,5.2,1.62,10.55,11.0,mat='trim',seg=14)
    for a in range(8):
        ang=a*_m.pi/4; cx,cy=10.8+1.46*_m.cos(ang),5.2+1.46*_m.sin(ang); tx,ty=-_m.sin(ang),_m.cos(ang)
        seg=((cx-0.5*tx,cy-0.5*ty),(cx+0.5*tx,cy+0.5*ty))
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.72,[(-.5,8.0),(.5,8.0),(.5,10.3),(-.5,10.3)],'roof',0.03)
        for h in (8.75,9.5):
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.72,[(-.5,h),(.5,h),(.5,h+0.09),(-.5,h+0.09)],'trim',0.05)
    s.chimney(5.4,-4.6,7.2,10.7,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.6m/ridge 9.6m tall 1-story; tower cone total 16.0m from photo proportions (3-story tower+belfry+conical roof).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="trim": _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.95,0.94,0.92,1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))  # stage-5: white trim (photo)
if __name__=="__main__":
    main()

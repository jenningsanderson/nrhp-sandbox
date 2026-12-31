""" Bennington High School (05000948), Bennington, Bennington County, VT.
1913 Beaux Arts brick school, 7-bay 2-story flat-roofed south facade, forward end wings, grand central colonnaded entrance with paired Corinthian columns (Sec.7).
English-bond brick, stone water table/cornice/frieze, soldier-course parapet, large window banks; 1939/1958/1975 additions to rear.
Match: reassigned by exact name + 650 Main St programme (score 22.9, 128m from NRHP point); top candidate explicitly rejected. Footprint problem: top candidate rejected as the newer school north of the site; named 'Old Bennington High School' footprint reassigned; footprint merges 1913 block with later additions.
Frame u at 11.4 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='05000948'; NAME='Bennington High School'; GERS='f7bd21b0-03f9-4420-96b3-dfbc4a0e8a41'
ANG=11.4; EAVE=11.0; TOTAL=13.2
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.18963971538462,42.87876616923077)
FOOTPRINTS=[{"gersId":'f7bd21b0-03f9-4420-96b3-dfbc4a0e8a41',"version":1,"outline":[[-73.1897672, 42.8784039], [-73.1896782, 42.8784171], [-73.1897474, 42.8786615], [-73.1897464, 42.8788038], [-73.1896206, 42.8788017], [-73.1895913, 42.8786365], [-73.189167, 42.8787087], [-73.1890616, 42.8787573], [-73.1890802, 42.878846], [-73.1891592, 42.8788331], [-73.1891602, 42.8788946], [-73.1891163, 42.8788939], [-73.1891221, 42.8789854], [-73.1891641, 42.8789868], [-73.1891631, 42.8790447], [-73.1897777, 42.8790383], [-73.1897796, 42.8790797], [-73.1901493, 42.8790733], [-73.1901454, 42.8789654], [-73.1902069, 42.8789682], [-73.1902069, 42.8788789], [-73.1901952, 42.8786915], [-73.1900781, 42.8783577], [-73.1899854, 42.8783715], [-73.1899918, 42.8783946], [-73.1897714, 42.8784263], [-73.1897672, 42.8784039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000001b000000a0765325254c52c0e596fb896f704540e87008b0234c52c0a35fb6f86f704540116047d2244c52c08d60e3fa7770454029a215ce244c52c0de4c96a47c70454077e970be224c52c0a895f8927c704540cb468c43224c52c034492c2977704540e09ee74f1b4c52c0f79ad486797045407c3bd395194c52c0854f841e7b7045408ed4d6e3194c52c0371c96067e704540346f302f1b4c52c037925f9a7d7045401c2d62331b4c52c0c5d0459e7f704540fee8407b1a4c52c0b39366987f704540db9c94931a4c52c0ab54f59782704540f2c4bd431b4c52c0cfceb3a3827045400a078c3f1b4c52c06f1c678984704540a5c05d51254c52c03937b75384704540abdc5559254c52c0eb0901af85704540de36f8672b4c52c0b624517985704540089f9c572b4c52c064a82ff0817045404fbe8f592c4c52c0ac9cac07827045404fbe8f592c4c52c07d52921a7f704540ccf67c282c4c52c0f8e28bf678704540e4cb553d2a4c52c04bd86d066e704540ebed85b8284c52c0861e317a6e70454086e05dd3284c52c0d3fdf73b6f704540d52df136254c52c02039e34570704540a0765325254c52c0e596fb896f704540',-73.18963971538462,42.87876616923077)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-42.35,42.79,-35.65,-4.17,0,11.0,mat='wall')
    s.box(-42.35,42.79,-35.65,-4.17,11.0,11.35,mat="roof")
    s.walls(-36.8,11.32,-4.17,38.33,0,12.4,mat='wall')
    s.box(-36.8,11.32,-4.17,38.33,12.4,12.75,mat="roof")
    s.walls(11.32,42.79,-4.17,24.17,0,7.5,mat='trim')
    s.box(11.32,42.79,-4.17,24.17,7.5,7.85,mat="roof")
    # identity / openings
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.071,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.214,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.357,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.5,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.643,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.786,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.929,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.071,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.214,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.357,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.5,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.643,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.786,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.929,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.071,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.214,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.357,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.5,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.643,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.786,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-35.65),(35.98,-35.65)),0.929,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.125,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.375,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.625,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.875,1.05,0.4,2.4,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.125,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.375,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.625,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.875,1.05,3.6,6.8,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.125,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.375,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.625,1.05,7.6,10.6,kind='rect')
    s.win(((-35.54,-4.17),(35.98,-4.17)),0.875,1.05,7.6,10.6,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.125,1.05,0.4,2.4,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.375,1.05,0.4,2.4,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.625,1.05,0.4,2.4,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.875,1.05,0.4,2.4,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.125,1.05,3.6,6.8,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.375,1.05,3.6,6.8,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.625,1.05,3.6,6.8,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.875,1.05,3.6,6.8,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.125,1.05,7.6,10.6,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.375,1.05,7.6,10.6,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.625,1.05,7.6,10.6,kind='rect')
    s.win(((-42.35,-33.13),(-42.35,-6.69)),0.875,1.05,7.6,10.6,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.125,1.05,0.4,2.4,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.375,1.05,0.4,2.4,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.625,1.05,0.4,2.4,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.875,1.05,0.4,2.4,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.125,1.05,3.6,6.8,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.375,1.05,3.6,6.8,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.625,1.05,3.6,6.8,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.875,1.05,3.6,6.8,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.125,1.05,7.6,10.6,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.375,1.05,7.6,10.6,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.625,1.05,7.6,10.6,kind='rect')
    s.win(((42.79,-33.13),(42.79,-6.69)),0.875,1.05,7.6,10.6,kind='rect')
    s.win(((-37.24,-35.65),(37.68,-35.65)),0.18,2.4,0.5,3.6)
    s.win(((-37.24,-35.65),(37.68,-35.65)),0.38,2.4,0.5,3.6)
    s.win(((-37.24,-35.65),(37.68,-35.65)),0.62,2.4,0.5,3.6)
    s.win(((-37.24,-35.65),(37.68,-35.65)),0.82,2.4,0.5,3.6)
    s.win(((-37.24,-35.65),(37.68,-35.65)),0.5,1.6,0.1,3.4,kind="door")
    # materials / refinement
    s.band(-42.35,42.79,-35.65,-4.17,0,0.55,mat="accent",off=0.06)
    s.band(-42.35,42.79,-35.65,-4.17,10.55,11.0,mat="trim",off=0.10)
    s.box(-33.84,34.28,-38.25,-35.65,9.95,10.2,mat="trim")
    s.column(-32.13,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.column(-19.19,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.column(-6.25,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.column(6.69,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.column(19.63,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.column(32.57,-38.0,0.0,9.95,r=0.30,mat="trim")
    s.steps(((-37.24,-35.65),(37.68,-35.65)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: 7-bay window banks, end wings, paired colonnade, stone trim
    for cx in (-36,-24,-12,0,12,24,36):           # seven bays, triple banks
        for dx in (-2.6,0,2.6):
            for z0,z1 in [(3.5,6.7),(7.5,10.5)]:
                s.win(((cx+dx-2,-35.65),(cx+dx+2,-35.65)),0.5,1.5,z0,z1)
    for a,b in [(-42.35,-29.5),(29.5,42.79)]:      # forward end wings
        s.walls(a,b,-38.4,-35.65,0,11.0,mat="wall")
        s.box(a-0.2,b+0.2,-38.6,-35.5,11.0,11.55,mat="trim")   # parapet
        s.win(((a,-38.4),(b,-38.4)),0.5,2.2,7.6,10.2,kind="disc")  # blind medallion
        for t in (0.28,0.72):
            s.win(((a,-38.4),(b,-38.4)),t,1.5,3.5,6.7)
    for cx in (-18,-6,6,18):                       # paired columns (centre bays)
        for dx in (-0.85,0.85): s.column(cx+dx,-38.0,0,9.95,r=0.30,mat="trim")
    s.box(-34.5,35.0,-38.55,-35.5,9.95,10.75,mat="trim")  # entablature/frieze
    s.box(-34.5,35.0,-38.55,-35.5,10.75,11.35,mat="wall") # soldier-course parapet
    s.win(((-3,-35.65),(3,-35.65)),0.5,1.8,8.2,10.4,kind="disc")  # globe niche
    s.band(-42.35,42.79,-35.65,-4.17,0,1.15,mat="trim",off=0.12)  # stone water table
    s.band(-42.35,42.79,-35.65,-4.17,10.2,10.9,mat="trim",off=0.16)  # stone cornice
    s.steps(((-14,-38.4),(14,-38.4)),0.5,w=9.0,top=0.55,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 13.2m; Overture height 10.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

""" Ritchie Block (86003060), Bennington, Bennington County, VT.
1895-96 Classical Revival block: 3-story flat-roofed main block 13 bays (103ft) x 4 bays (53ft), yellow glazed brick granite-trimmed north facade, four storefronts, heavy stamped-tin entablature (Sec.7).
Other elevations red brick with segmental-arched openings; contemporary 1-story rear extension south of ell plan.
Match: matched score 35.4, nearest 4.6m, 465-473 Main St. Footprint problem: footprint merges main block and 1-story rear extension.
Frame u at 85.8 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='86003060'; NAME='Ritchie Block'; GERS='2c74aa5c-74c3-4dd0-8a1d-9cf35b63ba79'
ANG=85.8; EAVE=12.0; TOTAL=14.0
WALL=[0.72, 0.55, 0.32, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.19507415714286,42.877869371428574)
FOOTPRINTS=[{"gersId":'2c74aa5c-74c3-4dd0-8a1d-9cf35b63ba79',"version":1,"outline":[[-73.1948426, 42.8780524], [-73.1952219, 42.8780727], [-73.1952489, 42.8778024], [-73.1952535, 42.877756], [-73.1950478, 42.877745], [-73.1950391, 42.8778332], [-73.1948653, 42.8778239], [-73.1948426, 42.8780524]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000800000087b7184d784c52c05016630564704540a2fdfe837e4c52c05501adaf647045401e053ef57e4c52c0d72c3cd45b7045407e3b89087f4c52c013ef004f5a704540088ac4a97b4c52c01f9dbaf2597045403efc46857b4c52c0e8ab9ad65c70454004a84eac784c52c0d71297885c70454087b7184d784c52c05016630564704540',-73.19507415714286,42.877869371428574)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(3.29,20.51,-16.43,12.75,0,12.0,mat='wall')
    s.box(3.29,20.51,-16.43,12.75,12.0,12.35,mat="roof")
    s.walls(-12.52,3.29,-16.43,-3.0,0,4.6,mat='wall')
    s.walls(-7.0,3.29,-3.0,12.75,0,4.6,mat='wall')
    s.box(-12.52,3.29,-16.43,-3.0,4.6,4.95,mat="roof")
    s.box(-7.0,3.29,-3.0,12.75,4.6,4.95,mat="roof")    # identity / openings
    s.win(((20.51,-14.1),(20.51,10.42)),0.038,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.115,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.192,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.269,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.346,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.423,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.5,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.577,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.654,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.731,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.808,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.885,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.962,1.5,0.5,4.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.038,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.115,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.192,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.269,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.346,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.423,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.5,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.577,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.654,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.731,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.808,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.885,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.962,1.5,5.2,8.2,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.038,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.115,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.192,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.269,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.346,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.423,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.5,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.577,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.654,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.731,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.808,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.885,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.1),(20.51,10.42)),0.962,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.125,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.375,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.625,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.875,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.125,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.375,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.625,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.875,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.125,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.375,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.625,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,-16.43),(19.13,-16.43)),0.875,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.125,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.375,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.625,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.875,1.5,0.5,4.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.125,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.375,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.625,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.875,1.5,5.2,8.2,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.125,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.375,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.625,1.5,9.0,11.8,kind='rect')
    s.win(((4.67,12.75),(19.13,12.75)),0.875,1.5,9.0,11.8,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.125,1.5,0.5,4.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.375,1.5,0.5,4.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.625,1.5,0.5,4.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.875,1.5,0.5,4.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.125,1.5,5.2,8.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.375,1.5,5.2,8.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.625,1.5,5.2,8.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.875,1.5,5.2,8.2,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.125,1.5,9.0,11.8,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.375,1.5,9.0,11.8,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.625,1.5,9.0,11.8,kind='rect')
    s.win(((3.29,-14.1),(3.29,10.42)),0.875,1.5,9.0,11.8,kind='rect')
    s.win(((20.51,-14.68),(20.51,11.0)),0.18,2.4,0.5,3.6)
    s.win(((20.51,-14.68),(20.51,11.0)),0.38,2.4,0.5,3.6)
    s.win(((20.51,-14.68),(20.51,11.0)),0.62,2.4,0.5,3.6)
    s.win(((20.51,-14.68),(20.51,11.0)),0.82,2.4,0.5,3.6)
    s.win(((20.51,-14.68),(20.51,11.0)),0.5,1.6,0.1,3.4,kind="door")    # materials / refinement
    s.band(3.29,20.51,-16.43,12.75,0,0.55,mat="accent",off=0.06)
    s.band(3.29,20.51,-16.43,12.75,11.55,12.0,mat="trim",off=0.10)
    # stage-5: ell-plan rear (above), stamped-tin entablature, storefront pillars, arches
    s.band(3.29,20.51,-16.43,12.75,10.9,11.55,mat="trim",off=0.22)  # heavy entablature
    for v in [x*2.2-15.4 for x in range(14)]: s.box(20.45,20.75,v,v+0.5,10.55,10.9,mat="trim")  # modillion brackets
    for v in (-14.68,-7.4,-0.1,7.2,11.0): s.box(20.4,20.78,v-0.35,v+0.35,0,4.6,mat="trim")  # storefront pillars
    s.box(20.4,20.75,-16.43,12.75,4.6,5.05,mat="trim")  # storefront cornice
    for v in (-12,-8,-4,0,4,8):  # segmental-arched openings, side/rear (red-brick elevations)
        for z0,z1 in [(5.4,8.2),(8.8,11.2)]:
            s.win(((3.29,v-1.4),(3.29,v+1.4)),0.5,1.1,z0,z1,kind="arch")
            s.box(3.15,3.36,v-0.7,v+0.7,z1,z1+0.28,mat="trim")
    for u in (6,10,14,18):
        for z0,z1 in [(5.4,8.2),(8.8,11.2)]: s.win(((u,-16.43),(u+2.4,-16.43)),0.5,1.1,z0,z1,kind="arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.0m, total 14.0m; Overture height 14.0; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

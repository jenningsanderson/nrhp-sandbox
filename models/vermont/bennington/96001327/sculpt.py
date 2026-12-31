""" Wait Block (96001327), Manchester, Bennington County, VT.
Vernacular Italianate block: 3-story (+ rear basement) 4x3-bay flat-roofed load-bearing brick, marble trim, asymmetrically arcaded north facade, corbeled parapet (Sec.7).
Storefront with recessed double-leaf centre entrance flanked by large four-light display windows; segmental-arched openings with marble sills/keystones; rear 4-story clapboard fire-stair wing.
Match: matched score 90, point-in-footprint; Overture name 'Berkshire Bank' is current use. Footprint problem: footprint merges brick block and rear fire-stair wing; abutting row buildings excluded.
Frame u at -69.1 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='96001327'; NAME='Wait Block'; GERS='ac73b79e-cc11-4174-bf3d-b77ce0b41538'
ANG=-69.1; EAVE=11.4; TOTAL=12.6
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.0562224,43.17689266666667)
FOOTPRINTS=[{"gersId":'ac73b79e-cc11-4174-bf3d-b77ce0b41538',"version":1,"outline":[[-73.0562327, 43.176955], [-73.056345, 43.1769237], [-73.0563415, 43.176917], [-73.0562826, 43.1768036], [-73.0562702, 43.1767799], [-73.0561579, 43.1768111], [-73.056108, 43.176825], [-73.0561616, 43.1769275], [-73.0561723, 43.1769479], [-73.0561769, 43.1769466], [-73.056198, 43.1769407], [-73.0562221, 43.176934], [-73.0562327, 43.176955]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000d000000cfdd0951994352c08dee2076a6964540c2120f289b4352c094b1906fa596454016fa60199b4352c0a08d5c37a59645405e9555229a4352c054e81780a1964540522f53ee994352c08a8b48b9a09645405ffa4d17984352c0ef0802bfa1964540d0420246974352c0bf0e9c33a2964540a0d2d226984352c0ab21718fa59645403bdcb353984352c046cc913aa69645409a12ff66984352c0b711aa2fa696454070067fbf984352c06aea2bfea5964540ff339424994352c076c6f7c5a5964540cfdd0951994352c08dee2076a6964540',-73.0562224,43.17689266666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-6.24,9.79,-7.66,5.59,0,11.4,mat='wall')
    s.box(-6.24,9.79,-7.66,5.59,11.4,11.75,mat="roof")    # identity / openings
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.125,1.05,0.5,4.0,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.375,1.05,0.5,4.0,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.625,1.05,0.5,4.0,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.875,1.05,0.5,4.0,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.125,1.05,5.0,7.8,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.375,1.05,5.0,7.8,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.625,1.05,5.0,7.8,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.875,1.05,5.0,7.8,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.125,1.05,8.6,11.2,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.375,1.05,8.6,11.2,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.625,1.05,8.6,11.2,kind='rect')
    s.win(((-6.24,-6.6),(-6.24,4.53)),0.875,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.167,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.5,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.833,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.167,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.5,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.833,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.167,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.5,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,-7.66),(8.51,-7.66)),0.833,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.167,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.5,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.833,1.05,0.5,4.0,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.167,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.5,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.833,1.05,5.0,7.8,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.167,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.5,1.05,8.6,11.2,kind='rect')
    s.win(((-4.96,5.59),(8.51,5.59)),0.833,1.05,8.6,11.2,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.167,1.05,0.5,4.0,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.5,1.05,0.5,4.0,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.833,1.05,0.5,4.0,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.167,1.05,5.0,7.8,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.5,1.05,5.0,7.8,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.833,1.05,5.0,7.8,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.167,1.05,8.6,11.2,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.5,1.05,8.6,11.2,kind='rect')
    s.win(((9.79,-6.6),(9.79,4.53)),0.833,1.05,8.6,11.2,kind='rect')
    s.win(((-6.24,-6.87),(-6.24,4.79)),0.18,2.4,0.5,3.6)
    s.win(((-6.24,-6.87),(-6.24,4.79)),0.38,2.4,0.5,3.6)
    s.win(((-6.24,-6.87),(-6.24,4.79)),0.62,2.4,0.5,3.6)
    s.win(((-6.24,-6.87),(-6.24,4.79)),0.82,2.4,0.5,3.6)
    s.win(((-6.24,-6.87),(-6.24,4.79)),0.5,1.6,0.1,3.4,kind="door")    # materials / refinement
    s.band(-6.24,9.79,-7.66,5.59,0,0.55,mat="accent",off=0.06)
    s.band(-6.24,9.79,-7.66,5.59,10.95,11.4,mat="trim",off=0.10)
    # stage-5: rear fire-stair wing, arcaded north facade, parapet, storefront
    s.walls(9.79,14.2,-4.2,2.2,0,10.6,mat="trim")  # rear 4-story clapboard fire-stair wing
    s.roof_shed_u(9.79,14.2,-4.2,2.2,10.6,11.3)
    for z0 in (1.2,3.9,6.6,9.0):
        s.win(((14.2,-2.6),(14.2,0.6)),0.5,1.0,z0,z0+1.9,kind="arch")  # stair windows
        s.box(14.2,15.1,-3.2,1.2,z0-0.15,z0,mat="accent")  # fire-escape landing
        s.rail(((15.05,-3.2),(15.05,1.2)),z0,z0+0.95,n=7)
    for v in (-5.2,-1.0,3.2):  # asymmetrically arcaded north facade, upper floors
        for z0,z1 in [(4.9,7.6),(8.1,10.7)]:
            s.win(((-6.24,v-1.3),(-6.24,v+1.3)),0.5,1.25,z0,z1,kind="arch")
            s.box(-6.42,-6.18,v-0.22,v+0.22,z1-0.1,z1+0.42,mat="trim")  # marble keystone
            s.box(-6.42,-6.18,v-0.85,v+0.85,z0-0.3,z0-0.05,mat="trim")  # marble sill
    s.band(-6.24,9.79,-7.66,5.59,11.4,11.85,mat="wall",off=0.2)  # corbeled parapet, stepped
    s.band(-6.24,9.79,-7.66,5.59,11.85,12.2,mat="wall",off=0.1)
    s.box(-6.45,-6.15,-4.6,2.6,0.3,3.9,mat="accent")  # recessed storefront shadow
    for v in (-3.4,1.4):  # four-light display windows
        s.win(((-6.5,v-1.5),(-6.5,v+1.5)),0.5,2.7,0.55,3.6)
        for dv in (-0.68,0.0,0.68): s.box(-6.56,-6.46,v+dv-0.05,v+dv+0.05,0.55,3.6,mat="trim")
        s.box(-6.56,-6.46,v-1.35,v+1.35,2.05,2.15,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4m, total 12.6m; Overture height None; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

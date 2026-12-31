""" North Bennington Depot (73000189), North Bennington, Bennington County, VT.
1880 brick depot, 2 stories on cut-marble foundation, 1-story brick baggage room east, recessed wall panels with crenellated brick moulding, stone hood mouldings (Sec.7).
Bracketed wood cornice, mansard roof in alternating light/dark slate bands, pedimented dormers with round-arch windows, end chimneys; 2-story central south pavilion with mansard clock tower; bracketed canopy encircling building.
Match: reassigned by exact name + depot programme; top candidate explicitly rejected. Footprint problem: top candidate rejected as a house north of the tracks; named 'North Bennington Depot' footprint reassigned 208m south of NRHP point.
Frame u at -86.3 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='73000189'; NAME='North Bennington Depot'; GERS='4462d713-febc-4d8c-9559-a9b073bcf71b'
ANG=-86.3; EAVE=7.6; TOTAL=14.0
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.4, 0.38, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.242119875,42.9322951625)
FOOTPRINTS=[{"gersId":'4462d713-febc-4d8c-9559-a9b073bcf71b',"version":1,"outline":[[-73.2423549, 42.9323331], [-73.242346, 42.9322339], [-73.2420688, 42.9322471], [-73.2420709, 42.9322716], [-73.2419912, 42.9322754], [-73.2419959, 42.9323283], [-73.2420647, 42.932325], [-73.2420666, 42.9323469], [-73.2423549, 42.9323331]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000090000009f6120be824f52c039bde6b0567745404014cc98824f52c07c5cc0705377454072d8220e7e4f52c03a257bdf537745400db4f1167e4f52c0ab7e00ad54774540de7aa8c87c4f52c0c3eee0cc5477454008115fdc7c4f52c051d1a288567745400781f0fc7d4f52c0211ff46c567745400d9de8047e4f52c07403aa24577745409f6120be824f52c039bde6b056774540',-73.242119875,42.9322951625)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-4.55,4.69,-17.97,5.07,0,7.6,mat='wall')
    s.roof_hip(-4.55,4.69,-17.97,5.07,7.6,10.4,2.77)
    s.band(-4.55,4.69,-17.97,5.07,7.1,7.6,mat="trim",off=0.12)
    s.walls(-2.79,2.93,5.07,9.74,0,4.4,mat='wall')
    s.roof_hip(-2.79,2.93,5.07,9.74,4.4,6.2,1.4)
    s.band(-2.79,2.93,5.07,9.74,3.9,4.4,mat="trim",off=0.12)
def _stage2(s):
    s.win(((4.69,-16.13),(4.69,3.23)),0.071,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.214,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.357,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.643,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.786,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.929,1.05,0.6,3.8,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.071,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.214,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.357,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.5,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.643,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.786,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.13),(4.69,3.23)),0.929,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.167,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.5,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,-17.97),(3.95,-17.97)),0.833,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.167,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.5,1.05,4.6,7.4,kind='rect')
    s.win(((-3.81,5.07),(3.95,5.07)),0.833,1.05,4.6,7.4,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.167,1.05,4.6,7.4,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.5,1.05,4.6,7.4,kind='rect')
    s.win(((-4.55,-16.13),(-4.55,3.23)),0.833,1.05,4.6,7.4,kind='rect')
    s.win(((4.69,-16.59),(4.69,3.69)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-4.55,4.69,-17.97,5.07,0,0.55,mat="accent",off=0.06)
    s.band(-4.55,4.69,-17.97,5.07,7.15,7.6,mat="trim",off=0.10)
    s.box(4.69,7.49,-15.67,2.77,3.35,3.6,mat="trim")
    s.column(7.24,-15.21,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,-12.29,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,-9.37,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,-6.45,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,-3.53,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,-0.61,0.0,3.35,r=0.16,mat="trim")
    s.column(7.24,2.31,0.0,3.35,r=0.16,mat="trim")
    s.walls(2.77,5.97,-5.86,-2.66,0,10.8)
    s.pyramid(4.37,-4.26,1.9,1.9,10.8,14.0)
    s.win(((2.77,-4.26),(5.97,-4.26)),0.5,1.0,8.4,10.2,kind="arch")
    s.dormer(3.97,-11.55,"E",7.2)
    s.dormer(3.97,-4.26,"E",7.2)
    s.dormer(3.97,3.03,"E",7.2)
    s.chimney(0.07,-15.6,8.4,11.3,w=0.95)  # stage-5: end chimneys, were oversize centre cylinders
    s.chimney(0.07,3.1,8.4,11.3,w=0.95)
    s.steps(((4.69,-16.59),(4.69,3.69)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: banded slate mansard + pedimented round-arch dormers, mansard clock tower, encircling bracketed canopy, panels/hoods
    s.roof_hip(-4.7,4.85,-18.15,5.25,7.55,8.85,1.25,mat="trim")   # alternating slate bands
    s.roof_hip(-3.5,3.65,-16.95,4.05,8.85,9.95,1.5,mat="roof")
    s.roof_hip(-2.05,2.2,-15.5,2.6,9.95,10.7,2.2,mat="trim")
    s.band(-4.55,4.69,-17.97,5.07,7.05,7.65,mat="trim",off=0.17)   # bracketed cornice band
    s.brackets(((4.69,-17.2),(4.69,4.3)),7.15,n=16); s.brackets(((-4.55,-17.2),(-4.55,4.3)),7.15,n=16)
    for v in (-14.5,-10.0,0.5,3.6):
        s.dormer(3.95,v,"E",7.45,w=1.3,h=1.9); s.dormer(-3.8,v,"W",7.45,w=1.3,h=1.9)
        s.win(((3.97,v-0.6),(3.97,v+0.6)),0.5,0.95,7.85,9.15,kind="arch")  # round-arch dormer windows
    s.walls(2.55,6.2,-6.1,-2.4,0,11.15,mat="wall")         # central pavilion + clock tower, enlarged
    s.band(2.55,6.2,-6.1,-2.4,10.55,11.15,mat="trim",off=0.15)
    s.pyramid(4.37,-4.25,2.3,2.3,11.15,12.6,mat="trim"); s.pyramid(4.37,-4.25,1.55,1.55,12.6,14.35)  # mansard tower tiers
    s.win(((6.2,-5.35),(6.2,-3.15)),0.5,1.55,8.7,10.35,kind="disc")  # clock
    s.win(((6.2,-5.2),(6.2,-3.3)),0.5,1.3,4.7,7.5,kind="arch")
    s.box(-7.35,-4.55,-16.6,3.7,3.35,3.62,mat="trim")      # canopy encircling: west
    s.roof_shed_u(-7.5,-4.5,-16.7,3.8,3.55,4.25)
    for v in (-15.8,-11.5,-7.2,-2.9,1.4,3.3): s.column(-7.1,v,0,3.45,r=0.19,mat="trim")
    for v0,v1 in [(-20.1,-17.97),(5.07,7.6)]:              # canopy ends
        s.box(-4.55,4.69,v0,v1,3.35,3.62,mat="trim")
    for v in (-15.5,-11.5,-7.5,0.5,3.5):                   # recessed panels + stone hoods, front
        s.box(4.55,4.67,v-1.25,v+1.25,0.55,7.0,mat="trim")
        s.win(((4.69,v-0.95),(4.69,v+0.95)),0.5,1.35,0.75,3.7); s.win(((4.69,v-0.95),(4.69,v+0.95)),0.5,1.35,4.65,7.35)
        s.box(4.6,4.85,v-0.95,v+0.95,3.78,4.02,mat="trim"); s.box(4.6,4.85,v-0.95,v+0.95,7.42,7.66,mat="trim")
    for i in range(18):                                    # crenellated brick moulding
        v=-17.3+i*1.28; s.box(4.62,4.82,v,v+0.55,4.08,4.35,mat="accent")
    s.band(-4.55,4.69,-17.97,5.07,0,1.05,mat="trim",off=0.05)  # cut-marble foundation
    for seg in [((-2.79,9.74),(2.93,9.74)),((2.93,5.8),(2.93,9.0))]:  # baggage room
        for t in (0.3,0.7): s.win(seg,t,1.3,0.7,3.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 14.0m; Overture height 10.5; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

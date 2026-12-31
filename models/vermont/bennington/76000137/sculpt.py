""" Bennington Post Office (76000137), Bennington, Bennington County, VT.
1914 Federal Building/post office, 84x60 ft, 9 bays wide x 6 deep, full story over basement podium, white Vermont marble cladding, low parapeted sheet-metal roof (Sec.7).
Greek Doric hexastyle-in-antis portico on principal elevation with full-width stair, shallow central pavilions all elevations, 12/12 sash with blind grille windows above, Tuscan entablature/parapet.
Match: reassigned by exact name + documented dimensions; NRHP point appears offset south. Footprint problem: top point-in-footprint candidate (206m2) rejected as too small for documented 84x60ft building; named 'Old Bennington Post Office' footprint reassigned 195m north.
Frame u at -2.6 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='76000137'; NAME='Bennington Post Office'; GERS='f65d7dec-6d72-4a96-881b-1219d48ea212'
ANG=-2.6; EAVE=8.6; TOTAL=9.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='ashlar'
ANCHOR=(-73.1968407625,42.8775374)
FOOTPRINTS=[{"gersId":'f65d7dec-6d72-4a96-881b-1219d48ea212',"version":1,"outline":[[-73.1968013, 42.8776502], [-73.1970327, 42.8776578], [-73.1970474, 42.8774195], [-73.1968111, 42.8774117], [-73.1968048, 42.8775149], [-73.1967129, 42.8775119], [-73.1967096, 42.877565], [-73.1968063, 42.8775682], [-73.1968013, 42.8776502]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000009000000dcd37a64984c52c0f7297dd75670454086af0a2f9c4c52c0270a3e1757704540c2b0b26c9c4c52c0b4af3c484f704540597f958d984c52c05b50ce064f70454088ec2873984c52c059a0826852704540e20cb4f1964c52c0e82c584f52704540cbb3dce3964c52c09f8ec70c5470454065897379984c52c03a819f2754704540dcd37a64984c52c0f7297dd756704540',-73.1968407625,42.8775374)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-15.19,9.48,-12.72,11.55,0,8.6,mat='wall')
    s.box(-15.19,9.48,-12.72,11.55,8.6,8.95,mat="roof")
def _stage2(s):
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.056,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.167,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.278,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.389,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.611,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.722,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.833,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.944,1.05,0.4,2.2,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.056,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.167,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.278,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.389,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.5,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.611,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.722,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.833,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-10.78),(-15.19,9.61)),0.944,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.083,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.25,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.417,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.583,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.75,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.917,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.083,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.25,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.417,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.583,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.75,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,-12.72),(7.51,-12.72)),0.917,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.083,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.25,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.417,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.583,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.75,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.917,1.05,0.4,2.2,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.083,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.25,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.417,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.583,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.75,1.05,3.2,7.8,kind='rect')
    s.win(((-13.22,11.55),(7.51,11.55)),0.917,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.083,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.25,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.417,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.583,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.75,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.917,1.05,0.4,2.2,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.083,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.25,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.417,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.583,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.75,1.05,3.2,7.8,kind='rect')
    s.win(((9.48,-10.78),(9.48,9.61)),0.917,1.05,3.2,7.8,kind='rect')
    s.win(((-15.19,-11.26),(-15.19,10.09)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-15.19,9.48,-12.72,11.55,0,0.55,mat="accent",off=0.06)
    s.band(-15.19,9.48,-12.72,11.55,8.15,8.6,mat="trim",off=0.10)
    s.box(-17.79,-15.19,-10.29,9.12,7.55,7.8,mat="trim")
    s.column(-17.54,-9.81,0.0,7.55,r=0.16,mat="trim")
    s.column(-17.54,-6.12,0.0,7.55,r=0.16,mat="trim")
    s.column(-17.54,-2.43,0.0,7.55,r=0.16,mat="trim")
    s.column(-17.54,1.26,0.0,7.55,r=0.16,mat="trim")
    s.column(-17.54,4.95,0.0,7.55,r=0.16,mat="trim")
    s.column(-17.54,8.64,0.0,7.55,r=0.16,mat="trim")
    s.steps(((-15.19,-11.26),(-15.19,10.09)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: podium, low parapeted roof, hexastyle-in-antis portico (thick Doric, entablature, full-width stair), pavilions, 12/12 + blind grilles
    s.band(-15.19,9.48,-12.72,11.55,0,2.85,mat="trim",off=0.04)   # basement podium
    s.band(-15.19,9.48,-12.72,11.55,2.85,3.2,mat="trim",off=0.13)  # water table
    s.box(-14.7,9.0,-12.25,11.1,8.6,8.95,mat="roof")       # low sheet-metal roof, inset
    s.band(-15.19,9.48,-12.72,11.55,8.55,9.35,mat="trim",off=0.12)  # parapet
    s.band(-15.19,9.48,-12.72,11.55,8.15,8.55,mat="trim",off=0.15)  # Tuscan entablature
    for v in (-9.81,-6.12,-2.43,1.26,4.95,8.64): s.column(-17.54,v,0.9,7.55,r=0.36,mat="trim")  # hexastyle Doric, thickened
    s.box(-18.05,-15.1,-10.55,9.38,7.45,8.3,mat="trim")    # portico entablature
    s.box(-18.05,-15.1,-10.55,9.38,8.3,8.95,mat="wall")    # portico parapet
    s.box(-18.1,-15.19,-10.55,9.38,0,0.9,mat="trim")       # portico podium
    s.steps(((-15.19,-10.5),(-15.19,9.3)),0.5,w=17.5,top=0.95,n=4)  # full-width stair
    for seg,c in [(((-15.19,-4.2),(-15.19,3.0)),None),(((9.48,-4.2),(9.48,3.0)),None)]:  # shallow central pavilions, ends
        s.win(seg,0.5,1.6,3.3,7.6)
    s.box(-6.4,0.7,-13.15,-12.72,0,8.55,mat="wall"); s.box(-6.4,0.7,11.55,11.98,0,8.55,mat="wall")  # side pavilions
    for u in (-5.6,-2.85,-0.1):
        s.win(((u-0.95,-13.15),(u+0.95,-13.15)),0.5,1.45,3.3,7.6); s.win(((u-0.95,11.98),(u+0.95,11.98)),0.5,1.45,3.3,7.6)
    for i in range(9):                                      # 9-bay principal elevation
        v=-10.6+i*2.55
        s.win(((-15.19,v-0.95),(-15.19,v+0.95)),0.5,1.45,3.3,7.55)   # tall 12/12 sash
        s.win(((-15.19,v-0.8),(-15.19,v+0.8)),0.5,1.25,7.62,8.1)    # blind grille above (in entablature zone, accent)
        s.win(((-15.19,v-0.8),(-15.19,v+0.8)),0.5,1.25,0.55,2.3)     # basement sash
    for seg in [((-13.22,-12.72),(7.51,-12.72)),((-13.22,11.55),(7.51,11.55)),((9.48,-10.78),(9.48,9.61))]:
        for t in (0.12,0.3,0.5,0.7,0.88):
            s.win(seg,t,1.45,3.3,7.55); s.win(seg,t,1.2,0.55,2.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 9.6m; Overture height 10.4; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

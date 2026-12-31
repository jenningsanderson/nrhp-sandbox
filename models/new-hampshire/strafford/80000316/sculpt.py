#!/usr/bin/env python3
"""Sawyer Building (80000316), 4--6 Portland St., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
1825 three-story round-cornered brick Federal commercial block, irregular triangular 52x62x38 ft on triangular lot (Main St east, Portland St west), cut granite foundation, SE+SW elevations 17 bays incl. 5 entries with granite surrounds, granite lintels, 12/8 and 6/6 sash, low third-story hipped roof, 4 high narrow chimneys near end walls. Photo viewed: curved corner, brick, granite lintels, tall chimney, low hip roof.
MATCH: REJECTED tranche top b8f66163 'In Motion Chiropractic' (43 Main St = Reade House, rectangular, wrong identity) and other rectangular candidates. Reassigned in same Overture release to b51e6b81: triangular/round-corner footprint 21.9x19.7 m bbox, height 9.69 m, at published Sawyer coordinates 43.19639,-70.87194 between Main/Portland. identity_held: reassignment beyond tranche candidates, shape+coordinate verified.
Anchor = footprint ring vertex-mean (-70.8718896,43.1963253), never NRHP point.
Frame: u at 55.9 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000316"; NAME="Sawyer Building"; GERS="b51e6b81-32d9-4bf6-93d2-c7faeac15be0"
ANG=55.9; EAVE=9.6; TOTAL=13.0; ROOF_TOP=11.3  # low hip silhouette; TOTAL=chimney
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-70.8718896,43.1963253)
FOOTPRINTS=[{'gersId': 'b51e6b81-32d9-4bf6-93d2-c7faeac15be0', 'version': 2, 'outline': [[-70.8719067, 43.1964121], [-70.8720335, 43.1963597], [-70.8719535, 43.1962567], [-70.8719209, 43.196233], [-70.8718802, 43.1962306], [-70.8718525, 43.1962377], [-70.871725, 43.196375], [-70.8718456, 43.1964345], [-70.8718883, 43.1963885], [-70.8719067, 43.1964121]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000736ac251cdb751c0f4041d08249945400de19865cfb751c04ee08c50229945407f880d16ceb751c0790f86f01e994540bb8c518dcdb751c0afb2b6291e994540eb419ce2ccb751c0bbbc94151e994540e59b6d6eccb751c002df23511e994540c286a757cab751c04260e5d02299454056ca7c51ccb751c02fa704c424994540f6909504cdb751c0be67244223994540736ac251cdb751c0f4041d0824994540",-70.8718896,43.1963253)
T,_th=uv_transform(ANG)

def build():
    # Stage 6 (re-judge HELD 3.40): clipped hip top lowered TOTAL 13.0 ->
    # ROOF_TOP 11.3 m so chimneys (12.6-13.0) stand proud; granite entry
    # surrounds added. Stage 5: hip roof clipped to the triangular prism
    # (eave polygon = footprint polygon, inset top polygon, no rectangular
    # overhang), south corner rounded as an arc of short facets, fourth
    # chimney added, SE+SW bay count restored to 17 incl. 5 entries.
    s=UVSculptor(PTS,T,_th)
    # rounded corner: quadratic arc (-9.2,0)->(-6.3,-7.9), control (-10.4,-7.2)
    arc=[]
    for i in range(1,6):
        t=i/6; a,b,c=(-9.2,0.0),(-10.4,-7.2),(-6.3,-7.9)
        arc.append(((1-t)**2*a[0]+2*(1-t)*t*b[0]+t*t*c[0],
                    (1-t)**2*a[1]+2*(1-t)*t*b[1]+t*t*c[1]))
    PTS_UV=[(7.2,6.5),(-3.4,11.7),(-9.2,0.0)]+arc+[(-6.3,-7.9),(12.0,-7.9),(12.0,3.8),(5.8,3.8)]
    s.prism(PTS_UV,0,EAVE)
    # clipped hip: top polygon = eave polygon scaled 0.42 toward centroid
    cu=sum(p[0] for p in PTS_UV)/len(PTS_UV); cv=sum(p[1] for p in PTS_UV)/len(PTS_UV)
    TOP=[(cu+(u-cu)*0.42,cv+(v-cv)*0.42) for u,v in PTS_UV]
    def P3(p,h):
        x,y=s.T(*p); return [x,h,-y]
    for i in range(len(PTS_UV)):
        a,b=PTS_UV[i],PTS_UV[(i+1)%len(PTS_UV)]; a2,b2=TOP[i],TOP[(i+1)%len(PTS_UV)]
        s.B.g.triangle('roof',P3(a,EAVE),P3(b,EAVE),P3(b2,ROOF_TOP))
        s.B.g.triangle('roof',P3(a,EAVE),P3(b2,ROOF_TOP),P3(a2,ROOF_TOP))
        s.B.g.triangle('roof',P3((cu,cv),ROOF_TOP),P3(a2,ROOF_TOP),P3(b2,ROOF_TOP))
    SE=((12.0,-7.9),(-6.3,-7.9))
    # SE: 11 regular bays; ground doors at bays 2,5,8 (0-based), else windows
    for i in range(11):
        t=(i+0.5)/11
        s.win(SE,t,0.95,3.9,6.4); s.win(SE,t,0.95,7.1,9.1)
        if i in (2,5,8):
            s.win(SE,t,1.15,0.55,3.3,'door')
            du=12.0-18.3*t  # granite entry surround: jambs + lintel proud of wall
            s.box(du-0.78,du-0.58,-8.06,-7.86,0.45,3.55,mat='accent')
            s.box(du+0.58,du+0.78,-8.06,-7.86,0.45,3.55,mat='accent')
            s.box(du-0.85,du+0.85,-8.08,-7.86,3.3,3.58,mat='accent')
        else: s.win(SE,t,0.95,0.9,3.3)
        u=12.0-18.3*t  # granite lintels over SE upper windows
        s.box(u-0.6,u+0.6,-8.02,-7.88,6.4,6.58,mat='accent')
        s.box(u-0.6,u+0.6,-8.02,-7.88,9.1,9.28,mat='accent')
    # SW curved corner: 6 bays over two arc facets; 2 ground entries
    # (SE 3 + SW 2 = 5 entries; 11+6 = 17 bays on SE+SW)
    facets=[((-9.2,0.0),arc[2]),(arc[2],(-6.3,-7.9))]
    for fi,seg in enumerate(facets):
        for i in range(3):
            t=(i+0.5)/3
            s.win(seg,t,0.9,3.9,6.4); s.win(seg,t,0.9,7.1,9.1)
            if i==1:
                s.win(seg,t,1.1,0.55,3.3,'door')
                s.win(seg,t,1.7,3.3,3.58)  # granite lintel over SW entry
            else: s.win(seg,t,0.9,0.9,3.3)
    NW=((-3.4,11.7),(-9.2,0.0)); E=((12.0,-7.9),(12.0,3.8))
    for seg in (NW,E):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,0.9,3.9,6.4); s.win(seg,t,0.9,7.1,9.1); s.win(seg,t,0.9,0.9,3.3)
    s.prism(PTS_UV,0,0.65,mat='accent')   # cut granite foundation
    s.prism(PTS_UV,9.25,9.6,mat='trim')   # cornice band
    # four high narrow chimneys near end walls (4th added at curved corner)
    # bases rooted below lowered roof surface; tops 1.3-1.7 m proud of 11.3 ridge
    s.chimney(9.5,-4.5,9.4,13.0,w=0.85); s.chimney(-5.5,2.5,9.4,12.6,w=0.8)
    s.chimney(2.0,2.0,9.4,12.8,w=0.8); s.chimney(-6.8,-4.8,9.4,12.7,w=0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/roof 11.3m, total 13.0m incl. chimneys, from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

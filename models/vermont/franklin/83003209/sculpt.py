#!/usr/bin/env python3
"""Hathaway's Tavern (83003209), St. Albans, Franklin County, VT.
Evidence: 1793 Federal tavern/house, large rectangular two-story wood frame/clapboard, hip roof, five-bay symmetrical front, centre entrance (Section 7).
Evidence: Main block 46x32ft, shallow hip roof, Doric entrance portico, modillion cornice, stone foundation.
Evidence: Long narrow 1.5-story gable ell rear/east and one-story flat north wing; photos confirm white hip-roof house/ell.
Match: confident: footprint 3.4m, main + ell plan. Chosen 2b7fb4ac-1fdf-466e-bc40-c38bf9de9887 score 36.6 dist 3.4m.
Footprint problem: merged main/ell/north wing footprint; three masses modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -6.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003209"; NAME="Hathaway's Tavern"; GERS="2b7fb4ac-1fdf-466e-bc40-c38bf9de9887"
ANG=-6.2; EAVE=6.6; TOTAL=10.35
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-73.08081853076922, 44.82269296153846)
FOOTPRINTS=[
 {'gersId': '2b7fb4ac-1fdf-466e-bc40-c38bf9de9887', 'version': 1, 'outline': [[-73.0808477, 44.8227396], [-73.0808437, 44.8227655], [-73.0808428, 44.8227721], [-73.0808395, 44.8227937], [-73.0808394, 44.8227941], [-73.0808448, 44.8227945], [-73.0809174, 44.8228001], [-73.0809264, 44.8227411], [-73.0809674, 44.8227451], [-73.080989, 44.8226099], [-73.0809894, 44.8226071], [-73.0809104, 44.822601], [-73.0808856, 44.8225991], [-73.0808648, 44.8225975], [-73.0808491, 44.8225963], [-73.0808464, 44.8225961], [-73.0808354, 44.8226621], [-73.0806534, 44.8226481], [-73.0806533, 44.8226489], [-73.0806529, 44.8226512], [-73.0806491, 44.8226759], [-73.0806458, 44.8226968], [-73.0806434, 44.8227121], [-73.080646, 44.8227123], [-73.0808494, 44.8227281], [-73.0808493, 44.8227287], [-73.0808477, 44.8227396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000003dddd49b2c4552c0e38ffd874f6946409ce50d8b2c4552c078634161506946407e8747872c4552c0d7c79e9850694640662e70792c4552c06b6dd04d516946409cce04792c4552c0bf6b2b51516946404e03ab8f2c4552c0126a8654516946405aab2cc02d4552c0a1528083516946408358ece52d4552c09cc992944f694640b3c2e3912e4552c0ddb820b64f6946407d957cec2e4552c0d4eefc474b694640a7142aee2e4552c08cfa7f304b694640007ad0a22d4552c0155454fd4a694640e9adcb3a2d4552c0091c64ed4a69464072d98de32c4552c0bc22f8df4a6946404e1ab4a12c4552c0c227e7d54a694640f5ff60962c4552c098a839d44a694640fbd63d682c4552c05094dffd4c694640ebd3e06c294552c0ebce6e884c6946402074756c294552c091cb248f4c694640f7f4c76a294552c0f10170a24c694640ebbcd75a294552c08bdaa2714d694640d363004d294552c00e43f5204e694640d968ef42294552c001c34da14e6946406823d74d294552c02b42fba24e694640ae39f6a22c4552c0078085274f694640e3d98aa22c4552c084fd8d2c4f6946403dddd49b2c4552c0e38ffd874f694640",-73.08081853076922,44.82269296153846)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="roof"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.26)/L
        for t in ts:
            P(seg,t-d,0.44,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.44,h0,h1,mat=mat,off=0.09)
    # stage-5: five-bay front + Doric portico, modillions, legible north wing
    s.walls(-12.4,-1.0,-10.9,10.9,0,6.6,mat="wall"); s.roof_hip(-12.4,-1.0,-10.9,10.9,6.6,9.35,3.6)
    s.walls(-1.0,13.5,-3.5,3.6,0,4.8,mat="wall"); s.roof_gable(-1.0,13.5,-3.5,3.6,4.8,7.3,axis="u")
    s.walls(-9.0,-2.8,4.4,10.9,0,3.6,mat="trim")  # one-story north wing, pale against main block
    s.box(-9.25,-2.55,4.15,11.15,3.6,4.05,mat="roof"); s.band(-9.0,-2.8,4.4,10.9,3.25,3.6,mat="trim",off=0.1)
    s.box(-12.6,-0.8,-11.1,11.1,0,0.5,mat="roof"); s.box(-1.2,13.7,-3.7,3.8,0,0.5,mat="roof")  # stone foundation
    front=((-12.4,-10.9),(-12.4,10.9))
    W(front,[0.1,0.3,0.7,0.9],1.15,1.0,3.15); SH(front,[0.1,0.3,0.7,0.9],1.15,1.0,3.15)
    W(front,[0.1,0.3,0.5,0.7,0.9],1.15,4.2,6.35); SH(front,[0.1,0.3,0.5,0.7,0.9],1.15,4.2,6.35)
    for seg in [((-12.4,-10.9),(-1.0,-10.9)),((-1.0,10.9),(-12.4,10.9))]:
        W(seg,[0.22,0.5,0.78],1.1,1.0,3.15); W(seg,[0.22,0.5,0.78],1.1,4.2,6.35)
    s.win(front,0.5,1.4,0.25,3.2,"door")
    # Doric entrance portico with pediment
    s.box(-14.35,-12.3,-2.5,2.5,3.4,3.75,mat="trim")
    s.roof_gable(-14.35,-12.3,-2.5,2.5,3.75,4.9,axis="u",over=0.15,gable="trim")
    for v in (-2.1,-0.7,0.7,2.1): s.column(-14.05,v,0,3.4,r=0.15)
    s.steps(front,0.5,w=3.2,top=0.5,n=3)
    s.brackets(((-12.45,-10.9),(-12.45,10.9)),6.6,n=18)  # modillion cornice
    s.band(-12.4,-1.0,-10.9,10.9,6.2,6.6,mat="trim",off=0.12)
    W(((-1.0,-3.5),(13.5,-3.5)),[0.12,0.32,0.52,0.72,0.9],1.05,1.0,3.0)
    W(((13.5,3.6),(-1.0,3.6)),[0.12,0.32,0.52,0.72,0.9],1.05,1.0,3.0)
    W(((13.5,-3.5),(13.5,3.6)),[0.3,0.7],1.05,1.0,3.0); W(((13.5,-3.5),(13.5,3.6)),[0.3,0.7],1.0,3.8,4.65)
    W(((-9.0,4.4),(-2.8,4.4)),[0.25,0.55,0.85],1.05,1.0,3.05)
    s.win(((-2.8,4.4),(-2.8,10.9)),0.5,1.15,0.25,2.95,"door")
    for v in (-6.0,6.0): s.chimney(-6.7,v,8.55,10.35,w=0.85,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.4m; Overture height 7.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

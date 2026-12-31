#!/usr/bin/env python3
"""Wheelock Law Office (75000148), Barre City, Washington County, VT.
Evidence: Wheelock Law Office: originally square plan c.21.5ft each elevation on narrow 26.5ft lot, one story with belcast slate mansard roof, slender mansard-roofed two-story entrance tower c.6.5ft square at east corner of south front (nomination description).
Evidence: Brick common stretcher bond, rubblestone foundation with granite blocks, elaborate wood modillion cornice, segmental/gable arches, mansard punctuated by gable dormers and bull's-eye dormer front, bull's-eyes on tower.
Evidence: Flat-roof one-story rear brick addition masked behind. Modelled at documented scale inside merged footprint.
Match: assumptive within merged footprint: 0f720ddf (874m2) covers Wheelock plus Worthen/Newbury neighbours; documented 21.5ft square modelled at footprint centre-south, flagged. Chosen 0f720ddf-a571-4c89-a47b-6467d424f66d score 37.9 dist 2.1m.
Footprint problem: severely merged footprint; internal partition inferred, anchor is merged-footprint vertex-mean
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -46.7 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="75000148"; NAME='Wheelock Law Office'; GERS="0f720ddf-a571-4c89-a47b-6467d424f66d"
ANG=-46.7; EAVE=4.6; TOTAL=7.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.36, 0.38]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.50312728461539, 44.198346)
FOOTPRINTS=[
 {'gersId': '0f720ddf-a571-4c89-a47b-6467d424f66d', 'version': 2, 'outline': [[-72.502827, 44.1983155], [-72.5030973, 44.1985226], [-72.5031446, 44.1984919], [-72.5031479, 44.1984945], [-72.50324, 44.1984352], [-72.50321, 44.1984141], [-72.5033567, 44.1983124], [-72.5033374, 44.1982907], [-72.5033212, 44.1983011], [-72.5031505, 44.1981677], [-72.5030805, 44.1981614], [-72.5028743, 44.198298], [-72.5028673, 44.1982929], [-72.502827, 44.1983155]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000e000000ee224c512e2052c01b65fd66621946402d8d04bf322052c029424530691946402d8a6885332052c0ad82bd2e6819464045e33f93332052c0cbf78c446819464080828b15352052c007301b53661946404a41b797342052c05b481ba2651946403d2e05ff362052c01532fc4c62194640a3f611ae362052c0ecccf396611946408b581f6a362052c063a131ee61194640d49d279e332052c0d04f278f5d19464057b08d78322052c02f2a4e5a5d194640ee1fb0172f2052c05d6e30d46119464095ee53fa2e2052c0b64368a961194640ee224c512e2052c01b65fd6662194640",-72.50312728461539,44.198346)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-3.3,3.3,-3.3,3.3,0,3.7)  # documented 21.5ft-square scale inside merged footprint
    s.roof_hip(-3.3,3.3,-3.3,3.3,3.7,5.9,1.7); s.roof_hip(-1.7,1.7,-1.7,1.7,5.8,6.9,1.1)  # belcast mansard tiers
    s.box(-0.7,0.7,-0.7,0.7,6.85,7.15,mat='roof')
    # stage-2 identity/openings
    W(((-3.3,-3.3),(3.3,-3.3)),[0.25,0.62],1.05,0.9,3.2,kind='arch')
    W(((3.3,3.3),(-3.3,3.3)),[0.28,0.72],1.05,0.9,3.2,kind='arch')
    W(((-3.3,3.3),(-3.3,-3.3)),[0.28,0.72],1.05,0.9,3.2,kind='arch')
    W(((3.3,-3.3),(3.3,3.3)),[0.35,0.75],1.05,0.9,3.2,kind='arch')
    s.box(2.1,4.15,-4.75,-2.7,0,6.1,mat='wall')  # slender two-story entrance tower, c.6.5ft square
    s.roof_hip(2.1,4.15,-4.75,-2.7,6.1,7.7,0.75); s.box(2.75,3.5,-4.1,-3.35,7.65,7.95,mat='roof')  # mansard tower cap
    s.win(((2.1,-4.75),(4.15,-4.75)),0.5,1.15,0.25,2.9,'arch')
    s.win(((2.1,-4.75),(4.15,-4.75)),0.5,0.95,3.7,5.7,'arch')
    s.win(((2.1,-4.75),(4.15,-4.75)),0.5,0.8,6.25,7.05,'disc')  # tower bull's-eye
    for u in (-2.2,0.9): s.dormer(u,-2.95,'S',4.15,w=1.05,h=1.35,depth=1.25)  # gable dormers
    s.win(((-3.3,-3.3),(3.3,-3.3)),0.5,0.95,4.55,5.5,'disc')  # front bull's-eye dormer
    # stage-3 materials/refinement
    s.band(-3.3,3.3,-3.3,3.3,3.35,3.7,mat='trim',off=0.16); s.band(-3.3,3.3,-3.3,3.3,0,0.6,mat='trim',off=0.08)
    s.walls(-2.6,2.6,3.3,5.7,0,2.6,mat='trim'); s.box(-2.8,2.8,3.2,5.9,2.6,2.85,mat='roof')  # flat-roof rear addition, subordinate

    s.brackets(((-3.3,-3.5),(3.3,-3.5)),3.35,n=9); s.brackets(((-3.3,3.5),(3.3,3.5)),3.35,n=9)  # modillion cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/mansard top 7.6m, tower to 9.6m; Overture height 8.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

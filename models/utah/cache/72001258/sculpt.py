#!/usr/bin/env python3
"""Old Main, Utah State University (Utah State University campus, Logan).
Evidence: 1889-1902 buff brick/stone Campus Gothic college building three sections 342x190 ft planned, north+south wings, enlarged central section, front (west) 80 ft including tower added 1901-02, tower with lit 'A' on four sides, steep gabled roofs, dense tall arched windows. Nomination text sparse; Photos p.1 aerial only viewed, secondary USU/Wikipedia form used, heights/bays inferred and labelled.
MATCH: Named candidate 'Old Main', point-in-footprint, score 90.0, margin 90.0; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="72001258"; NAME='Old Main, Utah State University'; GERS="da3d8920-39bc-4a4d-b6f1-05fcaf40875f"
ANG=0; EAVE=14.5; TOTAL=32.5
WALL=[0.78, 0.68, 0.5, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.81417835571429, 41.740813505714286)
FOOTPRINTS=[
 {'gersId': 'da3d8920-39bc-4a4d-b6f1-05fcaf40875f', 'version': 3, 'outline': [[-111.8140054, 41.7410279], [-111.8139822, 41.7410268], [-111.813987, 41.7411297], [-111.8139866, 41.7411557], [-111.8139853, 41.7412479], [-111.8140883, 41.7412452], [-111.814088, 41.7412718], [-111.8141094, 41.7412721], [-111.8141311, 41.7412711], [-111.8141309, 41.7412448], [-111.8142391, 41.7412455], [-111.8142861, 41.7412469], [-111.8142982, 41.7412432], [-111.8143103, 41.7412389], [-111.8143247, 41.7412297], [-111.814333, 41.7412214], [-111.8143385, 41.7412073], [-111.8143393, 41.7411946], [-111.8143352, 41.7411804], [-111.8143286, 41.7411691], [-111.8143213, 41.7411603], [-111.8143119, 41.7411512], [-111.8142884, 41.7411417], [-111.8142397, 41.7411402], [-111.8142419, 41.7411036], [-111.8142444, 41.7410328], [-111.814245, 41.7410143], [-111.8142121, 41.7410139], [-111.814215, 41.7409294], [-111.8142162, 41.7408959], [-111.8142714, 41.7408963], [-111.8144552, 41.7408975], [-111.814453, 41.7408096], [-111.8145099, 41.7408106], [-111.8145105, 41.7407498], [-111.8144483, 41.74075], [-111.8144541, 41.7406522], [-111.8141749, 41.740649], [-111.8141752, 41.7406283], [-111.8142287, 41.7406295], [-111.8142299, 41.740537], [-111.8142526, 41.7405365], [-111.814254, 41.7404104], [-111.8143024, 41.7404107], [-111.81433, 41.7403974], [-111.814348, 41.7403784], [-111.8143547, 41.7403572], [-111.8143431, 41.740328], [-111.814315, 41.7403108], [-111.8142507, 41.7403081], [-111.8142349, 41.7403075], [-111.8141537, 41.7403046], [-111.8141548, 41.7402754], [-111.8141299, 41.7402745], [-111.8141175, 41.7402742], [-111.8140982, 41.7402738], [-111.8140977, 41.7403047], [-111.8139986, 41.7403023], [-111.8139937, 41.7405076], [-111.8140304, 41.7405379], [-111.8140247, 41.7406466], [-111.8139605, 41.7406461], [-111.8138601, 41.7406454], [-111.8138248, 41.740646], [-111.8137472, 41.7406456], [-111.8137481, 41.7407259], [-111.8137472, 41.7408106], [-111.8137438, 41.7408955], [-111.813989, 41.7409019], [-111.8140054, 41.7409187], [-111.8140054, 41.7410279]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000470000001df11aaa18f45bc037f69100dade4440ac21cc4818f45bc0d2ba57f7d9de4440a017ee5c18f45bc012cc8756ddde44407798405b18f45bc03b5fa230dede44402fbbcc5518f45bc0455d1036e1de44409923d0051af45bc093286a1fe1de44403a048e041af45bc039398dfee1de44407017505e1af45bc0f8771101e2de4440044a54b91af45bc027fcadf8e1de44406f8a7db81af45bc03f2a0f1ce1de4440f767507e1cf45bc05167ee21e1de4440984572431df45bc075e1ac2de1de4440448c32761df45bc0f230a30ee1de4440f1d2f2a81df45bc0f20291eae0de4440cdb458e51df45bc07529649de0de44406ec328081ef45bc0340cc457e0de4440eb573a1f1ef45bc03a877ce1dfde44403e5695221ef45bc0647cf376dfde4440d3fe62111ef45bc0d537d5ffdede4440a34cb4f51df45bc023a70aa1dede4440ebfb15d71df45bc0f9cb3857dede444098cfa8af1df45bc011b2e20adede4440c7e0174d1df45bc0d69931bbddde4440b6a6d4801cf45bc01d609caeddde44401be20e8a1cf45bc05479967bdcde4440e03c8b941cf45bc0b4a1ac29dade44409e7b0f971cf45bc0262f7c8ed9de44407b60110d1cf45bc0d230218bd9de4440693a3b191cf45bc08cd24ac6d6de4440e6b7431e1cf45bc0c81e46add5de44405c44ca051df45bc01c1da1b0d5de4440a803b40820f45bc01618b2bad5de444043c879ff1ff45bc00b4856d9d2de44402bb121ee20f45bc0dcc3b9e1d2de4440e9efa5f020f45bc060c2b2e3d0de44401932c3eb1ff45bc0894160e5d0de4440f6e5160420f45bc0f05af8b0cdde4440572e0a711bf45bc055682096cdde4440b64d4c721bf45bc0fc7e7be8ccde4440bc7db1521cf45bc0f6798cf2ccde444039fbb9571cf45bc02e3d9aeac9de4440b6ebefb61cf45bc0457f68e6c9de4440c828cfbc1cf45bc024cf9ac4c5de44407a43d0871df45bc0e20d1fc7c5de4440b58993fb1df45bc08f858d57c5de444008e412471ef45bc018552bb8c4de444002f62c631ef45bc0d7ad5406c4de44404a8e85321ef45bc013286211c3de44401a69a9bc1df45bc014701981c2de4440b0cff7ae1cf45bc0613b736ac2de4440c2b0b26c1cf45bc0e4bd6a65c2de4440b7da1e181bf45bc0080a174dc2de444069f8bb1c1bf45bc044842458c1de444087cc4bb41af45bc008c89750c1de44407b6649801af45bc04a89134ec1de4440e12e562f1af45bc0f68ab84ac1de4440ed4f3d2d1af45bc09dc9ed4dc2de4440597f958d18f45bc0a9d3cb39c2de44409a29087918f45bc04038faf3c8de4440c97cf61219f45bc069f926f2c9de4440b8280efb18f45bc06172fe81cdde444017efc7ed17f45bc079b4cc7dcdde44403c41ac4816f45bc06777ed77cdde44401f2b9db415f45bc0e4f4f57ccdde44408acd226f14f45bc091f69a79cdde4440a82be97214f45bc06ce6351bd0de44408acd226f14f45bc0dcc3b9e1d2de4440a814e06014f45bc07520eba9d5de44407193516518f45bc0aa059bdfd5de44401df11aaa18f45bc057bf886cd6de44401df11aaa18f45bc037f69100dade4440',-111.81417835571429,41.740813505714286)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.080*Wd,U0+0.620*Wd,V0+0.800*Dp,V0+0.980*Dp,0.0,14.5,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.620*Wd,V0+0.800*Dp,V0+0.980*Dp,14.5,21.0,axis='u',over=0.35)
    s.walls(U0+0.080*Wd,U0+0.620*Wd,V0+0.020*Dp,V0+0.240*Dp,0.0,14.5,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.620*Wd,V0+0.020*Dp,V0+0.240*Dp,14.5,21.0,axis='u',over=0.35)
    s.walls(U0+0.340*Wd,U0+0.980*Wd,V0+0.340*Dp,V0+0.680*Dp,0.0,15.5,mat='wall')
    s.roof_gable(U0+0.340*Wd,U0+0.980*Wd,V0+0.340*Dp,V0+0.680*Dp,15.5,22.5,axis='u',over=0.35)
    s.walls(U0+0.080*Wd,U0+0.400*Wd,V0+0.300*Dp,V0+0.510*Dp,0.0,15.5,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.400*Wd,V0+0.300*Dp,V0+0.510*Dp,15.5,22.5,axis='v',over=0.35)
    s.walls(U0+0.080*Wd,U0+0.400*Wd,V0+0.510*Dp,V0+0.720*Dp,0.0,15.5,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.400*Wd,V0+0.510*Dp,V0+0.720*Dp,15.5,22.5,axis='v',over=0.35)
    s.walls(U0+0.010*Wd,U0+0.230*Wd,V0+0.435*Dp,V0+0.565*Dp,0.0,26.0,mat='wall')  # stage5 tower mass
    s.pyramid(U0+0.120*Wd,V0+0.500*Dp,0.088*Wd,0.053*Dp,26.0,32.5)  # steep setback cap
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.1,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.22,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.34,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.46,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.58,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.7,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.82,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.94,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.1,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.22,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.34,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.46,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.58,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.7,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.82,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.980*Dp),(U0+0.620*Wd,V0+0.980*Dp)),0.94,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.1,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.22,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.34,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.46,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.58,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.7,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.82,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.94,1.5,3.0,7.0,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.1,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.22,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.34,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.46,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.58,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.7,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.82,1.5,8.6,13.4,'arch')
    s.win(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.620*Wd,V0+0.020*Dp)),0.94,1.5,8.6,13.4,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.14,1.6,3.2,7.6,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.3,1.6,3.2,7.6,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.5,1.6,3.2,7.6,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.7,1.6,3.2,7.6,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.86,1.6,3.2,7.6,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.14,1.6,9.2,14.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.3,1.6,9.2,14.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.5,1.6,9.2,14.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.7,1.6,9.2,14.2,'arch')
    s.win(((U0+0.980*Wd,V0+0.340*Dp),(U0+0.980*Wd,V0+0.680*Dp)),0.86,1.6,9.2,14.2,'arch')
    s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),0.18,1.5,3.2,7.6,'arch')
    s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),0.82,1.5,3.2,7.6,'arch')
    s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),0.18,1.5,9.2,14.2,'arch')
    s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),0.82,1.5,9.2,14.2,'arch')
    s.band(U0+0.080*Wd,U0+0.620*Wd,V0+0.800*Dp,V0+0.980*Dp,13.9,14.5,mat='trim',off=0.08)
    s.band(U0+0.080*Wd,U0+0.620*Wd,V0+0.020*Dp,V0+0.240*Dp,13.9,14.5,mat='trim',off=0.08)
    s.band(U0+0.340*Wd,U0+0.980*Wd,V0+0.340*Dp,V0+0.680*Dp,14.9,15.5,mat='trim',off=0.08)
    s.band(U0+0.010*Wd,U0+0.230*Wd,V0+0.435*Dp,V0+0.565*Dp,24.6,26.1,mat='trim',off=0.14)
    s.steps(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),0.5,w=3.4,top=0.4,n=4)
    # stage5: tower buttresses, lit 'A' panels four faces, dense west arched windows
    for _u,_v in ((0.010,0.435),(0.010,0.565),(0.230,0.435),(0.230,0.565)):
        s.box(U0+_u*Wd-0.85,U0+_u*Wd+0.85,V0+_v*Dp-0.85,V0+_v*Dp+0.85,0.0,24.6,mat='wall')
    s.win(((U0+0.010*Wd,V0+0.435*Dp),(U0+0.010*Wd,V0+0.565*Dp)),0.5,3.2,0.4,5.6,'arch')
    for _seg in (((U0+0.010*Wd,V0+0.435*Dp),(U0+0.010*Wd,V0+0.565*Dp)),
                 ((U0+0.230*Wd,V0+0.435*Dp),(U0+0.230*Wd,V0+0.565*Dp)),
                 ((U0+0.010*Wd,V0+0.435*Dp),(U0+0.230*Wd,V0+0.435*Dp)),
                 ((U0+0.010*Wd,V0+0.565*Dp),(U0+0.230*Wd,V0+0.565*Dp))):
        s.win(_seg,0.5,4.6,19.5,25.8,'rect',mat='trim')
        s.win(_seg,0.5,2.6,20.3,25.0,'arch')
        s.win(_seg,0.5,2.0,9.0,15.5,'arch')
    for _t in (0.30,0.42,0.58,0.70):
        s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),_t,1.7,3.0,8.0,'arch')
        s.win(((U0+0.080*Wd,V0+0.300*Dp),(U0+0.080*Wd,V0+0.720*Dp)),_t,1.7,9.2,14.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3-4 story wings eave 14.5/ridge 19.5, west tower 30.0 inferred from form/photos; Overture h 11.95 ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()

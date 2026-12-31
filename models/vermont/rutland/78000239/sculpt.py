#!/usr/bin/env python3
"""Baxter, H. H., Memorial Library (78000239), Rutland, Rutland County, VT.
Evidence: 1889 Baxter Memorial Library: 1-story Richardsonian Romanesque rock-faced grey marble, cruciform plan, red slate gable roof, arched entrance portico, centered tower with open arched upper level + pyramidal cap, semicircular wing opposite, arched windows, eyebrow dormers, marble coping/finial; 1956 rear addition.
Match: Chosen a4a48ecb score 111.3, dist 0.0m, area 247m2, named 'H H Baxter Memorial Library'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.85 'H H Baxter Memorial Library'"]. Rejected neighbours: 17dbddac (31, 9m), de3e3a1e (31, 9m).
Footprint problem: cruciform + semicircular wing approximated within footprint; rear addition included in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Cruciform plan made legible (cross-gable transept through the centre tower, partition strips), semicircular wing built at the rear with conical red-slate roof, arched entrance portico with columns and pediment at the front, open arched tower level with openings on all faces under the pyramidal cap, eyebrow dormers, and regular arched windows; rock-faced grey marble wall colour darkened against the red slate."""
import math, sys
from pathlib import Path
REF="78000239"; NAME='Baxter, H. H., Memorial Library'; GERS="a4a48ecb-6162-47cd-9c68-f470da445dd7"
ANG=5; EAVE=5.4; TOTAL=9.5; FRONT="N"
WALL=[0.56, 0.57, 0.58, 1]; ROOF=[0.55, 0.2, 0.16, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-72.98105585666667, 43.61227804333334)
FOOTPRINTS=[{'gersId': 'a4a48ecb-6162-47cd-9c68-f470da445dd7', 'version': 1, 'outline': [[-72.9810338, 43.612347], [-72.9811073, 43.6123423], [-72.9811586, 43.6123391], [-72.981156, 43.6123171], [-72.9812168, 43.6123132], [-72.9812108, 43.6122626], [-72.9812098, 43.6122544], [-72.9812082, 43.6122409], [-72.9811515, 43.6122445], [-72.98115, 43.6122315], [-72.9811266, 43.6122329], [-72.9811259, 43.6122273], [-72.9811064, 43.6122286], [-72.9810893, 43.6122296], [-72.9810898, 43.6122335], [-72.9810785, 43.6122342], [-72.9810809, 43.6122545], [-72.9810274, 43.6122579], [-72.9810246, 43.6122348], [-72.9810166, 43.6122353], [-72.9809653, 43.6122386], [-72.98097, 43.6122774], [-72.9809125, 43.6122811], [-72.9809138, 43.6122916], [-72.9808809, 43.6122937], [-72.9808869, 43.6123438], [-72.9809042, 43.6123427], [-72.9809209, 43.6123417], [-72.9809205, 43.6123383], [-72.9810319, 43.6123312], [-72.9810338, 43.612347]]}]
U0,U1,V0,V1=(-12.59, 14.2, -5.1, 7.45)  # footprint bounds in frame (m)
BANDS=[(1.3, 4.2)]; BAYS_FRONT=5; BAYS_SIDE=4; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001f00000052d1fd41c93e52c0e066f16261ce45407bd74576ca3e52c08d3a843b61ce45401bcc704dcb3e52c0f247ac2061ce45408c118942cb3e52c00aa41f6860ce45404a928c41cc3e52c05e74684760ce4540d91e6228cc3e52c02fc8f19e5ece4540f1603024cc3e52c0826a285a5ece45404a647a1dcc3e52c00663e9e85dce4540f73aa92fcb3e52c0f4531c075ece45401b9e5e29cb3e52c05f0a0f9a5dce4540150f39c7ca3e52c08384cda55dce45408c7049c4ca3e52c0f49bd3765dce45405d797f72ca3e52c08356bb815dce4540277dc62aca3e52c053d21e8a5dce45401c5cdf2cca3e52c00002d6aa5dce4540c2137afdc93e52c0123fb5b05dce4540bc0e8b07ca3e52c0172aff5a5ece4540b7de2527c93e52c0dc9b84775ece45409364671bc93e52c08fbcbdb55dce45405275d9f9c83e52c0777aefb95dce4540b180ae22c83e52c0a62c9ed55dce4540db166536c83e52c03b8a181b5fce454035ef3845c73e52c0bd3a223a5fce45407cccac4ac73e52c0c9ce36925fce454059b1aec0c63e52c0ff85d4a35fce4540ca24d9d9c63e52c04574194861ce454094e06822c73e52c0e038df3e61ce4540a05d7468c73e52c010bd7b3661ce454076dec666c73e52c04b4bf61961ce45404cb5053ac93e52c0042967de60ce454052d1fd41c93e52c0e066f16261ce4540",-72.98105585666667,43.61227804333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    # tower massing (stage 1) + belfry openings (stage 2 in final)
    tu,tv=u0+(u1-u0)*0.5,v0+(v1-v0)*0.85
    s.walls(tu-1.8,tu+1.8,tv-1.8,tv+1.8,0,9.6)
    s.band(tu-1.8,tu+1.8,tv-1.8,tv+1.8,9.1,9.6,mat='trim',off=0.1)
    s.pyramid(tu,tv,2.15,2.15,9.6,12.8)
    s.win(((tu-1.8,tv+1.8),(tu+1.8,tv+1.8)),0.5,1.1,7.0,8.9,'arch')
    s.win(((tu+1.8,tv-1.8),(tu+1.8,tv+1.8)),0.5,1.1,7.0,8.9,'arch')

    # porch/veranda massing: 1 level(s), front width fraction 0.3
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.3; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.3; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
            s.box(min(pu,pu+sgn*1.9),max(pu,pu+sgn*1.9),pa,pb,ph-0.35,ph,mat='trim')
            s.box(min(pu,pu+sgn*2.05),max(pu,pu+sgn*2.05),pa-0.15,pb+0.15,pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pu+sgn*1.7,pa+pw*i/max(1,int(pw//2.4)),ph,pr,r=0.13)
            s.rail(((pu+sgn*1.8,pa),(pu+sgn*1.8,pb)),ph,ph+0.85,n=max(5,int(pw//0.9)))
    # ---- stage 2: identity / openings / features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door (no twin doors on even-bay fronts)
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(2):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/2
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(2-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(2-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: cruciform transept, semicircular wing, portico, open tower level
    s.roof_gable(uc-3.9,uc+3.9,v0-0.2,v1+0.2,EAVE-0.35,TOTAL+0.35,axis='v')  # transept cross gable
    for px in (uc-3.95,uc+3.8): s.box(px,px+0.15,v0-0.06,v1+0.06,0,EAVE,mat='trim')
    s.cyl(uc,v0+0.4,3.35,0,EAVE-0.55,mat='wall',seg=14)  # semicircular rear wing
    s.cone(uc,v0+0.4,3.75,EAVE-0.55,TOTAL-1.15,seg=14)
    for dt in (-2.2,0,2.2): s.win(((uc-3.4,v0-3.0),(uc+3.4,v0-3.0)),0.5+dt/6.8,0.95,1.35,4.15,'arch')
    s.box(uc-2.7,uc+2.7,v1,v1+2.15,3.55,3.82,mat='roof')  # entrance portico
    s.roof_gable(uc-2.85,uc+2.85,v1-0.1,v1+2.3,3.82,5.05,axis='v',gable='trim')
    for px in (uc-2.35,uc+2.35): s.column(px,v1+1.85,0.3,3.55,r=0.19)
    s.win(fseg,0.5,2.05,0.25,3.45,'arch')
    s.steps(((u0,v1+2.05),(u1,v1+2.05)),0.5,w=3.2,top=0.85,n=4)
    tu,tv=uc,v0+(v1-v0)*0.85
    for sg in (((tu-1.88,tv+1.88),(tu+1.88,tv+1.88)),((tu-1.88,tv-1.88),(tu+1.88,tv-1.88)),
               ((tu+1.88,tv-1.88),(tu+1.88,tv+1.88)),((tu-1.88,tv-1.88),(tu-1.88,tv+1.88))):
        s.win(sg,0.5,1.45,6.85,9.15,'arch')  # open arched tower level
    s.band(tu-1.8,tu+1.8,tv-1.8,tv+1.8,6.45,6.85,mat='trim',off=0.13)
    for i in range(5):
        t=(i+0.5)/5
        if i!=2: s.win(fseg,t,1.0,1.3,4.25,'arch')
    for i in range(3): s.dormer(u0+(u1-u0)*(i+0.5)/3,v1-0.65,'N',EAVE+0.05,w=1.05,h=1.05)  # eyebrow dormers
    s.band(u0,u1,v0,v1,0,0.8,mat='trim',off=0.11)  # marble coping/base
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/total 9.5m from documented stories/roof form in Section 7; Overture height 9.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()

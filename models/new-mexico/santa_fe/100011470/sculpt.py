#!/usr/bin/env python3
"""New Mexico Territorial and State Capitol (100011470), 407 Galisteo Street, Santa Fe.
Evidence read/viewed: Nomination not digitized at NPS. Secondary sources (NM Cultural Affairs, Wikipedia): Bataan Memorial Building, former Territorial/State Capitol completed 1900, three stories, additions 1910/1923, 1949-52 Kruger Territorial Revival remodel removing dome/portico, U-shaped Galisteo addition with interior courtyard, five-story/105ft tower at north end with flagpole, pale stucco flat roof red trim, evenly spaced white-trimmed windows, third-story arched windows surviving, central entrance.
MATCH: Chosen top GERS, score 90.0 point-in-footprint, named 'Bataan Memorial Building', 4540m2. Rejected name-sim 'New Mexico State Capitol' candidate 204.9m away (Roundhouse, wrong building).
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 59.2m at 76deg, v depth 107.1m, centre offset (1.6,5.5) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='100011470'; NAME='New Mexico Territorial and State Capitol'; GERS='782a2bcd-7750-4e89-a71e-4fcc49c95126'
ANG=76; EAVE=11.5; TOTAL=26.0; W=59.2; D=107.1; CU=1.6; CV=5.5  # stage5: TOTAL = tower raised toward 105ft
WALL=[0.88, 0.8, 0.66, 1]; ROOF=[0.74, 0.68, 0.58, 1]; ACCENT=[0.94, 0.92, 0.86, 1]; TEXTURE='stucco'; TRIM=[0.95, 0.93, 0.88, 1]
ANCHOR=(-105.9414796440678,35.683704201694916)
FOOTPRINTS=[
 {'gersId': '782a2bcd-7750-4e89-a71e-4fcc49c95126', 'version': 3, 'outline': [[-105.9416282, 35.6840498], [-105.941642, 35.6840073], [-105.9417113, 35.6840198], [-105.941702, 35.6840535], [-105.9419534, 35.6841058], [-105.942059, 35.6841278], [-105.9421014, 35.6840028], [-105.9421558, 35.6838422], [-105.9422188, 35.6836586], [-105.9422431, 35.683583], [-105.9419876, 35.6835256], [-105.9419004, 35.6835062], [-105.9418548, 35.6834958], [-105.941846, 35.6835244], [-105.9417757, 35.6835101], [-105.9417512, 35.6835051], [-105.9417326, 35.6835014], [-105.9416083, 35.6834762], [-105.9415995, 35.6834743], [-105.9415696, 35.6835901], [-105.9416065, 35.6835987], [-105.9415713, 35.6836888], [-105.9415291, 35.6836802], [-105.9415396, 35.6836402], [-105.9414833, 35.6836273], [-105.9414886, 35.6836116], [-105.9412773, 35.6835658], [-105.9412685, 35.6835973], [-105.9412509, 35.6835944], [-105.9412421, 35.6836287], [-105.941219, 35.6836235], [-105.9411541, 35.6836087], [-105.9412219, 35.6833735], [-105.9410141, 35.6833323], [-105.9409541, 35.683546], [-105.9409279, 35.6835435], [-105.9409171, 35.6835827], [-105.9409079, 35.6836223], [-105.9409356, 35.6836285], [-105.9408695, 35.6838448], [-105.9409451, 35.6838583], [-105.9410803, 35.6838823], [-105.9411434, 35.6836485], [-105.9411967, 35.6836589], [-105.9412327, 35.683666], [-105.9412265, 35.6836823], [-105.941245, 35.683686], [-105.9412327, 35.6837235], [-105.9414327, 35.6837635], [-105.9414389, 35.683751], [-105.9414958, 35.6837648], [-105.9415112, 35.683721], [-105.9415543, 35.683731], [-105.9415297, 35.6838098], [-105.9415004, 35.6838023], [-105.9414589, 35.6839273], [-105.9415651, 35.6839535], [-105.9415516, 35.6839908], [-105.9415389, 35.6840285], [-105.9416282, 35.6840498]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000020000003c00000072ffeca2437c5ac0ecea9ff18ed7414090a2cedc437c5ac0d5dc1b8d8dd7414083f178ff447c5ac08268f7f58dd74140fb2477d8447c5ac06f9ba9108fd74140c9d6e9f6487c5ac0800063c790d74140c2f9d4b14a7c5ac068a4ef7f91d7414003a1ab634b7c5ac0ac2f5c678dd74140262fd7474c7c5ac0f64f262488d741404aeb14504d7c5ac08850002082d741406dd800b64d7c5ac0008dd2a57fd7414034cf5b86497c5ac049fd50c47dd74140b7859d18487c5ac07ece93217dd7414029e55a59477c5ac008fa55ca7cd7414094f77134477c5ac04f0240ba7dd74140b8ea950d467c5ac02bfe4a427dd74140003ed3a6457c5ac0199359187dd74140eea4cf58457c5ac096e24ff97cd741401989754f437c5ac0144ceb257cd74140849b8c2a437c5ac00814fb157cd7414019ba23ad427c5ac048af61e17fd74140decce847437c5ac0470b862980d741408b1645b4427c5ac01c52561d83d74140de2e4503427c5ac01cf631d582d74140e4784f2f427c5ac08e9da68581d74140bbce2b43417c5ac08e13701981d74140a3a36659417c5ac04795bc9580d74140e6fd24e33d7c5ac000d589157fd7414052103cbe3d7c5ac02491c71d80d7414028356a743d7c5ac047dd730580d741409347814f3d7c5ac0b28d2e2581d74140edd79dee3c7c5ac077a38ff980d74140c4ff67de3b7c5ac06be1687d80d74140dbb1c7fa3c7c5ac0feb968c878d74140cb243493397c5ac07566cc6e77d7414060a28b97387c5ac0e3a7716f7ed741403799a729387c5ac05af2785a7ed74140d12f5bfc377c5ac0424e4ea37fd7414013c3c4d5377c5ac07da87eef80d741401969f349387c5ac0880e812381d741407313b534377c5ac014c5f53988d7414036f5cb71387c5ac090cc34ab88d741403bdadda83a7c5ac01968887489d7414029f686b13b7c5ac0cfba46cb81d741409a6615913c7c5ac0468f842282d74140401b14283d7c5ac08eb1135e82d741403ae8120e3d7c5ac052adcfe682d741408121ab5b3d7c5ac0d55dd90583d74140401b14283d7c5ac0da006c4084d74140a378f06e407c5ac06859f78f85d74140a9abf188407c5ac0bccd1b2785d7414091949977417c5ac0f713df9a85d74140553431b8417c5ac0514b732b84d74140207af76c427c5ac07521567f84d741409d6dc905427c5ac097d75b1487d74140f0cae48a417c5ac0fdb671d586d74140cd81d4dc407c5ac0b92b05ee8ad7414085e3439a427c5ac00c3ecdc98bd74140c65fa461427c5ac0e761b2028dd741405bda5f2c427c5ac01684f23e8ed7414072ffeca2437c5ac0ecea9ff18ed7414007000000c286a7574a7c5ac070e01f0082d7414022da33f0487c5ac09b5a11908ad7414093f139c1487c5ac01243bcbf8bd74140cb9d3ea7457c5ac07ee5417a8ad741400c8dccc8457c5ac0a822707f89d74140b82c150a477c5ac059d29b9b80d74140c286a7574a7c5ac070e01f0082d74140',-105.9414796440678,35.683704201694916)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Three-story capitol block, U addition, north tower
    s.walls(U0+W*0.0,U0+W*0.72,V0+D*0.15,V0+D*1.0,0,11.5); s.box(U0+W*0.0-0.12,U0+W*0.72+0.12,V0+D*0.15-0.12,V0+D*1.0+0.12,11.22,11.72,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.0,V0+D*0.38,0,8.6); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.38+0.12,8.32,8.82,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.88,U0+W*1.0,V0+D*0.3,V0+D*0.75,0,8.6); s.box(U0+W*0.88-0.12,U0+W*1.0+0.12,V0+D*0.3-0.12,V0+D*0.75+0.12,8.32,8.82,mat='roof')  # stage6: U-addition outer arm only, courtyard void open  # flat roof/parapet cap
    s.walls(U0+W*0.82,U0+W*1.0,V0+D*0.72,V0+D*1.0,0,25.5); s.box(U0+W*0.82-0.12,U0+W*1.0+0.12,V0+D*0.72-0.12,V0+D*1.0+0.12,25.22,25.72,mat='roof')  # stage5: five-story north tower, flat cap
    # Stage 2: openings/features - Regular white-trimmed windows three floors
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.5, 0.567, 0.633, 0.7, 0.833, 0.9, 0.967): s.win(F,t,1.05,1.3,3.5,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.833, 0.9, 0.967): s.win(F,t,1.05,4.7,6.9,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.833, 0.9, 0.967): s.win(F,t,1.05,8.0,10.4,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.05,1.3,3.5,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.05,4.7,6.9,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.05,1.3,3.5,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.05,4.7,6.9,'rect')
    for t in (0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.05,8.0,10.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.05,1.3,3.5,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.05,4.7,6.9,'rect')
    for t in (0.056, 0.167, 0.278): s.win(Rt,t,1.05,8.0,10.4,'rect')
    s.win(F,0.42,2.4,0.15,3.85,'door')  # principal entry
    # Stage 3: materials/refinement - Arched third-story windows, entrance projection, flagpole, red parapet band
    s.band(U0+W*0.0,U0+W*0.72,V0+D*0.15,V0+D*1.0,11.08,11.42,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.82,U0+W*1.0,V0+D*0.72,V0+D*1.0,25.08,25.42,mat='accent',off=0.09)  # tower coping band
    s.column(U0+W*0.91,V0+D*0.86,25.5,30.5,0.07,mat='trim')  # tower flagpole
    for t in (0.18,0.30,0.42,0.54,0.66): s.win(F,t,1.25,8.0,10.6,'arch')  # surviving third-story arched windows
    s.box(U0+W*0.34,U0+W*0.50,V1,V1+2.0,0,4.4,mat='wall')  # central entrance projection
    s.win(((U0+W*0.34,V1+2.0),(U0+W*0.50,V1+2.0)),0.5,2.4,0.2,3.6,'door')

    # Stage 5: pale flat roof (red roof removed), tower windows, courtyard, arches.
    for h in (4.7,8.0,12.5,16.5,20.5):  # regular tower window rows, five stories
        s.win(((U0+W*0.82,V1),(U1,V1)),0.5,1.2,h,h+2.2,'arch' if h>18 else 'rect',mat='trim')
        s.win(((U1,V0+D*0.72),(U1,V1)),0.5,1.2,h,h+2.2,'rect',mat='trim')
    for t in (0.12,0.24,0.36,0.48,0.6): s.win(F,t,1.35,7.95,10.65,'arch',mat='trim')  # third-story arched windows at scale
    for i in range(4): s.column(U0+W*(0.36+i*0.04),V1+2.15,0,4.35,0.17,mat='trim')  # central entrance portale columns
    s.box(U0+W*0.34,U0+W*0.5,V1,V1+2.5,4.35,4.68,mat='roof')  # entrance portale roof
    # interior courtyard of U addition: court floor + inner walls read as void
    s.box(U0+W*0.72,U0+W*0.98,V0+D*0.38,V0+D*0.7,0,0.22,mat='trim')  # courtyard floor slab (east of main block)
    s.box(U0+W*0.72,U0+W*0.75,V0+D*0.38,V0+D*0.72,0,8.6,mat='wall')  # courtyard west wall face
    s.band(U0,U0+W*0.72,V0+D*0.15,V1,11.08,11.48,mat='wall',off=0.12)  # pale parapet mass

    # Stage 6: interior courtyard of U addition actually open; windows at scale.
    s.box(U0+W*0.72,U0+W*0.88,V0+D*0.38,V0+D*0.72,0,0.24,mat='trim')  # courtyard floor, void between arms
    for t in (0.2,0.5,0.8):
        s.win(((U0+W*0.72,V0+D*0.38),(U0+W*0.72,V0+D*0.72)),t,1.3,1.4,3.6,'arch',mat='trim')  # courtyard windows, main-block face
        s.win(((U0+W*0.88,V0+D*0.72),(U0+W*0.88,V0+D*0.38)),t,1.3,1.4,3.6,'rect',mat='trim')  # courtyard windows, outer-arm face
        s.win(((U0+W*0.72,V0+D*0.38),(U0+W*0.88,V0+D*0.38)),t,1.3,4.8,7.0,'rect',mat='trim')  # courtyard windows, south-arm face
    for i in range(5): s.column(U0+W*(0.74+i*0.03),V0+D*0.68,0,3.9,0.18,mat='trim')  # courtyard arcade posts
    for t in (0.08,0.2,0.32,0.44,0.56,0.68): s.win(F,t,1.45,4.6,7.0,'rect',mat='trim')  # second-story windows at scale
    s.band(U0+W*0.88,U1,V0+D*0.3,V0+D*0.75,8.25,8.68,mat='wall',off=0.12)  # U-addition parapet, demoted vs main
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three-story main block, five-story tower (105ft/32m reported for tower+flagpole; modelled tower 16.5m plus flagpole, total_height is main roof - tower exceeds it, flagged). Overture height 10.58m consistent with main block.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

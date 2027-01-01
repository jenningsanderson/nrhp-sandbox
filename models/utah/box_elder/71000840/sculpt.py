#!/usr/bin/env python3
"""Box Elder Stake Tabernacle (Main St. between 2nd and 3rd South Sts., Brigham City).
Evidence: Box Elder Stake Tabernacle, Main St: large stone/brick tabernacle approx 50x95 ft, tower at each of four corners originally, sixteen brick buttresses with steeples added to exterior, major front (west) tower with spire, tall arched windows between buttresses along long sides, steep gabled roof. Photo p.1 viewed (west front + south side).
MATCH: Named candidate 'Box Elder Tabernacle', 5.5 m, score 56.2, 453 m2, margin 42.4; accepted. Footprint trace includes buttresses/towers (82-pt ring).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="71000840"; NAME='Box Elder Stake Tabernacle'; GERS="85ff7b42-60d2-4b64-8a05-edefdb7f6a03"
ANG=0; EAVE=9.5; TOTAL=21.5
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01490215, 41.50541729390244)
FOOTPRINTS=[
 {'gersId': '85ff7b42-60d2-4b64-8a05-edefdb7f6a03', 'version': 2, 'outline': [[-112.0147195, 41.5053639], [-112.0147148, 41.5054561], [-112.0147154, 41.5054692], [-112.014713, 41.5054691], [-112.0147126, 41.5054792], [-112.014715, 41.5054793], [-112.0147149, 41.5054815], [-112.0147268, 41.5054818], [-112.0147269, 41.5054792], [-112.014767, 41.5054802], [-112.0147669, 41.5054835], [-112.0147809, 41.5054839], [-112.0147811, 41.5054805], [-112.0148166, 41.5054814], [-112.0148164, 41.5054852], [-112.0148321, 41.5054856], [-112.0148322, 41.5054826], [-112.0148654, 41.5054835], [-112.0148653, 41.5054863], [-112.0148817, 41.5054868], [-112.0148818, 41.5054842], [-112.0149161, 41.5054851], [-112.0149159, 41.5054884], [-112.0149316, 41.5054889], [-112.0149317, 41.5054861], [-112.014964, 41.505487], [-112.0149638, 41.5054906], [-112.0149815, 41.5054911], [-112.0149817, 41.5054875], [-112.015014, 41.5054884], [-112.0150139, 41.5054917], [-112.015032, 41.5054923], [-112.0150321, 41.5054893], [-112.015047, 41.5054898], [-112.0150469, 41.5054934], [-112.0150636, 41.5054939], [-112.0150638, 41.5054903], [-112.0150679, 41.5054905], [-112.0150684, 41.5054814], [-112.0150641, 41.5054813], [-112.0150659, 41.5054477], [-112.0150847, 41.5054483], [-112.0150872, 41.5054007], [-112.0150696, 41.5054001], [-112.0150715, 41.5053643], [-112.0150744, 41.5053644], [-112.0150749, 41.5053549], [-112.0150714, 41.5053548], [-112.0150716, 41.5053522], [-112.0150565, 41.5053518], [-112.0150564, 41.5053551], [-112.0150355, 41.5053545], [-112.0150356, 41.5053515], [-112.0150206, 41.505351], [-112.0150205, 41.5053538], [-112.0149866, 41.5053529], [-112.0149867, 41.5053498], [-112.0149689, 41.5053493], [-112.0149687, 41.5053522], [-112.0149361, 41.5053512], [-112.0149363, 41.5053475], [-112.0149208, 41.505347], [-112.0149207, 41.5053502], [-112.0148842, 41.505349], [-112.0148844, 41.5053459], [-112.0148683, 41.5053454], [-112.0148681, 41.5053481], [-112.0148356, 41.505347], [-112.0148358, 41.505344], [-112.0148223, 41.5053435], [-112.0148221, 41.5053467], [-112.0147861, 41.5053455], [-112.0147862, 41.5053429], [-112.014774, 41.5053425], [-112.0147738, 41.5053452], [-112.0147341, 41.5053438], [-112.0147343, 41.505341], [-112.0147217, 41.5053406], [-112.0147216, 41.5053437], [-112.0147181, 41.5053436], [-112.0147176, 41.5053522], [-112.0147206, 41.5053523], [-112.0147195, 41.5053639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000005300000043c70e2af1005cc01d8aa7c3afc0444019315816f1005cc0288815c9b2c04440d86fdc18f1005cc05191f936b3c04440de74cb0ef1005cc0bcd12236b3c04440b4f51d0df1005cc07567dc8ab3c04440aef02e17f1005cc00927b38bb3c04440e490c316f1005cc0d49d279eb3c04440fc17ad48f1005cc092dcaba0b3c04440c6771849f1005cc07567dc8ab3c04440d88349f1f1005cc045e33f93b3c044400d24def0f1005cc07495eeaeb3c04440c086962bf2005cc0c89349b2b3c0444054466d2cf2005cc00322c495b3c04440071c53c1f2005cc03fde509db3c04440725c7cc0f2005cc0574e31bdb3c04440961b5602f3005cc0aa4c8cc0b3c04440607bc102f3005cc039d961a7b3c04440e3b5018ef3005cc07495eeaeb3c044401856968df3005cc0bc896bc6b3c04440c5b35fd2f3005cc0a4479dcab3c044408f13cbd2f3005cc086d2cdb4b3c04440c46ba862f4005cc0c28e5abcb3c0444030acd161f4005cc0f14009d8b3c04440536baba3f4005cc0dafe3adcb3c044401ecb16a4f4005cc0920abec4b3c0444083a7902bf5005cc0cec64accb3c04440eee7b92af5005cc0bcb77deab3c04440e222f774f5005cc0a475afeeb3c0444077e2cd75f5005cc0b6847cd0b3c04440dbbe47fdf5005cc0f14009d8b3c04440115fdcfcf5005cc021f3b7f3b3c044402f19c748f6005cc09e70c0f8b3c04440f9783249f6005cc02dfd95dfb3c04440c939b187f6005cc015bbc7e3b3c04440ffd94587f6005cc003acfa01b4c044400b5751cdf6005cc0eb692c06b4c044409f1628cef6005cc0fd78f9e7b3c044400b6e5adff6005cc027f8a6e9b3c04440ff4c73e1f6005cc03fde509db3c04440ff356acff6005cc0aa1e7a9cb3c044403af2f6d6f6005cc051ab9e82b2c04440e14ad125f7005cc0ce28a787b2c04440a5a54d30f7005cc011f05af8b0c044407cca7be6f6005cc0947252f3b0c0444082e673eef6005cc0708802c7afc0444070c09dfaf6005cc00548d9c7afc04440649fb6fcf6005cc0ca2f2878afc04440b78608eef6005cc035705177afc044404c46dfeef6005cc017fb8161afc04440e7c589aff6005cc0c4fc265eafc044401d661eaff6005cc0f4aed579afc04440db317557f6005cc07731cd74afc04440a691e057f6005cc006bea25bafc044400b71f618f6005cc01d007157afc0444041118b18f6005cc065f4ed6eafc0444035385b8af5005cc029386167afc04440ff97c68af5005cc02305604dafc0444041fd1d40f5005cc03b472e49afc04440ac3d473ff5005cc017fb8161afc04440e8418bb6f4005cc0477f1e59afc044407d0162b7f4005cc0c4ce143aafc04440ee015f76f4005cc0dc10e335afc0444024a2f375f4005cc07703bb50afc04440890edcdcf3005cc07d08aa46afc044401eceb2ddf3005cc077d5a82cafc04440d18f2b9af3005cc08f177728afc044403cd05499f3005cc0414c1d3fafc0444042340411f3005cc0dc10e335afc04440d7f3da11f3005cc06b9db81cafc0444019703bd9f2005cc083df8618afc0444084b064d8f2005cc01dd25e33afc04440ddfb6541f2005cc023d74d29afc04440a85bd141f2005cc006627e13afc0444031b5a50ef2005cc0b2632310afc044409cf5ce0df2005cc06598c926afc04440b4684b67f1005cc0411e0b1bafc0444049282268f1005cc0fa298e03afc04440a8024933f1005cc0a62b3300afc04440dea2dd32f1005cc0ac5e341aafc04440318a2f24f1005cc0189f5d19afc044403dab1622f1005cc017fb8161afc04440f6e4ab2ef1005cc0acba5862afc0444043c70e2af1005cc01d8aa7c3afc04440",-112.01490215,41.50541729390244)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut10_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut10_panelized=True  # stage-5: panelize large planes so openings/bays read
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage-5: panelized roof planes (identical geometry, subdivided so
    # towers/openings are not swallowed by single-triangle painter sorting).
    def _pt(u, v, h):
        x, y = T(u, v); return [x, h, -y]
    def _quad(mat, a, b, c, d):
        n = max(1, int(max(math.dist(a, b), math.dist(d, c)) / 2.2))
        m = max(1, int(max(math.dist(a, d), math.dist(b, c)) / 2.2))
        def mix(i, j):
            p = [a[k]*(1-i/n)*(1-j/m) + b[k]*(i/n)*(1-j/m) + c[k]*(i/n)*(j/m)
                 + d[k]*(1-i/n)*(j/m) for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(m):
                s.B.g.quad(mat, mix(i, j), mix(i+1, j), mix(i+1, j+1), mix(i, j+1), u=3, v=2)
    def _tri(mat, a, b, c):
        n = max(1, int(max(math.dist(a, b), math.dist(b, c), math.dist(c, a)) / 2.2))
        def mix(i, j):
            p = [(a[k]*(n-i-j) + b[k]*i + c[k]*j) / n for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat, mix(i, j), mix(i+1, j), mix(i, j+1))
                if i+j < n-1:
                    s.B.g.triangle(mat, mix(i+1, j), mix(i+1, j+1), mix(i, j+1))
    def roof_gable_p(u0, u1, v0, v1, eave, ridge, axis="u", over=0.3, mat="roof", gable="wall"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == "u":
            vm = (v0+v1)/2
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (u1, vm, ridge), (u0, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (u0, vm, ridge), (u1, vm, ridge))
            for u in (u0+over, u1-over):
                _tri(gable, (u, v0+over, eave), (u, v1-over, eave), (u, vm, ridge))
        else:
            um = (u0+u1)/2
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, v1, ridge), (um, v0, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, v0, ridge), (um, v1, ridge))
            for v in (v0+over, v1-over):
                _tri(gable, (u0+over, v, eave), (u1-over, v, eave), (um, v, ridge))
    def roof_hip_p(u0, u1, v0, v1, eave, ridge, inset, over=0.3, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (b, vm, ridge), (a, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (a, vm, ridge), (b, vm, ridge))
            _tri(mat, (u1, v0, eave), (u1, v1, eave), (b, vm, ridge))
            _tri(mat, (u0, v1, eave), (u0, v0, eave), (a, vm, ridge))
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, b, ridge), (um, a, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, a, ridge), (um, b, ridge))
            _tri(mat, (u0, v1, eave), (u1, v1, eave), (um, b, ridge))
            _tri(mat, (u1, v0, eave), (u0, v0, eave), (um, a, ridge))
    s.box(U0,U1,V0,V1,0,0.8,mat='trim')
    s.walls(U0+3.2,U1-1.2,V0+1.4,V1-1.4,0.8,9.5)
    roof_gable_p(U0+3.2,U1-1.2,V0+1.4,V1-1.4,9.5,14.0,axis='u',over=0.55)
    s.walls(U0+0.8,U0+3.6,CV-2.3,CV+2.3,0.8,16.5)  # major front tower west, raised/slimmed stage 5
    s.pyramid(U0+2.2,CV,1.75,2.55,16.5,21.5)  # tower spire, dominates silhouette
    for u,v in ((U0+3.4,V0+1.6),(U0+3.4,V1-1.6),(U1-1.4,V0+1.6),(U1-1.4,V1-1.6)): s.cyl(u,v,1.15,0.8,13.0,seg=8)  # corner towers, taller stage 5
    for u,v in ((U0+3.4,V0+1.6),(U0+3.4,V1-1.6),(U1-1.4,V0+1.6),(U1-1.4,V1-1.6)): s.cone(u,v,1.45,13.0,16.2,seg=8)
    W((U0+0.8,CV-2.3),(U0+0.8,CV+2.3),[0.5],1.9,0.8,4.4,'door')
    W((U0+0.8,CV-2.3),(U0+0.8,CV+2.3),[0.5],1.35,5.4,9.4,'arch'); W((U0+0.8,CV-2.3),(U0+0.8,CV+2.3),[0.5],1.1,11.0,14.6,'arch')
    for t in (0.10,0.23,0.36,0.49,0.62,0.75,0.88): W((U0+3.2,V0+1.4),(U1-1.2,V0+1.4),[t],1.4,2.0,8.3,'arch'); W((U0+3.2,V1-1.4),(U1-1.2,V1-1.4),[t],1.4,2.0,8.3,'arch')  # tall arched windows between buttresses
    W((U1-1.2,V0+1.4),(U1-1.2,V1-1.4),[0.5],1.5,2.4,8.0,'arch')
    s.steps(((U0+0.4,CV-2.6),(U0+0.4,CV+2.6)),0.5,w=2.4,top=0.8,n=4)
    for i in range(8): u=U0+4.9+i*3.35; s.box(u-0.48,u+0.48,V0+0.7,V0+1.6,0.8,9.3,mat='wall'); s.pyramid(u,V0+1.15,0.66,0.6,9.3,11.4); s.box(u-0.48,u+0.48,V1-1.6,V1-0.7,0.8,9.3,mat='wall'); s.pyramid(u,V1-1.15,0.66,0.6,9.3,11.4)  # sixteen buttress-steeples, regular rhythm
    s.band(U0+3.2,U1-1.2,V0+1.4,V1-1.4,9.1,9.5,mat='trim',off=0.1)
    s.cyl(U0+2.2,CV,0.3,21.2,22.3,mat='trim',seg=8)  # spire finial
    # Stage 5 fix: tower/spire raised above (see replacements); tower trim.
    s.band(U0+0.8,U0+3.6,CV-2.3,CV+2.3,15.9,16.5,mat='trim',off=0.12)  # tower cornice below spire
    s.band(U0+0.8,U0+3.6,CV-2.3,CV+2.3,9.2,9.6,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5/ridge 14.0, front spire 15.5 m scaled from photo vs 95 ft length; Overture height 7.44 m ML below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

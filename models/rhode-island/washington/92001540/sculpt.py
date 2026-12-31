#!/usr/bin/env python3
"""Kenyon's Department Store (92001540), South Kingstown, Washington County, RI.
Evidence: 1891/1899 2.5-story shingled wood-frame Queen Anne commercial block, narrow end to Main St (NW), SW flank on Kenyon Ave, gable-on-hip roof, prominent front gable through eaves, panelled peak on brackets over triple 2nd-story window, elliptical fanlights in front/rear gablets, jigsawn rafter ends, flaring shingle break between stories.
Evidence: Broad shallow SW ell (shed-roof SE part with end gable paired window, jerkin-head NW part with subsidiary entrance + triple window), irregular single/pair/ribbon windows 2/2 and 1/1, square fixed border-pane windows. 1924 1-story NE addition flat roof, 4 triple windows; 1924 3-bay storefront wraps sides, brick base, fluted pilasters, fascia/modillions/cornice, panelled parapet with raised centre name panel (plain band, no text), plate glass + frosted transoms, recessed centre entrance. Photo ph-01 Main St front viewed; interior ph-03 not modelled.
Match: Chosen stored top candidate 60bf0ddc score33.4 dist6.6m area628.1m2, long NW-SE strip converging with narrow-end-to-Main long block+additions; 2c765b30 NE is adjacent commercial block, rejected. Footprint merged (main+addition+storefront), identity assumptive, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -39 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="92001540"; NAME="Kenyon's Department Store"; GERS="60bf0ddc-27a7-448f-8eef-b145e581091e"
ANG=-39; EAVE=7.6; TOTAL=12.0
WALL=[0.77, 0.69, 0.56]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.24, 0.28, 0.30]  # pale shingles / asphalt / plate glass+brick base
TEXTURE="clapboard"  # stage-9: horizontal course texture (no shingle kind in plain_texture; was flat)
ANCHOR=(-71.49941913, 41.43800474)
FOOTPRINTS=[
 {'gersId': '60bf0ddc-27a7-448f-8eef-b145e581091e', 'version': 3, 'outline': [[-71.4994467, 41.4381782], [-71.4995124, 41.4381187], [-71.499518, 41.4381221], [-71.4995945, 41.4380528], [-71.49952, 41.4380066], [-71.4995397, 41.4379887], [-71.4994626, 41.4379408], [-71.4994867, 41.437919], [-71.4994637, 41.4379047], [-71.4994395, 41.4379266], [-71.4994086, 41.4379073], [-71.4993888, 41.4379252], [-71.4993014, 41.4378711], [-71.4992249, 41.4379404], [-71.4992287, 41.4379428], [-71.4991592, 41.4380057], [-71.4994226, 41.4381691], [-71.4994264, 41.4381656], [-71.4994467, 41.4381782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization, P
# Stage-5 fix round (judge W7): panelize long walls/openings so regular bays
# read (painter-sorted single quads drew triangular shards over openings),
# openings offset proud, explicit documented base colour via stage-5 texture.
PANEL=[True,0.6]; install_panelization(Builder,PANEL)
# Stage-7 fix round (stage-5 re-judge): glazing/opening planes subdivided
# into <=0.28m cells and offset further proud, wall panelization finer (0.6m),
# roof/box planes segmented -- painter-sorted single quads interleaved
# wall panels through panes/roofs (shattered triangular shards). Plain
# dark glazing and stage-5 colours/panelization/offsets kept in kind.
import math as _math
_orig_poly=Builder.poly
def _cell_poly(self,a,b,t,width,outline,mat,off=0.07):
    if len(outline)==4 and {round(p[0],3) for p in outline}<={-0.5,0.5}:
        h0=min(p[1] for p in outline); h1=max(p[1] for p in outline)
        if h1>h0:
            L=_math.hypot(b[0]-a[0],b[1]-a[1]) or 1
            nx=max(1,int(_math.ceil(width/0.28))); ny=max(1,int(_math.ceil((h1-h0)/0.28)))
            for i in range(nx):
                for j in range(ny):
                    ha=h0+(h1-h0)*j/ny; hb=h0+(h1-h0)*(j+1)/ny
                    _orig_poly(self,a,b,t+((i+0.5)/nx-0.5)*width/L,width/nx,[(-.5,ha),(.5,ha),(.5,hb),(-.5,hb)],mat,0.02+off*1.8)
            return
    return _orig_poly(self,a,b,t,width,outline,mat,0.02+off*1.8)
Builder.poly=_cell_poly
_orig_box=UVSculptor.box
def _seg_box(self,u0,u1,v0,v1,h0,h1,mat="trim"):
    nu=max(1,int(_math.ceil(abs(u1-u0)/2.0))); nv=max(1,int(_math.ceil(abs(v1-v0)/2.0)))
    nh=max(1,int(_math.ceil(abs(h1-h0)/2.0))) if nu==nv==1 else 1
    for i in range(nu):
        for j in range(nv):
            for k in range(nh):
                _orig_box(self,u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,
                          v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,
                          h0+(h1-h0)*k/nh,h0+(h1-h0)*(k+1)/nh,mat)
UVSculptor.box=_seg_box
def _seg_gable(self,u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
    # segmented clean roof planes + strip-subdivided gable triangles
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,int(_math.ceil((u1-u0)/1.5))); nr=2
        for i in range(n):
            a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
            for r in range(nr):
                f0,f1=r/nr,(r+1)/nr
                self.B.roof_quad(mat,(self.T(a,v0-over+(vm-v0+over)*f0),eave+(ridge-eave)*f0),
                    (self.T(b,v0-over+(vm-v0+over)*f0),eave+(ridge-eave)*f0),
                    (self.T(b,v0-over+(vm-v0+over)*f1),eave+(ridge-eave)*f1),
                    (self.T(a,v0-over+(vm-v0+over)*f1),eave+(ridge-eave)*f1))
                self.B.roof_quad(mat,(self.T(b,v1+over-(v1+over-vm)*f0),eave+(ridge-eave)*f0),
                    (self.T(a,v1+over-(v1+over-vm)*f0),eave+(ridge-eave)*f0),
                    (self.T(a,v1+over-(v1+over-vm)*f1),eave+(ridge-eave)*f1),
                    (self.T(b,v1+over-(v1+over-vm)*f1),eave+(ridge-eave)*f1))
        for u in (u0,u1):
            m=max(2,int(_math.ceil((v1-v0)/1.2)))
            for i in range(m):
                va=v0+(v1-v0)*i/m; vb=v0+(v1-v0)*(i+1)/m
                ha=ridge-abs(va-vm)/((v1-v0)/2)*(ridge-eave); hb=ridge-abs(vb-vm)/((v1-v0)/2)*(ridge-eave)
                self.B.g.quad(gable,P(self.T(u,va),eave),P(self.T(u,vb),eave),P(self.T(u,vb),hb),P(self.T(u,va),ha))
    else:
        um=(u0+u1)/2; n=max(1,int(_math.ceil((v1-v0)/1.5))); nr=2
        for i in range(n):
            a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
            for r in range(nr):
                f0,f1=r/nr,(r+1)/nr
                self.B.roof_quad(mat,(self.T(u1+over-(u1+over-um)*f0,a),eave+(ridge-eave)*f0),
                    (self.T(u1+over-(u1+over-um)*f0,b),eave+(ridge-eave)*f0),
                    (self.T(u1+over-(u1+over-um)*f1,b),eave+(ridge-eave)*f1),
                    (self.T(u1+over-(u1+over-um)*f1,a),eave+(ridge-eave)*f1))
                self.B.roof_quad(mat,(self.T(u0-over+(um-u0+over)*f0,b),eave+(ridge-eave)*f0),
                    (self.T(u0-over+(um-u0+over)*f0,a),eave+(ridge-eave)*f0),
                    (self.T(u0-over+(um-u0+over)*f1,a),eave+(ridge-eave)*f1),
                    (self.T(u0-over+(um-u0+over)*f1,b),eave+(ridge-eave)*f1))
        for v in (v0,v1):
            m=max(2,int(_math.ceil((u1-u0)/1.2)))
            for i in range(m):
                ua=u0+(u1-u0)*i/m; ub=u0+(u1-u0)*(i+1)/m
                ha=ridge-abs(ua-um)/((u1-u0)/2)*(ridge-eave); hb=ridge-abs(ub-um)/((u1-u0)/2)*(ridge-eave)
                self.B.g.quad(gable,P(self.T(ua,v),eave),P(self.T(ub,v),eave),P(self.T(ub,v),hb),P(self.T(ua,v),ha))
UVSculptor.roof_gable=_seg_gable
def _seg_hip(self,u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat="roof"):
    # segmented gable-on-hip slopes (long axis u), fan end triangles
    u0-=over; u1+=over; v0-=over; v1+=over
    vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=14; nr=2
    for i in range(n):
        f0,f1=i/n,(i+1)/n
        for r in range(nr):
            g0,g1=r/nr,(r+1)/nr
            def pt(f,g,sgn):
                bu=u0+(u1-u0)*f; tu=a+(b-a)*f
                return (self.T(bu+(tu-bu)*g,(v0 if sgn<0 else v1)+(vm-(v0 if sgn<0 else v1))*g),
                        eave+(ridge-eave)*g)
            self.B.roof_quad(mat,pt(f0,g0,-1),pt(f1,g0,-1),pt(f1,g1,-1),pt(f0,g1,-1))
            self.B.roof_quad(mat,pt(f1,g0,1),pt(f0,g0,1),pt(f0,g1,1),pt(f1,g1,1))
    for ue,ur in ((u0,a),(u1,b)):
        m=8
        for i in range(m):
            va=v0+(v1-v0)*i/m; vb=v0+(v1-v0)*(i+1)/m
            self.B.g.triangle(mat,P(self.T(ur,vm),ridge),P(self.T(ue,va),eave),P(self.T(ue,vb),eave))
UVSculptor.roof_hip=_seg_hip

PTS=footprint_from_wkb("0103000000010000001300000016a64aeff6df51c0fb68273916b84440937cdb02f8df51c00d22084614b84440da70581af8df51c0d2938d6214b84440bcb0355bf9df51c0ebf5381d12b84440abecbb22f8df51c05137ab9910b844406fa35c75f8df51c03f42830310b84440cf24fb31f7df51c0c3cab2710eb844405e521097f7df51c005a6d3ba0db8444082429836f7df51c0e1a1de420db8444028b517d1f6df51c0348694fa0db84440d5157d4ff6df51c0ff16ae580db8444047ff70fcf5df51c0110cd6ee0db8444035f6db8df4df51c0892e03290cb8444054b6fe4cf3df51c070cc576e0eb8444060eeee5cf3df51c064c279820eb84440d7df6d39f2df51c0157b1e9210b844408878358af6df51c0134fd1ec15b8444094b0259af6df51c0b91d75cf15b8444016a64aeff6df51c0fb68273916b84440",-71.49941913,41.43800474)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-18.0,10.0,-6.0,5.0,0,7.6)
    # stage-9: gable-on-hip rebuilt segmented, hip starting BEHIND the front
    # gable block (u=-12.5) so no hip plane crosses/obscures the front gablet
    # fanlight; side decks beside the front gable at eave level
    for i in range(16):
        a=-12.8+23.1*i/16; b=-12.8+23.1*(i+1)/16
        for r in range(3):
            f0,f1=r/3,(r+1)/3
            s.B.roof_quad("roof",(T(a,-6.3+5.8*f0),7.6+2.6*f0),(T(b,-6.3+5.8*f0),7.6+2.6*f0),
                          (T(b,-6.3+5.8*f1),7.6+2.6*f1),(T(a,-6.3+5.8*f1),7.6+2.6*f1))
            s.B.roof_quad("roof",(T(b,5.3-5.8*f0),7.6+2.6*f0),(T(a,5.3-5.8*f0),7.6+2.6*f0),
                          (T(a,5.3-5.8*f1),7.6+2.6*f1),(T(b,5.3-5.8*f1),7.6+2.6*f1))
    for i in range(8):  # east hip end, segmented
        va=-6.3+11.6*i/8; vb=-6.3+11.6*(i+1)/8
        ha=10.2-abs(va+0.5)/5.8*2.6; hb=10.2-abs(vb+0.5)/5.8*2.6
        s.B.g.quad("roof",P(T(10.3,va),7.6),P(T(10.3,vb),7.6),P(T(10.3,vb),hb),P(T(10.3,va),ha))
    for i in range(8):  # west hip end behind front gable, segmented (fills valley gap)
        va=-6.3+11.6*i/8; vb=-6.3+11.6*(i+1)/8
        ha=10.2-abs(va+0.5)/5.8*2.6; hb=10.2-abs(vb+0.5)/5.8*2.6
        s.B.g.quad("roof",P(T(-12.8,vb),7.6),P(T(-12.8,va),7.6),P(T(-12.8,va),ha),P(T(-12.8,vb),hb))
    s.box(-18.2,-12.4,-6.2,-3.4,7.45,7.68,mat="roof"); s.box(-18.2,-12.4,3.4,5.2,7.45,7.68,mat="roof")
    s.walls(-18.0,-12.5,-3.5,3.5,7.6,9.8); s.roof_gable(-18.0,-12.5,-3.5,3.5,9.8,12.0,axis="u")  # front gable raised clear of hip roof
    s.walls(-16.0,8.0,5.0,9.0,0,4.2); s.box(-16.2,8.2,4.9,9.2,4.2,4.5,mat="roof")
    s.walls(-2.0,8.0,-9.0,-6.0,0,7.4); s.roof_gable(-2.0,8.0,-9.0,-6.0,7.4,9.4,axis="v")
    s.walls(-21.0,-18.0,-8.0,8.0,0,4.6); s.box(-21.15,-17.95,-8.1,8.1,4.6,4.8,mat="roof")  # dark flat storefront roof behind parapet
    s.box(-21.28,-21.02,-8.1,8.1,4.6,5.55,mat="accent")  # stage-7: VERTICAL panelled parapet (ph-01 dark band)
    s.box(-21.1,-18.0,7.85,8.1,4.6,5.55,mat="accent"); s.box(-21.1,-18.0,-8.1,-7.85,4.6,5.55,mat="accent")  # side parapets
    s.box(-21.36,-20.94,-8.18,8.18,5.55,5.68,mat="trim")  # thin coping only
    for v in (-6.5,-4.0,-2.6,2.6,4.0,6.5): s.box(-21.38,-21.28,v-0.09,v+0.09,4.78,5.4,mat="trim")  # parapet panel dividers
    # stage-2 identity/openings
    for v in (-5.2,0,5.2):
        s.win(((-21.0,-8.0),(-21.0,8.0)),(v+8.0)/16.0,4.3,0.7,3.55)
        s.win(((-21.0,-8.0),(-21.0,8.0)),(v+8.0)/16.0,4.3,3.7,4.35)
    s.win(((-21.0,-8.0),(-21.0,8.0)),0.5,1.9,0.25,3.5,"door")
    for dv in (-1.25,0,1.25): s.win(((-18.0,-6.0),(-18.0,5.0)),(dv+6.0)/11.0,1.05,5.2,7.7)  # triple window, taller
    for dv in (-1.9,-0.65,0.65,1.9): s.box(-18.28,-18.08,dv-0.09,dv+0.09,5.0,9.8,mat="trim")  # vertical gable posts (ph-01)
    s.box(-18.3,-18.06,-2.0,2.0,8.85,9.7,mat="accent")  # panelled peak band under fanlight
    s.win(((-18.0,-3.5),(-18.0,3.5)),0.5,1.5,10.15,11.15,"disc")  # elliptical fanlight in raised front gablet
    s.walls(4.5,10.0,-3.2,3.2,7.6,9.0); s.roof_gable(4.5,10.0,-3.2,3.2,9.0,10.7,axis="u")  # rear gablet through eaves
    s.win(((10.0,-3.2),(10.0,3.2)),0.5,1.5,9.25,10.25,"disc")  # elliptical fanlight IN rear gablet, not roof slope
    for u in (-12.0,-7.0,3.0):
        s.win(((-18.0,-6.0),(10.0,-6.0)),(u+18.0)/28.0,1.15,1.3,3.6); s.win(((-18.0,-6.0),(10.0,-6.0)),(u+18.0)/28.0,1.15,4.9,7.1)
    for u in (-0.5,3.0,6.5):
        s.win(((-2.0,-9.0),(8.0,-9.0)),(u+2.0)/10.0,1.35,4.9,7.0)
    s.win(((-2.0,-9.0),(8.0,-9.0)),0.18,1.7,0.25,3.3,"door")
    for u in (-12.0,-6.0,0,6.0):
        s.win(((-16.0,9.0),(8.0,9.0)),(u+16.0)/24.0,2.5,2.35,3.85)
    for dv in (-2.2,2.2): s.win(((10.0,-6.0),(10.0,5.0)),(dv+6.0)/11.0,1.5,4.9,7.1)
    s.chimney(6.5,-7.5,8.6,10.6,w=0.8,mat="accent")
    # stage-3 materials/refinement
    s.band(-18.0,10.0,-6.0,5.0,7.28,7.65,mat="trim",off=0.12); s.band(-18.0,10.0,-6.0,5.0,3.8,4.2,mat="trim",off=0.2)  # flaring shingle story break
    s.brackets(((-18.2,-6.0),(-18.2,5.0)),7.3,n=11)  # jigsawn rafter-end brackets, front eave
    for v in (-8.0,-2.65,2.65,8.0): s.box(-21.25,-20.95,v-0.32,v+0.32,0,4.6,mat="trim")
    s.box(-21.44,-21.3,-2.35,2.35,4.82,5.48,mat="accent")  # raised centre name panel on parapet
    s.box(-21.48,-21.44,-2.35,2.35,5.4,5.48,mat="trim"); s.box(-21.48,-21.44,-2.35,2.35,4.82,4.9,mat="trim")  # panel border
    s.box(-21.5,-21.44,-1.7,1.7,5.02,5.3,mat="trim")  # plain pale name band (no text modelled)
    s.box(-21.15,-20.9,-8.0,8.0,0,0.62,mat="accent")  # brick storefront base
    for sgn in (-1,1):  # storefront wraps one bay each side
        s.win(((-21.0,sgn*8.0),(-18.0,sgn*8.0)),0.5,2.2,0.75,3.55); s.win(((-21.0,sgn*8.0),(-18.0,sgn*8.0)),0.5,2.2,3.7,4.35)
    s.brackets(((-21.15,-8.0),(-21.15,8.0)),4.6,n=15)
    for v in (-5.2,5.2): s.box(-22.0,-21.35,v-1.5,v+1.5,0.42,0.62,mat="accent")
    # stage-9: SW flank fenestration filled to documented irregular rhythm
    # (single/pair/ribbon 2/2 and 1/1, Section 7) -- flank was sparse
    for u in (-15.2,-9.6,-4.6):
        s.win(((-18.0,-6.0),(10.0,-6.0)),(u+18.0)/28.0,1.15,4.9,7.1)
    s.win(((-18.0,-6.0),(10.0,-6.0)),( -9.6+18.0)/28.0,1.15,1.3,3.6)
    # shingle course lines on main block + SW ell (flaring break kept above)
    for _h in [0.8+0.5*i for i in range(14)]:
        s.band(-18.0,10.0,-6.0,5.0,_h,_h+0.035,mat="accent",off=0.015)
    for _h in [0.8+0.5*i for i in range(13)]:
        s.band(-2.0,8.0,-9.0,-6.0,_h,_h+0.035,mat="accent",off=0.015)
    # modillion/dentil row under storefront parapet coping (fascia/modillions/cornice)
    for _i in range(15):
        _v=-7.5+1.07*_i; s.box(-21.5,-21.3,_v-0.16,_v+0.16,5.28,5.56,mat="trim")
    # brick courses on the storefront base
    for _h in (0.18,0.36): s.box(-21.2,-21.14,-8.0,8.0,_h,_h+0.045,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 12.0m (stage-7 raised front gable) from nomination stories/form and photos; Overture height 8.210200309753418 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

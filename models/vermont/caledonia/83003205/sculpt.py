#!/usr/bin/env python3
"""Lee Farm (83003205), Waterford, Caledonia County, VT.
Evidence: Farm complex: Greek Revival 2.5-story 3x2-bay main house c.1859, eaves-front, paneled corner pilasters, complete entablature, 6/6 sash with louvered shutters, two interior end chimneys (Section 7).
Evidence: Main block connected by two wings and small barn ell to large 1911 gambrel-roofed barn SW; 1.5-story wing with six-bay shed porch on fluted Doric columns.
Evidence: Separate harness shop, tenant house and equipment shed also in complex. Chosen footprint is a merged 83m connected-complex outline (924m2); house+wings+barn masses modelled along it, separate buildings not modelled.
Match: assumptive-nearest (1.9m) merged farm-complex footprint. Chosen b5386795-82a4-4d6d-afae-a23abb91c4c0 score 38.1 dist 1.9m.
Footprint problem: merged/oversize complex footprint; gambrel barn roof approximated with steep gable + cupola, separate outbuildings not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 61.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="83003205"; NAME='Lee Farm'; GERS="b5386795-82a4-4d6d-afae-a23abb91c4c0"
ANG=61.8; EAVE=7.4; TOTAL=11.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.44, 0.42, 0.4]; ACCENT=[0.17, 0.23, 0.19]; TEXTURE="clapboard"
ANCHOR=(-71.95048968617886, 44.42214116422764)
FOOTPRINTS=[
 {'gersId': 'b5386795-82a4-4d6d-afae-a23abb91c4c0', 'version': 1, 'outline': [[-71.9500782, 44.4224635], [-71.9500782, 44.422468], [-71.9501534, 44.4224774], [-71.9501784, 44.422491], [-71.9501973, 44.4224866], [-71.9502355, 44.4224283], [-71.9503112, 44.4223481], [-71.9503116, 44.4223477], [-71.9503092, 44.4223459], [-71.9502991, 44.4223386], [-71.9502995, 44.4222981], [-71.9503084, 44.422295], [-71.9503121, 44.4222937], [-71.950306, 44.4222801], [-71.9503221, 44.4222574], [-71.950325, 44.4222532], [-71.9503251, 44.4222531], [-71.9503441, 44.4222353], [-71.950363, 44.4222369], [-71.9504005, 44.4222401], [-71.9504006, 44.42224], [-71.9504041, 44.4222351], [-71.9504083, 44.4222292], [-71.9504117, 44.4222243], [-71.9504159, 44.4222184], [-71.9504193, 44.4222136], [-71.9504235, 44.4222077], [-71.950427, 44.4222028], [-71.9504312, 44.4221969], [-71.9504346, 44.4221921], [-71.9504388, 44.4221861], [-71.9504422, 44.4221813], [-71.9504514, 44.4221683], [-71.9504594, 44.4221706], [-71.9504615, 44.4221712], [-71.9504792, 44.4221761], [-71.9504841, 44.4221774], [-71.9504989, 44.4221816], [-71.9505066, 44.4221837], [-71.9505186, 44.4221871], [-71.9505217, 44.4221879], [-71.9505383, 44.4221926], [-71.9505442, 44.4221942], [-71.9505734, 44.4222023], [-71.9505829, 44.422205], [-71.9505831, 44.4222049], [-71.9505888, 44.4222036], [-71.9505893, 44.4222035], [-71.9506018, 44.4222006], [-71.9506035, 44.4221983], [-71.9506045, 44.422197], [-71.9506116, 44.4221875], [-71.9506121, 44.4221868], [-71.9506196, 44.4221767], [-71.9506197, 44.4221766], [-71.9507226, 44.4220392], [-71.950719, 44.4220339], [-71.9507164, 44.4220301], [-71.9507191, 44.4220264], [-71.9507231, 44.4220206], [-71.9507267, 44.4220156], [-71.9507308, 44.4220099], [-71.9507343, 44.4220049], [-71.9507384, 44.4219991], [-71.9507419, 44.4219942], [-71.9507446, 44.4219917], [-71.9507723, 44.4219656], [-71.9507786, 44.4219596], [-71.9507799, 44.4219584], [-71.9507768, 44.4219569], [-71.9507586, 44.4219481], [-71.9507425, 44.4219403], [-71.9507236, 44.4219312], [-71.9507238, 44.4219307], [-71.9507351, 44.4218965], [-71.9507354, 44.4218958], [-71.9507405, 44.4218803], [-71.9507423, 44.4218749], [-71.950743, 44.4218728], [-71.9507361, 44.4218717], [-71.9507117, 44.4218681], [-71.9507117, 44.4218636], [-71.9506991, 44.4218635], [-71.9506737, 44.4219039], [-71.9506674, 44.4219039], [-71.9506673, 44.4219084], [-71.9506611, 44.4219084], [-71.9506611, 44.4219039], [-71.9506548, 44.4219038], [-71.9506046, 44.4219036], [-71.950541, 44.4219933], [-71.9505347, 44.4219933], [-71.9505283, 44.4220067], [-71.9504655, 44.4220019], [-71.9504528, 44.4220199], [-71.9504527, 44.4220334], [-71.9505028, 44.4220471], [-71.9505027, 44.4220606], [-71.9504836, 44.4220875], [-71.9504647, 44.4220874], [-71.9504328, 44.4221413], [-71.9504266, 44.4221412], [-71.9504265, 44.4221502], [-71.9504202, 44.4221502], [-71.9504201, 44.4221592], [-71.9504138, 44.4221592], [-71.9504074, 44.4221726], [-71.9504012, 44.4221681], [-71.9503949, 44.4221681], [-71.9503886, 44.4221725], [-71.9503824, 44.4221635], [-71.950351, 44.4221679], [-71.9503448, 44.4221588], [-71.9503259, 44.4221632], [-71.9503009, 44.4221541], [-71.9501673, 44.4223335], [-71.950161, 44.4223334], [-71.950161, 44.4223424], [-71.9501547, 44.4223424], [-71.9501546, 44.4223469], [-71.9501484, 44.4223469], [-71.9500657, 44.4224545], [-71.9500656, 44.4224635], [-71.9500782, 44.4224635]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000007c0000001f69cb14cefc51c07920b248133646401f69cb14cefc51c0a3cd716e13364640bacb3450cffc51c049264cbd13364640665710b9cffc51c05bed612f14364640d70f5608d0fc51c0c6ff780a14364640e3ff8ea8d0fc51c0d3b36a2112364640714111e6d1fc51c08d83a6800f3646409bc0bee7d1fc51c03a854b7d0f364640a1c5adddd1fc51c0c30c326e0f364640c4fa50b3d1fc51c0526bf5300f364640ee79feb4d1fc51c0db5438dd0d3646404dc752dad1fc51c0d52137c30d3646408f9fd7e9d1fc51c046674fb80d36464053cc41d0d1fc51c035a039460d364640a00ac913d2fc51c03bbfcd870c3646408fe4f21fd2fc51c0d05092640c36464059445e20d2fc51c03b91bb630c364640945c0f70d2fc51c0be5b6ace0b364640051555bfd2fc51c00c55d6db0b36464088669e5cd3fc51c0a747aef60b36464052c6095dd3fc51c01288d7f50b364640ffdeb76bd3fc51c095dcbccc0b3646403596557dd3fc51c047b53e9b0b364640174f988bd3fc51c0cb0924720b3646404c06369dd3fc51c07de2a5400b3646402ebf78abd3fc51c095f661180b364640647616bdd3fc51c048cfe3e60a364640118fc4cbd3fc51c0cb23c9bd0a364640464662ddd3fc51c07efc4a8c0a36464028ffa4ebd3fc51c0951007640a3646405eb642fdd3fc51c0b329b2310a364640406f850bd4fc51c0cb3d6e090a364640ffdb1b32d4fc51c037f4609c0936464040cba953d4fc51c0962aacaf09364640dba6785cd4fc51c013a8b4b409364640cfe1b5a6d4fc51c09053cfdd093646408d3743bbd4fc51c01f0eb7e809364640939856f9d4fc51c08a7cf20b0a3646407568a219d5fc51c0bf33901d0a364640574ff74bd5fc51c084a5153a0a364640dae8f758d5fc51c02aa2cb400a3646401c06989ed5fc51c07ece38680a364640c21957b7d5fc51c0cbc7a4750a364640a45cd031d6fc51c0e36597b90a364640c2e8a859d6fc51c0959a3dd00a36464057a87f5ad6fc51c000db66cf0a36464069fc6772d6fc51c072207fc40a3646405ddb8074d6fc51c0dd60a8c30a36464033a1eea8d6fc51c000ad54ab0a364640a4fd0fb0d6fc51c0a17609980a3646408cbb41b4d6fc51c012bc218d0a364640b04c09d2d6fc51c0d7a3703d0a364640a42b22d4d6fc51c0c56691370a364640f13b97f3d6fc51c00dd1d7e209364640bc9b02f4d6fc51c0781101e2093646405ca49aa3d8fc51c0a4d0686105364640e52b8194d8fc51c0d426f3340536464056719989d8fc51c0bcb6121505364640af8bec94d8fc51c0390609f6043646405083b3a5d8fc51c0819e61c504364640c7fbccb4d8fc51c06f33709b043646403253ffc5d8fc51c04b8b9f6b04364640de6badd4d8fc51c03920ae41043646404ac3dfe5d8fc51c081b8061104364640f6db8df4d8fc51c0040dece7033646404ff6e0ffd8fc51c07b57f3d203364640559c0f74d9fc51c0bd0402f802364640262f7c8ed9fc51c0db1dadc5023646406d0cf093d9fc51c0e1229cbb02364640ea72ef86d9fc51c028e906af023646400259993ad9fc51c0ff0d356502364640b51a12f7d8fc51c0a6aec623023646404462cca7d8fc51c0be9470d701364640d921a3a8d8fc51c0d5d63ed301364640326a08d8d8fc51c000e65ab40036464091894ad9d8fc51c0eea87bae00364640e49eaeeed8fc51c0d0a9752c00364640205b3bf6d8fc51c06b4029ffff354640a9f92af9d8fc51c036898bedff3546401a283adcd8fc51c0d04d51e4ff3546402cdbe275d8fc51c0e25c1ec6ff3546402cdbe275d8fc51c0b9af5ea0ff3546408bb50941d8fc51c024f0879fff354640b5aa80d6d7fc51c005476ef200364640e51714bcd7fc51c005476ef2003646401bb8a8bbd7fc51c02ff42d18013646401585a7a1d7fc51c02ff42d18013646401585a7a1d7fc51c005476ef20036464044f23a87d7fc51c0718797f100364640571badb4d6fc51c04708eaef003646407520eba9d5fc51c0c8505fe003364640a58d7e8fd5fc51c0c8505fe0033646400a9ba674d5fc51c0b098c750043646407c9e3f6dd4fc51c0c8ac8328043646401019fb37d4fc51c06f6182bf0436464046b98f37d4fc51c0eb68c130053646406930b209d5fc51c092efada3053646409fd04609d5fc51c00ff7ec140636464099582ab9d4fc51c0744694f60636464028a0e469d4fc51c0df86bdf506364640ed4218e4d3fc51c03de5e2b908364640e70f17cad3fc51c0a8250cb9083646401db0abc9d3fc51c0fb7f8b04093646404c1d3fafd3fc51c0fb7f8b040936464082bdd3aed3fc51c04fda0a5009364640b22a6794d3fc51c04fda0a500936464017388f79d3fc51c0372273c00936464011058e5fd3fc51c00d75b39a0936464041722145d3fc51c00d75b39a0936464070dfb42ad3fc51c0a2629cbf093646406aacb310d3fc51c04f081d7409364640232e008dd2fc51c0e3f50599093646401dfbfe72d2fc51c0fbdbaf4c09364640ac42b923d2fc51c090c998710936464000b7ddbad1fc51c0a8af422509364640a2ce818acffc51c0ab402d060f364640d13b1570cffc51c0168156050f364640d13b1570cffc51c069dbd5500f36464001a9a855cffc51c069dbd5500f36464037493d55cffc51c0938895760f36464031163c3bcffc51c0938895760f36464049a35de0cdfc51c026c632fd123646407f43f2dfcdfc51c07920b248133646401f69cb14cefc51c07920b24813364640",-71.95048968617886,44.42214116422764)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # stage-5 helpers (explicit local primitives; dimensions at call sites)
    def panel(seg,t,w,h0,h1,mat='accent',off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def shutters(seg,ts,w,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**.5
        for t in ts:
            for d in (-(w/2+0.30),(w/2+0.30)): panel(seg,t+d/L,0.44,h0,h1)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,inset):
        prof=[(v0-0.3,eave),(v0+inset,mid),((v0+v1)/2,ridge),(v1-inset,mid),(v1+0.3,eave)]
        for (va,ha),(vb,hb) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(u0-0.3,va),ha),(s.T(u1+0.3,va),ha),(s.T(u1+0.3,vb),hb),(s.T(u0-0.3,vb),hb))
        for u in (u0,u1):
            for i in range(1,len(prof)-1):
                s.B.g.triangle('wall',P(s.T(u,prof[0][0]+0.3),eave),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        stages=[(eave,0.0),((eave+top)/2,inset*0.38),(top,inset)]
        for (ha,ia),(hb,ib) in zip(stages,stages[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                s.B.roof_quad('roof',(s.T(*A[k]),ha),(s.T(*A[(k+1)%4]),ha),(s.T(*B[(k+1)%4]),hb),(s.T(*B[k]),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-20.0,-8.0,-4.5,11.0,0,7.4)
    s.roof_gable(-20.0,-8.0,-4.5,11.0,7.4,10.6,axis='u')
    s.walls(-8.0,4.0,-4.5,6.0,0,5.2)
    s.roof_gable(-8.0,4.0,-4.5,6.0,5.2,8.0,axis='u')
    s.walls(4.0,22.0,-12.6,-1.0,0,7.0)
    gambrel(4.0,22.0,-12.6,-1.0,7.0,9.7,11.4,2.7)  # 1911 gambrel barn
    s.walls(22.0,40.0,-12.6,-2.0,0,4.6)
    s.roof_gable(22.0,40.0,-12.6,-2.0,4.6,7.4,axis='u')
    # stage-2 identity/openings
    W(((-20.0,-4.5),(-8.0,-4.5)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-8.0,11.0),(-20.0,11.0)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-20.0,11.0),(-20.0,-4.5)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-8.0,-4.5),(-8.0,11.0)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-20.0,-4.5),(-8.0,-4.5)),[0.167, 0.5, 0.833],1.05,4.5,6.9)
    W(((-8.0,11.0),(-20.0,11.0)),[0.167, 0.5, 0.833],1.05,4.5,6.9)
    W(((-20.0,11.0),(-20.0,-4.5)),[0.167, 0.5, 0.833],1.05,4.5,6.9)
    W(((-8.0,-4.5),(-8.0,11.0)),[0.167, 0.5, 0.833],1.05,4.5,6.9)
    W(((-8.0,-4.5),(4.0,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((4.0,6.0),(-8.0,6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-8.0,6.0),(-8.0,-4.5)),[0.25, 0.75],1.05,1.0,2.9)
    W(((4.0,-4.5),(4.0,6.0)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-8.0,-4.5),(4.0,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.0)
    W(((4.0,6.0),(-8.0,6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.0)
    W(((-8.0,6.0),(-8.0,-4.5)),[0.25, 0.75],1.05,3.8,5.0)
    W(((4.0,-4.5),(4.0,6.0)),[0.25, 0.75],1.05,3.8,5.0)
    W(((4.0,-12.6),(22.0,-12.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.6)
    W(((22.0,-1.0),(4.0,-1.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.6)
    W(((4.0,-1.0),(4.0,-12.6)),[0.167, 0.5, 0.833],1.05,1.2,3.6)
    W(((22.0,-12.6),(22.0,-1.0)),[0.167, 0.5, 0.833],1.05,1.2,3.6)
    W(((4.0,-12.6),(22.0,-12.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.8,6.8)
    W(((22.0,-1.0),(4.0,-1.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.8,6.8)
    W(((4.0,-1.0),(4.0,-12.6)),[0.167, 0.5, 0.833],1.05,4.8,6.8)
    W(((22.0,-12.6),(22.0,-1.0)),[0.167, 0.5, 0.833],1.05,4.8,6.8)
    W(((22.0,-12.6),(40.0,-12.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((40.0,-2.0),(22.0,-2.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((22.0,-2.0),(22.0,-12.6)),[0.25, 0.75],1.05,1.0,3.0)
    W(((40.0,-12.6),(40.0,-2.0)),[0.25, 0.75],1.05,1.0,3.0)
    s.win(((-20.0,-4.5),(-8.0,-4.5)),0.5,1.25,0.25,2.85,'door')
    s.box(-8.0,4.0,-6.2,-4.5,2.9,3.2,mat='roof')
    for u in (-7.0,-3.5,0.0,3.2): s.column(u,-6.0,0,2.9,r=0.13)
    s.win(((4.0,-12.6),(22.0,-12.6)),0.5,3.4,0.3,4.4,'door')
    s.box(11.4,14.6,-7.6,-5.4,11.4,13.0,mat='wall'); s.pyramid(13.0,-6.5,1.8,1.3,13.0,14.4)
    # stage-3 materials/refinement
    for u in (-17.0,-11.0): s.chimney(u,3.2,9.6,11.4,w=0.8,mat='roof')  # interior end chimneys (brick tone)
    s.band(-20.0,-8.0,-4.5,11.0,6.95,7.4,mat='trim',off=0.11)
    
    # stage-5 fix: gambrel barn (above), no house dormers, pilasters/entablature/shutters, Doric porch
    for u in (-20.0,-8.0):  # paneled corner pilasters, main house
        for v in (-4.5,11.0): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,6.95,mat='trim')
    s.band(-20.0,-8.0,-4.5,11.0,6.5,6.95,mat='trim',off=0.09)  # complete entablature frieze
    shutters(((-20.0,-4.5),(-8.0,-4.5)),[0.167,0.833],1.05,1.1,3.3)
    shutters(((-20.0,-4.5),(-8.0,-4.5)),[0.167,0.5,0.833],1.05,4.5,6.9)
    shutters(((-20.0,11.0),(-20.0,-4.5)),[0.167,0.5,0.833],1.05,4.5,6.9)
    s.box(-8.2,4.2,-6.5,-4.5,0,0.35,mat='trim')  # six-bay porch deck
    s.box(-8.2,4.2,-6.5,-6.15,2.55,3.2,mat='trim')  # porch entablature
    s.roof_shed_v(-8.2,4.2,-6.5,-4.5,3.2,3.75)
    for u in (-7.6,-5.1,-2.6,-0.1,2.4,3.9): s.column(u,-6.25,0.35,2.9,r=0.14)  # fluted Doric columns, six bays
    s.rail(((-8.2,-6.5),(4.2,-6.5)),0.45,1.25,n=17)
    panel(((4.0,-12.6),(22.0,-12.6)),0.5,3.4,0.3,4.4,mat='roof',off=0.12)  # barn door leaf
    panel(((4.0,-12.6),(22.0,-12.6)),0.5,3.4,2.25,2.45,mat='trim',off=0.14)
    for seg in [((11.4,-7.6),(14.6,-7.6)),((14.6,-5.4),(11.4,-5.4))]:
        for t in (0.3,0.5,0.7): panel(seg,t,0.5,11.7,12.7,mat='accent',off=0.1)  # cupola louvers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'House eave 7.4m/ridge 10.6m, barn ridge 11.4m; Overture height 12.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

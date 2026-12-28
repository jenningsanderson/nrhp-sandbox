import math,sys
sys.path.insert(0,'pipeline/manual')
from _oregon_tranche1_helpers import band,panels,rect,setpts,prism,cone,shed,gable_prism,hip_prism,dormer
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
__all__=['band','panels','rect','setpts','prism','cone','shed','gable_prism','hip_prism','dormer','porch_cols','bay','turret','arch_front','belvedere','monitor','chimney_at','gablet','band2','cap','volume','storefront','spire']
def volume(b,eave,roof='gable',total=None,mat='wall'):
    b.walls(eave,mat=mat)
    if roof=='flat': b.flat_roof(eave)
    elif roof=='hip': b.gable_roof(eave,total or eave+2.5,hip=True)
    elif roof=='gable': b.gable_roof(eave,total or eave+2.5,hip=False)
    elif roof=='mansard':
        b.gable_roof(eave,(total or eave+3),hip=True)
        band(b,eave-0.1,eave+0.5,'roof',0.35)
def storefront(b,edge,count,h=3.4,w=2.2):
    panels(b,edge,count,0.25,h,w=w,doors={count//2})
    band(b,h,h+0.45,'trim',0.12)
def spire(b,x,y,h0,h,r=1.2,mat='wall'):
    prism(b,x,y,r,h0,h,mat=mat,n=8); cone(b,x,y,r*1.25,h,h+3.2,mat='roof',n=8)

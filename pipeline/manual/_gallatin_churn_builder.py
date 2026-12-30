"""footprint_builder on plans already in local metres, for five Gallatin County models."""
from footprint_builder import *
from footprint_builder import B as _B

# key -> (nrhpRef, gers, name, footprint pts local m, overture height m)
PLANS = {
 "82003164": ("82003164","f39e06c4-7b41-4a11-b705-5c771b370461","Maudlow School",
   [[2.88,7.27],[-5.59,5.93],[-2.97,-7.4],[5.67,-5.79]], 4.37),
 "87001828": ("87001828","366a865f-f021-4336-8e02-650994fa75f9","Panton House",
   [[6.93,5.74],[-6.74,5.96],[-6.93,-5.74],[6.74,-5.96]], 4.93),
 "81000346": ("81000346","d9619cbd-7a66-454b-9ff0-b47ddf9f0391","Rea School",
   [[-4.47,-6.74],[4.47,-6.74],[4.47,6.74],[-4.47,6.74]], 5.3),
 "87001838-204": ("87001838","f7702b83-6619-4cbe-a67f-952fb06aed82","Spieth Houses - 204 N. Bozeman",
   [[-4.09,-7.26],[4.21,-7.19],[4.09,7.26],[-4.21,7.19]], 8.2),
 "87001838-209": ("87001838","40136ad0-4089-4cf5-bb0a-b08f0426b95f","Spieth Houses - 209 E. Lamme",
   [[-5.62,-8.19],[5.62,-8.19],[5.62,8.19],[-5.62,8.19]], 7.2),
 "00001566": ("00001566","5c42edec-3647-4b58-8ded-75f5b3261573","Methodist Episcopal Church",
   [[12.16,7.42],[-8.18,7.3],[-8.11,-4.06],[-8.1,-5.39],[12.23,-5.27]], 5.0),
}

class B(_B):
    def footprint_pts(self): return [list(p) for p in PLANS[self.ref][3]]
    def write(self, path):
        key=self.ref; self.ref,gers,name=PLANS[key][:3]
        self.extras={"nrhpRef":self.ref,"overtureBuildingId":gers}; footprints.use(footprints._footprints,name)
        try: return super().write(path)
        finally: self.ref=key

"""Final step of the Oregon scripts: write the model. The evidence and gaps passed in stay in the script as notes."""
from footprint_builder import record, ROOT

def finish(b, eave, total, evidence, gaps, materials=None, held=False,
           held_reason=None, extra_refs=None, mismatch=None, az=35,
           height_note=None):
    gers = record(b.ref)["gers"]
    print(b.ref, gers, b.write(ROOT/"models/oregon/by-gers"/gers/"model.gltf"), "held" if held else "publishable")

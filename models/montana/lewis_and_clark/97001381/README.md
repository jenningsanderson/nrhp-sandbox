---
nrhp_ref: '97001381'
name: Wolf Creek Hotel
state: montana
county: Lewis and Clark
city: Wolf Creek
address: Jct. of Main St. and Bissonmett St.
gers_id: 0b214590-7535-441b-af40-70573b0a6e71
status: finished
publishable: true
held_reason: null
lon: -112.07004731099994
lat: 47.00623923100005
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001381
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.07050374285714
  lat: 47.006442542857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000e6c292bc84045cc0d62027a7d18047402332079c80045cc0954b3ed1d0804740d6c56d3480045cc0cfb3a382d4804740d5fe188483045cc0fe1d9b2ed5804740d42c2ba883045cc0ed4218e4d380474099840b7984045cc0946de00ed4804740e6c292bc84045cc0d62027a7d1804740
  bbox:
  - -112.0706016
  - 47.0063726
  - -112.070325
  - 47.0065058
  index_anchor_offset_m: 41.3
---

# 97001381 Wolf Creek Hotel — tranche E rebuild
Status: finished/publishable in index; candidate rebuilt, index/models-by-gers untouched.
Evidence: old docstring + index/judge (2.5-storey rectangular high hipped roof, wide clapboards, shallow hipped front porch turned posts/concrete floor, two doorways centre+east, upper heads tie cornice, two hipped front dormers, cupola lost, east T-111 shed porch; attached log house west front-gable, full porch square posts, drop siding over logs — judge: brown + horizontal courses, distinct east shed). Queue east neighbour rejected; main 0b214590 227m2, log house 38a5c899 west.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001381.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001381.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/97001381
Anchor: local (0,0)=main-block footprint area centroid, GERS 0b214590-7535-441b-af40-70573b0a6e71; approx -112.070457,47.006439 bbox centre. Log house placed west by relative footprint position, offset approximate. NRHP point -112.070047,47.006239 locator only.
Stages/improvements: 1 main hip-roof block, front porch, brown log house, east shed -> 2 two doors, 5 upper bays, porch posts, dormers, log-house openings -> 3 cornice, drop-siding courses, chimneys, steps.
Gaps: ice house/shed outbuildings not modelled; rear bay rhythm inferred; log-house depth/offset from ML footprint approx; hip roof over bbox of irregular footprint.

## Judge reviews

# JUDGE 97001381 Wolf Creek Hotel — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 4, mean 3.8
- Largest discrepancy: East wall blank and porch fascia/upper-bay heads weak; front openings partly hidden under deep porch roof in render; log-house offset approximate, outbuildings unmodelled.
- Judge fix: Stage 4: east ground-floor windows, porch fascia, upper-bay head trim strip. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 4, features 4, materials 3.5, footprintFit 4, mean 3.9
- Verdict: PASS
- Reason: FootprintFit=4.0, no category <3, mean 3.9.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.

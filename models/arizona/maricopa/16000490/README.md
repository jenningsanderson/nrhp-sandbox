---
nrhp_ref: '16000490'
name: Welnick Arcade Market and Liefgreen Seed Company Building
state: arizona
county: maricopa
city: Phoenix
address: 341-345 W. Van Buren St.
gers_id: 7ac75e7a-7bfd-41ce-b395-430a0715f101
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07827255
lat: 33.44977885
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000490
sculpt: sculpt.py
anchor:
  lon: -112.07827255
  lat: 33.44977885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000ffae74e302055cc09722540493b940407d55d39a0b055cc0dee8bef792b9404000d8ca950b055cc0fb96941689b940408fda69100b055cc090566b1789b94040c57afe0f0b055cc067672cf587b940401fe0a4c409055cc091e6d9f687b940401fe0a4c409055cc0c1e03f8287b940407792be5aff045cc0791ad58e87b940407792be5aff045cc0d998d71187b94040678cc525fd045cc097d75b1487b94040fc4b9c26fd045cc0a2934a1d89b940406d0a1ae9fb045cc0cc12f81e89b940409da5bff2fb045cc0ae39515c9fb9404090af4edffc045cc01a7a7a5b9fb940405b0fbadffc045cc09c6c0377a0b9404049e647b2fd045cc007ad2c76a0b9404049e647b2fd045cc0b43808dfa0b94040b21a01cb00055cc0cb7ad6daa0b94040700b96ea02055cc0787c7bd7a0b940405eceb6e402055cc0ba7c355195b94040ffae74e302055cc09722540493b94040
  bbox:
  - -112.0788333
  - 33.4494345
  - -112.0778754
  - 33.4502219
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000490 — Welnick Arcade Market and Liefgreen Seed Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1927 Welnick Arcade + Liefgreen Seed, contiguous one-story each approx 50x140ft, Spanish Colonial Revival cast-stone cornice/piers/lintel string, Welnick 3 bays Van Buren + 7 bays 4th Ave, Liefgreen 2 bays + Mission tile parapet, hipped roofs hidden by parapets, awnings (Section 7 via GetAsset; pdfhost 500). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `7ac75e7a-7bfd-41ce-b395-430a0715f101` v1, score 25.0, dist 15.0 m,
area 5205 m2, name None. nearest 15m score25 MERGED 5205m2 downtown footprint; assumptive.
Anchor = footprint ring vertex-mean (-112.07827255, 33.44977885), never NRHP point [-112.07794519299995, 33.44929901800003].
Held/identity: identity_held merged shrink documented combined 30.5x42.7m modelled at west end of merged south strip; front north inferred.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stucco, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 5.6 m / total 6.4 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): west 4th Ave front 5->7 documented bays with cast-stone piers between; segmented Mission-tile (terracotta roof material) parapet cap on Liefgreen north front, pale inset flat roofs retained in trim; awnings pulled inside footprint. Merged-footprint placement cap remains; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 16000490 (Maricopa, tranche az8-4)

Scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: merged downtown footprint (5205m2) shrink/placement at the west end of the south strip is assumptive; west front has 5 bays modelled vs 7 documented on 4th Ave and Mission-tile parapet is absent
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Evidence is Section 7 via NPS GetAsset substitute after pdfhost 500 (labelled). Two contiguous one-story Spanish Colonial Revival blocks with cast-stone bands/cornice, regular storefront strip-panel bays (Welnick 3 north + Liefgreen 2 north), awning slabs north/west and pale flat roofs inset behind parapets read well; stucco TEXTURE and cream palette documented, dark glass accent only. South elevation sparse (one door each), east party wall blank, hipped roofs hidden by parapets are represented only by pale flat inset slabs, front orientation inferred.

Regression/detail check: Regression/detail: bay rhythm regular, awnings attached not detached, no invented signage. Merged cap applied. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/4/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged downtown footprint (5205m2) placement at west end of south strip remains assumptive; terracotta roof material now dominates the flat roof planes in render instead of pale inset roofs behind parapets, Mission-tile cap only on Liefgreen north front
footprintProblem: merged

Critique: Stage-5 front/opposite renders verify west 4th Ave front now 7 documented bays with cast-stone piers between (regular storefront strip panels, rectangular in code), segmented Mission-tile terracotta parapet cap on Liefgreen north front, awnings pulled inside footprint (bbox 30.6x39.7m, down from stage-3 31.6x40.8m), two contiguous one-story Spanish Colonial Revival blocks with bands/cornice. Stucco TEXTURE/cream palette judged from README/sculpt.py (renderer ignores TEXTURE); south/east elevations sparse. Evidence is GetAsset substitute Section 7 labelled in cache/README.
Regression/detail check: vs stage-3 bay count/parapet fixed with regular rhythm and no invented signage, but roof-plane colour regression noted above; candidate==stage-5 hash verified. Merged cap honest, footprint below pass bar.

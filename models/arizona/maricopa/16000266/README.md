---
nrhp_ref: '16000266'
name: Falcon Field World War II Aviation Hangers
state: arizona
county: maricopa
city: Mesa
address: 4800 E. Falcon Dr.
gers_id: dc3c5f0e-1775-4ca0-a359-3e32c11ac9db
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7312092
lat: 33.45493699
eave_height_m: 5.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000266
sculpt: sculpt.py
anchor:
  lon: -111.7312092
  lat: 33.45493699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000c04f66cdd9ee5bc0eb7afda435ba40402b908fccd9ee5bc0c2d375f233ba40406a4a5755d4ee5bc0fd8f02fa33ba404034aac255d4ee5bc0986835c934ba4040acc95356d3ee5bc0c1e7e2ca34ba4040acc95356d3ee5bc0ef456a9038ba4040ffc7ae59d3ee5bc00b81b79b3bba40407b67b455c9ee5bc0ed39faa93bba4040da86f656c9ee5bc004d2b47a3dba404053399270c6ee5bc0ec8fe67e3dba4040959ee925c6ee5bc01094dbf63dba404078465b95c4ee5bc00520a45d3bba4040d7659d96c4ee5bc04272d7b738ba4040b5f74e71c1ee5bc01ff818ac38ba4040567f8461c0ee5bc0971a46e636ba4040df1d7464c0ee5bc07be871ce3eba404086ec1747c0ee5bc07be871ce3eba4040e50b5a48c0ee5bc0bb6f6bc141ba4040f00c6487c2ee5bc0fc30e7be41ba4040ae4be889c2ee5bc07668fdd247ba4040040f1d4cd4ee5bc0c33357bc47ba4040bd31a946d4ee5bc01186a6913bba40402bd5aa02daee5bc0d6c9198a3bba40406d962600daee5bc0eb7afda435ba4040c04f66cdd9ee5bc0eb7afda435ba4040
  bbox:
  - -111.7320563
  - 33.4547103
  - -111.7304857
  - 33.4553169
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 16000266 — Falcon Field World War II Aviation Hangers

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1941 West+East WWII hangars, each approx 200x100ft timber barrel-roof, 5V-crimp tin gable ends, multileaved doors both ends (west hangar west end), clerestory fiberglass ribbon above 10ft sheathing, Falcon emblem on gables (Section 7 via GetAsset substitute; pdfhost 500). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `dc3c5f0e-1775-4ca0-a359-3e32c11ac9db` v1, score 112.5, dist 0.0 m,
area 5436 m2, name None. score112.5 point-in-footprint polygon-overlap; MERGED footprint 5436m2 incl aux buildings.
Anchor = footprint ring vertex-mean (-111.73120920, 33.45493699), never NRHP point [-111.73054899999995, 33.455120000000086].
Held/identity: identity_held merged shrink: documented 61x30.5m each modelled 46x30m within merged footprint north strip; emblem not modelled as accent.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE metal, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 5.2 m / total 9.5 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): hangars lengthened 46->49 m x 30.5 m within merged footprint north strip (documented ~61x30.5 m each cannot fit side-by-side inside merged footprint; merged cap remains), continuous mullioned clerestory ribbon above sheathing, abstract Falcon emblem panel (swept-wing triangles + body, no invented lettering) and 5V-crimp ribs on outer gables, larger end doors. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 16000266 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: merged footprint shrink: documented hangars are about 61x30.5m each but modelled 46x30m in the north strip of a 5436m2 merged footprint; Falcon emblem is a blank trim slab
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Evidence is Section 7 via NPS GetAsset substitute after pdfhost 500 (labelled in README/cache), not the pdfhost Text. Two barrel-roof hangars with clerestory ribbon panels north/south and large multileaved end doors (16m strip-panel doors, sub-panelized) capture the type; metal TEXTURE and pale grey wall/roof palette are right, accent dark glass/door panels only. Length shrink and merged aux buildings cap footprint fit; clerestory reads as segmented dark windows rather than a continuous fiberglass ribbon above 10ft sheathing, gable-end 5V-crimp/emblem detail absent, inner end doors face a 2m gap.

Regression/detail check: Regression/detail: door/clerestory rhythm regular, barrel roofs seated on walls, no invented signage (emblem correctly not faked as accent-black). candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged footprint shrink remains -- hangars lengthened only 46->49m x 30.5m vs documented approx 61x30.5m (200x100ft) each, in north strip of 5436m2 merged footprint; emblem panel reads small/faint on outer gables
footprintProblem: merged

Critique: Stage-5 front/opposite renders verify two barrel-roof hangars (bbox 100.5x30.9m, h9.5m), continuous mullioned clerestory ribbon above sheathing on both long sides, larger multileaved end doors (sub-panelized strip panels, rectangular in code), abstract Falcon emblem panel with swept-wing triangles/body and no invented lettering plus 5V-crimp ribs on outer gables in sculpt.py. Metal TEXTURE/pale grey palette judged from README/sculpt.py (renderer ignores TEXTURE). Evidence is GetAsset substitute Section 7 labelled in cache/README after pdfhost failure.
Regression/detail check: vs stage-3 length/clerestory/emblem improved, door/clerestory rhythm regular, no invented signage; candidate==stage-5 hash verified. Merged cap honest, footprint below pass bar.

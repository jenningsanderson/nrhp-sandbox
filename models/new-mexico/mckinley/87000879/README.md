---
nrhp_ref: '87000879'
name: McKinley County Courthouse
state: new-mexico
county: mckinley
city: Gallup
address: 205--209 W. Hill St.
gers_id: 4be5cb08-0bdf-4db7-a8b3-3b9c2ac95eed
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.74252374
lat: 35.52455259
eave_height_m: 13.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000879
sculpt: sculpt.py
anchor:
  lon: -108.74252374
  lat: 35.52455259
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0106000000020000000103000000010000001800000006eb49aa802f5bc0607fc81121c34140dc268172802f5bc037be9b1320c3414022e17b7f832f5bc0e569543b1ec341406e2d3828862f5bc0fc242d4b2ac341401469d1f1872f5bc05b41d3122bc341407f1c284b882f5bc0e34cb8fc2cc341401f7013a4882f5bc0d784590d2ec341400d028640892f5bc06bce667a2ec34140b312a91f8a2f5bc06ba054562ec34140305f03c78a2f5bc07868b3452dc34140ef6f75a58a2f5bc025146c6d2bc3414006c6b0798b2f5bc05b41d3122bc341402acd412b8b2f5bc03e1af3df28c3414006c6b0798b2f5bc0df59716028c341407f1c284b882f5bc0754a51781ac341405c9434da852f5bc033839d071cc3414098c68a75852f5bc0e12e562f1ac34140b72d2526832f5bc033558be31bc341406a375552822f5bc0b83f170d19c34140c005d9b27c2f5bc0f103a1061dc341400dfca8867d2f5bc060adda3521c34140e36256397e2f5bc096ac2fb720c34140ddd0949d7e2f5bc0896e073422c3414006eb49aa802f5bc0607fc81121c3414001030000000100000005000000eb3713d3852f5bc04cc3f01131c341404b749659842f5bc01a868f8829c341402b8881ae7d2f5bc0904e5df92cc34140cb4bfe277f2f5bc0c18bbe8234c34140eb3713d3852f5bc04cc3f01131c34140
  bbox:
  - -108.7428879
  - 35.524202
  - -108.741986
  - 35.5248559
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000879 — McKinley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1939 Pueblo Revival brown stucco, flat parapeted roofs, central 3.5-story section, asymmetrical lower wings (east 1-story, west 2-story), one-story entry porch on four piers with incised motifs, viga ends, bell tower NE parapet corner with rounded openings, inset metal windows. Photo in 87002216 file (north facade) viewed; own Photos file shows Palace Hotel (MPS mix-up).
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `4be5cb08-0bdf-4db7-a8b3-3b9c2ac95eed` v3, score 115.0, dist 0.0 m,
area 3544.5 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'McKinley County Courthouse'.
score 115.0 point-in-footprint + exact name; footprint is merged courthouse-square complex (3544m2, multipolygon), model is courthouse massing within it.
Anchor = footprint ring vertex-mean (-108.74252374, 35.52455259), never the NRHP point
(-108.74224545599998, 35.52481769700006).
Footprint problem: merged complex footprint; wing extents approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×22 m main block on footprint axes
   (u at 20°, front at +v, centre offset 8,0), roof flat, plus documented wings/towers where present.
2. Openings/features: 7 front bays, 5 side bays, 3 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 13.0 m / total 14.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: correct swapped photo used: dark brown stucco, bell tower moved to U0 end with rounded openings, thick porch piers with motif panels+vigas, stepped parapets, fewer/larger windows, rear row removed. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
dark-brown stucco now actually rendered: wall baseColorFactor [0.34,0.23,0.15] + light stucco texture (was default pale beige, texture ignored by renderer), wider inset windows; merged-complex wings demoted/unchanged in extent. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.

---
nrhp_ref: '83002991'
name: First National Bank of Glendale Building
state: arizona
county: maricopa
city: Glendale
address: 6838 N. 58th Dr.
gers_id: f1db342e-db39-4643-9628-dcd91a3f1606
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.18525585
lat: 33.53829555
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002991
sculpt: sculpt.py
anchor:
  lon: -112.18525585
  lat: 33.53829555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062a98999d80b5cc019709692e5c44040e52b8194d80b5cc00c74ed0be8c44040e2e82adddd0b5cc0fa64202ae8c440405f6633e2dd0b5cc00861c9b0e5c4404062a98999d80b5cc019709692e5c44040
  bbox:
  - -112.1854177
  - 33.538256
  - -112.185094
  - 33.5383351
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002991 — First National Bank of Glendale Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story brick/frame/terra-cotta bank 65ft x 26ft4in, flat roof parapets, east Neoclassical terra-cotta front 3 bays/4 pilasters/frieze/entry hood/cornice, marble step, skylight, 2 brick chimneys. Photos viewed (front). NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `f1db342e-db39-4643-9628-dcd91a3f1606` v1, score 30.9, dist 9.1 m,
area 249.8 m², sources OpenStreetMap, USGS Lidar. score30.9 dist9.1 nearest <=25m, road frontage convergence, assumptive identity_held; footprint length merged, documented 19.8m depth modelled.
Anchor = footprint ring vertex-mean (-112.18525585, 33.53829555), never the NRHP
point (-112.18499573799994, 33.53833674300006). Held/identity flags: identity_held assumptive nearest; merged length flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stone`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 5.6 m / total 6.4 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): terra-cotta front panel only, brick south / frame north side walls, skylight and chimneys seated. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 83002991 First National Bank of Glendale Building

Scores: 3.5/3.5/3.5/3.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: stone TEXTURE/pale palette applied to all walls vs brick/frame sides with terra-cotta east front only
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey bank 65ft x 26ft4in, flat parapet roof, east Neoclassical terra-cotta front 3 bays/4 pilasters/frieze/entry hood/cornice, marble step, skylight, 2 chimneys. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: long narrow documented block, parapet and skylight/chimneys present.
- Openings: east door/windows/transom and regular side panels; side windows invented rhythm, front glazing simplified.
- Features: 4 pilasters, hood, step, cornice band present and legible front render.
- Materials: pale stone front plausible, but TEXTURE stone everywhere loses brick/frame side walls; flat roof grey.
- Footprint: assumptive nearest 30.9, merged length shrunk to documented depth, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest identity with merged footprint length; side windows invented rhythm
footprintProblem: merged

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Terra-cotta front panel/pilasters only on east front, brick south / frame (trim) north side walls coded, skylight and chimneys seated, side windows sparser. Neoclassical front, frieze/hood/cornice and marble step present; material contrast weak in render (texture ignored, palette from sculpt.py).

Regression/detail check: No regression vs stage 3: bbox unchanged, material zoning is documented; assumptive/merged cap holds footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.

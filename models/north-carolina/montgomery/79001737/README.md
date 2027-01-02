---
nrhp_ref: '79001737'
name: Montgomery County Courthouse
state: north-carolina
county: montgomery
city: Troy
address: E. Main St. between S. Main and S. Pearl Sts.
gers_id: 40a06d5f-fe8b-4d6f-9b59-de9b4b39ffeb
overture_version: 2
status: finished
held_reason: null
lon: -79.89323229166666
lat: 35.358171675
eave_height_m: 11.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001737
sculpt: sculpt.py
anchor:
  lon: -79.89323229166666
  lat: 35.358171675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003765b84b2cf953c0dd1a22b8dbad414030fe6c9a2df953c04e8e4cd1dbad41408f4bc1bf2df953c0f1df72abd6ad41407e703e752cf953c0152c1f93d6ad41402584fd8d2cf953c0b2a03028d3ad4140627da8d928f953c0b2440ce0d2ad414092ea3bbf28f953c04bb5aa80d6ad4140b03495ea27f953c03f7dba70d6ad4140b00683c627f953c00d439a67dbad414003d1933229f953c03cf54883dbad4140afd2382f29f953c0e37b35f6dbad4140e3665d482cf953c0bf5d9b32dcad41403765b84b2cf953c0dd1a22b8dbad4140
  bbox:
  - -79.8934173
  - 35.3579979
  - -79.8930527
  - 35.3582824
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: acf7dc7d-ab04-419a-8bf0-6a58a346a142 ncC
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: 74979849-9390-4a43-953b-70648e84b267 F1
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001737 — Montgomery County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round awaiting re-judge).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute web/NARA-indexed summaries + NC Architects + courthouse history read, no nomination photos viewed. 1921 Benton & Benton three-story rectangular tan/buff brick Classical Revival courthouse, faces north to E.Main, pedimented tetrastyle Doric portico full height with clock in tympanum, recessed entrance with small pediment, cast stone trim, flat roof line, courtroom second story. Footprint T-shape includes south rear projection modelled as lower rear block (inference).

## Match decision

Chosen GERS `40a06d5f-fe8b-4d6f-9b59-de9b4b39ffeb` v2, score 61.7, dist 3.3 m,
area 827.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 61.7 dist 3.3m area 827.7m2 named exactly 'Montgomery County Courthouse' name-sim 1.00, margin 44.4 over next; identity strong. Overture floors=3 height 10.60m corroborates.
Anchor = footprint ring vertex-mean (-79.89323229166666, 35.358171675), never the NRHP point
(-79.89307787899997, 35.35806487900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.5×18.0 m block on footprint axes (u at -2.6°), roof massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, chimneys/porch/portico/steps as documented or flagged inference; ornament simplified.
5. Fix round (stage-5, judge largest discrepancy): degenerate flat prism + vertical spine + floating clock disc replaced by a solid triangular pediment prism the depth of the entablature (tympanum flush with its front face, apex 13.4 m) with the clock disc set in the tympanum. Columns/entablature/steps/bands/massing/openings retained unchanged from stage-3.

Eave 11.4m pediment total 13.4m inferred 3 stories + portico pediment; Overture height 10.60m close to eave, portico exceeds it. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 79001737 Montgomery County Courthouse

Scores: 3/3/2/4/4 = 3.2
Verdict: HELD
Largest discrepancy: portico pediment is not a pediment: degenerate flat prism plus a vertical spine with a floating clock disc, instead of a triangular pediment with clock in tympanum
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: 3-storey main block plus lower T-plan rear projection matches footprint area/shape well and Overture height/floors corroborate; shallow hip cap vs documented flat roof line is a minor read. Openings: regular 3-level sash on sides/rear, but 9-bay north rhythm is invented from summaries and centre three bays are omitted behind portico (only door shown), so recessed entrance/courtroom fenestration unverified. Features: tetrastyle Doric columns, entablature, steps present, but pediment geometry is broken (see largest discrepancy) - the building's signature silhouette fails; no Doric capitals/small entrance pediment. Materials: tan/buff brick with cast-stone trim correct. Footprint/identity: exact-name match score 61.7, 3.3m, margin 44.4 - identity strong, T footprint followed in two rectangular volumes.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
Substitute summaries/NC Architects only; NPS placeholders, no nomination photos viewed - text-only judging, bay count unverified. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (substitute summaries/NC Architects; NPS PDFs placeholders, no photos, bay count unverified). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3.5/4/4 = 3.50
Verdict: PASS
Largest discrepancy: Nine-bay north rhythm is invented from summaries with centre three bays omitted behind the portico (only the door shown), shallow hip cap reads against the documented flat roof line, and Doric capitals/small entrance pediment are absent.
footprintProblem: none

Critique: Stage-3 largest discrepancy is fixed: degenerate flat prism, vertical spine and floating clock disc replaced by a solid triangular pediment prism the depth of the entablature, tympanum flush with its front face, apex 13.4 m, clock disc set in the tympanum, over the tetrastyle Doric columns/entablature/steps. Three-storey tan/buff brick block with cast-stone trim, lower T-plan rear projection and exact-name footprint identity (score 61.7, 3.3 m, margin 44.4) retained.
Regression vs stage-3: no regression — columns/entablature/steps/bands/massing/openings unchanged, floating clock gone; window bays regular with no irregular overlap (renderer triangulation not counted).

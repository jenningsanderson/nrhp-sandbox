# JUDGE 02001686 Regan, Thomas P., Cabin — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3, footprintFit 1, mean 2.9
- Largest discrepancy: L-plan log cabin form credible (battered stone chimney, deck, shutters, rafter tails) but no cached Overture footprint within 350 m (queue candidate 2.66 km away); east entry plain.
- Judge fix: Stage 4 form-only: east shutters, stone chimney cap, east eave trim. Rendered iteration-4-judge.png. Siting unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3, footprintFit 1, mean 3.0
- Verdict: HELD
- Reason: FootprintFit=1.0 <3. Held evidence-form, not sited; needs field/latest-Overture rematch.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.

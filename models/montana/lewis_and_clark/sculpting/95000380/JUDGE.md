# JUDGE 95000380 Power, C. B., Bungalow — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 4, materials 3, footprintFit 1.5, mean 3.0
- Largest discrepancy: Main-bungalow form strong (clipped gable, dormers, stone chimneys, pergola/balcony) but 5-building complex with neither cached footprint identifiable as main house; south sun porch read as solid dark block; other 4 buildings unmodelled.
- Judge fix: Stage 4 form-only: sun-porch glazing mullions/sill/head trim. Rendered iteration-4-judge.png. Complex/siting unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 1.5, mean 3.1
- Verdict: HELD
- Reason: FootprintFit=1.5 <3. Held evidence-form (main house only); needs footprint identification within complex.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.

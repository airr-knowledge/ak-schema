-- Post load

-- composite tables
INSERT INTO "AlphaBetaTCRComplexComposite"
(akc_id, species, antigen, epitope, mhc,
tra_akc_id, tra_sequence, tra_sequence_aa, tra_v_call, tra_v_gene, tra_v_subgroup, tra_j_call, tra_j_gene, tra_j_subgroup, tra_c_call, tra_junction_aa, tra_cdr1_aa, tra_cdr2_aa,
trb_akc_id, trb_sequence, trb_sequence_aa, trb_v_call, trb_v_gene, trb_v_subgroup, trb_j_call, trb_j_gene, trb_j_subgroup, trb_d_call, trb_c_call, trb_junction_aa, trb_cdr1_aa, trb_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope, c.mhc,
tra.akc_id as tra_akc_id, tra.sequence as tra_sequence, tra.sequence_aa as tra_sequence_aa,
tra.v_call as tra_v_call, tra.v_gene as tra_v_gene, tra.v_subgroup as tra_v_subgroup,
tra.j_call as tra_j_call, tra.j_gene as tra_j_gene, tra.j_subgroup as tra_j_subgroup,
tra.c_call as tra_c_call, tra.junction_aa as tra_junction_aa, tra.cdr1_aa as tra_cdr1_aa, tra.cdr2_aa as tra_cdr2_aa,
trb.akc_id as trb_akc_id, trb.sequence as trb_sequence, trb.sequence_aa as trb_sequence_aa,
trb.v_call as trb_v_call, trb.v_gene as trb_v_gene, trb.v_subgroup as trb_v_subgroup,
trb.j_call as trb_j_call, trb.j_gene as trb_j_gene, trb.j_subgroup as trb_j_subgroup,
trb.d_call as trb_d_call, trb.c_call as trb_c_call, trb.junction_aa as trb_junction_aa, trb.cdr1_aa as trb_cdr1_aa, trb.cdr2_aa as trb_cdr2_aa
FROM "AlphaBetaTCRpMHCComplex" c
JOIN "AlphaBetaTCR" t ON t.akc_id = c.ab_tcr
LEFT OUTER JOIN "CanonicalAlphaChain" tra ON tra.akc_id = t.tra_chain
LEFT OUTER JOIN "CanonicalBetaChain" trb ON trb.akc_id = t.trb_chain
ON CONFLICT DO NOTHING;

INSERT INTO "PairedAlphaBetaTCRComplexComposite"
(akc_id, species, antigen, epitope, mhc,
tra_akc_id, tra_sequence, tra_sequence_aa, tra_v_call, tra_v_gene, tra_v_subgroup, tra_j_call, tra_j_gene, tra_j_subgroup, tra_c_call, tra_junction_aa, tra_cdr1_aa, tra_cdr2_aa,
trb_akc_id, trb_sequence, trb_sequence_aa, trb_v_call, trb_v_gene, trb_v_subgroup, trb_j_call, trb_j_gene, trb_j_subgroup, trb_d_call, trb_c_call, trb_junction_aa, trb_cdr1_aa, trb_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope, c.mhc,
tra.akc_id as tra_akc_id, tra.sequence as tra_sequence, tra.sequence_aa as tra_sequence_aa,
tra.v_call as tra_v_call, tra.v_gene as tra_v_gene, tra.v_subgroup as tra_v_subgroup,
tra.j_call as tra_j_call, tra.j_gene as tra_j_gene, tra.j_subgroup as tra_j_subgroup,
tra.c_call as tra_c_call, tra.junction_aa as tra_junction_aa, tra.cdr1_aa as tra_cdr1_aa, tra.cdr2_aa as tra_cdr2_aa,
trb.akc_id as trb_akc_id, trb.sequence as trb_sequence, trb.sequence_aa as trb_sequence_aa,
trb.v_call as trb_v_call, trb.v_gene as trb_v_gene, trb.v_subgroup as trb_v_subgroup,
trb.j_call as trb_j_call, trb.j_gene as trb_j_gene, trb.j_subgroup as trb_j_subgroup,
trb.d_call as trb_d_call, trb.c_call as trb_c_call, trb.junction_aa as trb_junction_aa, trb.cdr1_aa as trb_cdr1_aa, trb.cdr2_aa as trb_cdr2_aa
FROM "AlphaBetaTCRpMHCComplex" c
JOIN "AlphaBetaTCR" t ON t.akc_id = c.ab_tcr
LEFT OUTER JOIN "CanonicalAlphaChain" tra ON tra.akc_id = t.tra_chain
LEFT OUTER JOIN "CanonicalBetaChain" trb ON trb.akc_id = t.trb_chain
WHERE t.tra_chain is not NULL and t.trb_chain is not NULL
ON CONFLICT DO NOTHING;

INSERT INTO "GammaDeltaTCRComplexComposite"
(akc_id, species, antigen, epitope, mhc,
trg_akc_id, trg_sequence, trg_sequence_aa, trg_v_call, trg_v_gene, trg_v_subgroup, trg_j_call, trg_j_gene, trg_j_subgroup, trg_c_call, trg_junction_aa, trg_cdr1_aa, trg_cdr2_aa,
trd_akc_id, trd_sequence, trd_sequence_aa, trd_v_call, trd_v_gene, trd_v_subgroup, trd_j_call, trd_j_gene, trd_j_subgroup, trd_d_call, trd_c_call, trd_junction_aa, trd_cdr1_aa, trd_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope, c.mhc,
trg.akc_id as trg_akc_id, trg.sequence as trg_sequence, trg.sequence_aa as trg_sequence_aa,
trg.v_call as trg_v_call, trg.v_gene as trg_v_gene, trg.v_subgroup as trg_v_subgroup,
trg.j_call as trg_j_call, trg.j_gene as trg_j_gene, trg.j_subgroup as trg_j_subgroup,
trg.c_call as trg_c_call, trg.junction_aa as trg_junction_aa, trg.cdr1_aa as trg_cdr1_aa, trg.cdr2_aa as trg_cdr2_aa,
trd.akc_id as trd_akc_id, trd.sequence as trd_sequence, trd.sequence_aa as trd_sequence_aa,
trd.v_call as trd_v_call, trd.v_gene as trd_v_gene, trd.v_subgroup as trd_v_subgroup,
trd.j_call as trd_j_call, trd.j_gene as trd_j_gene, trd.j_subgroup as trd_j_subgroup,
trd.d_call as trd_d_call, trd.c_call as trd_c_call, trd.junction_aa as trd_junction_aa, trd.cdr1_aa as trd_cdr1_aa, trd.cdr2_aa as trd_cdr2_aa
FROM "GammaDeltaTCRpMHCComplex" c
JOIN "GammaDeltaTCR" t ON t.akc_id = c.gd_tcr
LEFT OUTER JOIN "CanonicalGammaChain" trg ON trg.akc_id = t.trg_chain
LEFT OUTER JOIN "CanonicalDeltaChain" trd ON trd.akc_id = t.trd_chain
ON CONFLICT DO NOTHING;

INSERT INTO "PairedGammaDeltaTCRComplexComposite"
(akc_id, species, antigen, epitope, mhc,
trg_akc_id, trg_sequence, trg_sequence_aa, trg_v_call, trg_v_gene, trg_v_subgroup, trg_j_call, trg_j_gene, trg_j_subgroup, trg_c_call, trg_junction_aa, trg_cdr1_aa, trg_cdr2_aa,
trd_akc_id, trd_sequence, trd_sequence_aa, trd_v_call, trd_v_gene, trd_v_subgroup, trd_j_call, trd_j_gene, trd_j_subgroup, trd_d_call, trd_c_call, trd_junction_aa, trd_cdr1_aa, trd_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope, c.mhc,
trg.akc_id as trg_akc_id, trg.sequence as trg_sequence, trg.sequence_aa as trg_sequence_aa,
trg.v_call as trg_v_call, trg.v_gene as trg_v_gene, trg.v_subgroup as trg_v_subgroup,
trg.j_call as trg_j_call, trg.j_gene as trg_j_gene, trg.j_subgroup as trg_j_subgroup,
trg.c_call as trg_c_call, trg.junction_aa as trg_junction_aa, trg.cdr1_aa as trg_cdr1_aa, trg.cdr2_aa as trg_cdr2_aa,
trd.akc_id as trd_akc_id, trd.sequence as trd_sequence, trd.sequence_aa as trd_sequence_aa,
trd.v_call as trd_v_call, trd.v_gene as trd_v_gene, trd.v_subgroup as trd_v_subgroup,
trd.j_call as trd_j_call, trd.j_gene as trd_j_gene, trd.j_subgroup as trd_j_subgroup,
trd.d_call as trd_d_call, trd.c_call as trd_c_call, trd.junction_aa as trd_junction_aa, trd.cdr1_aa as trd_cdr1_aa, trd.cdr2_aa as trd_cdr2_aa
FROM "GammaDeltaTCRpMHCComplex" c
JOIN "GammaDeltaTCR" t ON t.akc_id = c.gd_tcr
LEFT OUTER JOIN "CanonicalGammaChain" trg ON trg.akc_id = t.trg_chain
LEFT OUTER JOIN "CanonicalDeltaChain" trd ON trd.akc_id = t.trd_chain
WHERE t.trg_chain is not NULL and t.trd_chain is not NULL
ON CONFLICT DO NOTHING;

INSERT INTO "HeavyKappaBCRComplexComposite"
(akc_id, species, antigen, epitope,
igk_akc_id, igk_sequence, igk_sequence_aa, igk_v_call, igk_v_gene, igk_v_subgroup, igk_j_call, igk_j_gene, igk_j_subgroup, igk_c_call, igk_junction_aa, igk_cdr1_aa, igk_cdr2_aa,
igh_akc_id, igh_sequence, igh_sequence_aa, igh_v_call, igh_v_gene, igh_v_subgroup, igh_j_call, igh_j_gene, igh_j_subgroup, igh_d_call, igh_c_call, igh_junction_aa, igh_cdr1_aa, igh_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope,
igk.akc_id as igk_akc_id, igk.sequence as igk_sequence, igk.sequence_aa as igk_sequence_aa,
igk.v_call as igk_v_call, igk.v_gene as igk_v_gene, igk.v_subgroup as igk_v_subgroup,
igk.j_call as igk_j_call, igk.j_gene as igk_j_gene, igk.j_subgroup as igk_j_subgroup,
igk.c_call as igk_c_call, igk.junction_aa as igk_junction_aa, igk.cdr1_aa as igk_cdr1_aa, igk.cdr2_aa as igk_cdr2_aa,
igh.akc_id as igh_akc_id, igh.sequence as igh_sequence, igh.sequence_aa as igh_sequence_aa,
igh.v_call as igh_v_call, igh.v_gene as igh_v_gene, igh.v_subgroup as igh_v_subgroup,
igh.j_call as igh_j_call, igh.j_gene as igh_j_gene, igh.j_subgroup as igh_j_subgroup,
igh.d_call as igh_d_call, igh.c_call as igh_c_call, igh.junction_aa as igh_junction_aa, igh.cdr1_aa as igh_cdr1_aa, igh.cdr2_aa as igh_cdr2_aa
FROM "HeavyKappaBCRAntigenComplex" c
JOIN "HeavyKappaBCR" t ON t.akc_id = c.hk_bcr
LEFT OUTER JOIN "CanonicalKappaChain" igk ON igk.akc_id = t.igk_chain
LEFT OUTER JOIN "CanonicalHeavyChain" igh ON igh.akc_id = t.igh_chain
ON CONFLICT DO NOTHING;

INSERT INTO "PairedHeavyKappaBCRComplexComposite"
(akc_id, species, antigen, epitope,
igk_akc_id, igk_sequence, igk_sequence_aa, igk_v_call, igk_v_gene, igk_v_subgroup, igk_j_call, igk_j_gene, igk_j_subgroup, igk_c_call, igk_junction_aa, igk_cdr1_aa, igk_cdr2_aa,
igh_akc_id, igh_sequence, igh_sequence_aa, igh_v_call, igh_v_gene, igh_v_subgroup, igh_j_call, igh_j_gene, igh_j_subgroup, igh_d_call, igh_c_call, igh_junction_aa, igh_cdr1_aa, igh_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope,
igk.akc_id as igk_akc_id, igk.sequence as igk_sequence, igk.sequence_aa as igk_sequence_aa,
igk.v_call as igk_v_call, igk.v_gene as igk_v_gene, igk.v_subgroup as igk_v_subgroup,
igk.j_call as igk_j_call, igk.j_gene as igk_j_gene, igk.j_subgroup as igk_j_subgroup,
igk.c_call as igk_c_call, igk.junction_aa as igk_junction_aa, igk.cdr1_aa as igk_cdr1_aa, igk.cdr2_aa as igk_cdr2_aa,
igh.akc_id as igh_akc_id, igh.sequence as igh_sequence, igh.sequence_aa as igh_sequence_aa,
igh.v_call as igh_v_call, igh.v_gene as igh_v_gene, igh.v_subgroup as igh_v_subgroup,
igh.j_call as igh_j_call, igh.j_gene as igh_j_gene, igh.j_subgroup as igh_j_subgroup,
igh.d_call as igh_d_call, igh.c_call as igh_c_call, igh.junction_aa as igh_junction_aa, igh.cdr1_aa as igh_cdr1_aa, igh.cdr2_aa as igh_cdr2_aa
FROM "HeavyKappaBCRAntigenComplex" c
JOIN "HeavyKappaBCR" t ON t.akc_id = c.hk_bcr
LEFT OUTER JOIN "CanonicalKappaChain" igk ON igk.akc_id = t.igk_chain
LEFT OUTER JOIN "CanonicalHeavyChain" igh ON igh.akc_id = t.igh_chain
WHERE t.igk_chain is not NULL and t.igh_chain is not NULL
ON CONFLICT DO NOTHING;

INSERT INTO "HeavyLambdaBCRComplexComposite"
(akc_id, species, antigen, epitope,
igl_akc_id, igl_sequence, igl_sequence_aa, igl_v_call, igl_v_gene, igl_v_subgroup, igl_j_call, igl_j_gene, igl_j_subgroup, igl_c_call, igl_junction_aa, igl_cdr1_aa, igl_cdr2_aa,
igh_akc_id, igh_sequence, igh_sequence_aa, igh_v_call, igh_v_gene, igh_v_subgroup, igh_j_call, igh_j_gene, igh_j_subgroup, igh_d_call, igh_c_call, igh_junction_aa, igh_cdr1_aa, igh_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope,
igl.akc_id as igl_akc_id, igl.sequence as igl_sequence, igl.sequence_aa as igl_sequence_aa,
igl.v_call as igl_v_call, igl.v_gene as igl_v_gene, igl.v_subgroup as igl_v_subgroup,
igl.j_call as igl_j_call, igl.j_gene as igl_j_gene, igl.j_subgroup as igl_j_subgroup,
igl.c_call as igl_c_call, igl.junction_aa as igl_junction_aa, igl.cdr1_aa as igl_cdr1_aa, igl.cdr2_aa as igl_cdr2_aa,
igh.akc_id as igh_akc_id, igh.sequence as igh_sequence, igh.sequence_aa as igh_sequence_aa,
igh.v_call as igh_v_call, igh.v_gene as igh_v_gene, igh.v_subgroup as igh_v_subgroup,
igh.j_call as igh_j_call, igh.j_gene as igh_j_gene, igh.j_subgroup as igh_j_subgroup,
igh.d_call as igh_d_call, igh.c_call as igh_c_call, igh.junction_aa as igh_junction_aa, igh.cdr1_aa as igh_cdr1_aa, igh.cdr2_aa as igh_cdr2_aa
FROM "HeavyLambdaBCRAntigenComplex" c
JOIN "HeavyLambdaBCR" t ON t.akc_id = c.hl_bcr
LEFT OUTER JOIN "CanonicalLambdaChain" igl ON igl.akc_id = t.igl_chain
LEFT OUTER JOIN "CanonicalHeavyChain" igh ON igh.akc_id = t.igh_chain
ON CONFLICT DO NOTHING;

INSERT INTO "PairedHeavyLambdaBCRComplexComposite"
(akc_id, species, antigen, epitope,
igl_akc_id, igl_sequence, igl_sequence_aa, igl_v_call, igl_v_gene, igl_v_subgroup, igl_j_call, igl_j_gene, igl_j_subgroup, igl_c_call, igl_junction_aa, igl_cdr1_aa, igl_cdr2_aa,
igh_akc_id, igh_sequence, igh_sequence_aa, igh_v_call, igh_v_gene, igh_v_subgroup, igh_j_call, igh_j_gene, igh_j_subgroup, igh_d_call, igh_c_call, igh_junction_aa, igh_cdr1_aa, igh_cdr2_aa)
SELECT c.akc_id, c.species, c.antigen, c.epitope,
igl.akc_id as igl_akc_id, igl.sequence as igl_sequence, igl.sequence_aa as igl_sequence_aa,
igl.v_call as igl_v_call, igl.v_gene as igl_v_gene, igl.v_subgroup as igl_v_subgroup,
igl.j_call as igl_j_call, igl.j_gene as igl_j_gene, igl.j_subgroup as igl_j_subgroup,
igl.c_call as igl_c_call, igl.junction_aa as igl_junction_aa, igl.cdr1_aa as igl_cdr1_aa, igl.cdr2_aa as igl_cdr2_aa,
igh.akc_id as igh_akc_id, igh.sequence as igh_sequence, igh.sequence_aa as igh_sequence_aa,
igh.v_call as igh_v_call, igh.v_gene as igh_v_gene, igh.v_subgroup as igh_v_subgroup,
igh.j_call as igh_j_call, igh.j_gene as igh_j_gene, igh.j_subgroup as igh_j_subgroup,
igh.d_call as igh_d_call, igh.c_call as igh_c_call, igh.junction_aa as igh_junction_aa, igh.cdr1_aa as igh_cdr1_aa, igh.cdr2_aa as igh_cdr2_aa
FROM "HeavyLambdaBCRAntigenComplex" c
JOIN "HeavyLambdaBCR" t ON t.akc_id = c.hl_bcr
LEFT OUTER JOIN "CanonicalLambdaChain" igl ON igl.akc_id = t.igl_chain
LEFT OUTER JOIN "CanonicalHeavyChain" igh ON igh.akc_id = t.igh_chain
WHERE t.igl_chain is not NULL and t.igh_chain is not NULL
ON CONFLICT DO NOTHING;

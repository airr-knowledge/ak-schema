-- Post load create indexes

-- Epitope
CREATE INDEX epitope_sequence_aa ON "Epitope" ("sequence_aa");

-- Antigen
CREATE INDEX antigen_species ON "Antigen" ("source_species");
-- more

-- reverse indexes for canonical back to raw chain table
CREATE INDEX alpha_chain_hash_infer_vdj_sequence_aa ON "AlphaChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX beta_chain_hash_infer_vdj_sequence_aa ON "BetaChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX gamma_chain_hash_infer_vdj_sequence_aa ON "GammaChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX delta_chain_hash_infer_vdj_sequence_aa ON "DeltaChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX heavy_chain_hash_infer_vdj_sequence_aa ON "HeavyChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX kappa_chain_hash_infer_vdj_sequence_aa ON "KappaChain" ("hash_infer_vdj_sequence_aa");
CREATE INDEX lambda_chain_hash_infer_vdj_sequence_aa ON "LambdaChain" ("hash_infer_vdj_sequence_aa");

-- composite tables

-- alpha-beta
CREATE INDEX ab_tcr_composites_antigen ON "AlphaBetaTCRComplexComposite" ("antigen");
CREATE INDEX ab_tcr_composites_epitope ON "AlphaBetaTCRComplexComposite" ("epitope");
CREATE INDEX ab_tcr_composites_species ON "AlphaBetaTCRComplexComposite" ("species");
CREATE INDEX ab_tcr_composites_mhc ON "AlphaBetaTCRComplexComposite" ("mhc");
CREATE INDEX ab_tcr_composites_tra_akc_id ON "AlphaBetaTCRComplexComposite" ("tra_akc_id");
CREATE INDEX ab_tcr_composites_tra_v_call ON "AlphaBetaTCRComplexComposite" ("tra_v_call");
CREATE INDEX ab_tcr_composites_tra_v_gene ON "AlphaBetaTCRComplexComposite" ("tra_v_gene");
CREATE INDEX ab_tcr_composites_tra_v_subgroup ON "AlphaBetaTCRComplexComposite" ("tra_v_subgroup");
CREATE INDEX ab_tcr_composites_tra_j_call ON "AlphaBetaTCRComplexComposite" ("tra_j_call");
CREATE INDEX ab_tcr_composites_tra_j_gene ON "AlphaBetaTCRComplexComposite" ("tra_j_gene");
CREATE INDEX ab_tcr_composites_tra_j_subgroup ON "AlphaBetaTCRComplexComposite" ("tra_j_subgroup");
CREATE INDEX ab_tcr_composites_tra_junction_aa ON "AlphaBetaTCRComplexComposite" ("tra_junction_aa");
CREATE INDEX ab_tcr_composites_trb_akc_id ON "AlphaBetaTCRComplexComposite" ("trb_akc_id");
CREATE INDEX ab_tcr_composites_trb_v_call ON "AlphaBetaTCRComplexComposite" ("trb_v_call");
CREATE INDEX ab_tcr_composites_trb_v_gene ON "AlphaBetaTCRComplexComposite" ("trb_v_gene");
CREATE INDEX ab_tcr_composites_trb_v_subgroup ON "AlphaBetaTCRComplexComposite" ("trb_v_subgroup");
CREATE INDEX ab_tcr_composites_trb_j_call ON "AlphaBetaTCRComplexComposite" ("trb_j_call");
CREATE INDEX ab_tcr_composites_trb_j_gene ON "AlphaBetaTCRComplexComposite" ("trb_j_gene");
CREATE INDEX ab_tcr_composites_trb_j_subgroup ON "AlphaBetaTCRComplexComposite" ("trb_j_subgroup");
CREATE INDEX ab_tcr_composites_trb_junction_aa ON "AlphaBetaTCRComplexComposite" ("trb_junction_aa");

CREATE INDEX pab_tcr_composites_antigen ON "PairedAlphaBetaTCRComplexComposite" ("antigen");
CREATE INDEX pab_tcr_composites_epitope ON "PairedAlphaBetaTCRComplexComposite" ("epitope");
CREATE INDEX pab_tcr_composites_species ON "PairedAlphaBetaTCRComplexComposite" ("species");
CREATE INDEX pab_tcr_composites_mhc ON "PairedAlphaBetaTCRComplexComposite" ("mhc");
CREATE INDEX pab_tcr_composites_tra_akc_id ON "PairedAlphaBetaTCRComplexComposite" ("tra_akc_id");
CREATE INDEX pab_tcr_composites_tra_v_call ON "PairedAlphaBetaTCRComplexComposite" ("tra_v_call");
CREATE INDEX pab_tcr_composites_tra_v_gene ON "PairedAlphaBetaTCRComplexComposite" ("tra_v_gene");
CREATE INDEX pab_tcr_composites_tra_v_subgroup ON "PairedAlphaBetaTCRComplexComposite" ("tra_v_subgroup");
CREATE INDEX pab_tcr_composites_tra_j_call ON "PairedAlphaBetaTCRComplexComposite" ("tra_j_call");
CREATE INDEX pab_tcr_composites_tra_j_gene ON "PairedAlphaBetaTCRComplexComposite" ("tra_j_gene");
CREATE INDEX pab_tcr_composites_tra_j_subgroup ON "PairedAlphaBetaTCRComplexComposite" ("tra_j_subgroup");
CREATE INDEX pab_tcr_composites_tra_junction_aa ON "PairedAlphaBetaTCRComplexComposite" ("tra_junction_aa");
CREATE INDEX pab_tcr_composites_trb_akc_id ON "PairedAlphaBetaTCRComplexComposite" ("trb_akc_id");
CREATE INDEX pab_tcr_composites_trb_v_call ON "PairedAlphaBetaTCRComplexComposite" ("trb_v_call");
CREATE INDEX pab_tcr_composites_trb_v_gene ON "PairedAlphaBetaTCRComplexComposite" ("trb_v_gene");
CREATE INDEX pab_tcr_composites_trb_v_subgroup ON "PairedAlphaBetaTCRComplexComposite" ("trb_v_subgroup");
CREATE INDEX pab_tcr_composites_trb_j_call ON "PairedAlphaBetaTCRComplexComposite" ("trb_j_call");
CREATE INDEX pab_tcr_composites_trb_j_gene ON "PairedAlphaBetaTCRComplexComposite" ("trb_j_gene");
CREATE INDEX pab_tcr_composites_trb_j_subgroup ON "PairedAlphaBetaTCRComplexComposite" ("trb_j_subgroup");
CREATE INDEX pab_tcr_composites_trb_junction_aa ON "PairedAlphaBetaTCRComplexComposite" ("trb_junction_aa");

-- gamma-delta
CREATE INDEX gd_tcr_composites_antigen ON "GammaDeltaTCRComplexComposite" ("antigen");
CREATE INDEX gd_tcr_composites_epitope ON "GammaDeltaTCRComplexComposite" ("epitope");
CREATE INDEX gd_tcr_composites_species ON "GammaDeltaTCRComplexComposite" ("species");
CREATE INDEX gd_tcr_composites_mhc ON "GammaDeltaTCRComplexComposite" ("mhc");
CREATE INDEX gd_tcr_composites_trg_akc_id ON "GammaDeltaTCRComplexComposite" ("trg_akc_id");
CREATE INDEX gd_tcr_composites_trg_v_call ON "GammaDeltaTCRComplexComposite" ("trg_v_call");
CREATE INDEX gd_tcr_composites_trg_v_gene ON "GammaDeltaTCRComplexComposite" ("trg_v_gene");
CREATE INDEX gd_tcr_composites_trg_v_subgroup ON "GammaDeltaTCRComplexComposite" ("trg_v_subgroup");
CREATE INDEX gd_tcr_composites_trg_j_call ON "GammaDeltaTCRComplexComposite" ("trg_j_call");
CREATE INDEX gd_tcr_composites_trg_j_gene ON "GammaDeltaTCRComplexComposite" ("trg_j_gene");
CREATE INDEX gd_tcr_composites_trg_j_subgroup ON "GammaDeltaTCRComplexComposite" ("trg_j_subgroup");
CREATE INDEX gd_tcr_composites_trg_junction_aa ON "GammaDeltaTCRComplexComposite" ("trg_junction_aa");
CREATE INDEX gd_tcr_composites_trd_akc_id ON "GammaDeltaTCRComplexComposite" ("trd_akc_id");
CREATE INDEX gd_tcr_composites_trd_v_call ON "GammaDeltaTCRComplexComposite" ("trd_v_call");
CREATE INDEX gd_tcr_composites_trd_v_gene ON "GammaDeltaTCRComplexComposite" ("trd_v_gene");
CREATE INDEX gd_tcr_composites_trd_v_subgroup ON "GammaDeltaTCRComplexComposite" ("trd_v_subgroup");
CREATE INDEX gd_tcr_composites_trd_j_call ON "GammaDeltaTCRComplexComposite" ("trd_j_call");
CREATE INDEX gd_tcr_composites_trd_j_gene ON "GammaDeltaTCRComplexComposite" ("trd_j_gene");
CREATE INDEX gd_tcr_composites_trd_j_subgroup ON "GammaDeltaTCRComplexComposite" ("trd_j_subgroup");
CREATE INDEX gd_tcr_composites_trd_junction_aa ON "GammaDeltaTCRComplexComposite" ("trd_junction_aa");

CREATE INDEX pgd_tcr_composites_antigen ON "PairedGammaDeltaTCRComplexComposite" ("antigen");
CREATE INDEX pgd_tcr_composites_epitope ON "PairedGammaDeltaTCRComplexComposite" ("epitope");
CREATE INDEX pgd_tcr_composites_species ON "PairedGammaDeltaTCRComplexComposite" ("species");
CREATE INDEX pgd_tcr_composites_mhc ON "PairedGammaDeltaTCRComplexComposite" ("mhc");
CREATE INDEX pgd_tcr_composites_trg_akc_id ON "PairedGammaDeltaTCRComplexComposite" ("trg_akc_id");
CREATE INDEX pgd_tcr_composites_trg_v_call ON "PairedGammaDeltaTCRComplexComposite" ("trg_v_call");
CREATE INDEX pgd_tcr_composites_trg_v_gene ON "PairedGammaDeltaTCRComplexComposite" ("trg_v_gene");
CREATE INDEX pgd_tcr_composites_trg_v_subgroup ON "PairedGammaDeltaTCRComplexComposite" ("trg_v_subgroup");
CREATE INDEX pgd_tcr_composites_trg_j_call ON "PairedGammaDeltaTCRComplexComposite" ("trg_j_call");
CREATE INDEX pgd_tcr_composites_trg_j_gene ON "PairedGammaDeltaTCRComplexComposite" ("trg_j_gene");
CREATE INDEX pgd_tcr_composites_trg_j_subgroup ON "PairedGammaDeltaTCRComplexComposite" ("trg_j_subgroup");
CREATE INDEX pgd_tcr_composites_trg_junction_aa ON "PairedGammaDeltaTCRComplexComposite" ("trg_junction_aa");
CREATE INDEX pgd_tcr_composites_trd_akc_id ON "PairedGammaDeltaTCRComplexComposite" ("trd_akc_id");
CREATE INDEX pgd_tcr_composites_trd_v_call ON "PairedGammaDeltaTCRComplexComposite" ("trd_v_call");
CREATE INDEX pgd_tcr_composites_trd_v_gene ON "PairedGammaDeltaTCRComplexComposite" ("trd_v_gene");
CREATE INDEX pgd_tcr_composites_trd_v_subgroup ON "PairedGammaDeltaTCRComplexComposite" ("trd_v_subgroup");
CREATE INDEX pgd_tcr_composites_trd_j_call ON "PairedGammaDeltaTCRComplexComposite" ("trd_j_call");
CREATE INDEX pgd_tcr_composites_trd_j_gene ON "PairedGammaDeltaTCRComplexComposite" ("trd_j_gene");
CREATE INDEX pgd_tcr_composites_trd_j_subgroup ON "PairedGammaDeltaTCRComplexComposite" ("trd_j_subgroup");
CREATE INDEX pgd_tcr_composites_trd_junction_aa ON "PairedGammaDeltaTCRComplexComposite" ("trd_junction_aa");

-- heavy-kappa
CREATE INDEX hk_bcr_composites_antigen ON "HeavyKappaBCRComplexComposite" ("antigen");
CREATE INDEX hk_bcr_composites_epitope ON "HeavyKappaBCRComplexComposite" ("epitope");
CREATE INDEX hk_bcr_composites_species ON "HeavyKappaBCRComplexComposite" ("species");
CREATE INDEX hk_bcr_composites_igk_akc_id ON "HeavyKappaBCRComplexComposite" ("igk_akc_id");
CREATE INDEX hk_bcr_composites_igk_v_call ON "HeavyKappaBCRComplexComposite" ("igk_v_call");
CREATE INDEX hk_bcr_composites_igk_v_gene ON "HeavyKappaBCRComplexComposite" ("igk_v_gene");
CREATE INDEX hk_bcr_composites_igk_v_subgroup ON "HeavyKappaBCRComplexComposite" ("igk_v_subgroup");
CREATE INDEX hk_bcr_composites_igk_j_call ON "HeavyKappaBCRComplexComposite" ("igk_j_call");
CREATE INDEX hk_bcr_composites_igk_j_gene ON "HeavyKappaBCRComplexComposite" ("igk_j_gene");
CREATE INDEX hk_bcr_composites_igk_j_subgroup ON "HeavyKappaBCRComplexComposite" ("igk_j_subgroup");
CREATE INDEX hk_bcr_composites_igk_junction_aa ON "HeavyKappaBCRComplexComposite" ("igk_junction_aa");
CREATE INDEX hk_bcr_composites_igh_akc_id ON "HeavyKappaBCRComplexComposite" ("igh_akc_id");
CREATE INDEX hk_bcr_composites_igh_v_call ON "HeavyKappaBCRComplexComposite" ("igh_v_call");
CREATE INDEX hk_bcr_composites_igh_v_gene ON "HeavyKappaBCRComplexComposite" ("igh_v_gene");
CREATE INDEX hk_bcr_composites_igh_v_subgroup ON "HeavyKappaBCRComplexComposite" ("igh_v_subgroup");
CREATE INDEX hk_bcr_composites_igh_j_call ON "HeavyKappaBCRComplexComposite" ("igh_j_call");
CREATE INDEX hk_bcr_composites_igh_j_gene ON "HeavyKappaBCRComplexComposite" ("igh_j_gene");
CREATE INDEX hk_bcr_composites_igh_j_subgroup ON "HeavyKappaBCRComplexComposite" ("igh_j_subgroup");
CREATE INDEX hk_bcr_composites_igh_junction_aa ON "HeavyKappaBCRComplexComposite" ("igh_junction_aa");

CREATE INDEX phk_bcr_composites_antigen ON "PairedHeavyKappaBCRComplexComposite" ("antigen");
CREATE INDEX phk_bcr_composites_epitope ON "PairedHeavyKappaBCRComplexComposite" ("epitope");
CREATE INDEX phk_bcr_composites_species ON "PairedHeavyKappaBCRComplexComposite" ("species");
CREATE INDEX phk_bcr_composites_igk_akc_id ON "PairedHeavyKappaBCRComplexComposite" ("igk_akc_id");
CREATE INDEX phk_bcr_composites_igk_v_call ON "PairedHeavyKappaBCRComplexComposite" ("igk_v_call");
CREATE INDEX phk_bcr_composites_igk_v_gene ON "PairedHeavyKappaBCRComplexComposite" ("igk_v_gene");
CREATE INDEX phk_bcr_composites_igk_v_subgroup ON "PairedHeavyKappaBCRComplexComposite" ("igk_v_subgroup");
CREATE INDEX phk_bcr_composites_igk_j_call ON "PairedHeavyKappaBCRComplexComposite" ("igk_j_call");
CREATE INDEX phk_bcr_composites_igk_j_gene ON "PairedHeavyKappaBCRComplexComposite" ("igk_j_gene");
CREATE INDEX phk_bcr_composites_igk_j_subgroup ON "PairedHeavyKappaBCRComplexComposite" ("igk_j_subgroup");
CREATE INDEX phk_bcr_composites_igk_junction_aa ON "PairedHeavyKappaBCRComplexComposite" ("igk_junction_aa");
CREATE INDEX phk_bcr_composites_igh_akc_id ON "PairedHeavyKappaBCRComplexComposite" ("igh_akc_id");
CREATE INDEX phk_bcr_composites_igh_v_call ON "PairedHeavyKappaBCRComplexComposite" ("igh_v_call");
CREATE INDEX phk_bcr_composites_igh_v_gene ON "PairedHeavyKappaBCRComplexComposite" ("igh_v_gene");
CREATE INDEX phk_bcr_composites_igh_v_subgroup ON "PairedHeavyKappaBCRComplexComposite" ("igh_v_subgroup");
CREATE INDEX phk_bcr_composites_igh_j_call ON "PairedHeavyKappaBCRComplexComposite" ("igh_j_call");
CREATE INDEX phk_bcr_composites_igh_j_gene ON "PairedHeavyKappaBCRComplexComposite" ("igh_j_gene");
CREATE INDEX phk_bcr_composites_igh_j_subgroup ON "PairedHeavyKappaBCRComplexComposite" ("igh_j_subgroup");
CREATE INDEX phk_bcr_composites_igh_junction_aa ON "PairedHeavyKappaBCRComplexComposite" ("igh_junction_aa");

-- heavy-lambda
CREATE INDEX hl_bcr_composites_antigen ON "HeavyLambdaBCRComplexComposite" ("antigen");
CREATE INDEX hl_bcr_composites_epitope ON "HeavyLambdaBCRComplexComposite" ("epitope");
CREATE INDEX hl_bcr_composites_species ON "HeavyLambdaBCRComplexComposite" ("species");
CREATE INDEX hl_bcr_composites_igl_akc_id ON "HeavyLambdaBCRComplexComposite" ("igl_akc_id");
CREATE INDEX hl_bcr_composites_igl_v_call ON "HeavyLambdaBCRComplexComposite" ("igl_v_call");
CREATE INDEX hl_bcr_composites_igl_v_gene ON "HeavyLambdaBCRComplexComposite" ("igl_v_gene");
CREATE INDEX hl_bcr_composites_igl_v_subgroup ON "HeavyLambdaBCRComplexComposite" ("igl_v_subgroup");
CREATE INDEX hl_bcr_composites_igl_j_call ON "HeavyLambdaBCRComplexComposite" ("igl_j_call");
CREATE INDEX hl_bcr_composites_igl_j_gene ON "HeavyLambdaBCRComplexComposite" ("igl_j_gene");
CREATE INDEX hl_bcr_composites_igl_j_subgroup ON "HeavyLambdaBCRComplexComposite" ("igl_j_subgroup");
CREATE INDEX hl_bcr_composites_igl_junction_aa ON "HeavyLambdaBCRComplexComposite" ("igl_junction_aa");
CREATE INDEX hl_bcr_composites_igh_akc_id ON "HeavyLambdaBCRComplexComposite" ("igh_akc_id");
CREATE INDEX hl_bcr_composites_igh_v_call ON "HeavyLambdaBCRComplexComposite" ("igh_v_call");
CREATE INDEX hl_bcr_composites_igh_v_gene ON "HeavyLambdaBCRComplexComposite" ("igh_v_gene");
CREATE INDEX hl_bcr_composites_igh_v_subgroup ON "HeavyLambdaBCRComplexComposite" ("igh_v_subgroup");
CREATE INDEX hl_bcr_composites_igh_j_call ON "HeavyLambdaBCRComplexComposite" ("igh_j_call");
CREATE INDEX hl_bcr_composites_igh_j_gene ON "HeavyLambdaBCRComplexComposite" ("igh_j_gene");
CREATE INDEX hl_bcr_composites_igh_j_subgroup ON "HeavyLambdaBCRComplexComposite" ("igh_j_subgroup");
CREATE INDEX hl_bcr_composites_igh_junction_aa ON "HeavyLambdaBCRComplexComposite" ("igh_junction_aa");

CREATE INDEX phl_bcr_composites_antigen ON "PairedHeavyLambdaBCRComplexComposite" ("antigen");
CREATE INDEX phl_bcr_composites_epitope ON "PairedHeavyLambdaBCRComplexComposite" ("epitope");
CREATE INDEX phl_bcr_composites_species ON "PairedHeavyLambdaBCRComplexComposite" ("species");
CREATE INDEX phl_bcr_composites_igl_akc_id ON "PairedHeavyLambdaBCRComplexComposite" ("igl_akc_id");
CREATE INDEX phl_bcr_composites_igl_v_call ON "PairedHeavyLambdaBCRComplexComposite" ("igl_v_call");
CREATE INDEX phl_bcr_composites_igl_v_gene ON "PairedHeavyLambdaBCRComplexComposite" ("igl_v_gene");
CREATE INDEX phl_bcr_composites_igl_v_subgroup ON "PairedHeavyLambdaBCRComplexComposite" ("igl_v_subgroup");
CREATE INDEX phl_bcr_composites_igl_j_call ON "PairedHeavyLambdaBCRComplexComposite" ("igl_j_call");
CREATE INDEX phl_bcr_composites_igl_j_gene ON "PairedHeavyLambdaBCRComplexComposite" ("igl_j_gene");
CREATE INDEX phl_bcr_composites_igl_j_subgroup ON "PairedHeavyLambdaBCRComplexComposite" ("igl_j_subgroup");
CREATE INDEX phl_bcr_composites_igl_junction_aa ON "PairedHeavyLambdaBCRComplexComposite" ("igl_junction_aa");
CREATE INDEX phl_bcr_composites_igh_akc_id ON "PairedHeavyLambdaBCRComplexComposite" ("igh_akc_id");
CREATE INDEX phl_bcr_composites_igh_v_call ON "PairedHeavyLambdaBCRComplexComposite" ("igh_v_call");
CREATE INDEX phl_bcr_composites_igh_v_gene ON "PairedHeavyLambdaBCRComplexComposite" ("igh_v_gene");
CREATE INDEX phl_bcr_composites_igh_v_subgroup ON "PairedHeavyLambdaBCRComplexComposite" ("igh_v_subgroup");
CREATE INDEX phl_bcr_composites_igh_j_call ON "PairedHeavyLambdaBCRComplexComposite" ("igh_j_call");
CREATE INDEX phl_bcr_composites_igh_j_gene ON "PairedHeavyLambdaBCRComplexComposite" ("igh_j_gene");
CREATE INDEX phl_bcr_composites_igh_j_subgroup ON "PairedHeavyLambdaBCRComplexComposite" ("igh_j_subgroup");
CREATE INDEX phl_bcr_composites_igh_junction_aa ON "PairedHeavyLambdaBCRComplexComposite" ("igh_junction_aa");

-- assay to composite mapping

-- alpha-beta
CREATE INDEX ab_assay_tcr_complexes_index ON "Assay_ab_tcell_complexes" ("ab_tcell_complexes_akc_id");
CREATE INDEX ab_assay_tcr_index ON "Assay_ab_tcell_complexes" ("assay_akc_id");

-- gamma-delta
CREATE INDEX gd_assay_tcr_complexes_index ON "Assay_gd_tcell_complexes" ("gd_tcell_complexes_akc_id");
CREATE INDEX gd_assay_tcr_index ON "Assay_gd_tcell_complexes" ("assay_akc_id");

-- heavy-kappa
CREATE INDEX hk_assay_bcr_complexes_index ON "Assay_hk_bcell_complexes" ("hk_bcell_complexes_akc_id");
CREATE INDEX hk_assay_bcr_index ON "Assay_hk_bcell_complexes" ("assay_akc_id");

-- heavy-lambda
CREATE INDEX hl_assay_bcr_complexes_index ON "Assay_hl_bcell_complexes" ("hl_bcell_complexes_akc_id");
CREATE INDEX hl_assay_bcr_index ON "Assay_hl_bcell_complexes" ("assay_akc_id");

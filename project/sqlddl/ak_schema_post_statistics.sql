-- Post load generate statistics

-- Statistics for the graph nodes (uniqueness counts)
-- For each species and for all species
-- For each receptor type
--   total number of receptors
--   total number of paired chain receptors
--   total number of complexes
--   total number of unique epitopes
--   total number of unique antigens
--   total number of unique antigen/epitope pairs
--   total number of unique MHCs
--   total number of unique chains for each type
--   total number of unique assays/investigations/participants/specimens

DELETE FROM "SummaryStatistics";

-- We insert blank records as placeholders

-- all
INSERT INTO "SummaryStatistics" (id, receptor_key) VALUES (0, 'alpha-beta');
INSERT INTO "SummaryStatistics" (id, receptor_key) VALUES (1, 'gamma-delta');
INSERT INTO "SummaryStatistics" (id, receptor_key) VALUES (2, 'heavy-kappa');
INSERT INTO "SummaryStatistics" (id, receptor_key) VALUES (3, 'heavy-lambda');

-- human
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (10, 'NCBITAXON:9606', 'alpha-beta');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (11, 'NCBITAXON:9606', 'gamma-delta');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (12, 'NCBITAXON:9606', 'heavy-kappa');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (13, 'NCBITAXON:9606', 'heavy-lambda');

-- mouse
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (20, 'NCBITAXON:10090', 'alpha-beta');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (21, 'NCBITAXON:10090', 'gamma-delta');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (22, 'NCBITAXON:10090', 'heavy-kappa');
INSERT INTO "SummaryStatistics" (id, host_species, receptor_key) VALUES (23, 'NCBITAXON:10090', 'heavy-lambda');

-- update with the actual calculations

-- alpha-beta

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "AlphaBetaTCRComplexComposite" c )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "AlphaBetaTCRComplexComposite" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "AlphaBetaTCR" c )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "AlphaBetaTCR" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "AlphaBetaTCR" c WHERE c.tra_chain is not NULL and c.trb_chain is not NULL )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "AlphaBetaTCR" c WHERE c.species = s.host_species and c.tra_chain is not NULL and c.trb_chain is not NULL )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_alpha_chains = ( SELECT COUNT(*) FROM "CanonicalAlphaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_alpha_chains = ( SELECT COUNT(*) FROM "CanonicalAlphaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_beta_chains = ( SELECT COUNT(*) FROM "CanonicalBetaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_beta_chains = ( SELECT COUNT(*) FROM "CanonicalBetaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "AlphaBetaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "AlphaBetaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "AlphaBetaTCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "AlphaBetaTCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "AlphaBetaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "AlphaBetaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_ab_tcell_complexes" c )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_ab_tcell_complexes" a JOIN "AlphaBetaTCRComplexComposite" c ON c.akc_id = a.ab_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "AlphaBetaTCRComplexComposite" c ON c.akc_id = a.ab_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "AlphaBetaTCRComplexComposite" c ON c.akc_id = a.ab_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'alpha-beta';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_ab_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "AlphaBetaTCRComplexComposite" c ON c.akc_id = a.ab_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'alpha-beta';

-- gamma-delta

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "GammaDeltaTCRComplexComposite" c )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "GammaDeltaTCRComplexComposite" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "GammaDeltaTCR" c )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "GammaDeltaTCR" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "GammaDeltaTCR" c WHERE c.trg_chain is not NULL and c.trd_chain is not NULL )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "GammaDeltaTCR" c WHERE c.species = s.host_species and c.trg_chain is not NULL and c.trd_chain is not NULL )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_gamma_chains = ( SELECT COUNT(*) FROM "CanonicalGammaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_gamma_chains = ( SELECT COUNT(*) FROM "CanonicalGammaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_delta_chains = ( SELECT COUNT(*) FROM "CanonicalDeltaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_delta_chains = ( SELECT COUNT(*) FROM "CanonicalDeltaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "GammaDeltaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "GammaDeltaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "GammaDeltaTCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "GammaDeltaTCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "GammaDeltaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "GammaDeltaTCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_gd_tcell_complexes" c )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_gd_tcell_complexes" a JOIN "GammaDeltaTCRComplexComposite" c ON c.akc_id = a.gd_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "GammaDeltaTCRComplexComposite" c ON c.akc_id = a.gd_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "GammaDeltaTCRComplexComposite" c ON c.akc_id = a.gd_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'gamma-delta';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_gd_tcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "GammaDeltaTCRComplexComposite" c ON c.akc_id = a.gd_tcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'gamma-delta';

-- heavy-kappa

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "HeavyKappaBCRComplexComposite" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "HeavyKappaBCRComplexComposite" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "HeavyKappaBCR" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "HeavyKappaBCR" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "HeavyKappaBCR" c WHERE c.igh_chain is not NULL and c.igk_chain is not NULL )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "HeavyKappaBCR" c WHERE c.species = s.host_species and c.igh_chain is not NULL and c.igk_chain is not NULL )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_heavy_chains = ( SELECT COUNT(*) FROM "CanonicalHeavyChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_heavy_chains = ( SELECT COUNT(*) FROM "CanonicalHeavyChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_kappa_chains = ( SELECT COUNT(*) FROM "CanonicalKappaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_kappa_chains = ( SELECT COUNT(*) FROM "CanonicalKappaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "HeavyKappaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "HeavyKappaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "HeavyKappaBCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "HeavyKappaBCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "HeavyKappaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "HeavyKappaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_hk_bcell_complexes" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_hk_bcell_complexes" a JOIN "HeavyKappaBCRComplexComposite" c ON c.akc_id = a.hk_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyKappaBCRComplexComposite" c ON c.akc_id = a.hk_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyKappaBCRComplexComposite" c ON c.akc_id = a.hk_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-kappa';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_hk_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyKappaBCRComplexComposite" c ON c.akc_id = a.hk_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-kappa';

-- heavy-lambda

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "HeavyLambdaBCRComplexComposite" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_complexes = ( SELECT COUNT(*) FROM "HeavyLambdaBCRComplexComposite" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "HeavyLambdaBCR" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_receptors = ( SELECT COUNT(*) FROM "HeavyLambdaBCR" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "HeavyLambdaBCR" c WHERE c.igh_chain is not NULL and c.igl_chain is not NULL )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_paired_chains = ( SELECT COUNT(*) FROM "HeavyLambdaBCR" c WHERE c.species = s.host_species and c.igh_chain is not NULL and c.igl_chain is not NULL )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_heavy_chains = ( SELECT COUNT(*) FROM "CanonicalHeavyChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_heavy_chains = ( SELECT COUNT(*) FROM "CanonicalHeavyChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_lambda_chains = ( SELECT COUNT(*) FROM "CanonicalLambdaChain" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_lambda_chains = ( SELECT COUNT(*) FROM "CanonicalLambdaChain" c WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_antigens = ( SELECT COUNT(distinct c.antigen) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen WHERE c.antigen is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_epitopes = ( SELECT COUNT(distinct c.epitope) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Epitope" g ON g.akc_id = c.epitope WHERE c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_epitope_antigens = ( SELECT COUNT(distinct (c.antigen, c.epitope)) FROM "HeavyLambdaBCRComplexComposite" c JOIN "Antigen" g ON g.akc_id = c.antigen JOIN "Epitope" e ON e.akc_id = c.epitope WHERE c.antigen is not null and c.epitope is not null and c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_hl_bcell_complexes" c )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_assays = ( SELECT COUNT(distinct assay_akc_id) FROM "Assay_hl_bcell_complexes" a JOIN "HeavyLambdaBCRComplexComposite" c ON c.akc_id = a.hl_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_investigations = ( SELECT COUNT(distinct qa.assay_object -> 'investigation' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyLambdaBCRComplexComposite" c ON c.akc_id = a.hl_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_participants = ( SELECT COUNT(distinct qa.assay_object -> 'participant' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyLambdaBCRComplexComposite" c ON c.akc_id = a.hl_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id )
WHERE s.host_species is NULL and s.receptor_key = 'heavy-lambda';

UPDATE "SummaryStatistics" s
SET num_of_specimens = ( SELECT COUNT(distinct qa.assay_object -> 'specimen' -> 'akc_id') FROM "Assay_hl_bcell_complexes" a JOIN "QueryAssay" qa ON qa.akc_id = a.assay_akc_id JOIN "HeavyLambdaBCRComplexComposite" c ON c.akc_id = a.hl_bcell_complexes_akc_id WHERE c.species = s.host_species )
WHERE s.host_species is not NULL and s.receptor_key = 'heavy-lambda';

-- Post load generate statistics
-- Table is defined with linkml
-- We insert blank records as placeholders

DELETE FROM "SummaryStatistics";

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

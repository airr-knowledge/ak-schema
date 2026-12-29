-- We modify a few tables to roll-up fields
-- until we can use single table inheritance with linkml

-- roll-up fields from PeptidicEpitope
ALTER TABLE "Epitope"
ADD COLUMN sequence_aa TEXT,
ADD COLUMN modifications TEXT;

-- roll-up fields from ImmuneExposure
ALTER TABLE "LifeEvent"
-- ImmuneExposure
ADD COLUMN exposure_material VARCHAR, 
ADD COLUMN disease TEXT REFERENCES "Diseases" (term_id), 
ADD COLUMN disease_stage TEXT, 
ADD COLUMN disease_severity TEXT;

-- roll-up fields from AIRRSequencingData
ALTER TABLE "SequenceData"
ADD COLUMN sequencing_data_id TEXT, 
ADD COLUMN file_type VARCHAR(5), 
ADD COLUMN filename TEXT, 
ADD COLUMN read_direction VARCHAR(7), 
ADD COLUMN read_length INTEGER, 
ADD COLUMN paired_filename TEXT, 
ADD COLUMN paired_read_direction VARCHAR(7), 
ADD COLUMN paired_read_length INTEGER, 
ADD COLUMN index_filename TEXT, 
ADD COLUMN index_length INTEGER;

-- roll-up fields from subclasses
ALTER TABLE "Assay"
-- AIRRSequencingAssay
ADD COLUMN repertoire_id TEXT, 
ADD COLUMN sequencing_run_id TEXT, 
ADD COLUMN total_reads_passing_qc_filter INTEGER, 
ADD COLUMN sequencing_platform TEXT, 
ADD COLUMN sequencing_facility TEXT, 
ADD COLUMN sequencing_run_date TIMESTAMP WITHOUT TIME ZONE, 
ADD COLUMN sequencing_kit TEXT, 
ADD COLUMN sequence_files TEXT REFERENCES "SequenceData" (akc_id), 
ADD COLUMN sequencing_files TEXT, -- should not be used
-- TCellReceptorEpitopeBindingAssay
ADD COLUMN mhc_evidence TEXT,
ADD COLUMN measurement_category VARCHAR(21);
-- AntibodyAntigenBindingAssay

-- tables to support the query API
CREATE TABLE "QueryAssay" (
       akc_id TEXT,
       assay_object JSONB,
       PRIMARY KEY (akc_id)
);
CREATE INDEX idx_query_assay_fts ON "QueryAssay" USING GIN (to_tsvector('english', assay_object));

CREATE TABLE "QueryRecord" (
       id BIGSERIAL PRIMARY KEY,
       endpoint TEXT,
       ip TEXT,
       status TEXT,
       message TEXT,
       record_count BIGINT,
       start_time TIMESTAMPTZ,
       elapsed_time DECIMAL,
       query JSONB
);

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

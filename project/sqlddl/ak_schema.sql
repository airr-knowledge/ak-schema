-- # Class: "AKObject" Description: "Anything uniquely identifiable in the AKC."
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ForeignObject" Description: "An object held outside of the AK."
--     * Slot: source_uri Description: AKC reference to a foreign thing.
-- # Class: "AIRRStandards" Description: "An object directly converted from the AIRR schema."
--     * Slot: id Description: 
-- # Class: "AIRRStandards_v1p6" Description: "An object directly converted from AIRR schema version 1.6."
--     * Slot: id Description: 
-- # Class: "AIRRStandards_v2p0" Description: "An object directly converted from AIRR schema version 2.0."
--     * Slot: id Description: 
-- # Class: "NamedThing" Description: "Name and description for AKC things."
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Process" Description: "A generic process."
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "PlanSpecification" Description: "A plan with specified actions to meet some objectives."
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "OntologyTable" Description: "standard schema for an ontology table"
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "BiomedicalInvestigations" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "PhenotypeAndTraits" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "Diseases" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "Cells" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "MHCRestriction" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "TaxonomicSpecies" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "UberAnatomy" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "Units" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "Geolocations" Description: ""
--     * Slot: term_id Description: ontology term ID
--     * Slot: term_label Description: ontology term descriptive label
-- # Class: "Investigation" Description: "A scientific investigation."
--     * Slot: investigation_type Description: Type of study design
--     * Slot: archival_id Description: Identifier for external archival resource for the investigation, e.g., BioProject
--     * Slot: inclusion_exclusion_criteria Description: List of criteria for inclusion/exclusion for the study
--     * Slot: release_date Description: Date of this release
--     * Slot: update_date Description: Subsequence updates to the investigation or its data
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Reference" Description: "A document about an investigation."
--     * Slot: title Description: The title of a reference
--     * Slot: journal Description: The journal in which a reference was published
--     * Slot: issue Description: The issue of the journal in which a reference was published
--     * Slot: month Description: The month of the issue of the journal in which a reference was published
--     * Slot: year Description: The year of the issue of the journal in which a reference was published
--     * Slot: pages Description: The pages of the issue of the journal in which a reference was published
--     * Slot: source_uri Description: AKC reference to a foreign thing.
-- # Class: "StudyArm" Description: "A population of participants of an investigation."
--     * Slot: investigation Description: An investigation in which the study arm participates
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Participant" Description: "A participant in an investigation."
--     * Slot: study_arm Description: The study arm that a participant is a member of
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: sex Description: Biological sex of subject
--     * Slot: age_min Description: Specific age or lower boundary of age range.
--     * Slot: age_max Description: Upper boundary of age range or equal to age_min for specific age. This field should only be null if age_min is null.
--     * Slot: age_unit Description: Unit of age range
--     * Slot: age_event Description: Event in the study schedule to which `Age` refers. For NCBI BioSample this MUST be `sampling`. For other implementations submitters need to be aware that there is currently no mechanism to encode to potential delta between `Age event` and `Sample collection time`, hence the chosen events should be in temporal proximity.
--     * Slot: race Description: Racial group of subject (as defined by NIH)
--     * Slot: ethnicity Description: Ethnic group of subject (defined as cultural/language-based membership)
--     * Slot: geolocation Description: The geolocation of a participant at birth
--     * Slot: strain Description: The strain of the participant (non-human study participants)
--     * Slot: genotype_set Description: Adaptive Immune loci genotype set
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "StudyEvent" Description: "An event that is part of the study design of an investigation."
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "LifeEvent" Description: "An event in which a study participant participates."
--     * Slot: type Description: 
--     * Slot: participant Description: The participant of a life event
--     * Slot: study_event Description: The study event corresponding to a life event
--     * Slot: life_event_type Description: The specific type of a life event
--     * Slot: geolocation Description: The geolocation of a participant at birth
--     * Slot: t0_event Description: The T0 event used to specify the time of this life event
--     * Slot: start Description: The start time of this life event, relative to the T0 event
--     * Slot: duration Description: The duration of this life event
--     * Slot: time_unit Description: The time unit used to measure the start and duration of this life event
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ImmuneExposure" Description: "An event involving the immune system of a study participant."
--     * Slot: exposure_material Description: The material relevant to an immune exposure
--     * Slot: disease Description: The disease relevant to an immune exposure
--     * Slot: disease_stage Description: Stage of disease at current intervention
--     * Slot: disease_severity Description: The severity of the disease relevant to an immune exposure
--     * Slot: type Description: 
--     * Slot: participant Description: The participant of a life event
--     * Slot: study_event Description: The study event corresponding to a life event
--     * Slot: life_event_type Description: The specific type of a life event
--     * Slot: geolocation Description: The geolocation of a participant at birth
--     * Slot: t0_event Description: The T0 event used to specify the time of this life event
--     * Slot: start Description: The start time of this life event, relative to the T0 event
--     * Slot: duration Description: The duration of this life event
--     * Slot: time_unit Description: The time unit used to measure the start and duration of this life event
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Assessment" Description: ""
--     * Slot: life_event Description: The life event corresponding to an immune exposure
--     * Slot: assessment_type Description: The specific type of an assessment
--     * Slot: target_entity_type Description: The type of the entity being measured
--     * Slot: measurement_value Description: The measurement result value
--     * Slot: measurement_unit Description: The measurement result value unit
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Specimen" Description: ""
--     * Slot: life_event Description: The life event corresponding to an immune exposure
--     * Slot: tissue Description: The actual tissue sampled, e.g. lymph node, liver, peripheral blood
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "SpecimenCollection" Description: ""
--     * Slot: type Description: 
--     * Slot: participant Description: The participant of a life event
--     * Slot: study_event Description: The study event corresponding to a life event
--     * Slot: life_event_type Description: The specific type of a life event
--     * Slot: geolocation Description: The geolocation of a participant at birth
--     * Slot: t0_event Description: The T0 event used to specify the time of this life event
--     * Slot: start Description: The start time of this life event, relative to the T0 event
--     * Slot: duration Description: The duration of this life event
--     * Slot: time_unit Description: The time unit used to measure the start and duration of this life event
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "SpecimenProcessing" Description: ""
--     * Slot: type Description: 
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CellIsolationProcessing" Description: ""
--     * Slot: tissue_processing Description: Enzymatic digestion and/or physical methods used to isolate cells from sample
--     * Slot: cell_subset Description: Commonly-used designation of isolated cell population
--     * Slot: cell_phenotype Description: List of cellular markers and their expression levels used to isolate the cell population
--     * Slot: cell_species Description: Binomial designation of the species from which the analyzed cells originate. Typically, this value should be identical to `species`, in which case it SHOULD NOT be set explicitly. However, there are valid experimental setups in which the two might differ, e.g., chimeric animal models. If set, this key will overwrite the `species` information for all lower layers of the schema.
--     * Slot: single_cell Description: TRUE if single cells were isolated into separate compartments
--     * Slot: cell_number Description: Total number of cells that went into the experiment
--     * Slot: cells_per_reaction Description: Number of cells for each biological replicate
--     * Slot: cell_storage Description: TRUE if cells were cryo-preserved between isolation and further processing
--     * Slot: cell_quality Description: Relative amount of viable cells after preparation and (if applicable) thawing
--     * Slot: cell_isolation Description: Description of the procedure used for marker-based isolation or enrich cells
--     * Slot: cell_processing_protocol Description: Description of the methods applied to the sample including cell preparation/ isolation/enrichment and nucleic acid extraction. This should closely mirror the Materials and methods section in the manuscript.
--     * Slot: type Description: 
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "LibraryPreparationProcessing" Description: ""
--     * Slot: template_class Description: The class of nucleic acid that was used as primary starting material for the following procedures
--     * Slot: template_quality Description: Description and results of the quality control performed on the template material
--     * Slot: template_amount Description: Amount of template that went into the process
--     * Slot: template_amount_unit Description: Unit of template amount
--     * Slot: library_generation_method Description: Generic type of library generation
--     * Slot: library_generation_protocol Description: Description of processes applied to substrate to obtain a library that is ready for sequencing
--     * Slot: library_generation_kit_version Description: When using a library generation protocol from a commercial provider, provide the protocol version number
--     * Slot: complete_sequences Description: To be considered `complete`, the procedure used for library construction MUST generate sequences that 1) include the first V gene codon that encodes the mature polypeptide chain (i.e. after the leader sequence) and 2) include the last complete codon of the J gene (i.e. 1 bp 5' of the J->C splice site) and 3) provide sequence information for all positions between 1) and 2). To be considered `complete & untemplated`, the sections of the sequences defined in points 1) to 3) of the previous sentence MUST be untemplated, i.e. MUST NOT overlap with the primers used in library preparation. `mixed` should only be used if the procedure used for library construction will likely produce multiple categories of sequences in the given experiment. It SHOULD NOT be used as a replacement of a NULL value.
--     * Slot: physical_linkage Description: In case an experimental setup is used that physically links nucleic acids derived from distinct `Rearrangements` before library preparation, this field describes the mode of that linkage. All `hetero_*` terms indicate that in case of paired-read sequencing, the two reads should be expected to map to distinct IG/TR loci. `*_head-head` refers to techniques that link the 5' ends of transcripts in a single-cell context. `*_tail-head` refers to techniques that link the 3' end of one transcript to the 5' end of another one in a single-cell context. This term does not provide any information whether a continuous reading-frame between the two is generated. `*_prelinked` refers to constructs in which the linkage was already present on the DNA level (e.g. scFv).
--     * Slot: type Description: 
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Assay" Description: ""
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: type Description: 
--     * Slot: assay_type Description: The specific type of an assay
--     * Slot: has_specified_output Description: output data item
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AIRRSequencingAssay" Description: ""
--     * Slot: repertoire_id Description: 
--     * Slot: sequence_files Description: 
--     * Slot: sequencing_run_id Description: ID of sequencing run assigned by the sequencing facility
--     * Slot: total_reads_passing_qc_filter Description: Number of usable reads for analysis
--     * Slot: sequencing_platform Description: Designation of sequencing instrument used
--     * Slot: sequencing_facility Description: Name and address of sequencing facility
--     * Slot: sequencing_run_date Description: Date of sequencing run
--     * Slot: sequencing_kit Description: Name, manufacturer, order and lot numbers of sequencing kit
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: type Description: 
--     * Slot: assay_type Description: The specific type of an assay
--     * Slot: has_specified_output Description: output data item
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: sequencing_files_sequencing_data_id Description: Set of sequencing files produced by the sequencing run
-- # Class: "TCellReceptorEpitopeBindingAssay" Description: ""
--     * Slot: mhc_evidence Description: Evidence code for MHC restriction
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: type Description: 
--     * Slot: assay_type Description: The specific type of an assay
--     * Slot: has_specified_output Description: output data item
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: measurement_category Description: The measurement result category
-- # Class: "AntibodyAntigenBindingAssay" Description: ""
--     * Slot: specimen Description: The specimen that was input for an assay
--     * Slot: type Description: 
--     * Slot: assay_type Description: The specific type of an assay
--     * Slot: has_specified_output Description: output data item
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "DataItem" Description: ""
--     * Slot: id Description: 
-- # Class: "MeasurementDatum" Description: ""
--     * Slot: id Description: 
--     * Slot: measurement_value Description: The measurement result value
--     * Slot: measurement_unit Description: The measurement result value unit
-- # Class: "MeasurementCategory" Description: ""
--     * Slot: id Description: 
--     * Slot: measurement_category Description: The measurement result category
-- # Class: "TCellReceptorEpitopeSpecificityMeasurement" Description: ""
--     * Slot: id Description: 
--     * Slot: measurement_category Description: The measurement result category
-- # Class: "DataSet" Description: ""
--     * Slot: id Description: 
-- # Class: "AKDataItem" Description: "data item with an akc_id"
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AKDataSet" Description: ""
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "SequenceData" Description: "sequence data items are given an akc_id"
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AIRRSequencingData" Description: ""
--     * Slot: sequencing_data_id Description: Persistent identifier of raw data stored in an archive (e.g. INSDC run ID). Data archive should  be identified in the CURIE prefix.
--     * Slot: file_type Description: File format for the raw reads or sequences
--     * Slot: filename Description: File name for the raw reads or sequences. The first file in paired-read sequencing.
--     * Slot: read_direction Description: Read direction for the raw reads or sequences. The first file in paired-read sequencing.
--     * Slot: read_length Description: Read length in bases for the first file in paired-read sequencing
--     * Slot: paired_filename Description: File name for the second file in paired-read sequencing
--     * Slot: paired_read_direction Description: Read direction for the second file in paired-read sequencing
--     * Slot: paired_read_length Description: Read length in bases for the second file in paired-read sequencing
--     * Slot: index_filename Description: File name for the index file
--     * Slot: index_length Description: Read length in bases for the index file
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AIRRSequenceAnnotationData" Description: "annotated VDJ sequence data"
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AIRRGenotypeData" Description: ""
--     * Slot: receptor_genotype_set_id Description: A unique identifier for this Receptor Genotype Set, typically generated by the repository  hosting the schema, for example from the underlying ID of the database record.
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "RNATranscriptomeData" Description: ""
--     * Slot: type Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "DataTransformation" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "InputOutputDataMap" Description: ""
--     * Slot: id Description: 
--     * Slot: data_transformation Description: a process that transforms input data into output data
--     * Slot: has_specified_input Description: input data item
--     * Slot: has_specified_output Description: output data item
-- # Class: "Conclusion" Description: ""
--     * Slot: result Description: The content of the conclusion
--     * Slot: data_location_type Description: The type of location where data was found, e.g. figure, table
--     * Slot: data_location_value Description: An identifier for the location of the data, e.g. figure 2
--     * Slot: organism Description: The type of organism that the conclusion is about
--     * Slot: experiment_type Description: The type of experiment that supports the conclusion
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ImmuneSystem" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Chain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ChainInferences" Description: ""
--     * Slot: id Description: 
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
-- # Class: "CanonicalAlphaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalBetaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalDeltaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalGammaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalHeavyChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalKappaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CanonicalLambdaChain" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AlphaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "BetaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "DeltaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "GammaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "KappaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "LambdaChain" Description: ""
--     * Slot: infer_vdj_sequence Description: Inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence Description: Hash of the inferred complete VDJ nucleotide sequence.
--     * Slot: infer_vdj_sequence_aa Description: Translation of inferred complete VDJ nucleotide sequence.
--     * Slot: hash_infer_vdj_sequence_aa Description: Hash of the translation of inferred complete VDJ nucleotide sequence.
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: v_gene Description: V gene designation for the chain
--     * Slot: v_subgroup Description: V gene subgroup/family designation for the chain
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: j_gene Description: J gene designation for the chain
--     * Slot: j_subgroup Description: J gene subgroup/family designation for the chain
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ImmuneReceptor" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "TCellReceptor" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AlphaBetaTCR" Description: ""
--     * Slot: tra_chain Description: T cell receptor alpha chain
--     * Slot: trb_chain Description: T cell receptor beta chain
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "GammaDeltaTCR" Description: ""
--     * Slot: trg_chain Description: T cell receptor gamma chain
--     * Slot: trd_chain Description: T cell receptor delta chain
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "BCellReceptor" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyKappaBCR" Description: ""
--     * Slot: igh_chain Description: IG heavy chain
--     * Slot: igk_chain Description: IG kappa light chain
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyLambdaBCR" Description: ""
--     * Slot: igh_chain Description: IG heavy chain
--     * Slot: igl_chain Description: IG lambda light chain
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: paired_chain Description: Flag to indicate the receptor object has both chains defined
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Epitope" Description: ""
--     * Slot: epitope_ref Description: CURIE identifiers for external epitope records
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "PeptidicEpitope" Description: ""
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: modifications Description: Post-translational modifications to the epitope peptide sequence
--     * Slot: epitope_ref Description: CURIE identifiers for external epitope records
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "DiscontinuousEpitope" Description: ""
--     * Slot: positional_residues Description: Numbered amino acid residues of a conformational epitope
--     * Slot: epitope_ref Description: CURIE identifiers for external epitope records
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "NonPeptidicEpitope" Description: ""
--     * Slot: epitope_name Description: Name of the non-peptidic epitope
--     * Slot: epitope_ref Description: CURIE identifiers for external epitope records
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Antigen" Description: ""
--     * Slot: source_molecule Description: The exact protein or other molecule that this antigen represents (e.g., the exact mutated protein)
--     * Slot: source_molecule_iri Description: The IRI for the source_molecule
--     * Slot: parent_molecule Description: The parent group of the protein or other molecule that this antigen represents, that the source_molecule was derived from
--     * Slot: parent_molecule_iri Description: The IRI for the parent_molecule
--     * Slot: source_species Description: The name of the species that the source molecule comes from
--     * Slot: source_species_iri Description: The IRI for the source_species
--     * Slot: source_organism Description: The name of the organism that the source molecule comes from (e.g., a specific strain)
--     * Slot: source_organism_iri Description: The IRI for the source_organism
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "MajorHistocompatibilityComplex" Description: ""
--     * Slot: mhc_ref Description: MHC Restriction Ontology term id
--     * Slot: mhc_class Description: Class of the major histocompatibility complex
--     * Slot: mhc_label Description: Human-readable label of the major histocompatibility complex
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyKappaBCRAntigenComplex" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: hk_bcr Description: heavy/kappa B cell receptor
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyLambdaBCRAntigenComplex" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: hl_bcr Description: heavy/lambda B cell receptor
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AlphaBetaTCRpMHCComplex" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: ab_tcr Description: alpha/beta T cell receptor
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "GammaDeltaTCRpMHCComplex" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: gd_tcr Description: gamma/delta T cell receptor
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ChainComposite" Description: ""
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AlphaChainComposite" Description: ""
--     * Slot: tra_akc_id Description: 
--     * Slot: tra_sequence Description: 
--     * Slot: tra_sequence_aa Description: 
--     * Slot: tra_v_call Description: 
--     * Slot: tra_v_gene Description: 
--     * Slot: tra_v_subgroup Description: 
--     * Slot: tra_j_call Description: 
--     * Slot: tra_j_gene Description: 
--     * Slot: tra_j_subgroup Description: 
--     * Slot: tra_c_call Description: 
--     * Slot: tra_junction_aa Description: 
--     * Slot: tra_cdr1_aa Description: 
--     * Slot: tra_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "BetaChainComposite" Description: ""
--     * Slot: trb_akc_id Description: 
--     * Slot: trb_sequence Description: 
--     * Slot: trb_sequence_aa Description: 
--     * Slot: trb_v_call Description: 
--     * Slot: trb_v_gene Description: 
--     * Slot: trb_v_subgroup Description: 
--     * Slot: trb_d_call Description: 
--     * Slot: trb_j_call Description: 
--     * Slot: trb_j_gene Description: 
--     * Slot: trb_j_subgroup Description: 
--     * Slot: trb_c_call Description: 
--     * Slot: trb_junction_aa Description: 
--     * Slot: trb_cdr1_aa Description: 
--     * Slot: trb_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "DeltaChainComposite" Description: ""
--     * Slot: trd_akc_id Description: 
--     * Slot: trd_sequence Description: 
--     * Slot: trd_sequence_aa Description: 
--     * Slot: trd_v_call Description: 
--     * Slot: trd_v_gene Description: 
--     * Slot: trd_v_subgroup Description: 
--     * Slot: trd_d_call Description: 
--     * Slot: trd_j_call Description: 
--     * Slot: trd_j_gene Description: 
--     * Slot: trd_j_subgroup Description: 
--     * Slot: trd_c_call Description: 
--     * Slot: trd_junction_aa Description: 
--     * Slot: trd_cdr1_aa Description: 
--     * Slot: trd_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "GammaChainComposite" Description: ""
--     * Slot: trg_akc_id Description: 
--     * Slot: trg_sequence Description: 
--     * Slot: trg_sequence_aa Description: 
--     * Slot: trg_v_call Description: 
--     * Slot: trg_v_gene Description: 
--     * Slot: trg_v_subgroup Description: 
--     * Slot: trg_j_call Description: 
--     * Slot: trg_j_gene Description: 
--     * Slot: trg_j_subgroup Description: 
--     * Slot: trg_c_call Description: 
--     * Slot: trg_junction_aa Description: 
--     * Slot: trg_cdr1_aa Description: 
--     * Slot: trg_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "AlphaBetaTCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: tra_akc_id Description: 
--     * Slot: tra_sequence Description: 
--     * Slot: tra_sequence_aa Description: 
--     * Slot: tra_v_call Description: 
--     * Slot: tra_v_gene Description: 
--     * Slot: tra_v_subgroup Description: 
--     * Slot: tra_j_call Description: 
--     * Slot: tra_j_gene Description: 
--     * Slot: tra_j_subgroup Description: 
--     * Slot: tra_c_call Description: 
--     * Slot: tra_junction_aa Description: 
--     * Slot: tra_cdr1_aa Description: 
--     * Slot: tra_cdr2_aa Description: 
--     * Slot: trb_akc_id Description: 
--     * Slot: trb_sequence Description: 
--     * Slot: trb_sequence_aa Description: 
--     * Slot: trb_v_call Description: 
--     * Slot: trb_v_gene Description: 
--     * Slot: trb_v_subgroup Description: 
--     * Slot: trb_d_call Description: 
--     * Slot: trb_j_call Description: 
--     * Slot: trb_j_gene Description: 
--     * Slot: trb_j_subgroup Description: 
--     * Slot: trb_c_call Description: 
--     * Slot: trb_junction_aa Description: 
--     * Slot: trb_cdr1_aa Description: 
--     * Slot: trb_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "GammaDeltaTCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: trg_akc_id Description: 
--     * Slot: trg_sequence Description: 
--     * Slot: trg_sequence_aa Description: 
--     * Slot: trg_v_call Description: 
--     * Slot: trg_v_gene Description: 
--     * Slot: trg_v_subgroup Description: 
--     * Slot: trg_j_call Description: 
--     * Slot: trg_j_gene Description: 
--     * Slot: trg_j_subgroup Description: 
--     * Slot: trg_c_call Description: 
--     * Slot: trg_junction_aa Description: 
--     * Slot: trg_cdr1_aa Description: 
--     * Slot: trg_cdr2_aa Description: 
--     * Slot: trd_akc_id Description: 
--     * Slot: trd_sequence Description: 
--     * Slot: trd_sequence_aa Description: 
--     * Slot: trd_v_call Description: 
--     * Slot: trd_v_gene Description: 
--     * Slot: trd_v_subgroup Description: 
--     * Slot: trd_d_call Description: 
--     * Slot: trd_j_call Description: 
--     * Slot: trd_j_gene Description: 
--     * Slot: trd_j_subgroup Description: 
--     * Slot: trd_c_call Description: 
--     * Slot: trd_junction_aa Description: 
--     * Slot: trd_cdr1_aa Description: 
--     * Slot: trd_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "HeavyChainComposite" Description: ""
--     * Slot: igh_akc_id Description: 
--     * Slot: igh_sequence Description: 
--     * Slot: igh_sequence_aa Description: 
--     * Slot: igh_v_call Description: 
--     * Slot: igh_v_gene Description: 
--     * Slot: igh_v_subgroup Description: 
--     * Slot: igh_d_call Description: 
--     * Slot: igh_j_call Description: 
--     * Slot: igh_j_gene Description: 
--     * Slot: igh_j_subgroup Description: 
--     * Slot: igh_c_call Description: 
--     * Slot: igh_junction_aa Description: 
--     * Slot: igh_cdr1_aa Description: 
--     * Slot: igh_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "KappaChainComposite" Description: ""
--     * Slot: igk_akc_id Description: 
--     * Slot: igk_sequence Description: 
--     * Slot: igk_sequence_aa Description: 
--     * Slot: igk_v_call Description: 
--     * Slot: igk_v_gene Description: 
--     * Slot: igk_v_subgroup Description: 
--     * Slot: igk_j_call Description: 
--     * Slot: igk_j_gene Description: 
--     * Slot: igk_j_subgroup Description: 
--     * Slot: igk_c_call Description: 
--     * Slot: igk_junction_aa Description: 
--     * Slot: igk_cdr1_aa Description: 
--     * Slot: igk_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "LambdaChainComposite" Description: ""
--     * Slot: igl_akc_id Description: 
--     * Slot: igl_sequence Description: 
--     * Slot: igl_sequence_aa Description: 
--     * Slot: igl_v_call Description: 
--     * Slot: igl_v_gene Description: 
--     * Slot: igl_v_subgroup Description: 
--     * Slot: igl_j_call Description: 
--     * Slot: igl_j_gene Description: 
--     * Slot: igl_j_subgroup Description: 
--     * Slot: igl_c_call Description: 
--     * Slot: igl_junction_aa Description: 
--     * Slot: igl_cdr1_aa Description: 
--     * Slot: igl_cdr2_aa Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "HeavyKappaBCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: igh_akc_id Description: 
--     * Slot: igh_sequence Description: 
--     * Slot: igh_sequence_aa Description: 
--     * Slot: igh_v_call Description: 
--     * Slot: igh_v_gene Description: 
--     * Slot: igh_v_subgroup Description: 
--     * Slot: igh_d_call Description: 
--     * Slot: igh_j_call Description: 
--     * Slot: igh_j_gene Description: 
--     * Slot: igh_j_subgroup Description: 
--     * Slot: igh_c_call Description: 
--     * Slot: igh_junction_aa Description: 
--     * Slot: igh_cdr1_aa Description: 
--     * Slot: igh_cdr2_aa Description: 
--     * Slot: igk_akc_id Description: 
--     * Slot: igk_sequence Description: 
--     * Slot: igk_sequence_aa Description: 
--     * Slot: igk_v_call Description: 
--     * Slot: igk_v_gene Description: 
--     * Slot: igk_v_subgroup Description: 
--     * Slot: igk_j_call Description: 
--     * Slot: igk_j_gene Description: 
--     * Slot: igk_j_subgroup Description: 
--     * Slot: igk_c_call Description: 
--     * Slot: igk_junction_aa Description: 
--     * Slot: igk_cdr1_aa Description: 
--     * Slot: igk_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "HeavyLambdaBCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: igh_akc_id Description: 
--     * Slot: igh_sequence Description: 
--     * Slot: igh_sequence_aa Description: 
--     * Slot: igh_v_call Description: 
--     * Slot: igh_v_gene Description: 
--     * Slot: igh_v_subgroup Description: 
--     * Slot: igh_d_call Description: 
--     * Slot: igh_j_call Description: 
--     * Slot: igh_j_gene Description: 
--     * Slot: igh_j_subgroup Description: 
--     * Slot: igh_c_call Description: 
--     * Slot: igh_junction_aa Description: 
--     * Slot: igh_cdr1_aa Description: 
--     * Slot: igh_cdr2_aa Description: 
--     * Slot: igl_akc_id Description: 
--     * Slot: igl_sequence Description: 
--     * Slot: igl_sequence_aa Description: 
--     * Slot: igl_v_call Description: 
--     * Slot: igl_v_gene Description: 
--     * Slot: igl_v_subgroup Description: 
--     * Slot: igl_j_call Description: 
--     * Slot: igl_j_gene Description: 
--     * Slot: igl_j_subgroup Description: 
--     * Slot: igl_c_call Description: 
--     * Slot: igl_junction_aa Description: 
--     * Slot: igl_cdr1_aa Description: 
--     * Slot: igl_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "PairedAlphaBetaTCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: tra_akc_id Description: 
--     * Slot: tra_sequence Description: 
--     * Slot: tra_sequence_aa Description: 
--     * Slot: tra_v_call Description: 
--     * Slot: tra_v_gene Description: 
--     * Slot: tra_v_subgroup Description: 
--     * Slot: tra_j_call Description: 
--     * Slot: tra_j_gene Description: 
--     * Slot: tra_j_subgroup Description: 
--     * Slot: tra_c_call Description: 
--     * Slot: tra_junction_aa Description: 
--     * Slot: tra_cdr1_aa Description: 
--     * Slot: tra_cdr2_aa Description: 
--     * Slot: trb_akc_id Description: 
--     * Slot: trb_sequence Description: 
--     * Slot: trb_sequence_aa Description: 
--     * Slot: trb_v_call Description: 
--     * Slot: trb_v_gene Description: 
--     * Slot: trb_v_subgroup Description: 
--     * Slot: trb_d_call Description: 
--     * Slot: trb_j_call Description: 
--     * Slot: trb_j_gene Description: 
--     * Slot: trb_j_subgroup Description: 
--     * Slot: trb_c_call Description: 
--     * Slot: trb_junction_aa Description: 
--     * Slot: trb_cdr1_aa Description: 
--     * Slot: trb_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "PairedGammaDeltaTCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: mhc Description: Major histocompatibility complex
--     * Slot: trg_akc_id Description: 
--     * Slot: trg_sequence Description: 
--     * Slot: trg_sequence_aa Description: 
--     * Slot: trg_v_call Description: 
--     * Slot: trg_v_gene Description: 
--     * Slot: trg_v_subgroup Description: 
--     * Slot: trg_j_call Description: 
--     * Slot: trg_j_gene Description: 
--     * Slot: trg_j_subgroup Description: 
--     * Slot: trg_c_call Description: 
--     * Slot: trg_junction_aa Description: 
--     * Slot: trg_cdr1_aa Description: 
--     * Slot: trg_cdr2_aa Description: 
--     * Slot: trd_akc_id Description: 
--     * Slot: trd_sequence Description: 
--     * Slot: trd_sequence_aa Description: 
--     * Slot: trd_v_call Description: 
--     * Slot: trd_v_gene Description: 
--     * Slot: trd_v_subgroup Description: 
--     * Slot: trd_d_call Description: 
--     * Slot: trd_j_call Description: 
--     * Slot: trd_j_gene Description: 
--     * Slot: trd_j_subgroup Description: 
--     * Slot: trd_c_call Description: 
--     * Slot: trd_junction_aa Description: 
--     * Slot: trd_cdr1_aa Description: 
--     * Slot: trd_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "PairedHeavyKappaBCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: igh_akc_id Description: 
--     * Slot: igh_sequence Description: 
--     * Slot: igh_sequence_aa Description: 
--     * Slot: igh_v_call Description: 
--     * Slot: igh_v_gene Description: 
--     * Slot: igh_v_subgroup Description: 
--     * Slot: igh_d_call Description: 
--     * Slot: igh_j_call Description: 
--     * Slot: igh_j_gene Description: 
--     * Slot: igh_j_subgroup Description: 
--     * Slot: igh_c_call Description: 
--     * Slot: igh_junction_aa Description: 
--     * Slot: igh_cdr1_aa Description: 
--     * Slot: igh_cdr2_aa Description: 
--     * Slot: igk_akc_id Description: 
--     * Slot: igk_sequence Description: 
--     * Slot: igk_sequence_aa Description: 
--     * Slot: igk_v_call Description: 
--     * Slot: igk_v_gene Description: 
--     * Slot: igk_v_subgroup Description: 
--     * Slot: igk_j_call Description: 
--     * Slot: igk_j_gene Description: 
--     * Slot: igk_j_subgroup Description: 
--     * Slot: igk_c_call Description: 
--     * Slot: igk_junction_aa Description: 
--     * Slot: igk_cdr1_aa Description: 
--     * Slot: igk_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "PairedHeavyLambdaBCRComplexComposite" Description: ""
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: epitope Description: Epitope of an antigen, which can be recognized by a T cell receptor or antibody
--     * Slot: igh_akc_id Description: 
--     * Slot: igh_sequence Description: 
--     * Slot: igh_sequence_aa Description: 
--     * Slot: igh_v_call Description: 
--     * Slot: igh_v_gene Description: 
--     * Slot: igh_v_subgroup Description: 
--     * Slot: igh_d_call Description: 
--     * Slot: igh_j_call Description: 
--     * Slot: igh_j_gene Description: 
--     * Slot: igh_j_subgroup Description: 
--     * Slot: igh_c_call Description: 
--     * Slot: igh_junction_aa Description: 
--     * Slot: igh_cdr1_aa Description: 
--     * Slot: igh_cdr2_aa Description: 
--     * Slot: igl_akc_id Description: 
--     * Slot: igl_sequence Description: 
--     * Slot: igl_sequence_aa Description: 
--     * Slot: igl_v_call Description: 
--     * Slot: igl_v_gene Description: 
--     * Slot: igl_v_subgroup Description: 
--     * Slot: igl_j_call Description: 
--     * Slot: igl_j_gene Description: 
--     * Slot: igl_j_subgroup Description: 
--     * Slot: igl_c_call Description: 
--     * Slot: igl_junction_aa Description: 
--     * Slot: igl_cdr1_aa Description: 
--     * Slot: igl_cdr2_aa Description: 
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
--     * Slot: species Description: Binomial designation of subject's species
-- # Class: "Model" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ConceptualModel" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "CommunicativeModel" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ModelSpecification" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ModelingFramework" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "Simulation" Description: ""
--     * Slot: name Description: A human-readable name for a thing
--     * Slot: description Description: A human-readable description for a thing
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "SimilarityCalculation" Description: ""
--     * Slot: chain_domain Description: Immune receptor chain element in binary relation domain
--     * Slot: chain_codomain Description: Immune receptor chain element in binary relation codomain
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "ChainSimilarity" Description: ""
--     * Slot: chain_similarity_type Description: Type of similarity calculation between two immune receptor chains
--     * Slot: chain_domain Description: Immune receptor chain element in binary relation domain
--     * Slot: chain_codomain Description: Immune receptor chain element in binary relation codomain
--     * Slot: akc_id Description: A unique identifier for a thing in the AKC.
-- # Class: "SummaryStatistics" Description: ""
--     * Slot: id Description: 
--     * Slot: host_species Description: 
--     * Slot: receptor_key Description: Receptor type
--     * Slot: num_of_complexes Description: 
--     * Slot: num_of_receptors Description: 
--     * Slot: num_of_paired_chains Description: 
--     * Slot: num_of_alpha_chains Description: 
--     * Slot: num_of_beta_chains Description: 
--     * Slot: num_of_gamma_chains Description: 
--     * Slot: num_of_delta_chains Description: 
--     * Slot: num_of_heavy_chains Description: 
--     * Slot: num_of_kappa_chains Description: 
--     * Slot: num_of_lambda_chains Description: 
--     * Slot: num_of_antigens Description: 
--     * Slot: num_of_epitopes Description: 
--     * Slot: num_of_epitope_antigens Description: 
--     * Slot: num_of_assays Description: 
--     * Slot: num_of_investigations Description: 
--     * Slot: num_of_participants Description: 
--     * Slot: num_of_specimens Description: 
-- # Class: "TimePoint" Description: ""
--     * Slot: id Description: 
--     * Slot: time_point_label Description: Informative label for the time point
--     * Slot: time_point_value Description: Value of the time point
--     * Slot: time_point_unit Description: Unit of the time point
-- # Class: "Acknowledgement" Description: ""
--     * Slot: acknowledgement_id Description: unique identifier of this Acknowledgement within the file
--     * Slot: individual_full_name Description: Full name of individual
--     * Slot: institution_name Description: Individual's department and institution name
--     * Slot: orcid_id Description: Individual's ORCID identifier
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
--     * Slot: GermlineSet_germline_set_id Description: Autocreated FK slot
-- # Class: "RearrangedSequence" Description: ""
--     * Slot: sequence_id Description: 
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: derivation Description: The class of nucleic acid that was used as primary starting material
--     * Slot: observation_type Description: The type of observation from which this sequence was drawn, such as direct sequencing or  inference from repertoire sequencing data.
--     * Slot: curation Description: 
--     * Slot: repository_name Description: 
--     * Slot: repository_ref Description: Queryable id or accession number of the sequence published by the repository
--     * Slot: deposited_version Description: Version number of the sequence within the repository
--     * Slot: sequence_start Description: 
--     * Slot: sequence_end Description: 
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
-- # Class: "UnrearrangedSequence" Description: ""
--     * Slot: sequence_id Description: 
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: curation Description: 
--     * Slot: repository_name Description: 
--     * Slot: repository_ref Description: Queryable id or accession number of the sequence published by the repository
--     * Slot: patch_no Description: Genome assembly patch number in which this gene was determined
--     * Slot: gff_seqid Description: Sequence (from the assembly) of a window including the gene and preferably also the promoter region.
--     * Slot: gff_start Description: Genomic co-ordinates of the start of the sequence of interest described in this record in  Ensemble GFF version 3.
--     * Slot: gff_end Description: Genomic co-ordinates of the end of the sequence of interest described in this record in  Ensemble GFF version 3.
--     * Slot: strand Description: sense (+ or -)
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
-- # Class: "SequenceDelineationV" Description: ""
--     * Slot: sequence_delineation_id Description: Unique identifier of this SequenceDelineationV within the file. Typically, generated by the  repository hosting the record.
--     * Slot: delineation_scheme Description: Name of the delineation scheme
--     * Slot: unaligned_sequence Description: entire V-sequence covered by this delineation
--     * Slot: aligned_sequence Description: Aligned sequence if this delineation provides an alignment. An aligned sequence should always be  provided for IMGT delineations.
--     * Slot: fwr1_start Description: 
--     * Slot: fwr1_end Description: 
--     * Slot: cdr1_start Description: 
--     * Slot: cdr1_end Description: 
--     * Slot: fwr2_start Description: 
--     * Slot: fwr2_end Description: 
--     * Slot: cdr2_start Description: 
--     * Slot: cdr2_end Description: 
--     * Slot: fwr3_start Description: 
--     * Slot: fwr3_end Description: 
--     * Slot: cdr3_start Description: 
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
-- # Class: "AlleleDescription" Description: ""
--     * Slot: allele_description_id Description: Unique identifier of this AlleleDescription within the file. Typically, generated by the  repository hosting the record.
--     * Slot: allele_description_ref Description: Unique reference to the allele description, in standardized form (Repo:Label:Version)
--     * Slot: maintainer Description: Maintainer of this sequence record
--     * Slot: lab_address Description: 
--     * Slot: release_version Description: 
--     * Slot: release_date Description: Date of this release
--     * Slot: release_description Description: Brief descriptive notes of the reason for this release and the changes embodied
--     * Slot: label Description: 
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: coding_sequence Description: Nucleotide sequence of the core coding region, such as the coding region of a D-, J- or C- gene  or the coding region of a V-gene excluding the leader.
--     * Slot: locus Description: 
--     * Slot: chromosome Description: chromosome on which the gene is located
--     * Slot: sequence_type Description: Sequence type (V, D, J, C)
--     * Slot: functional Description: True if the gene is functional, false if it is a pseudogene
--     * Slot: inference_type Description: Type of inference(s) from which this gene sequence was inferred
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: species_subgroup Description: Race, strain or other species subgroup to which this subject belongs
--     * Slot: species_subgroup_type Description: 
--     * Slot: status Description: Status of record, assumed active if the field is not present
--     * Slot: subgroup_designation Description: Identifier of the gene subgroup or clade, as (and if) defined
--     * Slot: gene_designation Description: Gene number or other identifier, as (and if) defined
--     * Slot: allele_designation Description: 
--     * Slot: allele_similarity_cluster_designation Description: ID of the similarity cluster used in this germline set, if designated
--     * Slot: allele_similarity_cluster_member_id Description: Membership ID of the allele within the similarity cluster, if a cluster is designated
--     * Slot: j_codon_frame Description: Codon position of the first nucleotide in the 'coding_sequence' field. Mandatory for J genes.  Not used for V or D genes. '1' means the sequence is in-frame, '2' means that the first bp is  missing from the first codon, and '3' means that the first 2 bp are missing.
--     * Slot: gene_start Description: Co-ordinate in the sequence field of the first nucleotide in the coding_sequence field.
--     * Slot: gene_end Description: Co-ordinate in the sequence field of the last gene-coding nucleotide in the coding_sequence field.
--     * Slot: utr_5_prime_start Description: Start co-ordinate in the sequence field of the 5 prime UTR (V-genes only).
--     * Slot: utr_5_prime_end Description: End co-ordinate in the sequence field of the 5 prime UTR (V-genes only).
--     * Slot: leader_1_start Description: Start co-ordinate in the sequence field of L-PART1 (V-genes only).
--     * Slot: leader_1_end Description: End co-ordinate in the sequence field of L-PART1 (V-genes only).
--     * Slot: leader_2_start Description: Start co-ordinate in the sequence field of L-PART2 (V-genes only).
--     * Slot: leader_2_end Description: End co-ordinate in the sequence field of L-PART2 (V-genes only).
--     * Slot: v_rs_start Description: Start co-ordinate in the sequence field of the V recombination site (V-genes only).
--     * Slot: v_rs_end Description: End co-ordinate in the sequence field of the V recombination site (V-genes only).
--     * Slot: d_rs_3_prime_start Description: Start co-ordinate in the sequence field of the 3 prime D recombination site (D-genes only).
--     * Slot: d_rs_3_prime_end Description: End co-ordinate in the sequence field of the 3 prime D recombination site (D-genes only).
--     * Slot: d_rs_5_prime_start Description: Start co-ordinate in the sequence field of the 5 prime D recombination site (D-genes only).
--     * Slot: d_rs_5_prime_end Description: End co-ordinate in the sequence field of 5 the prime D recombination site (D-genes only).
--     * Slot: j_cdr3_end Description: In the case of a J-gene, the co-ordinate in the sequence field of the first nucelotide of the  conserved PHE or TRP (IMGT codon position 118).
--     * Slot: j_rs_start Description: Start co-ordinate in the sequence field of J recombination site (J-genes only).
--     * Slot: j_rs_end Description: End co-ordinate in the sequence field of J recombination site (J-genes only).
--     * Slot: j_donor_splice Description: Co-ordinate in the sequence field of the final 3' nucleotide of the J-REGION (J-genes only).
--     * Slot: curation Description: 
--     * Slot: GermlineSet_germline_set_id Description: Autocreated FK slot
-- # Class: "GermlineSet" Description: ""
--     * Slot: germline_set_id Description: Unique identifier of the GermlineSet within this file. Typically, generated by the  repository hosting the record.
--     * Slot: author Description: Corresponding author
--     * Slot: lab_name Description: 
--     * Slot: lab_address Description: 
--     * Slot: release_version Description: 
--     * Slot: release_description Description: Brief descriptive notes of the reason for this release and the changes embodied
--     * Slot: release_date Description: Date of this release
--     * Slot: germline_set_name Description: descriptive name of this germline set
--     * Slot: germline_set_ref Description: 
--     * Slot: pub_ids Description: 
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: species_subgroup Description: Race, strain or other species subgroup to which this subject belongs
--     * Slot: species_subgroup_type Description: 
--     * Slot: locus Description: 
--     * Slot: curation Description: 
-- # Class: "GenotypeSet" Description: ""
--     * Slot: receptor_genotype_set_id Description: A unique identifier for this Receptor Genotype Set, typically generated by the repository  hosting the schema, for example from the underlying ID of the database record.
-- # Class: "Genotype" Description: ""
--     * Slot: receptor_genotype_id Description: A unique identifier within the file for this Receptor Genotype, typically generated by the  repository hosting the schema, for example from the underlying ID of the database record.
--     * Slot: locus Description: 
--     * Slot: inference_process Description: Information on how the genotype was acquired. Controlled vocabulary.
--     * Slot: AIRRGenotypeData_akc_id Description: Autocreated FK slot
--     * Slot: GenotypeSet_receptor_genotype_set_id Description: Autocreated FK slot
-- # Class: "DocumentedAllele" Description: ""
--     * Slot: id Description: 
--     * Slot: label Description: 
--     * Slot: germline_set_ref Description: 
--     * Slot: phasing Description: Chromosomal phasing indicator. Alleles with the same value are inferred to be located on the  same chromosome.
--     * Slot: Genotype_receptor_genotype_id Description: Autocreated FK slot
-- # Class: "UndocumentedAllele" Description: ""
--     * Slot: id Description: 
--     * Slot: allele_name Description: Allele name as allocated by the inference pipeline
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: phasing Description: Chromosomal phasing indicator. Alleles with the same value are inferred to be located on the  same chromosome.
--     * Slot: Genotype_receptor_genotype_id Description: Autocreated FK slot
-- # Class: "DeletedGene" Description: ""
--     * Slot: id Description: 
--     * Slot: label Description: 
--     * Slot: germline_set_ref Description: 
--     * Slot: phasing Description: Chromosomal phasing indicator. Alleles with the same value are inferred to be located on the  same chromosome.
--     * Slot: Genotype_receptor_genotype_id Description: Autocreated FK slot
-- # Class: "MHCGenotypeSet" Description: ""
--     * Slot: mhc_genotype_set_id Description: A unique identifier for this MHCGenotypeSet
-- # Class: "MHCGenotype" Description: ""
--     * Slot: mhc_genotype_id Description: A unique identifier for this MHCGenotype, assumed to be unique in the context of the study
--     * Slot: mhc_class Description: Class of the major histocompatibility complex
--     * Slot: mhc_genotyping_method Description: Information on how the genotype was determined. The content of this field should come from a list of recommended terms provided in the AIRR Schema documentation.
--     * Slot: MHCGenotypeSet_mhc_genotype_set_id Description: Autocreated FK slot
-- # Class: "MHCAllele" Description: ""
--     * Slot: allele_designation Description: 
--     * Slot: gene Description: The MHC gene to which the described allele belongs
--     * Slot: reference_set_ref Description: Repository and list from which it was taken (issuer/name/version)
--     * Slot: MHCGenotype_mhc_genotype_id Description: Autocreated FK slot
-- # Class: "SubjectGenotype" Description: ""
--     * Slot: id Description: 
--     * Slot: receptor_genotype_set_receptor_genotype_set_id Description: Immune receptor genotype set for this subject.
--     * Slot: mhc_genotype_set_mhc_genotype_set_id Description: MHC genotype set for this subject.
-- # Class: "Study" Description: ""
--     * Slot: study_id Description: Unique ID assigned by study registry such as one of the International Nucleotide Sequence Database Collaboration (INSDC) repositories.
--     * Slot: study_title Description: Descriptive study title
--     * Slot: study_type Description: Type of study design
--     * Slot: study_description Description: Generic study description
--     * Slot: inclusion_exclusion_criteria Description: List of criteria for inclusion/exclusion for the study
--     * Slot: grants Description: Funding agencies and grant numbers
--     * Slot: study_contact Description: Full contact information of the contact persons for this study This should include an e-mail address and a persistent identifier such as an ORCID ID.
--     * Slot: collected_by Description: Full contact information of the data collector, i.e. the person who is legally responsible for data collection and release. This should include an e-mail address and a persistent identifier such as an ORCID ID.
--     * Slot: lab_name Description: 
--     * Slot: lab_address Description: 
--     * Slot: submitted_by Description: Full contact information of the data depositor, i.e., the person submitting the data to a repository. This should include an e-mail address and a persistent identifier such as an ORCID ID. This is supposed to be a short-lived and technical role until the submission is relased.
--     * Slot: pub_ids Description: 
--     * Slot: adc_publish_date Description: Date the study was first published in the AIRR Data Commons.
--     * Slot: adc_update_date Description: Date the study data was updated in the AIRR Data Commons.
-- # Class: "Subject" Description: ""
--     * Slot: id Description: 
--     * Slot: subject_id Description: Subject ID assigned by submitter, unique within study. If possible, a persistent subject ID linked to an INSDC or similar repository study should be used.
--     * Slot: synthetic Description: TRUE for libraries in which the diversity has been synthetically generated (e.g. phage display)
--     * Slot: species Description: Binomial designation of subject's species
--     * Slot: sex Description: Biological sex of subject
--     * Slot: age_min Description: Specific age or lower boundary of age range.
--     * Slot: age_max Description: Upper boundary of age range or equal to age_min for specific age. This field should only be null if age_min is null.
--     * Slot: age_unit Description: Unit of age range
--     * Slot: age_event Description: Event in the study schedule to which `Age` refers. For NCBI BioSample this MUST be `sampling`. For other implementations submitters need to be aware that there is currently no mechanism to encode to potential delta between `Age event` and `Sample collection time`, hence the chosen events should be in temporal proximity.
--     * Slot: ancestry_population Description: Broad geographic origin of ancestry (continent)
--     * Slot: ethnicity Description: Ethnic group of subject (defined as cultural/language-based membership)
--     * Slot: race Description: Racial group of subject (as defined by NIH)
--     * Slot: strain_name Description: Non-human designation of the strain or breed of animal used
--     * Slot: linked_subjects Description: Subject ID to which `Relation type` refers
--     * Slot: link_type Description: Relation between subject and `linked_subjects`, can be genetic or environmental (e.g.exposure)
--     * Slot: genotype_id Description: 
-- # Class: "Diagnosis" Description: ""
--     * Slot: id Description: 
--     * Slot: study_group_description Description: Designation of study arm to which the subject is assigned to
--     * Slot: disease_diagnosis Description: Diagnosis of subject
--     * Slot: disease_length Description: Time duration between initial diagnosis and current intervention
--     * Slot: disease_stage Description: Stage of disease at current intervention
--     * Slot: prior_therapies Description: List of all relevant previous therapies applied to subject for treatment of `Diagnosis`
--     * Slot: immunogen Description: Antigen, vaccine or drug applied to subject at this intervention
--     * Slot: intervention Description: Description of intervention
--     * Slot: medical_history Description: Medical history of subject that is relevant to assess the course of disease and/or treatment
--     * Slot: Subject_id Description: Autocreated FK slot
-- # Class: "Sample" Description: ""
--     * Slot: id Description: 
--     * Slot: sample_id Description: Sample ID assigned by submitter, unique within study. If possible, a persistent sample ID linked to INSDC or similar repository study should be used.
--     * Slot: sample_type Description: The way the sample was obtained, e.g. fine-needle aspirate, organ harvest, peripheral venous puncture
--     * Slot: tissue Description: The actual tissue sampled, e.g. lymph node, liver, peripheral blood
--     * Slot: anatomic_site Description: The anatomic location of the tissue, e.g. Inguinal, femur
--     * Slot: disease_state_sample Description: Histopathologic evaluation of the sample
--     * Slot: collection_time_point_relative Description: Time point at which sample was taken, relative to `Collection time event`
--     * Slot: collection_time_point_relative_unit Description: Unit of Sample collection time
--     * Slot: collection_time_point_reference Description: Event in the study schedule to which `Sample collection time` relates to
--     * Slot: biomaterial_provider Description: Name and address of the entity providing the sample
-- # Class: "CellProcessing" Description: ""
--     * Slot: id Description: 
--     * Slot: tissue_processing Description: Enzymatic digestion and/or physical methods used to isolate cells from sample
--     * Slot: cell_subset Description: Commonly-used designation of isolated cell population
--     * Slot: cell_phenotype Description: List of cellular markers and their expression levels used to isolate the cell population
--     * Slot: cell_species Description: Binomial designation of the species from which the analyzed cells originate. Typically, this value should be identical to `species`, in which case it SHOULD NOT be set explicitly. However, there are valid experimental setups in which the two might differ, e.g., chimeric animal models. If set, this key will overwrite the `species` information for all lower layers of the schema.
--     * Slot: single_cell Description: TRUE if single cells were isolated into separate compartments
--     * Slot: cell_number Description: Total number of cells that went into the experiment
--     * Slot: cells_per_reaction Description: Number of cells for each biological replicate
--     * Slot: cell_storage Description: TRUE if cells were cryo-preserved between isolation and further processing
--     * Slot: cell_quality Description: Relative amount of viable cells after preparation and (if applicable) thawing
--     * Slot: cell_isolation Description: Description of the procedure used for marker-based isolation or enrich cells
--     * Slot: cell_processing_protocol Description: Description of the methods applied to the sample including cell preparation/ isolation/enrichment and nucleic acid extraction. This should closely mirror the Materials and methods section in the manuscript.
-- # Class: "PCRTarget" Description: ""
--     * Slot: id Description: 
--     * Slot: pcr_target_locus Description: Designation of the target locus. Note that this field uses a controlled vocubulary that is meant to provide a generic classification of the locus, not necessarily the correct designation according to a specific nomenclature.
--     * Slot: forward_pcr_primer_target_location Description: Position of the most distal nucleotide templated by the forward primer or primer mix
--     * Slot: reverse_pcr_primer_target_location Description: Position of the most proximal nucleotide templated by the reverse primer or primer mix
--     * Slot: LibraryPreparationProcessing_akc_id Description: Autocreated FK slot
--     * Slot: NucleicAcidProcessing_id Description: Autocreated FK slot
--     * Slot: SampleProcessing_sample_processing_id Description: Autocreated FK slot
-- # Class: "NucleicAcidProcessing" Description: ""
--     * Slot: id Description: 
--     * Slot: template_class Description: The class of nucleic acid that was used as primary starting material for the following procedures
--     * Slot: template_quality Description: Description and results of the quality control performed on the template material
--     * Slot: template_amount Description: Amount of template that went into the process
--     * Slot: template_amount_unit Description: Unit of template amount
--     * Slot: library_generation_method Description: Generic type of library generation
--     * Slot: library_generation_protocol Description: Description of processes applied to substrate to obtain a library that is ready for sequencing
--     * Slot: library_generation_kit_version Description: When using a library generation protocol from a commercial provider, provide the protocol version number
--     * Slot: complete_sequences Description: To be considered `complete`, the procedure used for library construction MUST generate sequences that 1) include the first V gene codon that encodes the mature polypeptide chain (i.e. after the leader sequence) and 2) include the last complete codon of the J gene (i.e. 1 bp 5' of the J->C splice site) and 3) provide sequence information for all positions between 1) and 2). To be considered `complete & untemplated`, the sections of the sequences defined in points 1) to 3) of the previous sentence MUST be untemplated, i.e. MUST NOT overlap with the primers used in library preparation. `mixed` should only be used if the procedure used for library construction will likely produce multiple categories of sequences in the given experiment. It SHOULD NOT be used as a replacement of a NULL value.
--     * Slot: physical_linkage Description: In case an experimental setup is used that physically links nucleic acids derived from distinct `Rearrangements` before library preparation, this field describes the mode of that linkage. All `hetero_*` terms indicate that in case of paired-read sequencing, the two reads should be expected to map to distinct IG/TR loci. `*_head-head` refers to techniques that link the 5' ends of transcripts in a single-cell context. `*_tail-head` refers to techniques that link the 3' end of one transcript to the 5' end of another one in a single-cell context. This term does not provide any information whether a continuous reading-frame between the two is generated. `*_prelinked` refers to constructs in which the linkage was already present on the DNA level (e.g. scFv).
-- # Class: "SequencingRun" Description: ""
--     * Slot: id Description: 
--     * Slot: sequencing_run_id Description: ID of sequencing run assigned by the sequencing facility
--     * Slot: total_reads_passing_qc_filter Description: Number of usable reads for analysis
--     * Slot: sequencing_platform Description: Designation of sequencing instrument used
--     * Slot: sequencing_facility Description: Name and address of sequencing facility
--     * Slot: sequencing_run_date Description: Date of sequencing run
--     * Slot: sequencing_kit Description: Name, manufacturer, order and lot numbers of sequencing kit
--     * Slot: sequencing_files_sequencing_data_id Description: Set of sequencing files produced by the sequencing run
-- # Class: "SequencingData" Description: ""
--     * Slot: sequencing_data_id Description: Persistent identifier of raw data stored in an archive (e.g. INSDC run ID). Data archive should  be identified in the CURIE prefix.
--     * Slot: file_type Description: File format for the raw reads or sequences
--     * Slot: filename Description: File name for the raw reads or sequences. The first file in paired-read sequencing.
--     * Slot: read_direction Description: Read direction for the raw reads or sequences. The first file in paired-read sequencing.
--     * Slot: read_length Description: Read length in bases for the first file in paired-read sequencing
--     * Slot: paired_filename Description: File name for the second file in paired-read sequencing
--     * Slot: paired_read_direction Description: Read direction for the second file in paired-read sequencing
--     * Slot: paired_read_length Description: Read length in bases for the second file in paired-read sequencing
--     * Slot: index_filename Description: File name for the index file
--     * Slot: index_length Description: Read length in bases for the index file
-- # Class: "DataProcessing" Description: ""
--     * Slot: data_processing_id Description: 
--     * Slot: primary_annotation Description: If true, indicates this is the primary or default data processing for the repertoire and its rearrangements. If false, indicates this is a secondary or additional data processing.
--     * Slot: software_versions Description: Version number and / or date, include company pipelines
--     * Slot: paired_reads_assembly Description: How paired end reads were assembled into a single receptor sequence
--     * Slot: quality_thresholds Description: How/if sequences were removed from (4) based on base quality scores
--     * Slot: primer_match_cutoffs Description: How primers were identified in the sequences, were they removed/masked/etc?
--     * Slot: collapsing_method Description: The method used for combining multiple sequences from (4) into a single sequence in (5)
--     * Slot: data_processing_protocols Description: General description of how QC is performed
--     * Slot: germline_database Description: Source of germline V(D)J genes with version number or date accessed.
--     * Slot: germline_set_ref Description: 
--     * Slot: analysis_provenance_id Description: Identifier for machine-readable PROV model of analysis provenance
--     * Slot: Repertoire_repertoire_id Description: Autocreated FK slot
-- # Class: "Repertoire" Description: ""
--     * Slot: repertoire_id Description: 
--     * Slot: repertoire_name Description: Short generic display name for the repertoire
--     * Slot: repertoire_description Description: 
--     * Slot: study_study_id Description: Study object
--     * Slot: subject_id Description: Subject object
-- # Class: "RepertoireFilter" Description: ""
--     * Slot: id Description: 
--     * Slot: repertoire_id Description: 
--     * Slot: repertoire_description Description: 
--     * Slot: RepertoireGroup_repertoire_group_id Description: Autocreated FK slot
--     * Slot: time_point_id Description: Time point designation for this repertoire within the group
-- # Class: "RepertoireGroup" Description: ""
--     * Slot: repertoire_group_id Description: Identifier for this repertoire collection
--     * Slot: repertoire_group_name Description: Short display name for this repertoire collection
--     * Slot: repertoire_group_description Description: Repertoire collection description
-- # Class: "Alignment" Description: ""
--     * Slot: sequence_id Description: 
--     * Slot: segment Description: The segment for this alignment. One of V, D, J or C.
--     * Slot: rev_comp Description: 
--     * Slot: call Description: Gene assignment with allele.
--     * Slot: score Description: Alignment score.
--     * Slot: identity Description: Alignment fractional identity.
--     * Slot: support Description: Alignment E-value, p-value, likelihood, probability or other similar measure of support for the gene assignment as defined by the alignment tool.
--     * Slot: cigar Description: Alignment CIGAR string.
--     * Slot: sequence_start Description: 
--     * Slot: sequence_end Description: 
--     * Slot: germline_start Description: Alignment start position in the reference sequence (1-based closed interval).
--     * Slot: germline_end Description: Alignment end position in the reference sequence (1-based closed interval).
--     * Slot: rank Description: Alignment rank.
--     * Slot: data_processing_id Description: 
-- # Class: "Rearrangement" Description: ""
--     * Slot: sequence_id Description: 
--     * Slot: sequence Description: Nucleotide sequence.
--     * Slot: quality Description: The Sanger/Phred quality scores for assessment of sequence quality. Phred quality scores from 0 to 93 are encoded using ASCII 33 to 126 (Used by Illumina from v1.8.)
--     * Slot: sequence_aa Description: Amino acid translation of the query nucleotide sequence.
--     * Slot: rev_comp Description: 
--     * Slot: productive Description: True if the V(D)J sequence is predicted to be productive.
--     * Slot: vj_in_frame Description: True if the V and J gene alignments are in-frame.
--     * Slot: stop_codon Description: True if the aligned sequence contains a stop codon.
--     * Slot: complete_vdj Description: Complete VDJ flag.
--     * Slot: locus Description: 
--     * Slot: v_call Description: 
--     * Slot: d_call Description: 
--     * Slot: d2_call Description: Second D gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHD3-10*01 if using IMGT/GENE-DB).
--     * Slot: j_call Description: 
--     * Slot: c_call Description: Constant region gene with allele. If referring to a known reference sequence in a database the relevant gene/allele nomenclature should be followed (e.g., IGHG1*01 if using IMGT/GENE-DB).
--     * Slot: sequence_alignment Description: 
--     * Slot: quality_alignment Description: Sanger/Phred quality scores for assessment of sequence_alignment quality. Phred quality scores from 0 to 93 are encoded using ASCII 33 to 126 (Used by Illumina from v1.8.)
--     * Slot: sequence_alignment_aa Description: Amino acid translation of the aligned query sequence.
--     * Slot: germline_alignment Description: 
--     * Slot: germline_alignment_aa Description: 
--     * Slot: junction Description: 
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: np1 Description: Nucleotide sequence of the combined N/P region between the V gene and first D gene alignment or between the V gene and J gene alignments.
--     * Slot: np1_aa Description: Amino acid translation of the np1 field.
--     * Slot: np2 Description: Nucleotide sequence of the combined N/P region between either the first D gene and J gene alignments or the first D gene and second D gene alignments.
--     * Slot: np2_aa Description: Amino acid translation of the np2 field.
--     * Slot: np3 Description: Nucleotide sequence of the combined N/P region between the second D gene and J gene alignments.
--     * Slot: np3_aa Description: Amino acid translation of the np3 field.
--     * Slot: cdr1 Description: Nucleotide sequence of the aligned CDR1 region.
--     * Slot: cdr1_aa Description: Amino acid translation of the cdr1 field.
--     * Slot: cdr2 Description: Nucleotide sequence of the aligned CDR2 region.
--     * Slot: cdr2_aa Description: Amino acid translation of the cdr2 field.
--     * Slot: cdr3 Description: Nucleotide sequence of the aligned CDR3 region.
--     * Slot: cdr3_aa Description: Amino acid translation of the cdr3 field.
--     * Slot: fwr1 Description: Nucleotide sequence of the aligned FWR1 region.
--     * Slot: fwr1_aa Description: Amino acid translation of the fwr1 field.
--     * Slot: fwr2 Description: Nucleotide sequence of the aligned FWR2 region.
--     * Slot: fwr2_aa Description: Amino acid translation of the fwr2 field.
--     * Slot: fwr3 Description: Nucleotide sequence of the aligned FWR3 region.
--     * Slot: fwr3_aa Description: Amino acid translation of the fwr3 field.
--     * Slot: fwr4 Description: Nucleotide sequence of the aligned FWR4 region.
--     * Slot: fwr4_aa Description: Amino acid translation of the fwr4 field.
--     * Slot: v_score Description: Alignment score for the V gene.
--     * Slot: v_identity Description: Fractional identity for the V gene alignment.
--     * Slot: v_support Description: V gene alignment E-value, p-value, likelihood, probability or other similar measure of support for the V gene assignment as defined by the alignment tool.
--     * Slot: v_cigar Description: CIGAR string for the V gene alignment.
--     * Slot: d_score Description: Alignment score for the first or only D gene alignment.
--     * Slot: d_identity Description: Fractional identity for the first or only D gene alignment.
--     * Slot: d_support Description: D gene alignment E-value, p-value, likelihood, probability or other similar measure of support for the first or only D gene as defined by the alignment tool.
--     * Slot: d_cigar Description: CIGAR string for the first or only D gene alignment.
--     * Slot: d2_score Description: Alignment score for the second D gene alignment.
--     * Slot: d2_identity Description: Fractional identity for the second D gene alignment.
--     * Slot: d2_support Description: D gene alignment E-value, p-value, likelihood, probability or other similar measure of support for the second D gene as defined by the alignment tool.
--     * Slot: d2_cigar Description: CIGAR string for the second D gene alignment.
--     * Slot: j_score Description: Alignment score for the J gene alignment.
--     * Slot: j_identity Description: Fractional identity for the J gene alignment.
--     * Slot: j_support Description: J gene alignment E-value, p-value, likelihood, probability or other similar measure of support for the J gene assignment as defined by the alignment tool.
--     * Slot: j_cigar Description: CIGAR string for the J gene alignment.
--     * Slot: c_score Description: Alignment score for the C gene alignment.
--     * Slot: c_identity Description: Fractional identity for the C gene alignment.
--     * Slot: c_support Description: C gene alignment E-value, p-value, likelihood, probability or other similar measure of support for the C gene assignment as defined by the alignment tool.
--     * Slot: c_cigar Description: CIGAR string for the C gene alignment.
--     * Slot: v_sequence_start Description: Start position of the V gene in the query sequence (1-based closed interval).
--     * Slot: v_sequence_end Description: End position of the V gene in the query sequence (1-based closed interval).
--     * Slot: v_germline_start Description: Alignment start position in the V gene reference sequence (1-based closed interval).
--     * Slot: v_germline_end Description: Alignment end position in the V gene reference sequence (1-based closed interval).
--     * Slot: v_alignment_start Description: 
--     * Slot: v_alignment_end Description: 
--     * Slot: d_sequence_start Description: Start position of the first or only D gene in the query sequence. (1-based closed interval).
--     * Slot: d_sequence_end Description: End position of the first or only D gene in the query sequence. (1-based closed interval).
--     * Slot: d_germline_start Description: Alignment start position in the D gene reference sequence for the first or only D gene (1-based closed interval).
--     * Slot: d_germline_end Description: Alignment end position in the D gene reference sequence for the first or only D gene (1-based closed interval).
--     * Slot: d_alignment_start Description: 
--     * Slot: d_alignment_end Description: 
--     * Slot: d2_sequence_start Description: Start position of the second D gene in the query sequence (1-based closed interval).
--     * Slot: d2_sequence_end Description: End position of the second D gene in the query sequence (1-based closed interval).
--     * Slot: d2_germline_start Description: Alignment start position in the second D gene reference sequence (1-based closed interval).
--     * Slot: d2_germline_end Description: Alignment end position in the second D gene reference sequence (1-based closed interval).
--     * Slot: d2_alignment_start Description: Start position of the second D gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: d2_alignment_end Description: End position of the second D gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: j_sequence_start Description: Start position of the J gene in the query sequence (1-based closed interval).
--     * Slot: j_sequence_end Description: End position of the J gene in the query sequence (1-based closed interval).
--     * Slot: j_germline_start Description: Alignment start position in the J gene reference sequence (1-based closed interval).
--     * Slot: j_germline_end Description: Alignment end position in the J gene reference sequence (1-based closed interval).
--     * Slot: j_alignment_start Description: Start position of the J gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: j_alignment_end Description: End position of the J gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: c_sequence_start Description: Start position of the C gene in the query sequence (1-based closed interval).
--     * Slot: c_sequence_end Description: End position of the C gene in the query sequence (1-based closed interval).
--     * Slot: c_germline_start Description: Alignment start position in the C gene reference sequence (1-based closed interval).
--     * Slot: c_germline_end Description: Alignment end position in the C gene reference sequence (1-based closed interval).
--     * Slot: c_alignment_start Description: Start position of the C gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: c_alignment_end Description: End position of the C gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: cdr1_start Description: 
--     * Slot: cdr1_end Description: 
--     * Slot: cdr2_start Description: 
--     * Slot: cdr2_end Description: 
--     * Slot: cdr3_start Description: 
--     * Slot: cdr3_end Description: CDR3 end position in the query sequence (1-based closed interval).
--     * Slot: fwr1_start Description: 
--     * Slot: fwr1_end Description: 
--     * Slot: fwr2_start Description: 
--     * Slot: fwr2_end Description: 
--     * Slot: fwr3_start Description: 
--     * Slot: fwr3_end Description: 
--     * Slot: fwr4_start Description: FWR4 start position in the query sequence (1-based closed interval).
--     * Slot: fwr4_end Description: FWR4 end position in the query sequence (1-based closed interval).
--     * Slot: v_sequence_alignment Description: Aligned portion of query sequence assigned to the V gene, including any indel corrections or numbering spacers.
--     * Slot: v_sequence_alignment_aa Description: Amino acid translation of the v_sequence_alignment field.
--     * Slot: d_sequence_alignment Description: Aligned portion of query sequence assigned to the first or only D gene, including any indel corrections or numbering spacers.
--     * Slot: d_sequence_alignment_aa Description: Amino acid translation of the d_sequence_alignment field.
--     * Slot: d2_sequence_alignment Description: Aligned portion of query sequence assigned to the second D gene, including any indel corrections or numbering spacers.
--     * Slot: d2_sequence_alignment_aa Description: Amino acid translation of the d2_sequence_alignment field.
--     * Slot: j_sequence_alignment Description: Aligned portion of query sequence assigned to the J gene, including any indel corrections or numbering spacers.
--     * Slot: j_sequence_alignment_aa Description: Amino acid translation of the j_sequence_alignment field.
--     * Slot: c_sequence_alignment Description: Aligned portion of query sequence assigned to the constant region, including any indel corrections or numbering spacers.
--     * Slot: c_sequence_alignment_aa Description: Amino acid translation of the c_sequence_alignment field.
--     * Slot: v_germline_alignment Description: Aligned V gene germline sequence spanning the same region as the v_sequence_alignment field and including the same set of corrections and spacers (if any).
--     * Slot: v_germline_alignment_aa Description: Amino acid translation of the v_germline_alignment field.
--     * Slot: d_germline_alignment Description: Aligned D gene germline sequence spanning the same region as the d_sequence_alignment field and including the same set of corrections and spacers (if any).
--     * Slot: d_germline_alignment_aa Description: Amino acid translation of the d_germline_alignment field.
--     * Slot: d2_germline_alignment Description: Aligned D gene germline sequence spanning the same region as the d2_sequence_alignment field and including the same set of corrections and spacers (if any).
--     * Slot: d2_germline_alignment_aa Description: Amino acid translation of the d2_germline_alignment field.
--     * Slot: j_germline_alignment Description: Aligned J gene germline sequence spanning the same region as the j_sequence_alignment field and including the same set of corrections and spacers (if any).
--     * Slot: j_germline_alignment_aa Description: Amino acid translation of the j_germline_alignment field.
--     * Slot: c_germline_alignment Description: Aligned constant region germline sequence spanning the same region as the c_sequence_alignment field and including the same set of corrections and spacers (if any).
--     * Slot: c_germline_alignment_aa Description: Amino acid translation of the c_germline_aligment field.
--     * Slot: junction_length Description: 
--     * Slot: junction_aa_length Description: 
--     * Slot: np1_length Description: Number of nucleotides between the V gene and first D gene alignments or between the V gene and J gene alignments.
--     * Slot: np2_length Description: Number of nucleotides between either the first D gene and J gene alignments or the first D gene and second D gene alignments.
--     * Slot: np3_length Description: Number of nucleotides between the second D gene and J gene alignments.
--     * Slot: n1_length Description: Number of untemplated nucleotides 5' of the first or only D gene alignment.
--     * Slot: n2_length Description: Number of untemplated nucleotides 3' of the first or only D gene alignment.
--     * Slot: n3_length Description: Number of untemplated nucleotides 3' of the second D gene alignment.
--     * Slot: p3v_length Description: Number of palindromic nucleotides 3' of the V gene alignment.
--     * Slot: p5d_length Description: Number of palindromic nucleotides 5' of the first or only D gene alignment.
--     * Slot: p3d_length Description: Number of palindromic nucleotides 3' of the first or only D gene alignment.
--     * Slot: p5d2_length Description: Number of palindromic nucleotides 5' of the second D gene alignment.
--     * Slot: p3d2_length Description: Number of palindromic nucleotides 3' of the second D gene alignment.
--     * Slot: p5j_length Description: Number of palindromic nucleotides 5' of the J gene alignment.
--     * Slot: v_frameshift Description: True if the V gene in the query nucleotide sequence contains a translational frameshift relative to the frame of the V gene reference sequence.
--     * Slot: j_frameshift Description: True if the J gene in the query nucleotide sequence contains a translational frameshift relative to the frame of the J gene reference sequence.
--     * Slot: d_frame Description: Numerical reading frame (1, 2, 3) of the first or only D gene in the query nucleotide sequence, where frame 1 is relative to the first codon of D gene reference sequence.
--     * Slot: d2_frame Description: Numerical reading frame (1, 2, 3) of the second D gene in the query nucleotide sequence, where frame 1 is relative to the first codon of D gene reference sequence.
--     * Slot: consensus_count Description: Number of reads contributing to the UMI consensus or contig assembly for this sequence. For example, the sum of the number of reads for all UMIs that contribute to the query sequence.
--     * Slot: duplicate_count Description: Copy number or number of duplicate observations for the query sequence. For example, the number of identical reads observed for this sequence.
--     * Slot: umi_count Description: 
--     * Slot: cell_id Description: 
--     * Slot: clone_id Description: 
--     * Slot: repertoire_id Description: 
--     * Slot: sample_processing_id Description: 
--     * Slot: data_processing_id Description: 
-- # Class: "Clone" Description: ""
--     * Slot: clone_id Description: 
--     * Slot: repertoire_id Description: 
--     * Slot: data_processing_id Description: 
--     * Slot: v_call Description: 
--     * Slot: d_call Description: 
--     * Slot: j_call Description: 
--     * Slot: junction Description: 
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: junction_length Description: 
--     * Slot: junction_aa_length Description: 
--     * Slot: germline_alignment Description: 
--     * Slot: germline_alignment_aa Description: 
--     * Slot: v_alignment_start Description: 
--     * Slot: v_alignment_end Description: 
--     * Slot: d_alignment_start Description: 
--     * Slot: d_alignment_end Description: 
--     * Slot: j_alignment_start Description: Start position of the J gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: j_alignment_end Description: End position of the J gene alignment in both the sequence_alignment and germline_alignment fields (1-based closed interval).
--     * Slot: junction_start Description: Junction region start position in the alignment (1-based closed interval).
--     * Slot: junction_end Description: Junction region end position in the alignment (1-based closed interval).
--     * Slot: umi_count Description: 
--     * Slot: clone_count Description: Absolute count of the size (number of members) of this clone in the repertoire. This could simply be the number of sequences (Rearrangement records) observed in this clone, the number of distinct cell barcodes (unique cell_id values), or a more sophisticated calculation appropriate to the experimental protocol. Absolute count is provided versus a frequency so that downstream analysis tools can perform their own normalization.
--     * Slot: seed_id Description: sequence_id of the seed sequence. Empty string (or null) if there is no seed sequence.
-- # Class: "Tree" Description: ""
--     * Slot: tree_id Description: Identifier for the tree.
--     * Slot: clone_id Description: 
--     * Slot: newick Description: Newick string of the tree edges.
-- # Class: "Node" Description: ""
--     * Slot: id Description: 
--     * Slot: sequence_id Description: 
--     * Slot: sequence_alignment Description: 
--     * Slot: junction Description: 
--     * Slot: junction_aa Description: Amino acid translation of the junction.
--     * Slot: Tree_tree_id Description: Autocreated FK slot
-- # Class: "Cell" Description: ""
--     * Slot: cell_id Description: 
--     * Slot: repertoire_id Description: 
--     * Slot: data_processing_id Description: 
--     * Slot: expression_study_method Description: Keyword describing the methodology used to assess expression. This values for this field MUST  come from a controlled vocabulary.
--     * Slot: expression_raw_doi Description: DOI of raw data set containing the current event
--     * Slot: expression_index Description: Index addressing the current event within the raw data set.
--     * Slot: virtual_pairing Description: boolean to indicate if pairing was inferred.
-- # Class: "CellExpression" Description: ""
--     * Slot: expression_id Description: Identifier of this expression property measurement.
--     * Slot: cell_id Description: 
--     * Slot: repertoire_id Description: 
--     * Slot: data_processing_id Description: 
--     * Slot: property_type Description: Keyword describing the property type and detection method used to measure the property value. The following keywords are recommended, but custom property types are also valid: "mrna_expression_by_read_count", "protein_expression_by_fluorescence_intensity", "antigen_bait_binding_by_fluorescence_intensity", "protein_expression_by_dna_barcode_count" and "antigen_bait_binding_by_dna_barcode_count".
--     * Slot: property Description: Name of the property observed, typically a gene or antibody identifier (and label) from a  canonical resource such as Ensembl (e.g. ENSG00000275747, IGHV3-79) or  Antibody Registry (ABREG:1236456, Purified anti-mouse/rat/human CD27 antibody).
--     * Slot: property_value Description: Level at which the property was observed in the experiment (non-normalized).
-- # Class: "Receptor" Description: ""
--     * Slot: receptor_id Description: ID of the current Receptor object, unique within the local repository.
--     * Slot: receptor_hash Description: The SHA256 hash of the receptor amino acid sequence, calculated on the concatenated ``receptor_variable_domain_*_aa`` sequences and represented as base16-encoded string.
--     * Slot: receptor_type Description: The top-level receptor type, either Immunoglobulin (Ig) or T Cell Receptor (TCR).
--     * Slot: receptor_variable_domain_1_aa Description: Complete amino acid sequence of the mature variable domain of the Ig heavy, TCR beta or TCR delta chain. The mature variable domain is defined as encompassing all AA from and including first AA after the the signal peptide to and including the last AA that is completely encoded by the J gene.
--     * Slot: receptor_variable_domain_1_locus Description: Locus from which the variable domain in receptor_variable_domain_1_aa originates
--     * Slot: receptor_variable_domain_2_aa Description: Complete amino acid sequence of the mature variable domain of the Ig light, TCR alpha or TCR gamma chain. The mature variable domain is defined as encompassing all AA from and including first AA after the the signal peptide to and including the last AA that is completely encoded by the J gene.
--     * Slot: receptor_variable_domain_2_locus Description: Locus from which the variable domain in receptor_variable_domain_2_aa originates
-- # Class: "ReceptorReactivity" Description: ""
--     * Slot: id Description: 
--     * Slot: ligand_type Description: Classification of ligand binding to receptor
--     * Slot: antigen_type Description: The type of antigen before processing by the immune system.
--     * Slot: antigen Description: A material entity with antigen role
--     * Slot: antigen_source_species Description: The species from which the antigen was isolated
--     * Slot: peptide_start Description: Start position of the peptide within the reference protein sequence
--     * Slot: peptide_end Description: End position of the peptide within the reference protein sequence
--     * Slot: mhc_class Description: Class of the major histocompatibility complex
--     * Slot: mhc_gene_1 Description: The MHC gene to which the mhc_allele_1 belongs
--     * Slot: mhc_allele_1 Description: Allele designation of the MHC alpha chain
--     * Slot: mhc_gene_2 Description: The MHC gene to which the mhc_allele_2 belongs
--     * Slot: mhc_allele_2 Description: Allele designation of the MHC class II beta chain or the invariant beta2-microglobin chain
--     * Slot: reactivity_method Description: The methodology used to assess expression (assay implemented in experiment)
--     * Slot: reactivity_readout Description: Reactivity measurement read-out
--     * Slot: reactivity_value Description: The absolute (processed) value of the measurement
--     * Slot: reactivity_unit Description: The unit of the measurement
--     * Slot: Receptor_receptor_id Description: Autocreated FK slot
-- # Class: "SampleProcessing" Description: ""
--     * Slot: sample_processing_id Description: 
--     * Slot: sample_id Description: Sample ID assigned by submitter, unique within study. If possible, a persistent sample ID linked to INSDC or similar repository study should be used.
--     * Slot: sample_type Description: The way the sample was obtained, e.g. fine-needle aspirate, organ harvest, peripheral venous puncture
--     * Slot: tissue Description: The actual tissue sampled, e.g. lymph node, liver, peripheral blood
--     * Slot: anatomic_site Description: The anatomic location of the tissue, e.g. Inguinal, femur
--     * Slot: disease_state_sample Description: Histopathologic evaluation of the sample
--     * Slot: collection_time_point_relative Description: Time point at which sample was taken, relative to `Collection time event`
--     * Slot: collection_time_point_relative_unit Description: Unit of Sample collection time
--     * Slot: collection_time_point_reference Description: Event in the study schedule to which `Sample collection time` relates to
--     * Slot: biomaterial_provider Description: Name and address of the entity providing the sample
--     * Slot: tissue_processing Description: Enzymatic digestion and/or physical methods used to isolate cells from sample
--     * Slot: cell_subset Description: Commonly-used designation of isolated cell population
--     * Slot: cell_phenotype Description: List of cellular markers and their expression levels used to isolate the cell population
--     * Slot: cell_species Description: Binomial designation of the species from which the analyzed cells originate. Typically, this value should be identical to `species`, in which case it SHOULD NOT be set explicitly. However, there are valid experimental setups in which the two might differ, e.g., chimeric animal models. If set, this key will overwrite the `species` information for all lower layers of the schema.
--     * Slot: single_cell Description: TRUE if single cells were isolated into separate compartments
--     * Slot: cell_number Description: Total number of cells that went into the experiment
--     * Slot: cells_per_reaction Description: Number of cells for each biological replicate
--     * Slot: cell_storage Description: TRUE if cells were cryo-preserved between isolation and further processing
--     * Slot: cell_quality Description: Relative amount of viable cells after preparation and (if applicable) thawing
--     * Slot: cell_isolation Description: Description of the procedure used for marker-based isolation or enrich cells
--     * Slot: cell_processing_protocol Description: Description of the methods applied to the sample including cell preparation/ isolation/enrichment and nucleic acid extraction. This should closely mirror the Materials and methods section in the manuscript.
--     * Slot: template_class Description: The class of nucleic acid that was used as primary starting material for the following procedures
--     * Slot: template_quality Description: Description and results of the quality control performed on the template material
--     * Slot: template_amount Description: Amount of template that went into the process
--     * Slot: template_amount_unit Description: Unit of template amount
--     * Slot: library_generation_method Description: Generic type of library generation
--     * Slot: library_generation_protocol Description: Description of processes applied to substrate to obtain a library that is ready for sequencing
--     * Slot: library_generation_kit_version Description: When using a library generation protocol from a commercial provider, provide the protocol version number
--     * Slot: complete_sequences Description: To be considered `complete`, the procedure used for library construction MUST generate sequences that 1) include the first V gene codon that encodes the mature polypeptide chain (i.e. after the leader sequence) and 2) include the last complete codon of the J gene (i.e. 1 bp 5' of the J->C splice site) and 3) provide sequence information for all positions between 1) and 2). To be considered `complete & untemplated`, the sections of the sequences defined in points 1) to 3) of the previous sentence MUST be untemplated, i.e. MUST NOT overlap with the primers used in library preparation. `mixed` should only be used if the procedure used for library construction will likely produce multiple categories of sequences in the given experiment. It SHOULD NOT be used as a replacement of a NULL value.
--     * Slot: physical_linkage Description: In case an experimental setup is used that physically links nucleic acids derived from distinct `Rearrangements` before library preparation, this field describes the mode of that linkage. All `hetero_*` terms indicate that in case of paired-read sequencing, the two reads should be expected to map to distinct IG/TR loci. `*_head-head` refers to techniques that link the 5' ends of transcripts in a single-cell context. `*_tail-head` refers to techniques that link the 3' end of one transcript to the 5' end of another one in a single-cell context. This term does not provide any information whether a continuous reading-frame between the two is generated. `*_prelinked` refers to constructs in which the linkage was already present on the DNA level (e.g. scFv).
--     * Slot: sequencing_run_id Description: ID of sequencing run assigned by the sequencing facility
--     * Slot: total_reads_passing_qc_filter Description: Number of usable reads for analysis
--     * Slot: sequencing_platform Description: Designation of sequencing instrument used
--     * Slot: sequencing_facility Description: Name and address of sequencing facility
--     * Slot: sequencing_run_date Description: Date of sequencing run
--     * Slot: sequencing_kit Description: Name, manufacturer, order and lot numbers of sequencing kit
--     * Slot: Repertoire_repertoire_id Description: Autocreated FK slot
--     * Slot: sequencing_files_sequencing_data_id Description: Set of sequencing files produced by the sequencing run
-- # Class: "OntologyTable_parent" Description: ""
--     * Slot: OntologyTable_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "BiomedicalInvestigations_parent" Description: ""
--     * Slot: BiomedicalInvestigations_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "PhenotypeAndTraits_parent" Description: ""
--     * Slot: PhenotypeAndTraits_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "Diseases_parent" Description: ""
--     * Slot: Diseases_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "Cells_parent" Description: ""
--     * Slot: Cells_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "MHCRestriction_parent" Description: ""
--     * Slot: MHCRestriction_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "TaxonomicSpecies_parent" Description: ""
--     * Slot: TaxonomicSpecies_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "UberAnatomy_parent" Description: ""
--     * Slot: UberAnatomy_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "Units_parent" Description: ""
--     * Slot: Units_term_id Description: Autocreated FK slot
--     * Slot: parent_term_id Description: parent term ID for ontology term
-- # Class: "Geolocations_parent" Description: ""
--     * Slot: Geolocations_term_id Description: Autocreated FK slot
--     * Slot: parent Description: parent term ID for ontology term
-- # Class: "Investigation_participants" Description: ""
--     * Slot: Investigation_akc_id Description: Autocreated FK slot
--     * Slot: participants_akc_id Description: The participants involved with the investigation
-- # Class: "Investigation_assays" Description: ""
--     * Slot: Investigation_akc_id Description: Autocreated FK slot
--     * Slot: assays_akc_id Description: The assays performed by the investigation
-- # Class: "Investigation_simulations" Description: ""
--     * Slot: Investigation_akc_id Description: Autocreated FK slot
--     * Slot: simulations_akc_id Description: The simulations performed by the investigation
-- # Class: "Investigation_documents" Description: ""
--     * Slot: Investigation_akc_id Description: Autocreated FK slot
--     * Slot: documents_source_uri Description: The documents produced by the investigation
-- # Class: "Investigation_conclusions" Description: ""
--     * Slot: Investigation_akc_id Description: Autocreated FK slot
--     * Slot: conclusions_akc_id Description: The conclusions from the investigation
-- # Class: "Reference_sources" Description: ""
--     * Slot: Reference_source_uri Description: Autocreated FK slot
--     * Slot: sources Description: The source URLs for a reference
-- # Class: "Reference_investigations" Description: ""
--     * Slot: Reference_source_uri Description: Autocreated FK slot
--     * Slot: investigations_akc_id Description: The investigations that a reference or conclusion are about
-- # Class: "Reference_authors" Description: ""
--     * Slot: Reference_source_uri Description: Autocreated FK slot
--     * Slot: authors Description: The authors of a reference
-- # Class: "Participant_life_events" Description: ""
--     * Slot: Participant_akc_id Description: Autocreated FK slot
--     * Slot: life_events_akc_id Description: The life events for a participant
-- # Class: "StudyEvent_study_arms" Description: ""
--     * Slot: StudyEvent_akc_id Description: Autocreated FK slot
--     * Slot: study_arms_akc_id Description: The study arms that are relevant for a study event
-- # Class: "Assay_specimen_processing" Description: ""
--     * Slot: Assay_akc_id Description: Autocreated FK slot
--     * Slot: specimen_processing_akc_id Description: A series of zero or more specimen processing steps that precede an assay
-- # Class: "Assay_ab_tcell_complexes" Description: ""
--     * Slot: Assay_akc_id Description: Autocreated FK slot
--     * Slot: ab_tcell_complexes_akc_id Description: 
-- # Class: "Assay_gd_tcell_complexes" Description: ""
--     * Slot: Assay_akc_id Description: Autocreated FK slot
--     * Slot: gd_tcell_complexes_akc_id Description: 
-- # Class: "Assay_hk_bcell_complexes" Description: ""
--     * Slot: Assay_akc_id Description: Autocreated FK slot
--     * Slot: hk_bcell_complexes_akc_id Description: 
-- # Class: "Assay_hl_bcell_complexes" Description: ""
--     * Slot: Assay_akc_id Description: Autocreated FK slot
--     * Slot: hl_bcell_complexes_akc_id Description: 
-- # Class: "AIRRSequencingAssay_specimen_processing" Description: ""
--     * Slot: AIRRSequencingAssay_akc_id Description: Autocreated FK slot
--     * Slot: specimen_processing_akc_id Description: A series of zero or more specimen processing steps that precede an assay
-- # Class: "AIRRSequencingAssay_ab_tcell_complexes" Description: ""
--     * Slot: AIRRSequencingAssay_akc_id Description: Autocreated FK slot
--     * Slot: ab_tcell_complexes_akc_id Description: 
-- # Class: "AIRRSequencingAssay_gd_tcell_complexes" Description: ""
--     * Slot: AIRRSequencingAssay_akc_id Description: Autocreated FK slot
--     * Slot: gd_tcell_complexes_akc_id Description: 
-- # Class: "AIRRSequencingAssay_hk_bcell_complexes" Description: ""
--     * Slot: AIRRSequencingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hk_bcell_complexes_akc_id Description: 
-- # Class: "AIRRSequencingAssay_hl_bcell_complexes" Description: ""
--     * Slot: AIRRSequencingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hl_bcell_complexes_akc_id Description: 
-- # Class: "TCellReceptorEpitopeBindingAssay_specimen_processing" Description: ""
--     * Slot: TCellReceptorEpitopeBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: specimen_processing_akc_id Description: A series of zero or more specimen processing steps that precede an assay
-- # Class: "TCellReceptorEpitopeBindingAssay_ab_tcell_complexes" Description: ""
--     * Slot: TCellReceptorEpitopeBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: ab_tcell_complexes_akc_id Description: 
-- # Class: "TCellReceptorEpitopeBindingAssay_gd_tcell_complexes" Description: ""
--     * Slot: TCellReceptorEpitopeBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: gd_tcell_complexes_akc_id Description: 
-- # Class: "TCellReceptorEpitopeBindingAssay_hk_bcell_complexes" Description: ""
--     * Slot: TCellReceptorEpitopeBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hk_bcell_complexes_akc_id Description: 
-- # Class: "TCellReceptorEpitopeBindingAssay_hl_bcell_complexes" Description: ""
--     * Slot: TCellReceptorEpitopeBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hl_bcell_complexes_akc_id Description: 
-- # Class: "AntibodyAntigenBindingAssay_specimen_processing" Description: ""
--     * Slot: AntibodyAntigenBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: specimen_processing_akc_id Description: A series of zero or more specimen processing steps that precede an assay
-- # Class: "AntibodyAntigenBindingAssay_ab_tcell_complexes" Description: ""
--     * Slot: AntibodyAntigenBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: ab_tcell_complexes_akc_id Description: 
-- # Class: "AntibodyAntigenBindingAssay_gd_tcell_complexes" Description: ""
--     * Slot: AntibodyAntigenBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: gd_tcell_complexes_akc_id Description: 
-- # Class: "AntibodyAntigenBindingAssay_hk_bcell_complexes" Description: ""
--     * Slot: AntibodyAntigenBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hk_bcell_complexes_akc_id Description: 
-- # Class: "AntibodyAntigenBindingAssay_hl_bcell_complexes" Description: ""
--     * Slot: AntibodyAntigenBindingAssay_akc_id Description: Autocreated FK slot
--     * Slot: hl_bcell_complexes_akc_id Description: 
-- # Class: "DataSet_data_items" Description: ""
--     * Slot: DataSet_id Description: Autocreated FK slot
--     * Slot: data_items_akc_id Description: set of data items
-- # Class: "AKDataItem_data_item_types" Description: ""
--     * Slot: AKDataItem_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "AKDataSet_data_items" Description: ""
--     * Slot: AKDataSet_akc_id Description: Autocreated FK slot
--     * Slot: data_items_akc_id Description: set of data items
-- # Class: "AKDataSet_data_item_types" Description: ""
--     * Slot: AKDataSet_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "SequenceData_data_item_types" Description: ""
--     * Slot: SequenceData_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "AIRRSequencingData_data_item_types" Description: ""
--     * Slot: AIRRSequencingData_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "AIRRSequenceAnnotationData_data_item_types" Description: ""
--     * Slot: AIRRSequenceAnnotationData_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "AIRRGenotypeData_data_items" Description: ""
--     * Slot: AIRRGenotypeData_akc_id Description: Autocreated FK slot
--     * Slot: data_items_akc_id Description: set of data items
-- # Class: "AIRRGenotypeData_data_item_types" Description: ""
--     * Slot: AIRRGenotypeData_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "RNATranscriptomeData_data_item_types" Description: ""
--     * Slot: RNATranscriptomeData_akc_id Description: Autocreated FK slot
--     * Slot: data_item_types Description: semantic types of the data
-- # Class: "DataTransformation_was_generated_by" Description: ""
--     * Slot: DataTransformation_akc_id Description: Autocreated FK slot
--     * Slot: was_generated_by_id Description: direct provenance link of one entity (input) to another (output) for a data transformation
-- # Class: "DataTransformation_data_transformation_types" Description: ""
--     * Slot: DataTransformation_akc_id Description: Autocreated FK slot
--     * Slot: data_transformation_types Description: semantic types of the data transformation
-- # Class: "Conclusion_investigations" Description: ""
--     * Slot: Conclusion_akc_id Description: Autocreated FK slot
--     * Slot: investigations_akc_id Description: The investigations that a reference or conclusion are about
-- # Class: "Conclusion_datasets" Description: ""
--     * Slot: Conclusion_akc_id Description: Autocreated FK slot
--     * Slot: datasets_akc_id Description: The datasets that support a conclusion
-- # Class: "Antigen_epitopes" Description: ""
--     * Slot: Antigen_akc_id Description: Autocreated FK slot
--     * Slot: epitopes_akc_id Description: Set of epitopes for an antigen
-- # Class: "SequenceDelineationV_alignment_labels" Description: ""
--     * Slot: SequenceDelineationV_sequence_delineation_id Description: Autocreated FK slot
--     * Slot: alignment_labels Description: One string for each codon in the aligned_sequence indicating the label of that codon according to  the numbering of the delineation scheme if it provides one.
-- # Class: "AlleleDescription_aliases" Description: ""
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
--     * Slot: aliases Description: Alternative names for this sequence
-- # Class: "AlleleDescription_paralogs" Description: ""
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
--     * Slot: paralogs Description: Gene symbols of any paralogs
-- # Class: "AlleleDescription_curational_tags" Description: ""
--     * Slot: AlleleDescription_allele_description_id Description: Autocreated FK slot
--     * Slot: curational_tags Description: Controlled-vocabulary tags applied to this description
-- # Class: "Study_keywords_study" Description: ""
--     * Slot: Study_study_id Description: Autocreated FK slot
--     * Slot: keywords_study Description: Keywords describing properties of one or more data sets in a study. "contains_schema" keywords indicate that the study contains data objects from the AIRR Schema of that type (Rearrangement, Clone, Cell, Receptor) while the other keywords indicate that the study design considers the type of data indicated (e.g. it is possible to have a study that "contains_paired_chain" but does not "contains_schema_cell").
-- # Class: "DataProcessing_data_processing_files" Description: ""
--     * Slot: DataProcessing_data_processing_id Description: Autocreated FK slot
--     * Slot: data_processing_files Description: Array of file names for data produced by this data processing.
-- # Class: "Clone_sequences" Description: ""
--     * Slot: Clone_clone_id Description: Autocreated FK slot
--     * Slot: sequences Description: List sequence_id strings that act as keys to the Rearrangement records for members of the clone.
-- # Class: "Cell_rearrangements" Description: ""
--     * Slot: Cell_cell_id Description: Autocreated FK slot
--     * Slot: rearrangements Description: Array of sequence identifiers defined for the Rearrangement object
-- # Class: "Cell_receptors" Description: ""
--     * Slot: Cell_cell_id Description: Autocreated FK slot
--     * Slot: receptors Description: Array of receptor identifiers defined for the Receptor object
-- # Class: "Receptor_receptor_ref" Description: ""
--     * Slot: Receptor_receptor_id Description: Autocreated FK slot
--     * Slot: receptor_ref Description: Array of receptor identifiers defined for the Receptor object

CREATE TABLE "AKObject" (
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ForeignObject" (
	source_uri TEXT NOT NULL, 
	PRIMARY KEY (source_uri)
);
CREATE TABLE "AIRRStandards" (
	id INTEGER NOT NULL, 
	PRIMARY KEY (id)
);
CREATE TABLE "AIRRStandards_v1p6" (
	id INTEGER NOT NULL, 
	PRIMARY KEY (id)
);
CREATE TABLE "AIRRStandards_v2p0" (
	id INTEGER NOT NULL, 
	PRIMARY KEY (id)
);
CREATE TABLE "NamedThing" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Process" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "PlanSpecification" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "OntologyTable" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "BiomedicalInvestigations" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "PhenotypeAndTraits" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "Diseases" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "Cells" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "MHCRestriction" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "TaxonomicSpecies" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "UberAnatomy" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "Units" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "Geolocations" (
	term_id TEXT NOT NULL, 
	term_label TEXT, 
	PRIMARY KEY (term_id)
);
CREATE TABLE "Reference" (
	title TEXT, 
	journal TEXT, 
	issue TEXT, 
	month TEXT, 
	year INTEGER, 
	pages TEXT, 
	source_uri TEXT NOT NULL, 
	PRIMARY KEY (source_uri)
);
CREATE TABLE "StudyEvent" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "DataItem" (
	id INTEGER NOT NULL, 
	PRIMARY KEY (id)
);
CREATE TABLE "MeasurementDatum" (
	id INTEGER NOT NULL, 
	measurement_value INTEGER, 
	measurement_unit VARCHAR, 
	PRIMARY KEY (id)
);
CREATE TABLE "MeasurementCategory" (
	id INTEGER NOT NULL, 
	measurement_category TEXT, 
	PRIMARY KEY (id)
);
CREATE TABLE "TCellReceptorEpitopeSpecificityMeasurement" (
	id INTEGER NOT NULL, 
	measurement_category VARCHAR(21), 
	PRIMARY KEY (id)
);
CREATE TABLE "DataSet" (
	id INTEGER NOT NULL, 
	PRIMARY KEY (id)
);
CREATE TABLE "AKDataItem" (
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "AKDataSet" (
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "SequenceData" (
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "AIRRSequencingData" (
	sequencing_data_id TEXT NOT NULL, 
	file_type VARCHAR(5), 
	filename TEXT, 
	read_direction VARCHAR(7), 
	read_length INTEGER, 
	paired_filename TEXT, 
	paired_read_direction VARCHAR(7), 
	paired_read_length INTEGER, 
	index_filename TEXT, 
	index_length INTEGER, 
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "AIRRSequenceAnnotationData" (
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "AIRRGenotypeData" (
	receptor_genotype_set_id TEXT NOT NULL, 
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "RNATranscriptomeData" (
	type TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "DataTransformation" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Conclusion" (
	result TEXT, 
	data_location_type TEXT, 
	data_location_value TEXT, 
	organism VARCHAR, 
	experiment_type TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ImmuneSystem" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Chain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ChainInferences" (
	id INTEGER NOT NULL, 
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	PRIMARY KEY (id)
);
CREATE TABLE "CanonicalAlphaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalBetaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalDeltaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalGammaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalHeavyChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalKappaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CanonicalLambdaChain" (
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ImmuneReceptor" (
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "TCellReceptor" (
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "BCellReceptor" (
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Epitope" (
	epitope_ref TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "PeptidicEpitope" (
	sequence_aa TEXT, 
	modifications TEXT, 
	epitope_ref TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "DiscontinuousEpitope" (
	positional_residues TEXT, 
	epitope_ref TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "NonPeptidicEpitope" (
	epitope_name TEXT, 
	epitope_ref TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ChainComposite" (
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Model" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ConceptualModel" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "CommunicativeModel" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ModelSpecification" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "ModelingFramework" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "Simulation" (
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id)
);
CREATE TABLE "TimePoint" (
	id INTEGER NOT NULL, 
	time_point_label TEXT, 
	time_point_value FLOAT, 
	time_point_unit VARCHAR, 
	PRIMARY KEY (id)
);
CREATE TABLE "GermlineSet" (
	germline_set_id TEXT NOT NULL, 
	author TEXT, 
	lab_name TEXT, 
	lab_address TEXT, 
	release_version INTEGER, 
	release_description TEXT, 
	release_date TIMESTAMP WITHOUT TIME ZONE, 
	germline_set_name TEXT, 
	germline_set_ref TEXT, 
	pub_ids TEXT, 
	species VARCHAR, 
	species_subgroup TEXT, 
	species_subgroup_type VARCHAR(10), 
	locus VARCHAR(3), 
	curation TEXT, 
	PRIMARY KEY (germline_set_id)
);
CREATE TABLE "GenotypeSet" (
	receptor_genotype_set_id TEXT NOT NULL, 
	PRIMARY KEY (receptor_genotype_set_id)
);
CREATE TABLE "MHCGenotypeSet" (
	mhc_genotype_set_id TEXT NOT NULL, 
	PRIMARY KEY (mhc_genotype_set_id)
);
CREATE TABLE "Study" (
	study_id TEXT NOT NULL, 
	study_title TEXT, 
	study_type VARCHAR, 
	study_description TEXT, 
	inclusion_exclusion_criteria TEXT, 
	grants TEXT, 
	study_contact TEXT, 
	collected_by TEXT, 
	lab_name TEXT, 
	lab_address TEXT, 
	submitted_by TEXT, 
	pub_ids TEXT, 
	adc_publish_date TIMESTAMP WITHOUT TIME ZONE, 
	adc_update_date TIMESTAMP WITHOUT TIME ZONE, 
	PRIMARY KEY (study_id)
);
CREATE TABLE "Sample" (
	id INTEGER NOT NULL, 
	sample_id TEXT, 
	sample_type TEXT, 
	tissue VARCHAR, 
	anatomic_site TEXT, 
	disease_state_sample TEXT, 
	collection_time_point_relative FLOAT, 
	collection_time_point_relative_unit VARCHAR, 
	collection_time_point_reference TEXT, 
	biomaterial_provider TEXT, 
	PRIMARY KEY (id)
);
CREATE TABLE "CellProcessing" (
	id INTEGER NOT NULL, 
	tissue_processing TEXT, 
	cell_subset VARCHAR, 
	cell_phenotype TEXT, 
	cell_species VARCHAR, 
	single_cell BOOLEAN, 
	cell_number INTEGER, 
	cells_per_reaction INTEGER, 
	cell_storage BOOLEAN, 
	cell_quality TEXT, 
	cell_isolation TEXT, 
	cell_processing_protocol TEXT, 
	PRIMARY KEY (id)
);
CREATE TABLE "NucleicAcidProcessing" (
	id INTEGER NOT NULL, 
	template_class VARCHAR(3), 
	template_quality TEXT, 
	template_amount FLOAT, 
	template_amount_unit VARCHAR, 
	library_generation_method VARCHAR(24), 
	library_generation_protocol TEXT, 
	library_generation_kit_version TEXT, 
	complete_sequences VARCHAR(20), 
	physical_linkage VARCHAR(16), 
	PRIMARY KEY (id)
);
CREATE TABLE "SequencingData" (
	sequencing_data_id TEXT NOT NULL, 
	file_type VARCHAR(5), 
	filename TEXT, 
	read_direction VARCHAR(7), 
	read_length INTEGER, 
	paired_filename TEXT, 
	paired_read_direction VARCHAR(7), 
	paired_read_length INTEGER, 
	index_filename TEXT, 
	index_length INTEGER, 
	PRIMARY KEY (sequencing_data_id)
);
CREATE TABLE "RepertoireGroup" (
	repertoire_group_id TEXT NOT NULL, 
	repertoire_group_name TEXT, 
	repertoire_group_description TEXT, 
	PRIMARY KEY (repertoire_group_id)
);
CREATE TABLE "Alignment" (
	sequence_id TEXT NOT NULL, 
	segment TEXT, 
	rev_comp BOOLEAN, 
	call TEXT, 
	score FLOAT, 
	identity FLOAT, 
	support FLOAT, 
	cigar TEXT, 
	sequence_start INTEGER, 
	sequence_end INTEGER, 
	germline_start INTEGER, 
	germline_end INTEGER, 
	rank INTEGER, 
	data_processing_id TEXT, 
	PRIMARY KEY (sequence_id)
);
CREATE TABLE "Rearrangement" (
	sequence_id TEXT NOT NULL, 
	sequence TEXT, 
	quality TEXT, 
	sequence_aa TEXT, 
	rev_comp BOOLEAN, 
	productive BOOLEAN, 
	vj_in_frame BOOLEAN, 
	stop_codon BOOLEAN, 
	complete_vdj BOOLEAN, 
	locus VARCHAR(3), 
	v_call TEXT, 
	d_call TEXT, 
	d2_call TEXT, 
	j_call TEXT, 
	c_call TEXT, 
	sequence_alignment TEXT, 
	quality_alignment TEXT, 
	sequence_alignment_aa TEXT, 
	germline_alignment TEXT, 
	germline_alignment_aa TEXT, 
	junction TEXT, 
	junction_aa TEXT, 
	np1 TEXT, 
	np1_aa TEXT, 
	np2 TEXT, 
	np2_aa TEXT, 
	np3 TEXT, 
	np3_aa TEXT, 
	cdr1 TEXT, 
	cdr1_aa TEXT, 
	cdr2 TEXT, 
	cdr2_aa TEXT, 
	cdr3 TEXT, 
	cdr3_aa TEXT, 
	fwr1 TEXT, 
	fwr1_aa TEXT, 
	fwr2 TEXT, 
	fwr2_aa TEXT, 
	fwr3 TEXT, 
	fwr3_aa TEXT, 
	fwr4 TEXT, 
	fwr4_aa TEXT, 
	v_score FLOAT, 
	v_identity FLOAT, 
	v_support FLOAT, 
	v_cigar TEXT, 
	d_score FLOAT, 
	d_identity FLOAT, 
	d_support FLOAT, 
	d_cigar TEXT, 
	d2_score FLOAT, 
	d2_identity FLOAT, 
	d2_support FLOAT, 
	d2_cigar TEXT, 
	j_score FLOAT, 
	j_identity FLOAT, 
	j_support FLOAT, 
	j_cigar TEXT, 
	c_score FLOAT, 
	c_identity FLOAT, 
	c_support FLOAT, 
	c_cigar TEXT, 
	v_sequence_start INTEGER, 
	v_sequence_end INTEGER, 
	v_germline_start INTEGER, 
	v_germline_end INTEGER, 
	v_alignment_start INTEGER, 
	v_alignment_end INTEGER, 
	d_sequence_start INTEGER, 
	d_sequence_end INTEGER, 
	d_germline_start INTEGER, 
	d_germline_end INTEGER, 
	d_alignment_start INTEGER, 
	d_alignment_end INTEGER, 
	d2_sequence_start INTEGER, 
	d2_sequence_end INTEGER, 
	d2_germline_start INTEGER, 
	d2_germline_end INTEGER, 
	d2_alignment_start INTEGER, 
	d2_alignment_end INTEGER, 
	j_sequence_start INTEGER, 
	j_sequence_end INTEGER, 
	j_germline_start INTEGER, 
	j_germline_end INTEGER, 
	j_alignment_start INTEGER, 
	j_alignment_end INTEGER, 
	c_sequence_start INTEGER, 
	c_sequence_end INTEGER, 
	c_germline_start INTEGER, 
	c_germline_end INTEGER, 
	c_alignment_start INTEGER, 
	c_alignment_end INTEGER, 
	cdr1_start INTEGER, 
	cdr1_end INTEGER, 
	cdr2_start INTEGER, 
	cdr2_end INTEGER, 
	cdr3_start INTEGER, 
	cdr3_end INTEGER, 
	fwr1_start INTEGER, 
	fwr1_end INTEGER, 
	fwr2_start INTEGER, 
	fwr2_end INTEGER, 
	fwr3_start INTEGER, 
	fwr3_end INTEGER, 
	fwr4_start INTEGER, 
	fwr4_end INTEGER, 
	v_sequence_alignment TEXT, 
	v_sequence_alignment_aa TEXT, 
	d_sequence_alignment TEXT, 
	d_sequence_alignment_aa TEXT, 
	d2_sequence_alignment TEXT, 
	d2_sequence_alignment_aa TEXT, 
	j_sequence_alignment TEXT, 
	j_sequence_alignment_aa TEXT, 
	c_sequence_alignment TEXT, 
	c_sequence_alignment_aa TEXT, 
	v_germline_alignment TEXT, 
	v_germline_alignment_aa TEXT, 
	d_germline_alignment TEXT, 
	d_germline_alignment_aa TEXT, 
	d2_germline_alignment TEXT, 
	d2_germline_alignment_aa TEXT, 
	j_germline_alignment TEXT, 
	j_germline_alignment_aa TEXT, 
	c_germline_alignment TEXT, 
	c_germline_alignment_aa TEXT, 
	junction_length INTEGER, 
	junction_aa_length INTEGER, 
	np1_length INTEGER, 
	np2_length INTEGER, 
	np3_length INTEGER, 
	n1_length INTEGER, 
	n2_length INTEGER, 
	n3_length INTEGER, 
	p3v_length INTEGER, 
	p5d_length INTEGER, 
	p3d_length INTEGER, 
	p5d2_length INTEGER, 
	p3d2_length INTEGER, 
	p5j_length INTEGER, 
	v_frameshift BOOLEAN, 
	j_frameshift BOOLEAN, 
	d_frame INTEGER, 
	d2_frame INTEGER, 
	consensus_count INTEGER, 
	duplicate_count INTEGER, 
	umi_count INTEGER, 
	cell_id TEXT, 
	clone_id TEXT, 
	repertoire_id TEXT, 
	sample_processing_id TEXT, 
	data_processing_id TEXT, 
	PRIMARY KEY (sequence_id)
);
CREATE TABLE "Clone" (
	clone_id TEXT NOT NULL, 
	repertoire_id TEXT, 
	data_processing_id TEXT, 
	v_call TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	junction TEXT, 
	junction_aa TEXT, 
	junction_length INTEGER, 
	junction_aa_length INTEGER, 
	germline_alignment TEXT, 
	germline_alignment_aa TEXT, 
	v_alignment_start INTEGER, 
	v_alignment_end INTEGER, 
	d_alignment_start INTEGER, 
	d_alignment_end INTEGER, 
	j_alignment_start INTEGER, 
	j_alignment_end INTEGER, 
	junction_start INTEGER, 
	junction_end INTEGER, 
	umi_count INTEGER, 
	clone_count INTEGER, 
	seed_id TEXT, 
	PRIMARY KEY (clone_id)
);
CREATE TABLE "Tree" (
	tree_id TEXT NOT NULL, 
	clone_id TEXT, 
	newick TEXT, 
	PRIMARY KEY (tree_id)
);
CREATE TABLE "Cell" (
	cell_id TEXT NOT NULL, 
	repertoire_id TEXT, 
	data_processing_id TEXT, 
	expression_study_method VARCHAR(25), 
	expression_raw_doi TEXT, 
	expression_index TEXT, 
	virtual_pairing BOOLEAN, 
	PRIMARY KEY (cell_id)
);
CREATE TABLE "CellExpression" (
	expression_id TEXT NOT NULL, 
	cell_id TEXT, 
	repertoire_id TEXT, 
	data_processing_id TEXT, 
	property_type TEXT, 
	property TEXT, 
	property_value FLOAT, 
	PRIMARY KEY (expression_id)
);
CREATE TABLE "Receptor" (
	receptor_id TEXT NOT NULL, 
	receptor_hash TEXT, 
	receptor_type VARCHAR(3), 
	receptor_variable_domain_1_aa TEXT, 
	receptor_variable_domain_1_locus VARCHAR(3), 
	receptor_variable_domain_2_aa TEXT, 
	receptor_variable_domain_2_locus VARCHAR(3), 
	PRIMARY KEY (receptor_id)
);
CREATE TABLE "Investigation" (
	investigation_type TEXT, 
	archival_id TEXT, 
	inclusion_exclusion_criteria TEXT, 
	release_date TIMESTAMP WITHOUT TIME ZONE, 
	update_date TIMESTAMP WITHOUT TIME ZONE, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(investigation_type) REFERENCES "BiomedicalInvestigations" (term_id)
);
CREATE TABLE "InputOutputDataMap" (
	id INTEGER NOT NULL, 
	data_transformation TEXT, 
	has_specified_input TEXT, 
	has_specified_output TEXT, 
	PRIMARY KEY (id), 
	UNIQUE (data_transformation, has_specified_input, has_specified_output), 
	FOREIGN KEY(data_transformation) REFERENCES "DataTransformation" (akc_id), 
	FOREIGN KEY(has_specified_input) REFERENCES "AKDataItem" (akc_id), 
	FOREIGN KEY(has_specified_output) REFERENCES "AKDataItem" (akc_id)
);
CREATE TABLE "AlphaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalAlphaChain" (akc_id)
);
CREATE TABLE "BetaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalBetaChain" (akc_id)
);
CREATE TABLE "DeltaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalDeltaChain" (akc_id)
);
CREATE TABLE "GammaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalGammaChain" (akc_id)
);
CREATE TABLE "HeavyChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalHeavyChain" (akc_id)
);
CREATE TABLE "KappaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalKappaChain" (akc_id)
);
CREATE TABLE "LambdaChain" (
	infer_vdj_sequence TEXT, 
	hash_infer_vdj_sequence TEXT, 
	infer_vdj_sequence_aa TEXT, 
	hash_infer_vdj_sequence_aa TEXT, 
	species VARCHAR, 
	complete_vdj BOOLEAN, 
	sequence TEXT, 
	sequence_aa TEXT, 
	locus VARCHAR(3), 
	v_call TEXT, 
	v_gene TEXT, 
	v_subgroup TEXT, 
	d_call TEXT, 
	j_call TEXT, 
	j_gene TEXT, 
	j_subgroup TEXT, 
	c_call TEXT, 
	junction_aa TEXT, 
	cdr1_aa TEXT, 
	cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hash_infer_vdj_sequence_aa) REFERENCES "CanonicalLambdaChain" (akc_id)
);
CREATE TABLE "AlphaBetaTCR" (
	tra_chain TEXT, 
	trb_chain TEXT, 
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(tra_chain) REFERENCES "CanonicalAlphaChain" (akc_id), 
	FOREIGN KEY(trb_chain) REFERENCES "CanonicalBetaChain" (akc_id)
);
CREATE TABLE "GammaDeltaTCR" (
	trg_chain TEXT, 
	trd_chain TEXT, 
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(trg_chain) REFERENCES "CanonicalGammaChain" (akc_id), 
	FOREIGN KEY(trd_chain) REFERENCES "CanonicalDeltaChain" (akc_id)
);
CREATE TABLE "HeavyKappaBCR" (
	igh_chain TEXT, 
	igk_chain TEXT, 
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(igh_chain) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igk_chain) REFERENCES "CanonicalKappaChain" (akc_id)
);
CREATE TABLE "HeavyLambdaBCR" (
	igh_chain TEXT, 
	igl_chain TEXT, 
	species VARCHAR, 
	paired_chain BOOLEAN, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(igh_chain) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igl_chain) REFERENCES "CanonicalLambdaChain" (akc_id)
);
CREATE TABLE "Antigen" (
	source_molecule TEXT, 
	source_molecule_iri TEXT, 
	parent_molecule TEXT, 
	parent_molecule_iri TEXT, 
	source_species TEXT, 
	source_species_iri TEXT, 
	source_organism TEXT, 
	source_organism_iri TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(source_species_iri) REFERENCES "TaxonomicSpecies" (term_id), 
	FOREIGN KEY(source_organism_iri) REFERENCES "TaxonomicSpecies" (term_id)
);
CREATE TABLE "MajorHistocompatibilityComplex" (
	mhc_ref TEXT, 
	mhc_class VARCHAR(16), 
	mhc_label TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(mhc_ref) REFERENCES "MHCRestriction" (term_id)
);
CREATE TABLE "AlphaChainComposite" (
	tra_akc_id TEXT, 
	tra_sequence TEXT, 
	tra_sequence_aa TEXT, 
	tra_v_call TEXT, 
	tra_v_gene TEXT, 
	tra_v_subgroup TEXT, 
	tra_j_call TEXT, 
	tra_j_gene TEXT, 
	tra_j_subgroup TEXT, 
	tra_c_call TEXT, 
	tra_junction_aa TEXT, 
	tra_cdr1_aa TEXT, 
	tra_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(tra_akc_id) REFERENCES "CanonicalAlphaChain" (akc_id)
);
CREATE TABLE "BetaChainComposite" (
	trb_akc_id TEXT, 
	trb_sequence TEXT, 
	trb_sequence_aa TEXT, 
	trb_v_call TEXT, 
	trb_v_gene TEXT, 
	trb_v_subgroup TEXT, 
	trb_d_call TEXT, 
	trb_j_call TEXT, 
	trb_j_gene TEXT, 
	trb_j_subgroup TEXT, 
	trb_c_call TEXT, 
	trb_junction_aa TEXT, 
	trb_cdr1_aa TEXT, 
	trb_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(trb_akc_id) REFERENCES "CanonicalBetaChain" (akc_id)
);
CREATE TABLE "DeltaChainComposite" (
	trd_akc_id TEXT, 
	trd_sequence TEXT, 
	trd_sequence_aa TEXT, 
	trd_v_call TEXT, 
	trd_v_gene TEXT, 
	trd_v_subgroup TEXT, 
	trd_d_call TEXT, 
	trd_j_call TEXT, 
	trd_j_gene TEXT, 
	trd_j_subgroup TEXT, 
	trd_c_call TEXT, 
	trd_junction_aa TEXT, 
	trd_cdr1_aa TEXT, 
	trd_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(trd_akc_id) REFERENCES "CanonicalDeltaChain" (akc_id)
);
CREATE TABLE "GammaChainComposite" (
	trg_akc_id TEXT, 
	trg_sequence TEXT, 
	trg_sequence_aa TEXT, 
	trg_v_call TEXT, 
	trg_v_gene TEXT, 
	trg_v_subgroup TEXT, 
	trg_j_call TEXT, 
	trg_j_gene TEXT, 
	trg_j_subgroup TEXT, 
	trg_c_call TEXT, 
	trg_junction_aa TEXT, 
	trg_cdr1_aa TEXT, 
	trg_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(trg_akc_id) REFERENCES "CanonicalGammaChain" (akc_id)
);
CREATE TABLE "HeavyChainComposite" (
	igh_akc_id TEXT, 
	igh_sequence TEXT, 
	igh_sequence_aa TEXT, 
	igh_v_call TEXT, 
	igh_v_gene TEXT, 
	igh_v_subgroup TEXT, 
	igh_d_call TEXT, 
	igh_j_call TEXT, 
	igh_j_gene TEXT, 
	igh_j_subgroup TEXT, 
	igh_c_call TEXT, 
	igh_junction_aa TEXT, 
	igh_cdr1_aa TEXT, 
	igh_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(igh_akc_id) REFERENCES "CanonicalHeavyChain" (akc_id)
);
CREATE TABLE "KappaChainComposite" (
	igk_akc_id TEXT, 
	igk_sequence TEXT, 
	igk_sequence_aa TEXT, 
	igk_v_call TEXT, 
	igk_v_gene TEXT, 
	igk_v_subgroup TEXT, 
	igk_j_call TEXT, 
	igk_j_gene TEXT, 
	igk_j_subgroup TEXT, 
	igk_c_call TEXT, 
	igk_junction_aa TEXT, 
	igk_cdr1_aa TEXT, 
	igk_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(igk_akc_id) REFERENCES "CanonicalKappaChain" (akc_id)
);
CREATE TABLE "LambdaChainComposite" (
	igl_akc_id TEXT, 
	igl_sequence TEXT, 
	igl_sequence_aa TEXT, 
	igl_v_call TEXT, 
	igl_v_gene TEXT, 
	igl_v_subgroup TEXT, 
	igl_j_call TEXT, 
	igl_j_gene TEXT, 
	igl_j_subgroup TEXT, 
	igl_c_call TEXT, 
	igl_junction_aa TEXT, 
	igl_cdr1_aa TEXT, 
	igl_cdr2_aa TEXT, 
	species VARCHAR, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(igl_akc_id) REFERENCES "CanonicalLambdaChain" (akc_id)
);
CREATE TABLE "SimilarityCalculation" (
	chain_domain TEXT, 
	chain_codomain TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(chain_domain) REFERENCES "Chain" (akc_id), 
	FOREIGN KEY(chain_codomain) REFERENCES "Chain" (akc_id)
);
CREATE TABLE "ChainSimilarity" (
	chain_similarity_type VARCHAR(26), 
	chain_domain TEXT, 
	chain_codomain TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(chain_domain) REFERENCES "Chain" (akc_id), 
	FOREIGN KEY(chain_codomain) REFERENCES "Chain" (akc_id)
);
CREATE TABLE "SummaryStatistics" (
	id INTEGER NOT NULL, 
	host_species TEXT, 
	receptor_key VARCHAR(12), 
	num_of_complexes INTEGER, 
	num_of_receptors INTEGER, 
	num_of_paired_chains INTEGER, 
	num_of_alpha_chains INTEGER, 
	num_of_beta_chains INTEGER, 
	num_of_gamma_chains INTEGER, 
	num_of_delta_chains INTEGER, 
	num_of_heavy_chains INTEGER, 
	num_of_kappa_chains INTEGER, 
	num_of_lambda_chains INTEGER, 
	num_of_antigens INTEGER, 
	num_of_epitopes INTEGER, 
	num_of_epitope_antigens INTEGER, 
	num_of_assays INTEGER, 
	num_of_investigations INTEGER, 
	num_of_participants INTEGER, 
	num_of_specimens INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY(host_species) REFERENCES "TaxonomicSpecies" (term_id)
);
CREATE TABLE "AlleleDescription" (
	allele_description_id TEXT NOT NULL, 
	allele_description_ref TEXT, 
	maintainer TEXT, 
	lab_address TEXT, 
	release_version INTEGER, 
	release_date TIMESTAMP WITHOUT TIME ZONE, 
	release_description TEXT, 
	label TEXT, 
	sequence TEXT, 
	coding_sequence TEXT, 
	locus VARCHAR(3), 
	chromosome INTEGER, 
	sequence_type VARCHAR(1), 
	functional BOOLEAN, 
	inference_type VARCHAR(22), 
	species VARCHAR, 
	species_subgroup TEXT, 
	species_subgroup_type VARCHAR(10), 
	status VARCHAR(9), 
	subgroup_designation TEXT, 
	gene_designation TEXT, 
	allele_designation TEXT, 
	allele_similarity_cluster_designation TEXT, 
	allele_similarity_cluster_member_id TEXT, 
	j_codon_frame VARCHAR(1), 
	gene_start INTEGER, 
	gene_end INTEGER, 
	utr_5_prime_start INTEGER, 
	utr_5_prime_end INTEGER, 
	leader_1_start INTEGER, 
	leader_1_end INTEGER, 
	leader_2_start INTEGER, 
	leader_2_end INTEGER, 
	v_rs_start INTEGER, 
	v_rs_end INTEGER, 
	d_rs_3_prime_start INTEGER, 
	d_rs_3_prime_end INTEGER, 
	d_rs_5_prime_start INTEGER, 
	d_rs_5_prime_end INTEGER, 
	j_cdr3_end INTEGER, 
	j_rs_start INTEGER, 
	j_rs_end INTEGER, 
	j_donor_splice INTEGER, 
	curation TEXT, 
	"GermlineSet_germline_set_id" TEXT, 
	PRIMARY KEY (allele_description_id), 
	FOREIGN KEY("GermlineSet_germline_set_id") REFERENCES "GermlineSet" (germline_set_id)
);
CREATE TABLE "Genotype" (
	receptor_genotype_id TEXT NOT NULL, 
	locus VARCHAR(3), 
	inference_process VARCHAR(21), 
	"AIRRGenotypeData_akc_id" TEXT, 
	"GenotypeSet_receptor_genotype_set_id" TEXT, 
	PRIMARY KEY (receptor_genotype_id), 
	FOREIGN KEY("AIRRGenotypeData_akc_id") REFERENCES "AIRRGenotypeData" (akc_id), 
	FOREIGN KEY("GenotypeSet_receptor_genotype_set_id") REFERENCES "GenotypeSet" (receptor_genotype_set_id)
);
CREATE TABLE "MHCGenotype" (
	mhc_genotype_id TEXT NOT NULL, 
	mhc_class VARCHAR(16), 
	mhc_genotyping_method TEXT, 
	"MHCGenotypeSet_mhc_genotype_set_id" TEXT, 
	PRIMARY KEY (mhc_genotype_id), 
	FOREIGN KEY("MHCGenotypeSet_mhc_genotype_set_id") REFERENCES "MHCGenotypeSet" (mhc_genotype_set_id)
);
CREATE TABLE "SubjectGenotype" (
	id INTEGER NOT NULL, 
	receptor_genotype_set_receptor_genotype_set_id TEXT, 
	mhc_genotype_set_mhc_genotype_set_id TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY(receptor_genotype_set_receptor_genotype_set_id) REFERENCES "GenotypeSet" (receptor_genotype_set_id), 
	FOREIGN KEY(mhc_genotype_set_mhc_genotype_set_id) REFERENCES "MHCGenotypeSet" (mhc_genotype_set_id)
);
CREATE TABLE "SequencingRun" (
	id INTEGER NOT NULL, 
	sequencing_run_id TEXT, 
	total_reads_passing_qc_filter INTEGER, 
	sequencing_platform TEXT, 
	sequencing_facility TEXT, 
	sequencing_run_date TIMESTAMP WITHOUT TIME ZONE, 
	sequencing_kit TEXT, 
	sequencing_files_sequencing_data_id TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY(sequencing_files_sequencing_data_id) REFERENCES "SequencingData" (sequencing_data_id)
);
CREATE TABLE "RepertoireFilter" (
	id INTEGER NOT NULL, 
	repertoire_id TEXT, 
	repertoire_description TEXT, 
	"RepertoireGroup_repertoire_group_id" TEXT, 
	time_point_id INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY("RepertoireGroup_repertoire_group_id") REFERENCES "RepertoireGroup" (repertoire_group_id), 
	FOREIGN KEY(time_point_id) REFERENCES "TimePoint" (id)
);
CREATE TABLE "Node" (
	id INTEGER NOT NULL, 
	sequence_id TEXT, 
	sequence_alignment TEXT, 
	junction TEXT, 
	junction_aa TEXT, 
	"Tree_tree_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY("Tree_tree_id") REFERENCES "Tree" (tree_id)
);
CREATE TABLE "OntologyTable_parent" (
	"OntologyTable_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("OntologyTable_term_id", parent_term_id), 
	FOREIGN KEY("OntologyTable_term_id") REFERENCES "OntologyTable" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "OntologyTable" (term_id)
);
CREATE TABLE "BiomedicalInvestigations_parent" (
	"BiomedicalInvestigations_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("BiomedicalInvestigations_term_id", parent_term_id), 
	FOREIGN KEY("BiomedicalInvestigations_term_id") REFERENCES "BiomedicalInvestigations" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "BiomedicalInvestigations" (term_id)
);
CREATE TABLE "PhenotypeAndTraits_parent" (
	"PhenotypeAndTraits_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("PhenotypeAndTraits_term_id", parent_term_id), 
	FOREIGN KEY("PhenotypeAndTraits_term_id") REFERENCES "PhenotypeAndTraits" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "PhenotypeAndTraits" (term_id)
);
CREATE TABLE "Diseases_parent" (
	"Diseases_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("Diseases_term_id", parent_term_id), 
	FOREIGN KEY("Diseases_term_id") REFERENCES "Diseases" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "Diseases" (term_id)
);
CREATE TABLE "Cells_parent" (
	"Cells_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("Cells_term_id", parent_term_id), 
	FOREIGN KEY("Cells_term_id") REFERENCES "Cells" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "Cells" (term_id)
);
CREATE TABLE "MHCRestriction_parent" (
	"MHCRestriction_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("MHCRestriction_term_id", parent_term_id), 
	FOREIGN KEY("MHCRestriction_term_id") REFERENCES "MHCRestriction" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "MHCRestriction" (term_id)
);
CREATE TABLE "TaxonomicSpecies_parent" (
	"TaxonomicSpecies_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("TaxonomicSpecies_term_id", parent_term_id), 
	FOREIGN KEY("TaxonomicSpecies_term_id") REFERENCES "TaxonomicSpecies" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "TaxonomicSpecies" (term_id)
);
CREATE TABLE "UberAnatomy_parent" (
	"UberAnatomy_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("UberAnatomy_term_id", parent_term_id), 
	FOREIGN KEY("UberAnatomy_term_id") REFERENCES "UberAnatomy" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "UberAnatomy" (term_id)
);
CREATE TABLE "Units_parent" (
	"Units_term_id" TEXT, 
	parent_term_id TEXT, 
	PRIMARY KEY ("Units_term_id", parent_term_id), 
	FOREIGN KEY("Units_term_id") REFERENCES "Units" (term_id), 
	FOREIGN KEY(parent_term_id) REFERENCES "Units" (term_id)
);
CREATE TABLE "Geolocations_parent" (
	"Geolocations_term_id" TEXT, 
	parent VARCHAR, 
	PRIMARY KEY ("Geolocations_term_id", parent), 
	FOREIGN KEY("Geolocations_term_id") REFERENCES "Geolocations" (term_id)
);
CREATE TABLE "Reference_sources" (
	"Reference_source_uri" TEXT, 
	sources TEXT, 
	PRIMARY KEY ("Reference_source_uri", sources), 
	FOREIGN KEY("Reference_source_uri") REFERENCES "Reference" (source_uri)
);
CREATE TABLE "Reference_authors" (
	"Reference_source_uri" TEXT, 
	authors TEXT, 
	PRIMARY KEY ("Reference_source_uri", authors), 
	FOREIGN KEY("Reference_source_uri") REFERENCES "Reference" (source_uri)
);
CREATE TABLE "DataSet_data_items" (
	"DataSet_id" INTEGER, 
	data_items_akc_id TEXT, 
	PRIMARY KEY ("DataSet_id", data_items_akc_id), 
	FOREIGN KEY("DataSet_id") REFERENCES "DataSet" (id), 
	FOREIGN KEY(data_items_akc_id) REFERENCES "AKObject" (akc_id)
);
CREATE TABLE "AKDataItem_data_item_types" (
	"AKDataItem_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("AKDataItem_akc_id", data_item_types), 
	FOREIGN KEY("AKDataItem_akc_id") REFERENCES "AKDataItem" (akc_id)
);
CREATE TABLE "AKDataSet_data_items" (
	"AKDataSet_akc_id" TEXT, 
	data_items_akc_id TEXT, 
	PRIMARY KEY ("AKDataSet_akc_id", data_items_akc_id), 
	FOREIGN KEY("AKDataSet_akc_id") REFERENCES "AKDataSet" (akc_id), 
	FOREIGN KEY(data_items_akc_id) REFERENCES "AKObject" (akc_id)
);
CREATE TABLE "AKDataSet_data_item_types" (
	"AKDataSet_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("AKDataSet_akc_id", data_item_types), 
	FOREIGN KEY("AKDataSet_akc_id") REFERENCES "AKDataSet" (akc_id)
);
CREATE TABLE "SequenceData_data_item_types" (
	"SequenceData_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("SequenceData_akc_id", data_item_types), 
	FOREIGN KEY("SequenceData_akc_id") REFERENCES "SequenceData" (akc_id)
);
CREATE TABLE "AIRRSequencingData_data_item_types" (
	"AIRRSequencingData_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("AIRRSequencingData_akc_id", data_item_types), 
	FOREIGN KEY("AIRRSequencingData_akc_id") REFERENCES "AIRRSequencingData" (akc_id)
);
CREATE TABLE "AIRRSequenceAnnotationData_data_item_types" (
	"AIRRSequenceAnnotationData_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("AIRRSequenceAnnotationData_akc_id", data_item_types), 
	FOREIGN KEY("AIRRSequenceAnnotationData_akc_id") REFERENCES "AIRRSequenceAnnotationData" (akc_id)
);
CREATE TABLE "AIRRGenotypeData_data_items" (
	"AIRRGenotypeData_akc_id" TEXT, 
	data_items_akc_id TEXT, 
	PRIMARY KEY ("AIRRGenotypeData_akc_id", data_items_akc_id), 
	FOREIGN KEY("AIRRGenotypeData_akc_id") REFERENCES "AIRRGenotypeData" (akc_id), 
	FOREIGN KEY(data_items_akc_id) REFERENCES "AKObject" (akc_id)
);
CREATE TABLE "AIRRGenotypeData_data_item_types" (
	"AIRRGenotypeData_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("AIRRGenotypeData_akc_id", data_item_types), 
	FOREIGN KEY("AIRRGenotypeData_akc_id") REFERENCES "AIRRGenotypeData" (akc_id)
);
CREATE TABLE "RNATranscriptomeData_data_item_types" (
	"RNATranscriptomeData_akc_id" TEXT, 
	data_item_types VARCHAR(29), 
	PRIMARY KEY ("RNATranscriptomeData_akc_id", data_item_types), 
	FOREIGN KEY("RNATranscriptomeData_akc_id") REFERENCES "RNATranscriptomeData" (akc_id)
);
CREATE TABLE "DataTransformation_data_transformation_types" (
	"DataTransformation_akc_id" TEXT, 
	data_transformation_types VARCHAR(25), 
	PRIMARY KEY ("DataTransformation_akc_id", data_transformation_types), 
	FOREIGN KEY("DataTransformation_akc_id") REFERENCES "DataTransformation" (akc_id)
);
CREATE TABLE "Conclusion_datasets" (
	"Conclusion_akc_id" TEXT, 
	datasets_akc_id TEXT, 
	PRIMARY KEY ("Conclusion_akc_id", datasets_akc_id), 
	FOREIGN KEY("Conclusion_akc_id") REFERENCES "Conclusion" (akc_id), 
	FOREIGN KEY(datasets_akc_id) REFERENCES "AKDataSet" (akc_id)
);
CREATE TABLE "Study_keywords_study" (
	"Study_study_id" TEXT, 
	keywords_study VARCHAR(29), 
	PRIMARY KEY ("Study_study_id", keywords_study), 
	FOREIGN KEY("Study_study_id") REFERENCES "Study" (study_id)
);
CREATE TABLE "Clone_sequences" (
	"Clone_clone_id" TEXT, 
	sequences TEXT, 
	PRIMARY KEY ("Clone_clone_id", sequences), 
	FOREIGN KEY("Clone_clone_id") REFERENCES "Clone" (clone_id)
);
CREATE TABLE "Cell_rearrangements" (
	"Cell_cell_id" TEXT, 
	rearrangements TEXT, 
	PRIMARY KEY ("Cell_cell_id", rearrangements), 
	FOREIGN KEY("Cell_cell_id") REFERENCES "Cell" (cell_id)
);
CREATE TABLE "Cell_receptors" (
	"Cell_cell_id" TEXT, 
	receptors TEXT, 
	PRIMARY KEY ("Cell_cell_id", receptors), 
	FOREIGN KEY("Cell_cell_id") REFERENCES "Cell" (cell_id)
);
CREATE TABLE "Receptor_receptor_ref" (
	"Receptor_receptor_id" TEXT, 
	receptor_ref TEXT, 
	PRIMARY KEY ("Receptor_receptor_id", receptor_ref), 
	FOREIGN KEY("Receptor_receptor_id") REFERENCES "Receptor" (receptor_id)
);
CREATE TABLE "StudyArm" (
	investigation TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(investigation) REFERENCES "Investigation" (akc_id)
);
CREATE TABLE "HeavyKappaBCRAntigenComplex" (
	species VARCHAR, 
	hk_bcr TEXT, 
	antigen TEXT, 
	epitope TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hk_bcr) REFERENCES "HeavyKappaBCR" (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id)
);
CREATE TABLE "HeavyLambdaBCRAntigenComplex" (
	species VARCHAR, 
	hl_bcr TEXT, 
	antigen TEXT, 
	epitope TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(hl_bcr) REFERENCES "HeavyLambdaBCR" (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id)
);
CREATE TABLE "AlphaBetaTCRpMHCComplex" (
	species VARCHAR, 
	ab_tcr TEXT, 
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(ab_tcr) REFERENCES "AlphaBetaTCR" (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id)
);
CREATE TABLE "GammaDeltaTCRpMHCComplex" (
	species VARCHAR, 
	gd_tcr TEXT, 
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(gd_tcr) REFERENCES "GammaDeltaTCR" (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id)
);
CREATE TABLE "AlphaBetaTCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	tra_akc_id TEXT, 
	tra_sequence TEXT, 
	tra_sequence_aa TEXT, 
	tra_v_call TEXT, 
	tra_v_gene TEXT, 
	tra_v_subgroup TEXT, 
	tra_j_call TEXT, 
	tra_j_gene TEXT, 
	tra_j_subgroup TEXT, 
	tra_c_call TEXT, 
	tra_junction_aa TEXT, 
	tra_cdr1_aa TEXT, 
	tra_cdr2_aa TEXT, 
	trb_akc_id TEXT, 
	trb_sequence TEXT, 
	trb_sequence_aa TEXT, 
	trb_v_call TEXT, 
	trb_v_gene TEXT, 
	trb_v_subgroup TEXT, 
	trb_d_call TEXT, 
	trb_j_call TEXT, 
	trb_j_gene TEXT, 
	trb_j_subgroup TEXT, 
	trb_c_call TEXT, 
	trb_junction_aa TEXT, 
	trb_cdr1_aa TEXT, 
	trb_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id), 
	FOREIGN KEY(tra_akc_id) REFERENCES "CanonicalAlphaChain" (akc_id), 
	FOREIGN KEY(trb_akc_id) REFERENCES "CanonicalBetaChain" (akc_id)
);
CREATE TABLE "GammaDeltaTCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	trg_akc_id TEXT, 
	trg_sequence TEXT, 
	trg_sequence_aa TEXT, 
	trg_v_call TEXT, 
	trg_v_gene TEXT, 
	trg_v_subgroup TEXT, 
	trg_j_call TEXT, 
	trg_j_gene TEXT, 
	trg_j_subgroup TEXT, 
	trg_c_call TEXT, 
	trg_junction_aa TEXT, 
	trg_cdr1_aa TEXT, 
	trg_cdr2_aa TEXT, 
	trd_akc_id TEXT, 
	trd_sequence TEXT, 
	trd_sequence_aa TEXT, 
	trd_v_call TEXT, 
	trd_v_gene TEXT, 
	trd_v_subgroup TEXT, 
	trd_d_call TEXT, 
	trd_j_call TEXT, 
	trd_j_gene TEXT, 
	trd_j_subgroup TEXT, 
	trd_c_call TEXT, 
	trd_junction_aa TEXT, 
	trd_cdr1_aa TEXT, 
	trd_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id), 
	FOREIGN KEY(trg_akc_id) REFERENCES "CanonicalGammaChain" (akc_id), 
	FOREIGN KEY(trd_akc_id) REFERENCES "CanonicalDeltaChain" (akc_id)
);
CREATE TABLE "HeavyKappaBCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	igh_akc_id TEXT, 
	igh_sequence TEXT, 
	igh_sequence_aa TEXT, 
	igh_v_call TEXT, 
	igh_v_gene TEXT, 
	igh_v_subgroup TEXT, 
	igh_d_call TEXT, 
	igh_j_call TEXT, 
	igh_j_gene TEXT, 
	igh_j_subgroup TEXT, 
	igh_c_call TEXT, 
	igh_junction_aa TEXT, 
	igh_cdr1_aa TEXT, 
	igh_cdr2_aa TEXT, 
	igk_akc_id TEXT, 
	igk_sequence TEXT, 
	igk_sequence_aa TEXT, 
	igk_v_call TEXT, 
	igk_v_gene TEXT, 
	igk_v_subgroup TEXT, 
	igk_j_call TEXT, 
	igk_j_gene TEXT, 
	igk_j_subgroup TEXT, 
	igk_c_call TEXT, 
	igk_junction_aa TEXT, 
	igk_cdr1_aa TEXT, 
	igk_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(igh_akc_id) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igk_akc_id) REFERENCES "CanonicalKappaChain" (akc_id)
);
CREATE TABLE "HeavyLambdaBCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	igh_akc_id TEXT, 
	igh_sequence TEXT, 
	igh_sequence_aa TEXT, 
	igh_v_call TEXT, 
	igh_v_gene TEXT, 
	igh_v_subgroup TEXT, 
	igh_d_call TEXT, 
	igh_j_call TEXT, 
	igh_j_gene TEXT, 
	igh_j_subgroup TEXT, 
	igh_c_call TEXT, 
	igh_junction_aa TEXT, 
	igh_cdr1_aa TEXT, 
	igh_cdr2_aa TEXT, 
	igl_akc_id TEXT, 
	igl_sequence TEXT, 
	igl_sequence_aa TEXT, 
	igl_v_call TEXT, 
	igl_v_gene TEXT, 
	igl_v_subgroup TEXT, 
	igl_j_call TEXT, 
	igl_j_gene TEXT, 
	igl_j_subgroup TEXT, 
	igl_c_call TEXT, 
	igl_junction_aa TEXT, 
	igl_cdr1_aa TEXT, 
	igl_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(igh_akc_id) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igl_akc_id) REFERENCES "CanonicalLambdaChain" (akc_id)
);
CREATE TABLE "PairedAlphaBetaTCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	tra_akc_id TEXT, 
	tra_sequence TEXT, 
	tra_sequence_aa TEXT, 
	tra_v_call TEXT, 
	tra_v_gene TEXT, 
	tra_v_subgroup TEXT, 
	tra_j_call TEXT, 
	tra_j_gene TEXT, 
	tra_j_subgroup TEXT, 
	tra_c_call TEXT, 
	tra_junction_aa TEXT, 
	tra_cdr1_aa TEXT, 
	tra_cdr2_aa TEXT, 
	trb_akc_id TEXT, 
	trb_sequence TEXT, 
	trb_sequence_aa TEXT, 
	trb_v_call TEXT, 
	trb_v_gene TEXT, 
	trb_v_subgroup TEXT, 
	trb_d_call TEXT, 
	trb_j_call TEXT, 
	trb_j_gene TEXT, 
	trb_j_subgroup TEXT, 
	trb_c_call TEXT, 
	trb_junction_aa TEXT, 
	trb_cdr1_aa TEXT, 
	trb_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id), 
	FOREIGN KEY(tra_akc_id) REFERENCES "CanonicalAlphaChain" (akc_id), 
	FOREIGN KEY(trb_akc_id) REFERENCES "CanonicalBetaChain" (akc_id)
);
CREATE TABLE "PairedGammaDeltaTCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	mhc TEXT, 
	trg_akc_id TEXT, 
	trg_sequence TEXT, 
	trg_sequence_aa TEXT, 
	trg_v_call TEXT, 
	trg_v_gene TEXT, 
	trg_v_subgroup TEXT, 
	trg_j_call TEXT, 
	trg_j_gene TEXT, 
	trg_j_subgroup TEXT, 
	trg_c_call TEXT, 
	trg_junction_aa TEXT, 
	trg_cdr1_aa TEXT, 
	trg_cdr2_aa TEXT, 
	trd_akc_id TEXT, 
	trd_sequence TEXT, 
	trd_sequence_aa TEXT, 
	trd_v_call TEXT, 
	trd_v_gene TEXT, 
	trd_v_subgroup TEXT, 
	trd_d_call TEXT, 
	trd_j_call TEXT, 
	trd_j_gene TEXT, 
	trd_j_subgroup TEXT, 
	trd_c_call TEXT, 
	trd_junction_aa TEXT, 
	trd_cdr1_aa TEXT, 
	trd_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(mhc) REFERENCES "MajorHistocompatibilityComplex" (akc_id), 
	FOREIGN KEY(trg_akc_id) REFERENCES "CanonicalGammaChain" (akc_id), 
	FOREIGN KEY(trd_akc_id) REFERENCES "CanonicalDeltaChain" (akc_id)
);
CREATE TABLE "PairedHeavyKappaBCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	igh_akc_id TEXT, 
	igh_sequence TEXT, 
	igh_sequence_aa TEXT, 
	igh_v_call TEXT, 
	igh_v_gene TEXT, 
	igh_v_subgroup TEXT, 
	igh_d_call TEXT, 
	igh_j_call TEXT, 
	igh_j_gene TEXT, 
	igh_j_subgroup TEXT, 
	igh_c_call TEXT, 
	igh_junction_aa TEXT, 
	igh_cdr1_aa TEXT, 
	igh_cdr2_aa TEXT, 
	igk_akc_id TEXT, 
	igk_sequence TEXT, 
	igk_sequence_aa TEXT, 
	igk_v_call TEXT, 
	igk_v_gene TEXT, 
	igk_v_subgroup TEXT, 
	igk_j_call TEXT, 
	igk_j_gene TEXT, 
	igk_j_subgroup TEXT, 
	igk_c_call TEXT, 
	igk_junction_aa TEXT, 
	igk_cdr1_aa TEXT, 
	igk_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(igh_akc_id) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igk_akc_id) REFERENCES "CanonicalKappaChain" (akc_id)
);
CREATE TABLE "PairedHeavyLambdaBCRComplexComposite" (
	antigen TEXT, 
	epitope TEXT, 
	igh_akc_id TEXT, 
	igh_sequence TEXT, 
	igh_sequence_aa TEXT, 
	igh_v_call TEXT, 
	igh_v_gene TEXT, 
	igh_v_subgroup TEXT, 
	igh_d_call TEXT, 
	igh_j_call TEXT, 
	igh_j_gene TEXT, 
	igh_j_subgroup TEXT, 
	igh_c_call TEXT, 
	igh_junction_aa TEXT, 
	igh_cdr1_aa TEXT, 
	igh_cdr2_aa TEXT, 
	igl_akc_id TEXT, 
	igl_sequence TEXT, 
	igl_sequence_aa TEXT, 
	igl_v_call TEXT, 
	igl_v_gene TEXT, 
	igl_v_subgroup TEXT, 
	igl_j_call TEXT, 
	igl_j_gene TEXT, 
	igl_j_subgroup TEXT, 
	igl_c_call TEXT, 
	igl_junction_aa TEXT, 
	igl_cdr1_aa TEXT, 
	igl_cdr2_aa TEXT, 
	akc_id TEXT NOT NULL, 
	species VARCHAR, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitope) REFERENCES "Epitope" (akc_id), 
	FOREIGN KEY(igh_akc_id) REFERENCES "CanonicalHeavyChain" (akc_id), 
	FOREIGN KEY(igl_akc_id) REFERENCES "CanonicalLambdaChain" (akc_id)
);
CREATE TABLE "Acknowledgement" (
	acknowledgement_id TEXT NOT NULL, 
	individual_full_name TEXT, 
	institution_name TEXT, 
	orcid_id TEXT, 
	"AlleleDescription_allele_description_id" TEXT, 
	"GermlineSet_germline_set_id" TEXT, 
	PRIMARY KEY (acknowledgement_id), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id), 
	FOREIGN KEY("GermlineSet_germline_set_id") REFERENCES "GermlineSet" (germline_set_id)
);
CREATE TABLE "RearrangedSequence" (
	sequence_id TEXT NOT NULL, 
	sequence TEXT, 
	derivation VARCHAR(3), 
	observation_type VARCHAR(25), 
	curation TEXT, 
	repository_name TEXT, 
	repository_ref TEXT, 
	deposited_version TEXT, 
	sequence_start INTEGER, 
	sequence_end INTEGER, 
	"AlleleDescription_allele_description_id" TEXT, 
	PRIMARY KEY (sequence_id), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "UnrearrangedSequence" (
	sequence_id TEXT NOT NULL, 
	sequence TEXT, 
	curation TEXT, 
	repository_name TEXT, 
	repository_ref TEXT, 
	patch_no TEXT, 
	gff_seqid TEXT, 
	gff_start INTEGER, 
	gff_end INTEGER, 
	strand VARCHAR(1), 
	"AlleleDescription_allele_description_id" TEXT, 
	PRIMARY KEY (sequence_id), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "SequenceDelineationV" (
	sequence_delineation_id TEXT NOT NULL, 
	delineation_scheme TEXT, 
	unaligned_sequence TEXT, 
	aligned_sequence TEXT, 
	fwr1_start INTEGER, 
	fwr1_end INTEGER, 
	cdr1_start INTEGER, 
	cdr1_end INTEGER, 
	fwr2_start INTEGER, 
	fwr2_end INTEGER, 
	cdr2_start INTEGER, 
	cdr2_end INTEGER, 
	fwr3_start INTEGER, 
	fwr3_end INTEGER, 
	cdr3_start INTEGER, 
	"AlleleDescription_allele_description_id" TEXT, 
	PRIMARY KEY (sequence_delineation_id), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "DocumentedAllele" (
	id INTEGER NOT NULL, 
	label TEXT, 
	germline_set_ref TEXT, 
	phasing INTEGER, 
	"Genotype_receptor_genotype_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY("Genotype_receptor_genotype_id") REFERENCES "Genotype" (receptor_genotype_id)
);
CREATE TABLE "UndocumentedAllele" (
	id INTEGER NOT NULL, 
	allele_name TEXT, 
	sequence TEXT, 
	phasing INTEGER, 
	"Genotype_receptor_genotype_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY("Genotype_receptor_genotype_id") REFERENCES "Genotype" (receptor_genotype_id)
);
CREATE TABLE "DeletedGene" (
	id INTEGER NOT NULL, 
	label TEXT, 
	germline_set_ref TEXT, 
	phasing INTEGER, 
	"Genotype_receptor_genotype_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY("Genotype_receptor_genotype_id") REFERENCES "Genotype" (receptor_genotype_id)
);
CREATE TABLE "MHCAllele" (
	allele_designation TEXT NOT NULL, 
	gene VARCHAR, 
	reference_set_ref TEXT, 
	"MHCGenotype_mhc_genotype_id" TEXT, 
	PRIMARY KEY (allele_designation), 
	FOREIGN KEY("MHCGenotype_mhc_genotype_id") REFERENCES "MHCGenotype" (mhc_genotype_id)
);
CREATE TABLE "Subject" (
	id INTEGER NOT NULL, 
	subject_id TEXT, 
	synthetic BOOLEAN, 
	species VARCHAR, 
	sex VARCHAR(13), 
	age_min FLOAT, 
	age_max FLOAT, 
	age_unit VARCHAR, 
	age_event TEXT, 
	ancestry_population TEXT, 
	ethnicity TEXT, 
	race TEXT, 
	strain_name TEXT, 
	linked_subjects TEXT, 
	link_type TEXT, 
	genotype_id INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY(genotype_id) REFERENCES "SubjectGenotype" (id)
);
CREATE TABLE "ReceptorReactivity" (
	id INTEGER NOT NULL, 
	ligand_type VARCHAR(15), 
	antigen_type VARCHAR(12), 
	antigen TEXT, 
	antigen_source_species VARCHAR, 
	peptide_start INTEGER, 
	peptide_end INTEGER, 
	mhc_class VARCHAR(16), 
	mhc_gene_1 VARCHAR, 
	mhc_allele_1 TEXT, 
	mhc_gene_2 VARCHAR, 
	mhc_allele_2 TEXT, 
	reactivity_method VARCHAR(19), 
	reactivity_readout VARCHAR(24), 
	reactivity_value FLOAT, 
	reactivity_unit TEXT, 
	"Receptor_receptor_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY(antigen) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY("Receptor_receptor_id") REFERENCES "Receptor" (receptor_id)
);
CREATE TABLE "Investigation_simulations" (
	investigation_akc_id TEXT, 
	simulations_akc_id TEXT, 
	PRIMARY KEY (investigation_akc_id, simulations_akc_id), 
	FOREIGN KEY(investigation_akc_id) REFERENCES "Investigation" (akc_id), 
	FOREIGN KEY(simulations_akc_id) REFERENCES "Simulation" (akc_id)
);
CREATE TABLE "Investigation_documents" (
	investigation_akc_id TEXT, 
	documents_source_uri TEXT, 
	PRIMARY KEY (investigation_akc_id, documents_source_uri), 
	FOREIGN KEY(investigation_akc_id) REFERENCES "Investigation" (akc_id), 
	FOREIGN KEY(documents_source_uri) REFERENCES "Reference" (source_uri)
);
CREATE TABLE "Investigation_conclusions" (
	investigation_akc_id TEXT, 
	conclusions_akc_id TEXT, 
	PRIMARY KEY (investigation_akc_id, conclusions_akc_id), 
	FOREIGN KEY(investigation_akc_id) REFERENCES "Investigation" (akc_id), 
	FOREIGN KEY(conclusions_akc_id) REFERENCES "Conclusion" (akc_id)
);
CREATE TABLE "Reference_investigations" (
	"Reference_source_uri" TEXT, 
	investigations_akc_id TEXT, 
	PRIMARY KEY ("Reference_source_uri", investigations_akc_id), 
	FOREIGN KEY("Reference_source_uri") REFERENCES "Reference" (source_uri), 
	FOREIGN KEY(investigations_akc_id) REFERENCES "Investigation" (akc_id)
);
CREATE TABLE "DataTransformation_was_generated_by" (
	"DataTransformation_akc_id" TEXT, 
	was_generated_by_id INTEGER, 
	PRIMARY KEY ("DataTransformation_akc_id", was_generated_by_id), 
	FOREIGN KEY("DataTransformation_akc_id") REFERENCES "DataTransformation" (akc_id), 
	FOREIGN KEY(was_generated_by_id) REFERENCES "InputOutputDataMap" (id)
);
CREATE TABLE "Conclusion_investigations" (
	"Conclusion_akc_id" TEXT, 
	investigations_akc_id TEXT, 
	PRIMARY KEY ("Conclusion_akc_id", investigations_akc_id), 
	FOREIGN KEY("Conclusion_akc_id") REFERENCES "Conclusion" (akc_id), 
	FOREIGN KEY(investigations_akc_id) REFERENCES "Investigation" (akc_id)
);
CREATE TABLE "Antigen_epitopes" (
	antigen_akc_id TEXT, 
	epitopes_akc_id TEXT, 
	PRIMARY KEY (antigen_akc_id, epitopes_akc_id), 
	FOREIGN KEY(antigen_akc_id) REFERENCES "Antigen" (akc_id), 
	FOREIGN KEY(epitopes_akc_id) REFERENCES "Epitope" (akc_id)
);
CREATE TABLE "AlleleDescription_aliases" (
	"AlleleDescription_allele_description_id" TEXT, 
	aliases TEXT, 
	PRIMARY KEY ("AlleleDescription_allele_description_id", aliases), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "AlleleDescription_paralogs" (
	"AlleleDescription_allele_description_id" TEXT, 
	paralogs TEXT, 
	PRIMARY KEY ("AlleleDescription_allele_description_id", paralogs), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "AlleleDescription_curational_tags" (
	"AlleleDescription_allele_description_id" TEXT, 
	curational_tags VARCHAR(18), 
	PRIMARY KEY ("AlleleDescription_allele_description_id", curational_tags), 
	FOREIGN KEY("AlleleDescription_allele_description_id") REFERENCES "AlleleDescription" (allele_description_id)
);
CREATE TABLE "Participant" (
	study_arm TEXT, 
	species TEXT, 
	sex TEXT, 
	age_min FLOAT, 
	age_max FLOAT, 
	age_unit TEXT, 
	age_event TEXT, 
	race TEXT, 
	ethnicity TEXT, 
	geolocation TEXT, 
	strain VARCHAR(20), 
	genotype_set TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(study_arm) REFERENCES "StudyArm" (akc_id), 
	FOREIGN KEY(species) REFERENCES "TaxonomicSpecies" (term_id), 
	FOREIGN KEY(sex) REFERENCES "PhenotypeAndTraits" (term_id), 
	FOREIGN KEY(age_unit) REFERENCES "Units" (term_id), 
	FOREIGN KEY(geolocation) REFERENCES "Geolocations" (term_id), 
	FOREIGN KEY(genotype_set) REFERENCES "AIRRGenotypeData" (akc_id)
);
CREATE TABLE "Diagnosis" (
	id INTEGER NOT NULL, 
	study_group_description TEXT, 
	disease_diagnosis VARCHAR, 
	disease_length TEXT, 
	disease_stage TEXT, 
	prior_therapies TEXT, 
	immunogen TEXT, 
	intervention TEXT, 
	medical_history TEXT, 
	"Subject_id" INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY("Subject_id") REFERENCES "Subject" (id)
);
CREATE TABLE "Repertoire" (
	repertoire_id TEXT NOT NULL, 
	repertoire_name TEXT, 
	repertoire_description TEXT, 
	study_study_id TEXT, 
	subject_id INTEGER, 
	PRIMARY KEY (repertoire_id), 
	FOREIGN KEY(study_study_id) REFERENCES "Study" (study_id), 
	FOREIGN KEY(subject_id) REFERENCES "Subject" (id)
);
CREATE TABLE "StudyEvent_study_arms" (
	"StudyEvent_akc_id" TEXT, 
	study_arms_akc_id TEXT, 
	PRIMARY KEY ("StudyEvent_akc_id", study_arms_akc_id), 
	FOREIGN KEY("StudyEvent_akc_id") REFERENCES "StudyEvent" (akc_id), 
	FOREIGN KEY(study_arms_akc_id) REFERENCES "StudyArm" (akc_id)
);
CREATE TABLE "SequenceDelineationV_alignment_labels" (
	"SequenceDelineationV_sequence_delineation_id" TEXT, 
	alignment_labels TEXT, 
	PRIMARY KEY ("SequenceDelineationV_sequence_delineation_id", alignment_labels), 
	FOREIGN KEY("SequenceDelineationV_sequence_delineation_id") REFERENCES "SequenceDelineationV" (sequence_delineation_id)
);
CREATE TABLE "LifeEvent" (
	type TEXT, 
	participant TEXT, 
	study_event TEXT, 
	life_event_type VARCHAR, 
	geolocation TEXT, 
	t0_event TEXT, 
	start INTEGER, 
	duration INTEGER, 
	time_unit TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(participant) REFERENCES "Participant" (akc_id), 
	FOREIGN KEY(study_event) REFERENCES "StudyEvent" (akc_id), 
	FOREIGN KEY(geolocation) REFERENCES "Geolocations" (term_id), 
	FOREIGN KEY(t0_event) REFERENCES "LifeEvent" (akc_id)
);
CREATE TABLE "DataProcessing" (
	data_processing_id TEXT NOT NULL, 
	primary_annotation BOOLEAN, 
	software_versions TEXT, 
	paired_reads_assembly TEXT, 
	quality_thresholds TEXT, 
	primer_match_cutoffs TEXT, 
	collapsing_method TEXT, 
	data_processing_protocols TEXT, 
	germline_database TEXT, 
	germline_set_ref TEXT, 
	analysis_provenance_id TEXT, 
	"Repertoire_repertoire_id" TEXT, 
	PRIMARY KEY (data_processing_id), 
	FOREIGN KEY("Repertoire_repertoire_id") REFERENCES "Repertoire" (repertoire_id)
);
CREATE TABLE "SampleProcessing" (
	sample_processing_id TEXT NOT NULL, 
	sample_id TEXT, 
	sample_type TEXT, 
	tissue VARCHAR, 
	anatomic_site TEXT, 
	disease_state_sample TEXT, 
	collection_time_point_relative FLOAT, 
	collection_time_point_relative_unit VARCHAR, 
	collection_time_point_reference TEXT, 
	biomaterial_provider TEXT, 
	tissue_processing TEXT, 
	cell_subset VARCHAR, 
	cell_phenotype TEXT, 
	cell_species VARCHAR, 
	single_cell BOOLEAN, 
	cell_number INTEGER, 
	cells_per_reaction INTEGER, 
	cell_storage BOOLEAN, 
	cell_quality TEXT, 
	cell_isolation TEXT, 
	cell_processing_protocol TEXT, 
	template_class VARCHAR(3), 
	template_quality TEXT, 
	template_amount FLOAT, 
	template_amount_unit VARCHAR, 
	library_generation_method VARCHAR(24), 
	library_generation_protocol TEXT, 
	library_generation_kit_version TEXT, 
	complete_sequences VARCHAR(20), 
	physical_linkage VARCHAR(16), 
	sequencing_run_id TEXT, 
	total_reads_passing_qc_filter INTEGER, 
	sequencing_platform TEXT, 
	sequencing_facility TEXT, 
	sequencing_run_date TIMESTAMP WITHOUT TIME ZONE, 
	sequencing_kit TEXT, 
	"Repertoire_repertoire_id" TEXT, 
	sequencing_files_sequencing_data_id TEXT, 
	PRIMARY KEY (sample_processing_id), 
	FOREIGN KEY("Repertoire_repertoire_id") REFERENCES "Repertoire" (repertoire_id), 
	FOREIGN KEY(sequencing_files_sequencing_data_id) REFERENCES "SequencingData" (sequencing_data_id)
);
CREATE TABLE "Investigation_participants" (
	investigation_akc_id TEXT, 
	participants_akc_id TEXT, 
	PRIMARY KEY (investigation_akc_id, participants_akc_id), 
	FOREIGN KEY(investigation_akc_id) REFERENCES "Investigation" (akc_id), 
	FOREIGN KEY(participants_akc_id) REFERENCES "Participant" (akc_id)
);
CREATE TABLE "ImmuneExposure" (
	exposure_material VARCHAR, 
	disease TEXT, 
	disease_stage TEXT, 
	disease_severity TEXT, 
	type TEXT, 
	participant TEXT, 
	study_event TEXT, 
	life_event_type VARCHAR, 
	geolocation TEXT, 
	t0_event TEXT, 
	start INTEGER, 
	duration INTEGER, 
	time_unit TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(disease) REFERENCES "Diseases" (term_id), 
	FOREIGN KEY(participant) REFERENCES "Participant" (akc_id), 
	FOREIGN KEY(study_event) REFERENCES "StudyEvent" (akc_id), 
	FOREIGN KEY(geolocation) REFERENCES "Geolocations" (term_id), 
	FOREIGN KEY(t0_event) REFERENCES "LifeEvent" (akc_id)
);
CREATE TABLE "Assessment" (
	life_event TEXT, 
	assessment_type TEXT, 
	target_entity_type TEXT, 
	measurement_value INTEGER, 
	measurement_unit VARCHAR, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(life_event) REFERENCES "LifeEvent" (akc_id)
);
CREATE TABLE "Specimen" (
	life_event TEXT, 
	tissue TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(life_event) REFERENCES "LifeEvent" (akc_id), 
	FOREIGN KEY(tissue) REFERENCES "UberAnatomy" (term_id)
);
CREATE TABLE "SpecimenCollection" (
	type TEXT, 
	participant TEXT, 
	study_event TEXT, 
	life_event_type VARCHAR, 
	geolocation TEXT, 
	t0_event TEXT, 
	start INTEGER, 
	duration INTEGER, 
	time_unit TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(participant) REFERENCES "Participant" (akc_id), 
	FOREIGN KEY(study_event) REFERENCES "StudyEvent" (akc_id), 
	FOREIGN KEY(geolocation) REFERENCES "Geolocations" (term_id), 
	FOREIGN KEY(t0_event) REFERENCES "LifeEvent" (akc_id)
);
CREATE TABLE "Participant_life_events" (
	"Participant_akc_id" TEXT, 
	life_events_akc_id TEXT, 
	PRIMARY KEY ("Participant_akc_id", life_events_akc_id), 
	FOREIGN KEY("Participant_akc_id") REFERENCES "Participant" (akc_id), 
	FOREIGN KEY(life_events_akc_id) REFERENCES "LifeEvent" (akc_id)
);
CREATE TABLE "DataProcessing_data_processing_files" (
	"DataProcessing_data_processing_id" TEXT, 
	data_processing_files TEXT, 
	PRIMARY KEY ("DataProcessing_data_processing_id", data_processing_files), 
	FOREIGN KEY("DataProcessing_data_processing_id") REFERENCES "DataProcessing" (data_processing_id)
);
CREATE TABLE "SpecimenProcessing" (
	type TEXT, 
	specimen TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id)
);
CREATE TABLE "CellIsolationProcessing" (
	tissue_processing TEXT, 
	cell_subset TEXT, 
	cell_phenotype TEXT, 
	cell_species TEXT, 
	single_cell BOOLEAN, 
	cell_number INTEGER, 
	cells_per_reaction INTEGER, 
	cell_storage BOOLEAN, 
	cell_quality TEXT, 
	cell_isolation TEXT, 
	cell_processing_protocol TEXT, 
	type TEXT, 
	specimen TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(cell_subset) REFERENCES "Cells" (term_id), 
	FOREIGN KEY(cell_species) REFERENCES "TaxonomicSpecies" (term_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id)
);
CREATE TABLE "LibraryPreparationProcessing" (
	template_class VARCHAR(3), 
	template_quality TEXT, 
	template_amount FLOAT, 
	template_amount_unit VARCHAR, 
	library_generation_method VARCHAR(24), 
	library_generation_protocol TEXT, 
	library_generation_kit_version TEXT, 
	complete_sequences VARCHAR(20), 
	physical_linkage VARCHAR(16), 
	type TEXT, 
	specimen TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id)
);
CREATE TABLE "Assay" (
	specimen TEXT, 
	type TEXT, 
	assay_type VARCHAR, 
	has_specified_output TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id), 
	FOREIGN KEY(has_specified_output) REFERENCES "AKDataItem" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay" (
	repertoire_id TEXT, 
	sequence_files TEXT, 
	sequencing_run_id TEXT, 
	total_reads_passing_qc_filter INTEGER, 
	sequencing_platform TEXT, 
	sequencing_facility TEXT, 
	sequencing_run_date TIMESTAMP WITHOUT TIME ZONE, 
	sequencing_kit TEXT, 
	specimen TEXT, 
	type TEXT, 
	assay_type VARCHAR, 
	has_specified_output TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	sequencing_files_sequencing_data_id TEXT, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(sequence_files) REFERENCES "AIRRSequencingData" (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id), 
	FOREIGN KEY(has_specified_output) REFERENCES "AKDataItem" (akc_id), 
	FOREIGN KEY(sequencing_files_sequencing_data_id) REFERENCES "SequencingData" (sequencing_data_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay" (
	mhc_evidence TEXT, 
	specimen TEXT, 
	type TEXT, 
	assay_type VARCHAR, 
	has_specified_output TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	measurement_category VARCHAR(21), 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id), 
	FOREIGN KEY(has_specified_output) REFERENCES "AKDataItem" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay" (
	specimen TEXT, 
	type TEXT, 
	assay_type VARCHAR, 
	has_specified_output TEXT, 
	name TEXT, 
	description TEXT, 
	akc_id TEXT NOT NULL, 
	PRIMARY KEY (akc_id), 
	FOREIGN KEY(specimen) REFERENCES "Specimen" (akc_id), 
	FOREIGN KEY(has_specified_output) REFERENCES "AKDataItem" (akc_id)
);
CREATE TABLE "PCRTarget" (
	id INTEGER NOT NULL, 
	pcr_target_locus VARCHAR(3), 
	forward_pcr_primer_target_location TEXT, 
	reverse_pcr_primer_target_location TEXT, 
	"LibraryPreparationProcessing_akc_id" TEXT, 
	"NucleicAcidProcessing_id" INTEGER, 
	"SampleProcessing_sample_processing_id" TEXT, 
	PRIMARY KEY (id), 
	FOREIGN KEY("LibraryPreparationProcessing_akc_id") REFERENCES "LibraryPreparationProcessing" (akc_id), 
	FOREIGN KEY("NucleicAcidProcessing_id") REFERENCES "NucleicAcidProcessing" (id), 
	FOREIGN KEY("SampleProcessing_sample_processing_id") REFERENCES "SampleProcessing" (sample_processing_id)
);
CREATE TABLE "Investigation_assays" (
	investigation_akc_id TEXT, 
	assays_akc_id TEXT, 
	PRIMARY KEY (investigation_akc_id, assays_akc_id), 
	FOREIGN KEY(investigation_akc_id) REFERENCES "Investigation" (akc_id), 
	FOREIGN KEY(assays_akc_id) REFERENCES "Assay" (akc_id)
);
CREATE TABLE "Assay_specimen_processing" (
	assay_akc_id TEXT, 
	specimen_processing_akc_id TEXT, 
	PRIMARY KEY (assay_akc_id, specimen_processing_akc_id), 
	FOREIGN KEY(assay_akc_id) REFERENCES "Assay" (akc_id), 
	FOREIGN KEY(specimen_processing_akc_id) REFERENCES "SpecimenProcessing" (akc_id)
);
CREATE TABLE "Assay_ab_tcell_complexes" (
	assay_akc_id TEXT, 
	ab_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY (assay_akc_id, ab_tcell_complexes_akc_id), 
	FOREIGN KEY(assay_akc_id) REFERENCES "Assay" (akc_id), 
	FOREIGN KEY(ab_tcell_complexes_akc_id) REFERENCES "AlphaBetaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "Assay_gd_tcell_complexes" (
	assay_akc_id TEXT, 
	gd_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY (assay_akc_id, gd_tcell_complexes_akc_id), 
	FOREIGN KEY(assay_akc_id) REFERENCES "Assay" (akc_id), 
	FOREIGN KEY(gd_tcell_complexes_akc_id) REFERENCES "GammaDeltaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "Assay_hk_bcell_complexes" (
	assay_akc_id TEXT, 
	hk_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY (assay_akc_id, hk_bcell_complexes_akc_id), 
	FOREIGN KEY(assay_akc_id) REFERENCES "Assay" (akc_id), 
	FOREIGN KEY(hk_bcell_complexes_akc_id) REFERENCES "HeavyKappaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "Assay_hl_bcell_complexes" (
	assay_akc_id TEXT, 
	hl_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY (assay_akc_id, hl_bcell_complexes_akc_id), 
	FOREIGN KEY(assay_akc_id) REFERENCES "Assay" (akc_id), 
	FOREIGN KEY(hl_bcell_complexes_akc_id) REFERENCES "HeavyLambdaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay_specimen_processing" (
	"AIRRSequencingAssay_akc_id" TEXT, 
	specimen_processing_akc_id TEXT, 
	PRIMARY KEY ("AIRRSequencingAssay_akc_id", specimen_processing_akc_id), 
	FOREIGN KEY("AIRRSequencingAssay_akc_id") REFERENCES "AIRRSequencingAssay" (akc_id), 
	FOREIGN KEY(specimen_processing_akc_id) REFERENCES "SpecimenProcessing" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay_ab_tcell_complexes" (
	"AIRRSequencingAssay_akc_id" TEXT, 
	ab_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AIRRSequencingAssay_akc_id", ab_tcell_complexes_akc_id), 
	FOREIGN KEY("AIRRSequencingAssay_akc_id") REFERENCES "AIRRSequencingAssay" (akc_id), 
	FOREIGN KEY(ab_tcell_complexes_akc_id) REFERENCES "AlphaBetaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay_gd_tcell_complexes" (
	"AIRRSequencingAssay_akc_id" TEXT, 
	gd_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AIRRSequencingAssay_akc_id", gd_tcell_complexes_akc_id), 
	FOREIGN KEY("AIRRSequencingAssay_akc_id") REFERENCES "AIRRSequencingAssay" (akc_id), 
	FOREIGN KEY(gd_tcell_complexes_akc_id) REFERENCES "GammaDeltaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay_hk_bcell_complexes" (
	"AIRRSequencingAssay_akc_id" TEXT, 
	hk_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AIRRSequencingAssay_akc_id", hk_bcell_complexes_akc_id), 
	FOREIGN KEY("AIRRSequencingAssay_akc_id") REFERENCES "AIRRSequencingAssay" (akc_id), 
	FOREIGN KEY(hk_bcell_complexes_akc_id) REFERENCES "HeavyKappaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "AIRRSequencingAssay_hl_bcell_complexes" (
	"AIRRSequencingAssay_akc_id" TEXT, 
	hl_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AIRRSequencingAssay_akc_id", hl_bcell_complexes_akc_id), 
	FOREIGN KEY("AIRRSequencingAssay_akc_id") REFERENCES "AIRRSequencingAssay" (akc_id), 
	FOREIGN KEY(hl_bcell_complexes_akc_id) REFERENCES "HeavyLambdaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay_specimen_processing" (
	"TCellReceptorEpitopeBindingAssay_akc_id" TEXT, 
	specimen_processing_akc_id TEXT, 
	PRIMARY KEY ("TCellReceptorEpitopeBindingAssay_akc_id", specimen_processing_akc_id), 
	FOREIGN KEY("TCellReceptorEpitopeBindingAssay_akc_id") REFERENCES "TCellReceptorEpitopeBindingAssay" (akc_id), 
	FOREIGN KEY(specimen_processing_akc_id) REFERENCES "SpecimenProcessing" (akc_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay_ab_tcell_complexes" (
	"TCellReceptorEpitopeBindingAssay_akc_id" TEXT, 
	ab_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("TCellReceptorEpitopeBindingAssay_akc_id", ab_tcell_complexes_akc_id), 
	FOREIGN KEY("TCellReceptorEpitopeBindingAssay_akc_id") REFERENCES "TCellReceptorEpitopeBindingAssay" (akc_id), 
	FOREIGN KEY(ab_tcell_complexes_akc_id) REFERENCES "AlphaBetaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay_gd_tcell_complexes" (
	"TCellReceptorEpitopeBindingAssay_akc_id" TEXT, 
	gd_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("TCellReceptorEpitopeBindingAssay_akc_id", gd_tcell_complexes_akc_id), 
	FOREIGN KEY("TCellReceptorEpitopeBindingAssay_akc_id") REFERENCES "TCellReceptorEpitopeBindingAssay" (akc_id), 
	FOREIGN KEY(gd_tcell_complexes_akc_id) REFERENCES "GammaDeltaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay_hk_bcell_complexes" (
	"TCellReceptorEpitopeBindingAssay_akc_id" TEXT, 
	hk_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("TCellReceptorEpitopeBindingAssay_akc_id", hk_bcell_complexes_akc_id), 
	FOREIGN KEY("TCellReceptorEpitopeBindingAssay_akc_id") REFERENCES "TCellReceptorEpitopeBindingAssay" (akc_id), 
	FOREIGN KEY(hk_bcell_complexes_akc_id) REFERENCES "HeavyKappaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "TCellReceptorEpitopeBindingAssay_hl_bcell_complexes" (
	"TCellReceptorEpitopeBindingAssay_akc_id" TEXT, 
	hl_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("TCellReceptorEpitopeBindingAssay_akc_id", hl_bcell_complexes_akc_id), 
	FOREIGN KEY("TCellReceptorEpitopeBindingAssay_akc_id") REFERENCES "TCellReceptorEpitopeBindingAssay" (akc_id), 
	FOREIGN KEY(hl_bcell_complexes_akc_id) REFERENCES "HeavyLambdaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay_specimen_processing" (
	"AntibodyAntigenBindingAssay_akc_id" TEXT, 
	specimen_processing_akc_id TEXT, 
	PRIMARY KEY ("AntibodyAntigenBindingAssay_akc_id", specimen_processing_akc_id), 
	FOREIGN KEY("AntibodyAntigenBindingAssay_akc_id") REFERENCES "AntibodyAntigenBindingAssay" (akc_id), 
	FOREIGN KEY(specimen_processing_akc_id) REFERENCES "SpecimenProcessing" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay_ab_tcell_complexes" (
	"AntibodyAntigenBindingAssay_akc_id" TEXT, 
	ab_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AntibodyAntigenBindingAssay_akc_id", ab_tcell_complexes_akc_id), 
	FOREIGN KEY("AntibodyAntigenBindingAssay_akc_id") REFERENCES "AntibodyAntigenBindingAssay" (akc_id), 
	FOREIGN KEY(ab_tcell_complexes_akc_id) REFERENCES "AlphaBetaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay_gd_tcell_complexes" (
	"AntibodyAntigenBindingAssay_akc_id" TEXT, 
	gd_tcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AntibodyAntigenBindingAssay_akc_id", gd_tcell_complexes_akc_id), 
	FOREIGN KEY("AntibodyAntigenBindingAssay_akc_id") REFERENCES "AntibodyAntigenBindingAssay" (akc_id), 
	FOREIGN KEY(gd_tcell_complexes_akc_id) REFERENCES "GammaDeltaTCRpMHCComplex" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay_hk_bcell_complexes" (
	"AntibodyAntigenBindingAssay_akc_id" TEXT, 
	hk_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AntibodyAntigenBindingAssay_akc_id", hk_bcell_complexes_akc_id), 
	FOREIGN KEY("AntibodyAntigenBindingAssay_akc_id") REFERENCES "AntibodyAntigenBindingAssay" (akc_id), 
	FOREIGN KEY(hk_bcell_complexes_akc_id) REFERENCES "HeavyKappaBCRAntigenComplex" (akc_id)
);
CREATE TABLE "AntibodyAntigenBindingAssay_hl_bcell_complexes" (
	"AntibodyAntigenBindingAssay_akc_id" TEXT, 
	hl_bcell_complexes_akc_id TEXT, 
	PRIMARY KEY ("AntibodyAntigenBindingAssay_akc_id", hl_bcell_complexes_akc_id), 
	FOREIGN KEY("AntibodyAntigenBindingAssay_akc_id") REFERENCES "AntibodyAntigenBindingAssay" (akc_id), 
	FOREIGN KEY(hl_bcell_complexes_akc_id) REFERENCES "HeavyLambdaBCRAntigenComplex" (akc_id)
);

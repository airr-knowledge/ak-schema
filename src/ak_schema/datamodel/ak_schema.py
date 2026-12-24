# Auto generated from ak_schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-12-24T19:34:12
# Schema: ak-schema
#
# id: https://github.com/airr-knowledge/ak-schema
# description: Common data model schema for the AIRR Knowledge Commons
# license: GNU GPL v3.0

import dataclasses
import re
from jsonasobj2 import JsonObj, as_dict
from typing import Optional, List, Union, Dict, ClassVar, Any
from dataclasses import dataclass
from datetime import date, datetime, time
from linkml_runtime.linkml_model.meta import EnumDefinition, PermissibleValue, PvFormulaOptions

from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.metamodelcore import empty_list, empty_dict, bnode
from linkml_runtime.utils.yamlutils import YAMLRoot, extended_str, extended_float, extended_int
from linkml_runtime.utils.dataclass_extensions_376 import dataclasses_init_fn_with_kwargs
from linkml_runtime.utils.formatutils import camelcase, underscore, sfx
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from rdflib import Namespace, URIRef
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.metamodelcore import Bool, Curie, Decimal, ElementIdentifier, NCName, NodeIdentifier, URI, URIorCURIE, XSDDate, XSDDateTime, XSDTime

metamodel_version = "1.7.0"
version = None

# Overwrite dataclasses _init_fn to add **kwargs in __init__
dataclasses._init_fn = dataclasses_init_fn_with_kwargs

# Namespaces
AKC = CurieNamespace('AKC', 'https://airr-knowledge.org/airrkb/api/v1/id/')
APOLLO_SV = CurieNamespace('APOLLO_SV', 'http://purl.obolibrary.org/obo/APOLLO_SV_')
BFO = CurieNamespace('BFO', 'http://purl.obolibrary.org/obo/BFO_')
CHEBI = CurieNamespace('CHEBI', 'http://purl.obolibrary.org/obo/CHEBI_')
CL = CurieNamespace('CL', 'http://purl.obolibrary.org/obo/CL_')
DOID = CurieNamespace('DOID', 'http://purl.obolibrary.org/obo/DOID_')
ECO = CurieNamespace('ECO', 'http://purl.obolibrary.org/obo/ECO_')
EXO = CurieNamespace('EXO', 'http://purl.obolibrary.org/obo/EXO_')
GAZ = CurieNamespace('GAZ', 'http://purl.obolibrary.org/obo/GAZ_')
GO = CurieNamespace('GO', 'http://purl.obolibrary.org/obo/GO_')
IAO = CurieNamespace('IAO', 'http://purl.obolibrary.org/obo/IAO_')
IEDB_ASSAY = CurieNamespace('IEDB_ASSAY', 'http://www.iedb.org/assay/')
IEDB_EPITOPE = CurieNamespace('IEDB_EPITOPE', 'http://www.iedb.org/epitope/')
IEDB_RECEPTOR = CurieNamespace('IEDB_RECEPTOR', 'http://www.iedb.org/receptor/')
IEDB_REFERENCE = CurieNamespace('IEDB_REFERENCE', 'http://www.iedb.org/reference/')
MRO = CurieNamespace('MRO', 'http://purl.obolibrary.org/obo/MRO_')
NCBIPROTEIN = CurieNamespace('NCBIPROTEIN', 'http://www.ncbi.nlm.nih.gov/protein/')
NCBITAXON = CurieNamespace('NCBITAXON', 'http://purl.obolibrary.org/obo/NCBITaxon_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
OGMS = CurieNamespace('OGMS', 'http://purl.obolibrary.org/obo/OGMS_')
OMRSE = CurieNamespace('OMRSE', 'http://purl.obolibrary.org/obo/OMRSE_')
ONTIE = CurieNamespace('ONTIE', 'https://ontology.iedb.org/ontology/ONTIE_')
PATO = CurieNamespace('PATO', 'http://purl.obolibrary.org/obo/PATO_')
PMID = CurieNamespace('PMID', 'https://pubmed.ncbi.nlm.nih.gov/')
RO = CurieNamespace('RO', 'http://purl.obolibrary.org/obo/RO_')
SBO = CurieNamespace('SBO', 'http://purl.obolibrary.org/obo/SBO_')
UBERON = CurieNamespace('UBERON', 'http://purl.obolibrary.org/obo/UBERON_')
UNIPROT = CurieNamespace('UNIPROT', 'http://www.uniprot.org/uniprot/')
VO = CurieNamespace('VO', 'http://purl.obolibrary.org/obo/VO_')
AK_SCHEMA = CurieNamespace('ak_schema', 'https://github.com/airr-knowledge/ak-schema/')
BIOLINK = CurieNamespace('biolink', 'https://w3id.org/biolink/')
DC = CurieNamespace('dc', 'http://purl.org/dc/elements/1.1/')
DOI = CurieNamespace('doi', 'https://www.doi.org/')
EXAMPLE = CurieNamespace('example', 'https://example.org/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
RDF = CurieNamespace('rdf', 'http://www.w3.org/1999/02/22-rdf-syntax-ns#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SHEX = CurieNamespace('shex', 'http://www.w3.org/ns/shex#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = AK_SCHEMA


# Types
class String(str):
    """ A character string """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "string"
    type_model_uri = AK_SCHEMA.String


class Integer(int):
    """ An integer """
    type_class_uri = XSD["integer"]
    type_class_curie = "xsd:integer"
    type_name = "integer"
    type_model_uri = AK_SCHEMA.Integer


class Boolean(Bool):
    """ A binary (true or false) value """
    type_class_uri = XSD["boolean"]
    type_class_curie = "xsd:boolean"
    type_name = "boolean"
    type_model_uri = AK_SCHEMA.Boolean


class Float(float):
    """ A real number that conforms to the xsd:float specification """
    type_class_uri = XSD["float"]
    type_class_curie = "xsd:float"
    type_name = "float"
    type_model_uri = AK_SCHEMA.Float


class Double(float):
    """ A real number that conforms to the xsd:double specification """
    type_class_uri = XSD["double"]
    type_class_curie = "xsd:double"
    type_name = "double"
    type_model_uri = AK_SCHEMA.Double


class Decimal(Decimal):
    """ A real number with arbitrary precision that conforms to the xsd:decimal specification """
    type_class_uri = XSD["decimal"]
    type_class_curie = "xsd:decimal"
    type_name = "decimal"
    type_model_uri = AK_SCHEMA.Decimal


class Time(XSDTime):
    """ A time object represents a (local) time of day, independent of any particular day """
    type_class_uri = XSD["time"]
    type_class_curie = "xsd:time"
    type_name = "time"
    type_model_uri = AK_SCHEMA.Time


class Date(XSDDate):
    """ a date (year, month and day) in an idealized calendar """
    type_class_uri = XSD["date"]
    type_class_curie = "xsd:date"
    type_name = "date"
    type_model_uri = AK_SCHEMA.Date


class Datetime(XSDDateTime):
    """ The combination of a date and time """
    type_class_uri = XSD["dateTime"]
    type_class_curie = "xsd:dateTime"
    type_name = "datetime"
    type_model_uri = AK_SCHEMA.Datetime


class DateOrDatetime(str):
    """ Either a date or a datetime """
    type_class_uri = LINKML["DateOrDatetime"]
    type_class_curie = "linkml:DateOrDatetime"
    type_name = "date_or_datetime"
    type_model_uri = AK_SCHEMA.DateOrDatetime


class Uriorcurie(URIorCURIE):
    """ a URI or a CURIE """
    type_class_uri = XSD["anyURI"]
    type_class_curie = "xsd:anyURI"
    type_name = "uriorcurie"
    type_model_uri = AK_SCHEMA.Uriorcurie


class Curie(Curie):
    """ a compact URI """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "curie"
    type_model_uri = AK_SCHEMA.Curie


class Uri(URI):
    """ a complete URI """
    type_class_uri = XSD["anyURI"]
    type_class_curie = "xsd:anyURI"
    type_name = "uri"
    type_model_uri = AK_SCHEMA.Uri


class Ncname(NCName):
    """ Prefix part of CURIE """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "ncname"
    type_model_uri = AK_SCHEMA.Ncname


class Objectidentifier(ElementIdentifier):
    """ A URI or CURIE that represents an object in the model. """
    type_class_uri = SHEX["iri"]
    type_class_curie = "shex:iri"
    type_name = "objectidentifier"
    type_model_uri = AK_SCHEMA.Objectidentifier


class Nodeidentifier(NodeIdentifier):
    """ A URI, CURIE or BNODE that represents a node in a model. """
    type_class_uri = SHEX["nonLiteral"]
    type_class_curie = "shex:nonLiteral"
    type_name = "nodeidentifier"
    type_model_uri = AK_SCHEMA.Nodeidentifier


class Jsonpointer(str):
    """ A string encoding a JSON Pointer. The value of the string MUST conform to JSON Point syntax and SHOULD dereference to a valid object within the current instance document when encoded in tree form. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "jsonpointer"
    type_model_uri = AK_SCHEMA.Jsonpointer


class Jsonpath(str):
    """ A string encoding a JSON Path. The value of the string MUST conform to JSON Point syntax and SHOULD dereference to zero or more valid objects within the current instance document when encoded in tree form. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "jsonpath"
    type_model_uri = AK_SCHEMA.Jsonpath


class Sparqlpath(str):
    """ A string encoding a SPARQL Property Path. The value of the string MUST conform to SPARQL syntax and SHOULD dereference to zero or more valid objects within the current instance document when encoded as RDF. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "sparqlpath"
    type_model_uri = AK_SCHEMA.Sparqlpath


# Class references
class AKObjectAkcId(URIorCURIE):
    pass


class ForeignObjectSourceUri(URIorCURIE):
    pass


class NamedThingAkcId(AKObjectAkcId):
    pass


class ProcessAkcId(NamedThingAkcId):
    pass


class PlanSpecificationAkcId(NamedThingAkcId):
    pass


class OntologyTableTermId(URIorCURIE):
    pass


class BiomedicalInvestigationsTermId(OntologyTableTermId):
    pass


class PhenotypeAndTraitsTermId(OntologyTableTermId):
    pass


class DiseasesTermId(OntologyTableTermId):
    pass


class CellsTermId(OntologyTableTermId):
    pass


class MHCRestrictionTermId(OntologyTableTermId):
    pass


class TaxonomicSpeciesTermId(OntologyTableTermId):
    pass


class UberAnatomyTermId(OntologyTableTermId):
    pass


class UnitsTermId(OntologyTableTermId):
    pass


class InvestigationAkcId(ProcessAkcId):
    pass


class ReferenceSourceUri(ForeignObjectSourceUri):
    pass


class StudyArmAkcId(NamedThingAkcId):
    pass


class ParticipantAkcId(NamedThingAkcId):
    pass


class StudyEventAkcId(ProcessAkcId):
    pass


class LifeEventAkcId(ProcessAkcId):
    pass


class ImmuneExposureAkcId(LifeEventAkcId):
    pass


class AssessmentAkcId(ProcessAkcId):
    pass


class SpecimenAkcId(NamedThingAkcId):
    pass


class SpecimenCollectionAkcId(LifeEventAkcId):
    pass


class SpecimenProcessingAkcId(ProcessAkcId):
    pass


class CellIsolationProcessingAkcId(SpecimenProcessingAkcId):
    pass


class LibraryPreparationProcessingAkcId(SpecimenProcessingAkcId):
    pass


class AssayAkcId(ProcessAkcId):
    pass


class AIRRSequencingAssayAkcId(AssayAkcId):
    pass


class TCellReceptorEpitopeBindingAssayAkcId(AssayAkcId):
    pass


class AntibodyAntigenBindingAssayAkcId(AssayAkcId):
    pass


class AKDataItemAkcId(AKObjectAkcId):
    pass


class AKDataSetAkcId(AKDataItemAkcId):
    pass


class SequenceDataAkcId(AKDataItemAkcId):
    pass


class AIRRSequencingDataAkcId(SequenceDataAkcId):
    pass


class AIRRSequenceAnnotationDataAkcId(AKDataItemAkcId):
    pass


class AIRRGenotypeDataAkcId(AKDataSetAkcId):
    pass


class RNATranscriptomeDataAkcId(SequenceDataAkcId):
    pass


class DataTransformationAkcId(ProcessAkcId):
    pass


class ConclusionAkcId(NamedThingAkcId):
    pass


class ImmuneSystemAkcId(NamedThingAkcId):
    pass


class ChainAkcId(AKObjectAkcId):
    pass


class CanonicalAlphaChainAkcId(ChainAkcId):
    pass


class CanonicalBetaChainAkcId(ChainAkcId):
    pass


class CanonicalDeltaChainAkcId(ChainAkcId):
    pass


class CanonicalGammaChainAkcId(ChainAkcId):
    pass


class CanonicalHeavyChainAkcId(ChainAkcId):
    pass


class CanonicalKappaChainAkcId(ChainAkcId):
    pass


class CanonicalLambdaChainAkcId(ChainAkcId):
    pass


class AlphaChainAkcId(ChainAkcId):
    pass


class BetaChainAkcId(ChainAkcId):
    pass


class DeltaChainAkcId(ChainAkcId):
    pass


class GammaChainAkcId(ChainAkcId):
    pass


class HeavyChainAkcId(ChainAkcId):
    pass


class KappaChainAkcId(ChainAkcId):
    pass


class LambdaChainAkcId(ChainAkcId):
    pass


class ImmuneReceptorAkcId(AKObjectAkcId):
    pass


class TCellReceptorAkcId(ImmuneReceptorAkcId):
    pass


class AlphaBetaTCRAkcId(TCellReceptorAkcId):
    pass


class GammaDeltaTCRAkcId(TCellReceptorAkcId):
    pass


class BCellReceptorAkcId(ImmuneReceptorAkcId):
    pass


class HeavyKappaBCRAkcId(BCellReceptorAkcId):
    pass


class HeavyLambdaBCRAkcId(BCellReceptorAkcId):
    pass


class EpitopeAkcId(AKObjectAkcId):
    pass


class PeptidicEpitopeAkcId(EpitopeAkcId):
    pass


class DiscontinuousEpitopeAkcId(EpitopeAkcId):
    pass


class NonPeptidicEpitopeAkcId(EpitopeAkcId):
    pass


class AntigenAkcId(AKObjectAkcId):
    pass


class MajorHistocompatibilityComplexAkcId(AKObjectAkcId):
    pass


class HeavyKappaBCRAntigenComplexAkcId(AKObjectAkcId):
    pass


class HeavyLambdaBCRAntigenComplexAkcId(AKObjectAkcId):
    pass


class AlphaBetaTCRpMHCComplexAkcId(AKObjectAkcId):
    pass


class GammaDeltaTCRpMHCComplexAkcId(AKObjectAkcId):
    pass


class ChainCompositeAkcId(AKObjectAkcId):
    pass


class AlphaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class BetaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class DeltaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class GammaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class AlphaBetaTCRComplexCompositeAkcId(AKObjectAkcId):
    pass


class GammaDeltaTCRComplexCompositeAkcId(AKObjectAkcId):
    pass


class HeavyChainCompositeAkcId(ChainCompositeAkcId):
    pass


class KappaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class LambdaChainCompositeAkcId(ChainCompositeAkcId):
    pass


class HeavyKappaBCRComplexCompositeAkcId(AKObjectAkcId):
    pass


class HeavyLambdaBCRComplexCompositeAkcId(AKObjectAkcId):
    pass


class PairedAlphaBetaTCRComplexCompositeAkcId(AlphaBetaTCRComplexCompositeAkcId):
    pass


class PairedGammaDeltaTCRComplexCompositeAkcId(GammaDeltaTCRComplexCompositeAkcId):
    pass


class PairedHeavyKappaBCRComplexCompositeAkcId(HeavyKappaBCRComplexCompositeAkcId):
    pass


class PairedHeavyLambdaBCRComplexCompositeAkcId(HeavyLambdaBCRComplexCompositeAkcId):
    pass


class ModelAkcId(NamedThingAkcId):
    pass


class ConceptualModelAkcId(ModelAkcId):
    pass


class CommunicativeModelAkcId(ModelAkcId):
    pass


class ModelSpecificationAkcId(PlanSpecificationAkcId):
    pass


class ModelingFrameworkAkcId(NamedThingAkcId):
    pass


class SimulationAkcId(ProcessAkcId):
    pass


class SimilarityCalculationAkcId(AKObjectAkcId):
    pass


class ChainSimilarityAkcId(SimilarityCalculationAkcId):
    pass


class AcknowledgementAcknowledgementId(extended_str):
    pass


class RearrangedSequenceSequenceId(extended_str):
    pass


class UnrearrangedSequenceSequenceId(extended_str):
    pass


class SequenceDelineationVSequenceDelineationId(extended_str):
    pass


class AlleleDescriptionAlleleDescriptionId(extended_str):
    pass


class GermlineSetGermlineSetId(extended_str):
    pass


class GenotypeSetReceptorGenotypeSetId(extended_str):
    pass


class GenotypeReceptorGenotypeId(extended_str):
    pass


class MHCGenotypeSetMhcGenotypeSetId(extended_str):
    pass


class MHCGenotypeMhcGenotypeId(extended_str):
    pass


class MHCAlleleAlleleDesignation(extended_str):
    pass


class StudyStudyId(extended_str):
    pass


class SequencingDataSequencingDataId(extended_str):
    pass


class DataProcessingDataProcessingId(extended_str):
    pass


class RepertoireRepertoireId(extended_str):
    pass


class RepertoireGroupRepertoireGroupId(extended_str):
    pass


class AlignmentSequenceId(extended_str):
    pass


class RearrangementSequenceId(extended_str):
    pass


class CloneCloneId(extended_str):
    pass


class TreeTreeId(extended_str):
    pass


class CellCellId(extended_str):
    pass


class CellExpressionExpressionId(extended_str):
    pass


class ReceptorReceptorId(extended_str):
    pass


class SampleProcessingSampleProcessingId(extended_str):
    pass


class QueryAlphaBetaTCRAkcId(TCellReceptorAkcId):
    pass


class QueryExperimentAkcId(URIorCURIE):
    pass


@dataclass(repr=False)
class AKObject(YAMLRoot):
    """
    Anything uniquely identifiable in the AKC.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AKObject"]
    class_class_curie: ClassVar[str] = "ak_schema:AKObject"
    class_name: ClassVar[str] = "AKObject"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AKObject

    akc_id: Union[str, AKObjectAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AKObjectAkcId):
            self.akc_id = AKObjectAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ForeignObject(YAMLRoot):
    """
    An object held outside of the AK.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ForeignObject"]
    class_class_curie: ClassVar[str] = "ak_schema:ForeignObject"
    class_name: ClassVar[str] = "ForeignObject"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ForeignObject

    source_uri: Union[str, ForeignObjectSourceUri] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.source_uri):
            self.MissingRequiredField("source_uri")
        if not isinstance(self.source_uri, ForeignObjectSourceUri):
            self.source_uri = ForeignObjectSourceUri(self.source_uri)

        super().__post_init__(**kwargs)


class AIRRStandards(YAMLRoot):
    """
    An object directly converted from the AIRR schema.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRStandards"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRStandards"
    class_name: ClassVar[str] = "AIRRStandards"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRStandards


class AIRRStandardsV1p6(YAMLRoot):
    """
    An object directly converted from AIRR schema version 1.6.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRStandardsV1p6"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRStandardsV1p6"
    class_name: ClassVar[str] = "AIRRStandards_v1p6"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRStandardsV1p6


class AIRRStandardsV2p0(YAMLRoot):
    """
    An object directly converted from AIRR schema version 2.0.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRStandardsV2p0"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRStandardsV2p0"
    class_name: ClassVar[str] = "AIRRStandards_v2p0"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRStandardsV2p0


@dataclass(repr=False)
class NamedThing(AKObject):
    """
    Name and description for AKC things.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["NamedThing"]
    class_class_curie: ClassVar[str] = "ak_schema:NamedThing"
    class_name: ClassVar[str] = "NamedThing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.NamedThing

    akc_id: Union[str, NamedThingAkcId] = None
    name: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Process(NamedThing):
    """
    A generic process.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = BFO["0000015"]
    class_class_curie: ClassVar[str] = "BFO:0000015"
    class_name: ClassVar[str] = "Process"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Process

    akc_id: Union[str, ProcessAkcId] = None

@dataclass(repr=False)
class PlanSpecification(NamedThing):
    """
    A plan with specified actions to meet some objectives.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PlanSpecification"]
    class_class_curie: ClassVar[str] = "ak_schema:PlanSpecification"
    class_name: ClassVar[str] = "PlanSpecification"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PlanSpecification

    akc_id: Union[str, PlanSpecificationAkcId] = None

@dataclass(repr=False)
class OntologyTable(YAMLRoot):
    """
    standard schema for an ontology table
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["OntologyTable"]
    class_class_curie: ClassVar[str] = "ak_schema:OntologyTable"
    class_name: ClassVar[str] = "OntologyTable"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.OntologyTable

    term_id: Union[str, OntologyTableTermId] = None
    term_label: Optional[str] = None
    parent: Optional[Union[Union[str, OntologyTableTermId], List[Union[str, OntologyTableTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, OntologyTableTermId):
            self.term_id = OntologyTableTermId(self.term_id)

        if self.term_label is not None and not isinstance(self.term_label, str):
            self.term_label = str(self.term_label)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, OntologyTableTermId) else OntologyTableTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BiomedicalInvestigations(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["BiomedicalInvestigations"]
    class_class_curie: ClassVar[str] = "ak_schema:BiomedicalInvestigations"
    class_name: ClassVar[str] = "BiomedicalInvestigations"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.BiomedicalInvestigations

    term_id: Union[str, BiomedicalInvestigationsTermId] = None
    parent: Optional[Union[Union[str, BiomedicalInvestigationsTermId], List[Union[str, BiomedicalInvestigationsTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, BiomedicalInvestigationsTermId):
            self.term_id = BiomedicalInvestigationsTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, BiomedicalInvestigationsTermId) else BiomedicalInvestigationsTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypeAndTraits(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PhenotypeAndTraits"]
    class_class_curie: ClassVar[str] = "ak_schema:PhenotypeAndTraits"
    class_name: ClassVar[str] = "PhenotypeAndTraits"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PhenotypeAndTraits

    term_id: Union[str, PhenotypeAndTraitsTermId] = None
    parent: Optional[Union[Union[str, PhenotypeAndTraitsTermId], List[Union[str, PhenotypeAndTraitsTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, PhenotypeAndTraitsTermId):
            self.term_id = PhenotypeAndTraitsTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, PhenotypeAndTraitsTermId) else PhenotypeAndTraitsTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Diseases(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Diseases"]
    class_class_curie: ClassVar[str] = "ak_schema:Diseases"
    class_name: ClassVar[str] = "Diseases"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Diseases

    term_id: Union[str, DiseasesTermId] = None
    parent: Optional[Union[Union[str, DiseasesTermId], List[Union[str, DiseasesTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, DiseasesTermId):
            self.term_id = DiseasesTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, DiseasesTermId) else DiseasesTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Cells(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Cells"]
    class_class_curie: ClassVar[str] = "ak_schema:Cells"
    class_name: ClassVar[str] = "Cells"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Cells

    term_id: Union[str, CellsTermId] = None
    parent: Optional[Union[Union[str, CellsTermId], List[Union[str, CellsTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, CellsTermId):
            self.term_id = CellsTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, CellsTermId) else CellsTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MHCRestriction(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["MHCRestriction"]
    class_class_curie: ClassVar[str] = "ak_schema:MHCRestriction"
    class_name: ClassVar[str] = "MHCRestriction"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MHCRestriction

    term_id: Union[str, MHCRestrictionTermId] = None
    parent: Optional[Union[Union[str, MHCRestrictionTermId], List[Union[str, MHCRestrictionTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, MHCRestrictionTermId):
            self.term_id = MHCRestrictionTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, MHCRestrictionTermId) else MHCRestrictionTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaxonomicSpecies(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["TaxonomicSpecies"]
    class_class_curie: ClassVar[str] = "ak_schema:TaxonomicSpecies"
    class_name: ClassVar[str] = "TaxonomicSpecies"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.TaxonomicSpecies

    term_id: Union[str, TaxonomicSpeciesTermId] = None
    parent: Optional[Union[Union[str, TaxonomicSpeciesTermId], List[Union[str, TaxonomicSpeciesTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, TaxonomicSpeciesTermId):
            self.term_id = TaxonomicSpeciesTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, TaxonomicSpeciesTermId) else TaxonomicSpeciesTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UberAnatomy(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["UberAnatomy"]
    class_class_curie: ClassVar[str] = "ak_schema:UberAnatomy"
    class_name: ClassVar[str] = "UberAnatomy"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.UberAnatomy

    term_id: Union[str, UberAnatomyTermId] = None
    parent: Optional[Union[Union[str, UberAnatomyTermId], List[Union[str, UberAnatomyTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, UberAnatomyTermId):
            self.term_id = UberAnatomyTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, UberAnatomyTermId) else UberAnatomyTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Units(OntologyTable):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Units"]
    class_class_curie: ClassVar[str] = "ak_schema:Units"
    class_name: ClassVar[str] = "Units"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Units

    term_id: Union[str, UnitsTermId] = None
    parent: Optional[Union[Union[str, UnitsTermId], List[Union[str, UnitsTermId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.term_id):
            self.MissingRequiredField("term_id")
        if not isinstance(self.term_id, UnitsTermId):
            self.term_id = UnitsTermId(self.term_id)

        if not isinstance(self.parent, list):
            self.parent = [self.parent] if self.parent is not None else []
        self.parent = [v if isinstance(v, UnitsTermId) else UnitsTermId(v) for v in self.parent]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AIRRKnowledgeCommons(YAMLRoot):
    """
    A container for instances of multiple classes.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRKnowledgeCommons"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRKnowledgeCommons"
    class_name: ClassVar[str] = "AIRRKnowledgeCommons"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRKnowledgeCommons

    investigations: Optional[Union[Dict[Union[str, InvestigationAkcId], Union[dict, "Investigation"]], List[Union[dict, "Investigation"]]]] = empty_dict()
    references: Optional[Union[Dict[Union[str, ReferenceSourceUri], Union[dict, "Reference"]], List[Union[dict, "Reference"]]]] = empty_dict()
    study_arms: Optional[Union[Dict[Union[str, StudyArmAkcId], Union[dict, "StudyArm"]], List[Union[dict, "StudyArm"]]]] = empty_dict()
    study_events: Optional[Union[Dict[Union[str, StudyEventAkcId], Union[dict, "StudyEvent"]], List[Union[dict, "StudyEvent"]]]] = empty_dict()
    participants: Optional[Union[Dict[Union[str, ParticipantAkcId], Union[dict, "Participant"]], List[Union[dict, "Participant"]]]] = empty_dict()
    life_events: Optional[Union[Dict[Union[str, LifeEventAkcId], Union[dict, "LifeEvent"]], List[Union[dict, "LifeEvent"]]]] = empty_dict()
    immune_exposures: Optional[Union[Dict[Union[str, ImmuneExposureAkcId], Union[dict, "ImmuneExposure"]], List[Union[dict, "ImmuneExposure"]]]] = empty_dict()
    assessments: Optional[Union[Dict[Union[str, AssessmentAkcId], Union[dict, "Assessment"]], List[Union[dict, "Assessment"]]]] = empty_dict()
    specimens: Optional[Union[Dict[Union[str, SpecimenAkcId], Union[dict, "Specimen"]], List[Union[dict, "Specimen"]]]] = empty_dict()
    specimen_collections: Optional[Union[Dict[Union[str, SpecimenCollectionAkcId], Union[dict, "SpecimenCollection"]], List[Union[dict, "SpecimenCollection"]]]] = empty_dict()
    specimen_processings: Optional[Union[Dict[Union[str, SpecimenProcessingAkcId], Union[dict, "SpecimenProcessing"]], List[Union[dict, "SpecimenProcessing"]]]] = empty_dict()
    assays: Optional[Union[Dict[Union[str, AssayAkcId], Union[dict, "Assay"]], List[Union[dict, "Assay"]]]] = empty_dict()
    datasets: Optional[Union[Dict[Union[str, AKDataSetAkcId], Union[dict, "AKDataSet"]], List[Union[dict, "AKDataSet"]]]] = empty_dict()
    sequence_data: Optional[Union[Dict[Union[str, SequenceDataAkcId], Union[dict, "SequenceData"]], List[Union[dict, "SequenceData"]]]] = empty_dict()
    transformations: Optional[Union[Dict[Union[str, DataTransformationAkcId], Union[dict, "DataTransformation"]], List[Union[dict, "DataTransformation"]]]] = empty_dict()
    input_output_map: Optional[Union[Union[dict, "InputOutputDataMap"], List[Union[dict, "InputOutputDataMap"]]]] = empty_list()
    conclusions: Optional[Union[Dict[Union[str, ConclusionAkcId], Union[dict, "Conclusion"]], List[Union[dict, "Conclusion"]]]] = empty_dict()
    alpha_chains: Optional[Union[Dict[Union[str, AlphaChainAkcId], Union[dict, "AlphaChain"]], List[Union[dict, "AlphaChain"]]]] = empty_dict()
    canonical_alpha_chains: Optional[Union[Dict[Union[str, CanonicalAlphaChainAkcId], Union[dict, "CanonicalAlphaChain"]], List[Union[dict, "CanonicalAlphaChain"]]]] = empty_dict()
    beta_chains: Optional[Union[Dict[Union[str, BetaChainAkcId], Union[dict, "BetaChain"]], List[Union[dict, "BetaChain"]]]] = empty_dict()
    canonical_beta_chains: Optional[Union[Dict[Union[str, CanonicalBetaChainAkcId], Union[dict, "CanonicalBetaChain"]], List[Union[dict, "CanonicalBetaChain"]]]] = empty_dict()
    ab_tcell_receptors: Optional[Union[Dict[Union[str, AlphaBetaTCRAkcId], Union[dict, "AlphaBetaTCR"]], List[Union[dict, "AlphaBetaTCR"]]]] = empty_dict()
    gamma_chains: Optional[Union[Dict[Union[str, GammaChainAkcId], Union[dict, "GammaChain"]], List[Union[dict, "GammaChain"]]]] = empty_dict()
    canonical_gamma_chains: Optional[Union[Dict[Union[str, CanonicalGammaChainAkcId], Union[dict, "CanonicalGammaChain"]], List[Union[dict, "CanonicalGammaChain"]]]] = empty_dict()
    delta_chains: Optional[Union[Dict[Union[str, DeltaChainAkcId], Union[dict, "DeltaChain"]], List[Union[dict, "DeltaChain"]]]] = empty_dict()
    canonical_delta_chains: Optional[Union[Dict[Union[str, CanonicalDeltaChainAkcId], Union[dict, "CanonicalDeltaChain"]], List[Union[dict, "CanonicalDeltaChain"]]]] = empty_dict()
    gd_tcell_receptors: Optional[Union[Dict[Union[str, GammaDeltaTCRAkcId], Union[dict, "GammaDeltaTCR"]], List[Union[dict, "GammaDeltaTCR"]]]] = empty_dict()
    heavy_chains: Optional[Union[Dict[Union[str, HeavyChainAkcId], Union[dict, "HeavyChain"]], List[Union[dict, "HeavyChain"]]]] = empty_dict()
    canonical_heavy_chains: Optional[Union[Dict[Union[str, CanonicalHeavyChainAkcId], Union[dict, "CanonicalHeavyChain"]], List[Union[dict, "CanonicalHeavyChain"]]]] = empty_dict()
    kappa_chains: Optional[Union[Dict[Union[str, KappaChainAkcId], Union[dict, "KappaChain"]], List[Union[dict, "KappaChain"]]]] = empty_dict()
    canonical_kappa_chains: Optional[Union[Dict[Union[str, CanonicalKappaChainAkcId], Union[dict, "CanonicalKappaChain"]], List[Union[dict, "CanonicalKappaChain"]]]] = empty_dict()
    lambda_chains: Optional[Union[Dict[Union[str, LambdaChainAkcId], Union[dict, "LambdaChain"]], List[Union[dict, "LambdaChain"]]]] = empty_dict()
    canonical_lambda_chains: Optional[Union[Dict[Union[str, CanonicalLambdaChainAkcId], Union[dict, "CanonicalLambdaChain"]], List[Union[dict, "CanonicalLambdaChain"]]]] = empty_dict()
    hk_bcell_receptors: Optional[Union[Dict[Union[str, HeavyKappaBCRAkcId], Union[dict, "HeavyKappaBCR"]], List[Union[dict, "HeavyKappaBCR"]]]] = empty_dict()
    hl_bcell_receptors: Optional[Union[Dict[Union[str, HeavyLambdaBCRAkcId], Union[dict, "HeavyLambdaBCR"]], List[Union[dict, "HeavyLambdaBCR"]]]] = empty_dict()
    antigens: Optional[Union[Dict[Union[str, AntigenAkcId], Union[dict, "Antigen"]], List[Union[dict, "Antigen"]]]] = empty_dict()
    epitopes: Optional[Union[Dict[Union[str, EpitopeAkcId], Union[dict, "Epitope"]], List[Union[dict, "Epitope"]]]] = empty_dict()
    mhcs: Optional[Union[Dict[Union[str, MajorHistocompatibilityComplexAkcId], Union[dict, "MajorHistocompatibilityComplex"]], List[Union[dict, "MajorHistocompatibilityComplex"]]]] = empty_dict()
    ab_tcell_complexes: Optional[Union[Dict[Union[str, AlphaBetaTCRpMHCComplexAkcId], Union[dict, "AlphaBetaTCRpMHCComplex"]], List[Union[dict, "AlphaBetaTCRpMHCComplex"]]]] = empty_dict()
    gd_tcell_complexes: Optional[Union[Dict[Union[str, GammaDeltaTCRpMHCComplexAkcId], Union[dict, "GammaDeltaTCRpMHCComplex"]], List[Union[dict, "GammaDeltaTCRpMHCComplex"]]]] = empty_dict()
    hk_bcell_complexes: Optional[Union[Dict[Union[str, HeavyKappaBCRAntigenComplexAkcId], Union[dict, "HeavyKappaBCRAntigenComplex"]], List[Union[dict, "HeavyKappaBCRAntigenComplex"]]]] = empty_dict()
    hl_bcell_complexes: Optional[Union[Dict[Union[str, HeavyLambdaBCRAntigenComplexAkcId], Union[dict, "HeavyLambdaBCRAntigenComplex"]], List[Union[dict, "HeavyLambdaBCRAntigenComplex"]]]] = empty_dict()
    ab_complex_composites: Optional[Union[Dict[Union[str, AlphaBetaTCRComplexCompositeAkcId], Union[dict, "AlphaBetaTCRComplexComposite"]], List[Union[dict, "AlphaBetaTCRComplexComposite"]]]] = empty_dict()
    gd_complex_composites: Optional[Union[Dict[Union[str, GammaDeltaTCRComplexCompositeAkcId], Union[dict, "GammaDeltaTCRComplexComposite"]], List[Union[dict, "GammaDeltaTCRComplexComposite"]]]] = empty_dict()
    hk_complex_composites: Optional[Union[Dict[Union[str, HeavyKappaBCRComplexCompositeAkcId], Union[dict, "HeavyKappaBCRComplexComposite"]], List[Union[dict, "HeavyKappaBCRComplexComposite"]]]] = empty_dict()
    hl_complex_composites: Optional[Union[Dict[Union[str, HeavyLambdaBCRComplexCompositeAkcId], Union[dict, "HeavyLambdaBCRComplexComposite"]], List[Union[dict, "HeavyLambdaBCRComplexComposite"]]]] = empty_dict()
    paired_ab_complex_composites: Optional[Union[Dict[Union[str, PairedAlphaBetaTCRComplexCompositeAkcId], Union[dict, "PairedAlphaBetaTCRComplexComposite"]], List[Union[dict, "PairedAlphaBetaTCRComplexComposite"]]]] = empty_dict()
    paired_gd_complex_composites: Optional[Union[Dict[Union[str, PairedGammaDeltaTCRComplexCompositeAkcId], Union[dict, "PairedGammaDeltaTCRComplexComposite"]], List[Union[dict, "PairedGammaDeltaTCRComplexComposite"]]]] = empty_dict()
    paired_hk_complex_composites: Optional[Union[Dict[Union[str, PairedHeavyKappaBCRComplexCompositeAkcId], Union[dict, "PairedHeavyKappaBCRComplexComposite"]], List[Union[dict, "PairedHeavyKappaBCRComplexComposite"]]]] = empty_dict()
    paired_hl_complex_composites: Optional[Union[Dict[Union[str, PairedHeavyLambdaBCRComplexCompositeAkcId], Union[dict, "PairedHeavyLambdaBCRComplexComposite"]], List[Union[dict, "PairedHeavyLambdaBCRComplexComposite"]]]] = empty_dict()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        self._normalize_inlined_as_dict(slot_name="investigations", slot_type=Investigation, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="references", slot_type=Reference, key_name="source_uri", keyed=True)

        self._normalize_inlined_as_dict(slot_name="study_arms", slot_type=StudyArm, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="study_events", slot_type=StudyEvent, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="participants", slot_type=Participant, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="life_events", slot_type=LifeEvent, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="immune_exposures", slot_type=ImmuneExposure, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="assessments", slot_type=Assessment, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="specimens", slot_type=Specimen, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="specimen_collections", slot_type=SpecimenCollection, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="specimen_processings", slot_type=SpecimenProcessing, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="assays", slot_type=Assay, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="datasets", slot_type=AKDataSet, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="sequence_data", slot_type=SequenceData, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="transformations", slot_type=DataTransformation, key_name="akc_id", keyed=True)

        if not isinstance(self.input_output_map, list):
            self.input_output_map = [self.input_output_map] if self.input_output_map is not None else []
        self.input_output_map = [v if isinstance(v, InputOutputDataMap) else InputOutputDataMap(**as_dict(v)) for v in self.input_output_map]

        self._normalize_inlined_as_dict(slot_name="conclusions", slot_type=Conclusion, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="alpha_chains", slot_type=AlphaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_alpha_chains", slot_type=CanonicalAlphaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="beta_chains", slot_type=BetaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_beta_chains", slot_type=CanonicalBetaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="ab_tcell_receptors", slot_type=AlphaBetaTCR, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="gamma_chains", slot_type=GammaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_gamma_chains", slot_type=CanonicalGammaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="delta_chains", slot_type=DeltaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_delta_chains", slot_type=CanonicalDeltaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="gd_tcell_receptors", slot_type=GammaDeltaTCR, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="heavy_chains", slot_type=HeavyChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_heavy_chains", slot_type=CanonicalHeavyChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="kappa_chains", slot_type=KappaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_kappa_chains", slot_type=CanonicalKappaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="lambda_chains", slot_type=LambdaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="canonical_lambda_chains", slot_type=CanonicalLambdaChain, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hk_bcell_receptors", slot_type=HeavyKappaBCR, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hl_bcell_receptors", slot_type=HeavyLambdaBCR, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="antigens", slot_type=Antigen, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="epitopes", slot_type=Epitope, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="mhcs", slot_type=MajorHistocompatibilityComplex, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="ab_tcell_complexes", slot_type=AlphaBetaTCRpMHCComplex, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="gd_tcell_complexes", slot_type=GammaDeltaTCRpMHCComplex, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hk_bcell_complexes", slot_type=HeavyKappaBCRAntigenComplex, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hl_bcell_complexes", slot_type=HeavyLambdaBCRAntigenComplex, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="ab_complex_composites", slot_type=AlphaBetaTCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="gd_complex_composites", slot_type=GammaDeltaTCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hk_complex_composites", slot_type=HeavyKappaBCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="hl_complex_composites", slot_type=HeavyLambdaBCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="paired_ab_complex_composites", slot_type=PairedAlphaBetaTCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="paired_gd_complex_composites", slot_type=PairedGammaDeltaTCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="paired_hk_complex_composites", slot_type=PairedHeavyKappaBCRComplexComposite, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_dict(slot_name="paired_hl_complex_composites", slot_type=PairedHeavyLambdaBCRComplexComposite, key_name="akc_id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Investigation(Process):
    """
    A scientific investigation.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000066"]
    class_class_curie: ClassVar[str] = "OBI:0000066"
    class_name: ClassVar[str] = "Investigation"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Investigation

    akc_id: Union[str, InvestigationAkcId] = None
    investigation_type: Optional[Union[str, BiomedicalInvestigationsTermId]] = None
    archival_id: Optional[Union[str, URIorCURIE]] = None
    inclusion_exclusion_criteria: Optional[str] = None
    release_date: Optional[Union[str, XSDDateTime]] = None
    update_date: Optional[Union[str, XSDDateTime]] = None
    participants: Optional[Union[Union[str, ParticipantAkcId], List[Union[str, ParticipantAkcId]]]] = empty_list()
    assays: Optional[Union[Union[str, AssayAkcId], List[Union[str, AssayAkcId]]]] = empty_list()
    simulations: Optional[Union[Union[str, SimulationAkcId], List[Union[str, SimulationAkcId]]]] = empty_list()
    documents: Optional[Union[Union[str, ReferenceSourceUri], List[Union[str, ReferenceSourceUri]]]] = empty_list()
    conclusions: Optional[Union[Union[str, ConclusionAkcId], List[Union[str, ConclusionAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, InvestigationAkcId):
            self.akc_id = InvestigationAkcId(self.akc_id)

        if self.investigation_type is not None and not isinstance(self.investigation_type, BiomedicalInvestigationsTermId):
            self.investigation_type = BiomedicalInvestigationsTermId(self.investigation_type)

        if self.archival_id is not None and not isinstance(self.archival_id, URIorCURIE):
            self.archival_id = URIorCURIE(self.archival_id)

        if self.inclusion_exclusion_criteria is not None and not isinstance(self.inclusion_exclusion_criteria, str):
            self.inclusion_exclusion_criteria = str(self.inclusion_exclusion_criteria)

        if self.release_date is not None and not isinstance(self.release_date, XSDDateTime):
            self.release_date = XSDDateTime(self.release_date)

        if self.update_date is not None and not isinstance(self.update_date, XSDDateTime):
            self.update_date = XSDDateTime(self.update_date)

        if not isinstance(self.participants, list):
            self.participants = [self.participants] if self.participants is not None else []
        self.participants = [v if isinstance(v, ParticipantAkcId) else ParticipantAkcId(v) for v in self.participants]

        if not isinstance(self.assays, list):
            self.assays = [self.assays] if self.assays is not None else []
        self.assays = [v if isinstance(v, AssayAkcId) else AssayAkcId(v) for v in self.assays]

        if not isinstance(self.simulations, list):
            self.simulations = [self.simulations] if self.simulations is not None else []
        self.simulations = [v if isinstance(v, SimulationAkcId) else SimulationAkcId(v) for v in self.simulations]

        if not isinstance(self.documents, list):
            self.documents = [self.documents] if self.documents is not None else []
        self.documents = [v if isinstance(v, ReferenceSourceUri) else ReferenceSourceUri(v) for v in self.documents]

        if not isinstance(self.conclusions, list):
            self.conclusions = [self.conclusions] if self.conclusions is not None else []
        self.conclusions = [v if isinstance(v, ConclusionAkcId) else ConclusionAkcId(v) for v in self.conclusions]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Reference(ForeignObject):
    """
    A document about an investigation.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = IAO["0000310"]
    class_class_curie: ClassVar[str] = "IAO:0000310"
    class_name: ClassVar[str] = "Reference"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Reference

    source_uri: Union[str, ReferenceSourceUri] = None
    sources: Optional[Union[Union[str, URIorCURIE], List[Union[str, URIorCURIE]]]] = empty_list()
    investigations: Optional[Union[Union[str, InvestigationAkcId], List[Union[str, InvestigationAkcId]]]] = empty_list()
    title: Optional[str] = None
    authors: Optional[Union[str, List[str]]] = empty_list()
    journal: Optional[str] = None
    issue: Optional[str] = None
    month: Optional[str] = None
    year: Optional[int] = None
    pages: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.source_uri):
            self.MissingRequiredField("source_uri")
        if not isinstance(self.source_uri, ReferenceSourceUri):
            self.source_uri = ReferenceSourceUri(self.source_uri)

        if not isinstance(self.sources, list):
            self.sources = [self.sources] if self.sources is not None else []
        self.sources = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.sources]

        if not isinstance(self.investigations, list):
            self.investigations = [self.investigations] if self.investigations is not None else []
        self.investigations = [v if isinstance(v, InvestigationAkcId) else InvestigationAkcId(v) for v in self.investigations]

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if not isinstance(self.authors, list):
            self.authors = [self.authors] if self.authors is not None else []
        self.authors = [v if isinstance(v, str) else str(v) for v in self.authors]

        if self.journal is not None and not isinstance(self.journal, str):
            self.journal = str(self.journal)

        if self.issue is not None and not isinstance(self.issue, str):
            self.issue = str(self.issue)

        if self.month is not None and not isinstance(self.month, str):
            self.month = str(self.month)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        if self.pages is not None and not isinstance(self.pages, str):
            self.pages = str(self.pages)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyArm(NamedThing):
    """
    A population of participants of an investigation.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000181"]
    class_class_curie: ClassVar[str] = "OBI:0000181"
    class_name: ClassVar[str] = "StudyArm"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.StudyArm

    akc_id: Union[str, StudyArmAkcId] = None
    investigation: Optional[Union[str, InvestigationAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, StudyArmAkcId):
            self.akc_id = StudyArmAkcId(self.akc_id)

        if self.investigation is not None and not isinstance(self.investigation, InvestigationAkcId):
            self.investigation = InvestigationAkcId(self.investigation)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Participant(NamedThing):
    """
    A participant in an investigation.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0100026"]
    class_class_curie: ClassVar[str] = "OBI:0100026"
    class_name: ClassVar[str] = "Participant"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Participant

    akc_id: Union[str, ParticipantAkcId] = None
    study_arm: Optional[Union[str, StudyArmAkcId]] = None
    species: Optional[Union[str, TaxonomicSpeciesTermId]] = None
    sex: Optional[Union[str, PhenotypeAndTraitsTermId]] = None
    age_min: Optional[float] = None
    age_max: Optional[float] = None
    age_unit: Optional[Union[str, UnitsTermId]] = None
    age_event: Optional[str] = None
    race: Optional[str] = None
    ethnicity: Optional[str] = None
    geolocation: Optional[Union[str, "GeolocationOntology"]] = None
    strain: Optional[Union[str, "StrainEnum"]] = None
    life_events: Optional[Union[Union[str, LifeEventAkcId], List[Union[str, LifeEventAkcId]]]] = empty_list()
    genotype_set: Optional[Union[str, AIRRGenotypeDataAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ParticipantAkcId):
            self.akc_id = ParticipantAkcId(self.akc_id)

        if self.study_arm is not None and not isinstance(self.study_arm, StudyArmAkcId):
            self.study_arm = StudyArmAkcId(self.study_arm)

        if self.species is not None and not isinstance(self.species, TaxonomicSpeciesTermId):
            self.species = TaxonomicSpeciesTermId(self.species)

        if self.sex is not None and not isinstance(self.sex, PhenotypeAndTraitsTermId):
            self.sex = PhenotypeAndTraitsTermId(self.sex)

        if self.age_min is not None and not isinstance(self.age_min, float):
            self.age_min = float(self.age_min)

        if self.age_max is not None and not isinstance(self.age_max, float):
            self.age_max = float(self.age_max)

        if self.age_unit is not None and not isinstance(self.age_unit, UnitsTermId):
            self.age_unit = UnitsTermId(self.age_unit)

        if self.age_event is not None and not isinstance(self.age_event, str):
            self.age_event = str(self.age_event)

        if self.race is not None and not isinstance(self.race, str):
            self.race = str(self.race)

        if self.ethnicity is not None and not isinstance(self.ethnicity, str):
            self.ethnicity = str(self.ethnicity)

        if self.geolocation is not None and not isinstance(self.geolocation, GeolocationOntology):
            self.geolocation = GeolocationOntology(self.geolocation)

        if self.strain is not None and not isinstance(self.strain, StrainEnum):
            self.strain = StrainEnum(self.strain)

        if not isinstance(self.life_events, list):
            self.life_events = [self.life_events] if self.life_events is not None else []
        self.life_events = [v if isinstance(v, LifeEventAkcId) else LifeEventAkcId(v) for v in self.life_events]

        if self.genotype_set is not None and not isinstance(self.genotype_set, AIRRGenotypeDataAkcId):
            self.genotype_set = AIRRGenotypeDataAkcId(self.genotype_set)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyEvent(Process):
    """
    An event that is part of the study design of an investigation.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = BFO["0000015"]
    class_class_curie: ClassVar[str] = "BFO:0000015"
    class_name: ClassVar[str] = "StudyEvent"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.StudyEvent

    akc_id: Union[str, StudyEventAkcId] = None
    study_arms: Optional[Union[Union[str, StudyArmAkcId], List[Union[str, StudyArmAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, StudyEventAkcId):
            self.akc_id = StudyEventAkcId(self.akc_id)

        if not isinstance(self.study_arms, list):
            self.study_arms = [self.study_arms] if self.study_arms is not None else []
        self.study_arms = [v if isinstance(v, StudyArmAkcId) else StudyArmAkcId(v) for v in self.study_arms]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LifeEvent(Process):
    """
    An event in which a study participant participates.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["LifeEvent"]
    class_class_curie: ClassVar[str] = "ak_schema:LifeEvent"
    class_name: ClassVar[str] = "LifeEvent"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.LifeEvent

    akc_id: Union[str, LifeEventAkcId] = None
    type: Optional[str] = None
    participant: Optional[Union[str, ParticipantAkcId]] = None
    study_event: Optional[Union[str, StudyEventAkcId]] = None
    life_event_type: Optional[Union[str, "LifeEventProcessOntology"]] = None
    geolocation: Optional[Union[str, "GeolocationOntology"]] = None
    t0_event: Optional[Union[str, LifeEventAkcId]] = None
    start: Optional[Decimal] = None
    duration: Optional[Decimal] = None
    time_unit: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, LifeEventAkcId):
            self.akc_id = LifeEventAkcId(self.akc_id)

        self.type = str(self.class_name)

        if self.participant is not None and not isinstance(self.participant, ParticipantAkcId):
            self.participant = ParticipantAkcId(self.participant)

        if self.study_event is not None and not isinstance(self.study_event, StudyEventAkcId):
            self.study_event = StudyEventAkcId(self.study_event)

        if self.geolocation is not None and not isinstance(self.geolocation, GeolocationOntology):
            self.geolocation = GeolocationOntology(self.geolocation)

        if self.t0_event is not None and not isinstance(self.t0_event, LifeEventAkcId):
            self.t0_event = LifeEventAkcId(self.t0_event)

        if self.start is not None and not isinstance(self.start, Decimal):
            self.start = Decimal(self.start)

        if self.duration is not None and not isinstance(self.duration, Decimal):
            self.duration = Decimal(self.duration)

        if self.time_unit is not None and not isinstance(self.time_unit, str):
            self.time_unit = str(self.time_unit)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class ImmuneExposure(LifeEvent):
    """
    An event involving the immune system of a study participant.
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ImmuneExposure"]
    class_class_curie: ClassVar[str] = "ak_schema:ImmuneExposure"
    class_name: ClassVar[str] = "ImmuneExposure"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ImmuneExposure

    akc_id: Union[str, ImmuneExposureAkcId] = None
    exposure_material: Optional[Union[str, "ExposureMaterialOntology"]] = None
    disease: Optional[Union[str, DiseasesTermId]] = None
    disease_stage: Optional[str] = None
    disease_severity: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ImmuneExposureAkcId):
            self.akc_id = ImmuneExposureAkcId(self.akc_id)

        if self.disease is not None and not isinstance(self.disease, DiseasesTermId):
            self.disease = DiseasesTermId(self.disease)

        if self.disease_stage is not None and not isinstance(self.disease_stage, str):
            self.disease_stage = str(self.disease_stage)

        if self.disease_severity is not None and not isinstance(self.disease_severity, str):
            self.disease_severity = str(self.disease_severity)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class Assessment(Process):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0002441"]
    class_class_curie: ClassVar[str] = "OBI:0002441"
    class_name: ClassVar[str] = "Assessment"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Assessment

    akc_id: Union[str, AssessmentAkcId] = None
    life_event: Optional[Union[str, LifeEventAkcId]] = None
    assessment_type: Optional[str] = None
    target_entity_type: Optional[str] = None
    measurement_value: Optional[Decimal] = None
    measurement_unit: Optional[Union[str, "MeasurementUnitOntology"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AssessmentAkcId):
            self.akc_id = AssessmentAkcId(self.akc_id)

        if self.life_event is not None and not isinstance(self.life_event, LifeEventAkcId):
            self.life_event = LifeEventAkcId(self.life_event)

        if self.assessment_type is not None and not isinstance(self.assessment_type, str):
            self.assessment_type = str(self.assessment_type)

        if self.target_entity_type is not None and not isinstance(self.target_entity_type, str):
            self.target_entity_type = str(self.target_entity_type)

        if self.measurement_value is not None and not isinstance(self.measurement_value, Decimal):
            self.measurement_value = Decimal(self.measurement_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Specimen(NamedThing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0100051"]
    class_class_curie: ClassVar[str] = "OBI:0100051"
    class_name: ClassVar[str] = "Specimen"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Specimen

    akc_id: Union[str, SpecimenAkcId] = None
    life_event: Optional[Union[str, LifeEventAkcId]] = None
    tissue: Optional[Union[str, UberAnatomyTermId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SpecimenAkcId):
            self.akc_id = SpecimenAkcId(self.akc_id)

        if self.life_event is not None and not isinstance(self.life_event, LifeEventAkcId):
            self.life_event = LifeEventAkcId(self.life_event)

        if self.tissue is not None and not isinstance(self.tissue, UberAnatomyTermId):
            self.tissue = UberAnatomyTermId(self.tissue)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SpecimenCollection(LifeEvent):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000659"]
    class_class_curie: ClassVar[str] = "OBI:0000659"
    class_name: ClassVar[str] = "SpecimenCollection"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SpecimenCollection

    akc_id: Union[str, SpecimenCollectionAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SpecimenCollectionAkcId):
            self.akc_id = SpecimenCollectionAkcId(self.akc_id)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class SpecimenProcessing(Process):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000094"]
    class_class_curie: ClassVar[str] = "OBI:0000094"
    class_name: ClassVar[str] = "SpecimenProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SpecimenProcessing

    akc_id: Union[str, SpecimenProcessingAkcId] = None
    type: Optional[str] = None
    specimen: Optional[Union[str, SpecimenAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SpecimenProcessingAkcId):
            self.akc_id = SpecimenProcessingAkcId(self.akc_id)

        self.type = str(self.class_name)

        if self.specimen is not None and not isinstance(self.specimen, SpecimenAkcId):
            self.specimen = SpecimenAkcId(self.specimen)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class CellIsolationProcessing(SpecimenProcessing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["00000512"]
    class_class_curie: ClassVar[str] = "OBI:00000512"
    class_name: ClassVar[str] = "CellIsolationProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CellIsolationProcessing

    akc_id: Union[str, CellIsolationProcessingAkcId] = None
    cell_subset: Optional[Union[str, CellsTermId]] = None
    cell_species: Optional[Union[str, TaxonomicSpeciesTermId]] = None
    tissue_processing: Optional[str] = None
    cell_phenotype: Optional[str] = None
    single_cell: Optional[Union[bool, Bool]] = None
    cell_number: Optional[int] = None
    cells_per_reaction: Optional[int] = None
    cell_storage: Optional[Union[bool, Bool]] = None
    cell_quality: Optional[str] = None
    cell_isolation: Optional[str] = None
    cell_processing_protocol: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CellIsolationProcessingAkcId):
            self.akc_id = CellIsolationProcessingAkcId(self.akc_id)

        if self.cell_subset is not None and not isinstance(self.cell_subset, CellsTermId):
            self.cell_subset = CellsTermId(self.cell_subset)

        if self.cell_species is not None and not isinstance(self.cell_species, TaxonomicSpeciesTermId):
            self.cell_species = TaxonomicSpeciesTermId(self.cell_species)

        if self.tissue_processing is not None and not isinstance(self.tissue_processing, str):
            self.tissue_processing = str(self.tissue_processing)

        if self.cell_phenotype is not None and not isinstance(self.cell_phenotype, str):
            self.cell_phenotype = str(self.cell_phenotype)

        if self.single_cell is not None and not isinstance(self.single_cell, Bool):
            self.single_cell = Bool(self.single_cell)

        if self.cell_number is not None and not isinstance(self.cell_number, int):
            self.cell_number = int(self.cell_number)

        if self.cells_per_reaction is not None and not isinstance(self.cells_per_reaction, int):
            self.cells_per_reaction = int(self.cells_per_reaction)

        if self.cell_storage is not None and not isinstance(self.cell_storage, Bool):
            self.cell_storage = Bool(self.cell_storage)

        if self.cell_quality is not None and not isinstance(self.cell_quality, str):
            self.cell_quality = str(self.cell_quality)

        if self.cell_isolation is not None and not isinstance(self.cell_isolation, str):
            self.cell_isolation = str(self.cell_isolation)

        if self.cell_processing_protocol is not None and not isinstance(self.cell_processing_protocol, str):
            self.cell_processing_protocol = str(self.cell_processing_protocol)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class LibraryPreparationProcessing(SpecimenProcessing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["00000711"]
    class_class_curie: ClassVar[str] = "OBI:00000711"
    class_name: ClassVar[str] = "LibraryPreparationProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.LibraryPreparationProcessing

    akc_id: Union[str, LibraryPreparationProcessingAkcId] = None
    template_class: Optional[Union[str, "TemplateClassEnum"]] = None
    template_quality: Optional[str] = None
    template_amount: Optional[float] = None
    template_amount_unit: Optional[Union[str, "TemplateAmountUnitOntology"]] = None
    library_generation_method: Optional[Union[str, "LibraryGenerationMethodEnum"]] = None
    library_generation_protocol: Optional[str] = None
    library_generation_kit_version: Optional[str] = None
    pcr_target: Optional[Union[Union[dict, "PCRTarget"], List[Union[dict, "PCRTarget"]]]] = empty_list()
    complete_sequences: Optional[Union[str, "CompleteSequencesEnum"]] = None
    physical_linkage: Optional[Union[str, "PhysicalLinkageEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, LibraryPreparationProcessingAkcId):
            self.akc_id = LibraryPreparationProcessingAkcId(self.akc_id)

        if self.template_class is not None and not isinstance(self.template_class, TemplateClassEnum):
            self.template_class = TemplateClassEnum(self.template_class)

        if self.template_quality is not None and not isinstance(self.template_quality, str):
            self.template_quality = str(self.template_quality)

        if self.template_amount is not None and not isinstance(self.template_amount, float):
            self.template_amount = float(self.template_amount)

        if self.library_generation_method is not None and not isinstance(self.library_generation_method, LibraryGenerationMethodEnum):
            self.library_generation_method = LibraryGenerationMethodEnum(self.library_generation_method)

        if self.library_generation_protocol is not None and not isinstance(self.library_generation_protocol, str):
            self.library_generation_protocol = str(self.library_generation_protocol)

        if self.library_generation_kit_version is not None and not isinstance(self.library_generation_kit_version, str):
            self.library_generation_kit_version = str(self.library_generation_kit_version)

        if not isinstance(self.pcr_target, list):
            self.pcr_target = [self.pcr_target] if self.pcr_target is not None else []
        self.pcr_target = [v if isinstance(v, PCRTarget) else PCRTarget(**as_dict(v)) for v in self.pcr_target]

        if self.complete_sequences is not None and not isinstance(self.complete_sequences, CompleteSequencesEnum):
            self.complete_sequences = CompleteSequencesEnum(self.complete_sequences)

        if self.physical_linkage is not None and not isinstance(self.physical_linkage, PhysicalLinkageEnum):
            self.physical_linkage = PhysicalLinkageEnum(self.physical_linkage)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class Assay(Process):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000070"]
    class_class_curie: ClassVar[str] = "OBI:0000070"
    class_name: ClassVar[str] = "Assay"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Assay

    akc_id: Union[str, AssayAkcId] = None
    specimen: Optional[Union[str, SpecimenAkcId]] = None
    specimen_processing: Optional[Union[Union[str, SpecimenProcessingAkcId], List[Union[str, SpecimenProcessingAkcId]]]] = empty_list()
    type: Optional[str] = None
    assay_type: Optional[Union[str, "AssayTypeOntology"]] = None
    has_specified_output: Optional[Union[str, AKDataItemAkcId]] = None
    ab_tcell_complexes: Optional[Union[Union[str, AlphaBetaTCRpMHCComplexAkcId], List[Union[str, AlphaBetaTCRpMHCComplexAkcId]]]] = empty_list()
    gd_tcell_complexes: Optional[Union[Union[str, GammaDeltaTCRpMHCComplexAkcId], List[Union[str, GammaDeltaTCRpMHCComplexAkcId]]]] = empty_list()
    hk_bcell_complexes: Optional[Union[Union[str, HeavyKappaBCRAntigenComplexAkcId], List[Union[str, HeavyKappaBCRAntigenComplexAkcId]]]] = empty_list()
    hl_bcell_complexes: Optional[Union[Union[str, HeavyLambdaBCRAntigenComplexAkcId], List[Union[str, HeavyLambdaBCRAntigenComplexAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AssayAkcId):
            self.akc_id = AssayAkcId(self.akc_id)

        if self.specimen is not None and not isinstance(self.specimen, SpecimenAkcId):
            self.specimen = SpecimenAkcId(self.specimen)

        if not isinstance(self.specimen_processing, list):
            self.specimen_processing = [self.specimen_processing] if self.specimen_processing is not None else []
        self.specimen_processing = [v if isinstance(v, SpecimenProcessingAkcId) else SpecimenProcessingAkcId(v) for v in self.specimen_processing]

        self.type = str(self.class_name)

        if self.has_specified_output is not None and not isinstance(self.has_specified_output, AKDataItemAkcId):
            self.has_specified_output = AKDataItemAkcId(self.has_specified_output)

        if not isinstance(self.ab_tcell_complexes, list):
            self.ab_tcell_complexes = [self.ab_tcell_complexes] if self.ab_tcell_complexes is not None else []
        self.ab_tcell_complexes = [v if isinstance(v, AlphaBetaTCRpMHCComplexAkcId) else AlphaBetaTCRpMHCComplexAkcId(v) for v in self.ab_tcell_complexes]

        if not isinstance(self.gd_tcell_complexes, list):
            self.gd_tcell_complexes = [self.gd_tcell_complexes] if self.gd_tcell_complexes is not None else []
        self.gd_tcell_complexes = [v if isinstance(v, GammaDeltaTCRpMHCComplexAkcId) else GammaDeltaTCRpMHCComplexAkcId(v) for v in self.gd_tcell_complexes]

        if not isinstance(self.hk_bcell_complexes, list):
            self.hk_bcell_complexes = [self.hk_bcell_complexes] if self.hk_bcell_complexes is not None else []
        self.hk_bcell_complexes = [v if isinstance(v, HeavyKappaBCRAntigenComplexAkcId) else HeavyKappaBCRAntigenComplexAkcId(v) for v in self.hk_bcell_complexes]

        if not isinstance(self.hl_bcell_complexes, list):
            self.hl_bcell_complexes = [self.hl_bcell_complexes] if self.hl_bcell_complexes is not None else []
        self.hl_bcell_complexes = [v if isinstance(v, HeavyLambdaBCRAntigenComplexAkcId) else HeavyLambdaBCRAntigenComplexAkcId(v) for v in self.hl_bcell_complexes]

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class AIRRSequencingAssay(Assay):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0600047"]
    class_class_curie: ClassVar[str] = "OBI:0600047"
    class_name: ClassVar[str] = "AIRRSequencingAssay"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRSequencingAssay

    akc_id: Union[str, AIRRSequencingAssayAkcId] = None
    repertoire_id: Optional[str] = None
    sequence_files: Optional[Union[str, AIRRSequencingDataAkcId]] = None
    sequencing_run_id: Optional[str] = None
    total_reads_passing_qc_filter: Optional[int] = None
    sequencing_platform: Optional[str] = None
    sequencing_facility: Optional[str] = None
    sequencing_run_date: Optional[Union[str, XSDDateTime]] = None
    sequencing_kit: Optional[str] = None
    sequencing_files: Optional[Union[dict, "SequencingData"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AIRRSequencingAssayAkcId):
            self.akc_id = AIRRSequencingAssayAkcId(self.akc_id)

        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.sequence_files is not None and not isinstance(self.sequence_files, AIRRSequencingDataAkcId):
            self.sequence_files = AIRRSequencingDataAkcId(self.sequence_files)

        if self.sequencing_run_id is not None and not isinstance(self.sequencing_run_id, str):
            self.sequencing_run_id = str(self.sequencing_run_id)

        if self.total_reads_passing_qc_filter is not None and not isinstance(self.total_reads_passing_qc_filter, int):
            self.total_reads_passing_qc_filter = int(self.total_reads_passing_qc_filter)

        if self.sequencing_platform is not None and not isinstance(self.sequencing_platform, str):
            self.sequencing_platform = str(self.sequencing_platform)

        if self.sequencing_facility is not None and not isinstance(self.sequencing_facility, str):
            self.sequencing_facility = str(self.sequencing_facility)

        if self.sequencing_run_date is not None and not isinstance(self.sequencing_run_date, XSDDateTime):
            self.sequencing_run_date = XSDDateTime(self.sequencing_run_date)

        if self.sequencing_kit is not None and not isinstance(self.sequencing_kit, str):
            self.sequencing_kit = str(self.sequencing_kit)

        if self.sequencing_files is not None and not isinstance(self.sequencing_files, SequencingData):
            self.sequencing_files = SequencingData(**as_dict(self.sequencing_files))

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class TCellReceptorEpitopeBindingAssay(Assay):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["1110037"]
    class_class_curie: ClassVar[str] = "OBI:1110037"
    class_name: ClassVar[str] = "TCellReceptorEpitopeBindingAssay"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.TCellReceptorEpitopeBindingAssay

    akc_id: Union[str, TCellReceptorEpitopeBindingAssayAkcId] = None
    mhc_evidence: Optional[Union[str, URIorCURIE]] = None
    measurement_category: Optional[Union[str, "CategoricalSpecificityEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, TCellReceptorEpitopeBindingAssayAkcId):
            self.akc_id = TCellReceptorEpitopeBindingAssayAkcId(self.akc_id)

        if self.mhc_evidence is not None and not isinstance(self.mhc_evidence, URIorCURIE):
            self.mhc_evidence = URIorCURIE(self.mhc_evidence)

        if self.measurement_category is not None and not isinstance(self.measurement_category, CategoricalSpecificityEnum):
            self.measurement_category = CategoricalSpecificityEnum(self.measurement_category)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class AntibodyAntigenBindingAssay(Assay):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0003127"]
    class_class_curie: ClassVar[str] = "OBI:0003127"
    class_name: ClassVar[str] = "AntibodyAntigenBindingAssay"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AntibodyAntigenBindingAssay

    akc_id: Union[str, AntibodyAntigenBindingAssayAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AntibodyAntigenBindingAssayAkcId):
            self.akc_id = AntibodyAntigenBindingAssayAkcId(self.akc_id)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


class DataItem(YAMLRoot):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = IAO["0000027"]
    class_class_curie: ClassVar[str] = "IAO:0000027"
    class_name: ClassVar[str] = "DataItem"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DataItem


@dataclass(repr=False)
class MeasurementDatum(DataItem):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = IAO["0000032"]
    class_class_curie: ClassVar[str] = "IAO:0000032"
    class_name: ClassVar[str] = "MeasurementDatum"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MeasurementDatum

    measurement_value: Optional[Decimal] = None
    measurement_unit: Optional[Union[str, "MeasurementUnitOntology"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.measurement_value is not None and not isinstance(self.measurement_value, Decimal):
            self.measurement_value = Decimal(self.measurement_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MeasurementCategory(DataItem):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0001930"]
    class_class_curie: ClassVar[str] = "OBI:0001930"
    class_name: ClassVar[str] = "MeasurementCategory"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MeasurementCategory

    measurement_category: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.measurement_category is not None and not isinstance(self.measurement_category, str):
            self.measurement_category = str(self.measurement_category)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TCellReceptorEpitopeSpecificityMeasurement(MeasurementCategory):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["TCellReceptorEpitopeSpecificityMeasurement"]
    class_class_curie: ClassVar[str] = "ak_schema:TCellReceptorEpitopeSpecificityMeasurement"
    class_name: ClassVar[str] = "TCellReceptorEpitopeSpecificityMeasurement"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.TCellReceptorEpitopeSpecificityMeasurement

    measurement_category: Optional[Union[str, "CategoricalSpecificityEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.measurement_category is not None and not isinstance(self.measurement_category, CategoricalSpecificityEnum):
            self.measurement_category = CategoricalSpecificityEnum(self.measurement_category)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataSet(DataItem):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = IAO["0000100"]
    class_class_curie: ClassVar[str] = "IAO:0000100"
    class_name: ClassVar[str] = "DataSet"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DataSet

    data_items: Optional[Union[Union[str, AKObjectAkcId], List[Union[str, AKObjectAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if not isinstance(self.data_items, list):
            self.data_items = [self.data_items] if self.data_items is not None else []
        self.data_items = [v if isinstance(v, AKObjectAkcId) else AKObjectAkcId(v) for v in self.data_items]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AKDataItem(AKObject):
    """
    data item with an akc_id
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AKDataItem"]
    class_class_curie: ClassVar[str] = "ak_schema:AKDataItem"
    class_name: ClassVar[str] = "AKDataItem"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AKDataItem

    akc_id: Union[str, AKDataItemAkcId] = None
    type: Optional[str] = None
    data_item_types: Optional[Union[Union[str, "DataItemTypeEnum"], List[Union[str, "DataItemTypeEnum"]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AKDataItemAkcId):
            self.akc_id = AKDataItemAkcId(self.akc_id)

        self.type = str(self.class_name)

        if not isinstance(self.data_item_types, list):
            self.data_item_types = [self.data_item_types] if self.data_item_types is not None else []
        self.data_item_types = [v if isinstance(v, DataItemTypeEnum) else DataItemTypeEnum(v) for v in self.data_item_types]

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class AKDataSet(AKDataItem):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = IAO["0000100"]
    class_class_curie: ClassVar[str] = "IAO:0000100"
    class_name: ClassVar[str] = "AKDataSet"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AKDataSet

    akc_id: Union[str, AKDataSetAkcId] = None
    data_items: Optional[Union[Union[str, AKObjectAkcId], List[Union[str, AKObjectAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AKDataSetAkcId):
            self.akc_id = AKDataSetAkcId(self.akc_id)

        if not isinstance(self.data_items, list):
            self.data_items = [self.data_items] if self.data_items is not None else []
        self.data_items = [v if isinstance(v, AKObjectAkcId) else AKObjectAkcId(v) for v in self.data_items]

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class SequenceData(AKDataItem):
    """
    sequence data items are given an akc_id
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000973"]
    class_class_curie: ClassVar[str] = "OBI:0000973"
    class_name: ClassVar[str] = "SequenceData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SequenceData

    akc_id: Union[str, SequenceDataAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SequenceDataAkcId):
            self.akc_id = SequenceDataAkcId(self.akc_id)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class AIRRSequencingData(SequenceData):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRSequencingData"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRSequencingData"
    class_name: ClassVar[str] = "AIRRSequencingData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRSequencingData

    akc_id: Union[str, AIRRSequencingDataAkcId] = None
    sequencing_data_id: Optional[str] = None
    file_type: Optional[Union[str, "FileTypeEnum"]] = None
    filename: Optional[str] = None
    read_direction: Optional[Union[str, "ReadDirectionEnum"]] = None
    read_length: Optional[int] = None
    paired_filename: Optional[str] = None
    paired_read_direction: Optional[Union[str, "PairedReadDirectionEnum"]] = None
    paired_read_length: Optional[int] = None
    index_filename: Optional[str] = None
    index_length: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AIRRSequencingDataAkcId):
            self.akc_id = AIRRSequencingDataAkcId(self.akc_id)

        if self.sequencing_data_id is not None and not isinstance(self.sequencing_data_id, str):
            self.sequencing_data_id = str(self.sequencing_data_id)

        if self.file_type is not None and not isinstance(self.file_type, FileTypeEnum):
            self.file_type = FileTypeEnum(self.file_type)

        if self.filename is not None and not isinstance(self.filename, str):
            self.filename = str(self.filename)

        if self.read_direction is not None and not isinstance(self.read_direction, ReadDirectionEnum):
            self.read_direction = ReadDirectionEnum(self.read_direction)

        if self.read_length is not None and not isinstance(self.read_length, int):
            self.read_length = int(self.read_length)

        if self.paired_filename is not None and not isinstance(self.paired_filename, str):
            self.paired_filename = str(self.paired_filename)

        if self.paired_read_direction is not None and not isinstance(self.paired_read_direction, PairedReadDirectionEnum):
            self.paired_read_direction = PairedReadDirectionEnum(self.paired_read_direction)

        if self.paired_read_length is not None and not isinstance(self.paired_read_length, int):
            self.paired_read_length = int(self.paired_read_length)

        if self.index_filename is not None and not isinstance(self.index_filename, str):
            self.index_filename = str(self.index_filename)

        if self.index_length is not None and not isinstance(self.index_length, int):
            self.index_length = int(self.index_length)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class AIRRSequenceAnnotationData(AKDataItem):
    """
    annotated VDJ sequence data
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRSequenceAnnotationData"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRSequenceAnnotationData"
    class_name: ClassVar[str] = "AIRRSequenceAnnotationData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRSequenceAnnotationData

    akc_id: Union[str, AIRRSequenceAnnotationDataAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AIRRSequenceAnnotationDataAkcId):
            self.akc_id = AIRRSequenceAnnotationDataAkcId(self.akc_id)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class AIRRGenotypeData(AKDataSet):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AIRRGenotypeData"]
    class_class_curie: ClassVar[str] = "ak_schema:AIRRGenotypeData"
    class_name: ClassVar[str] = "AIRRGenotypeData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AIRRGenotypeData

    akc_id: Union[str, AIRRGenotypeDataAkcId] = None
    receptor_genotype_set_id: Optional[str] = None
    genotype_class_list: Optional[Union[Dict[Union[str, GenotypeReceptorGenotypeId], Union[dict, "Genotype"]], List[Union[dict, "Genotype"]]]] = empty_dict()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AIRRGenotypeDataAkcId):
            self.akc_id = AIRRGenotypeDataAkcId(self.akc_id)

        if self.receptor_genotype_set_id is not None and not isinstance(self.receptor_genotype_set_id, str):
            self.receptor_genotype_set_id = str(self.receptor_genotype_set_id)

        self._normalize_inlined_as_list(slot_name="genotype_class_list", slot_type=Genotype, key_name="receptor_genotype_id", keyed=True)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class RNATranscriptomeData(SequenceData):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["RNATranscriptomeData"]
    class_class_curie: ClassVar[str] = "ak_schema:RNATranscriptomeData"
    class_name: ClassVar[str] = "RNATranscriptomeData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.RNATranscriptomeData

    akc_id: Union[str, RNATranscriptomeDataAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, RNATranscriptomeDataAkcId):
            self.akc_id = RNATranscriptomeDataAkcId(self.akc_id)

        super().__post_init__(**kwargs)
        self.type = str(self.class_name)


@dataclass(repr=False)
class DataTransformation(Process):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0200000"]
    class_class_curie: ClassVar[str] = "OBI:0200000"
    class_name: ClassVar[str] = "DataTransformation"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DataTransformation

    akc_id: Union[str, DataTransformationAkcId] = None
    was_generated_by: Optional[Union[Union[dict, "InputOutputDataMap"], List[Union[dict, "InputOutputDataMap"]]]] = empty_list()
    data_transformation_types: Optional[Union[Union[str, "DataTransformationTypeEnum"], List[Union[str, "DataTransformationTypeEnum"]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, DataTransformationAkcId):
            self.akc_id = DataTransformationAkcId(self.akc_id)

        if not isinstance(self.was_generated_by, list):
            self.was_generated_by = [self.was_generated_by] if self.was_generated_by is not None else []
        self.was_generated_by = [v if isinstance(v, InputOutputDataMap) else InputOutputDataMap(**as_dict(v)) for v in self.was_generated_by]

        if not isinstance(self.data_transformation_types, list):
            self.data_transformation_types = [self.data_transformation_types] if self.data_transformation_types is not None else []
        self.data_transformation_types = [v if isinstance(v, DataTransformationTypeEnum) else DataTransformationTypeEnum(v) for v in self.data_transformation_types]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InputOutputDataMap(YAMLRoot):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["InputOutputDataMap"]
    class_class_curie: ClassVar[str] = "ak_schema:InputOutputDataMap"
    class_name: ClassVar[str] = "InputOutputDataMap"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.InputOutputDataMap

    data_transformation: Optional[Union[str, DataTransformationAkcId]] = None
    has_specified_input: Optional[Union[str, AKDataItemAkcId]] = None
    has_specified_output: Optional[Union[str, AKDataItemAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.data_transformation is not None and not isinstance(self.data_transformation, DataTransformationAkcId):
            self.data_transformation = DataTransformationAkcId(self.data_transformation)

        if self.has_specified_input is not None and not isinstance(self.has_specified_input, AKDataItemAkcId):
            self.has_specified_input = AKDataItemAkcId(self.has_specified_input)

        if self.has_specified_output is not None and not isinstance(self.has_specified_output, AKDataItemAkcId):
            self.has_specified_output = AKDataItemAkcId(self.has_specified_output)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Conclusion(NamedThing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0001909"]
    class_class_curie: ClassVar[str] = "OBI:0001909"
    class_name: ClassVar[str] = "Conclusion"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Conclusion

    akc_id: Union[str, ConclusionAkcId] = None
    investigations: Optional[Union[Union[str, InvestigationAkcId], List[Union[str, InvestigationAkcId]]]] = empty_list()
    datasets: Optional[Union[Union[str, AKDataSetAkcId], List[Union[str, AKDataSetAkcId]]]] = empty_list()
    result: Optional[str] = None
    data_location_type: Optional[str] = None
    data_location_value: Optional[str] = None
    organism: Optional[Union[str, "SpeciesOntology"]] = None
    experiment_type: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ConclusionAkcId):
            self.akc_id = ConclusionAkcId(self.akc_id)

        if not isinstance(self.investigations, list):
            self.investigations = [self.investigations] if self.investigations is not None else []
        self.investigations = [v if isinstance(v, InvestigationAkcId) else InvestigationAkcId(v) for v in self.investigations]

        if not isinstance(self.datasets, list):
            self.datasets = [self.datasets] if self.datasets is not None else []
        self.datasets = [v if isinstance(v, AKDataSetAkcId) else AKDataSetAkcId(v) for v in self.datasets]

        if self.result is not None and not isinstance(self.result, str):
            self.result = str(self.result)

        if self.data_location_type is not None and not isinstance(self.data_location_type, str):
            self.data_location_type = str(self.data_location_type)

        if self.data_location_value is not None and not isinstance(self.data_location_value, str):
            self.data_location_value = str(self.data_location_value)

        if self.experiment_type is not None and not isinstance(self.experiment_type, str):
            self.experiment_type = str(self.experiment_type)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ImmuneSystem(NamedThing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = UBERON["0002405"]
    class_class_curie: ClassVar[str] = "UBERON:0002405"
    class_name: ClassVar[str] = "ImmuneSystem"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ImmuneSystem

    akc_id: Union[str, ImmuneSystemAkcId] = None

@dataclass(repr=False)
class Chain(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Chain"]
    class_class_curie: ClassVar[str] = "ak_schema:Chain"
    class_name: ClassVar[str] = "Chain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Chain

    akc_id: Union[str, ChainAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    complete_vdj: Optional[Union[bool, Bool]] = None
    sequence: Optional[str] = None
    sequence_aa: Optional[str] = None
    locus: Optional[Union[str, "LocusEnum"]] = None
    v_call: Optional[str] = None
    v_gene: Optional[str] = None
    v_subgroup: Optional[str] = None
    d_call: Optional[str] = None
    j_call: Optional[str] = None
    j_gene: Optional[str] = None
    j_subgroup: Optional[str] = None
    c_call: Optional[str] = None
    junction_aa: Optional[str] = None
    cdr1_aa: Optional[str] = None
    cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.complete_vdj is not None and not isinstance(self.complete_vdj, Bool):
            self.complete_vdj = Bool(self.complete_vdj)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.sequence_aa is not None and not isinstance(self.sequence_aa, str):
            self.sequence_aa = str(self.sequence_aa)

        if self.locus is not None and not isinstance(self.locus, LocusEnum):
            self.locus = LocusEnum(self.locus)

        if self.v_call is not None and not isinstance(self.v_call, str):
            self.v_call = str(self.v_call)

        if self.v_gene is not None and not isinstance(self.v_gene, str):
            self.v_gene = str(self.v_gene)

        if self.v_subgroup is not None and not isinstance(self.v_subgroup, str):
            self.v_subgroup = str(self.v_subgroup)

        if self.d_call is not None and not isinstance(self.d_call, str):
            self.d_call = str(self.d_call)

        if self.j_call is not None and not isinstance(self.j_call, str):
            self.j_call = str(self.j_call)

        if self.j_gene is not None and not isinstance(self.j_gene, str):
            self.j_gene = str(self.j_gene)

        if self.j_subgroup is not None and not isinstance(self.j_subgroup, str):
            self.j_subgroup = str(self.j_subgroup)

        if self.c_call is not None and not isinstance(self.c_call, str):
            self.c_call = str(self.c_call)

        if self.junction_aa is not None and not isinstance(self.junction_aa, str):
            self.junction_aa = str(self.junction_aa)

        if self.cdr1_aa is not None and not isinstance(self.cdr1_aa, str):
            self.cdr1_aa = str(self.cdr1_aa)

        if self.cdr2_aa is not None and not isinstance(self.cdr2_aa, str):
            self.cdr2_aa = str(self.cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChainInferences(YAMLRoot):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ChainInferences"]
    class_class_curie: ClassVar[str] = "ak_schema:ChainInferences"
    class_name: ClassVar[str] = "ChainInferences"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ChainInferences

    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, URIorCURIE):
            self.hash_infer_vdj_sequence_aa = URIorCURIE(self.hash_infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalAlphaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalAlphaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalAlphaChain"
    class_name: ClassVar[str] = "CanonicalAlphaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalAlphaChain

    akc_id: Union[str, CanonicalAlphaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalAlphaChainAkcId):
            self.akc_id = CanonicalAlphaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalBetaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalBetaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalBetaChain"
    class_name: ClassVar[str] = "CanonicalBetaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalBetaChain

    akc_id: Union[str, CanonicalBetaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalBetaChainAkcId):
            self.akc_id = CanonicalBetaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalDeltaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalDeltaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalDeltaChain"
    class_name: ClassVar[str] = "CanonicalDeltaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalDeltaChain

    akc_id: Union[str, CanonicalDeltaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalDeltaChainAkcId):
            self.akc_id = CanonicalDeltaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalGammaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalGammaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalGammaChain"
    class_name: ClassVar[str] = "CanonicalGammaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalGammaChain

    akc_id: Union[str, CanonicalGammaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalGammaChainAkcId):
            self.akc_id = CanonicalGammaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalHeavyChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalHeavyChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalHeavyChain"
    class_name: ClassVar[str] = "CanonicalHeavyChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalHeavyChain

    akc_id: Union[str, CanonicalHeavyChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalHeavyChainAkcId):
            self.akc_id = CanonicalHeavyChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalKappaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalKappaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalKappaChain"
    class_name: ClassVar[str] = "CanonicalKappaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalKappaChain

    akc_id: Union[str, CanonicalKappaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalKappaChainAkcId):
            self.akc_id = CanonicalKappaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CanonicalLambdaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CanonicalLambdaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:CanonicalLambdaChain"
    class_name: ClassVar[str] = "CanonicalLambdaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CanonicalLambdaChain

    akc_id: Union[str, CanonicalLambdaChainAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, CanonicalLambdaChainAkcId):
            self.akc_id = CanonicalLambdaChainAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlphaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AlphaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:AlphaChain"
    class_name: ClassVar[str] = "AlphaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlphaChain

    akc_id: Union[str, AlphaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalAlphaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AlphaChainAkcId):
            self.akc_id = AlphaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalAlphaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalAlphaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BetaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["BetaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:BetaChain"
    class_name: ClassVar[str] = "BetaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.BetaChain

    akc_id: Union[str, BetaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalBetaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, BetaChainAkcId):
            self.akc_id = BetaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalBetaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalBetaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DeltaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DeltaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:DeltaChain"
    class_name: ClassVar[str] = "DeltaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DeltaChain

    akc_id: Union[str, DeltaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalDeltaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, DeltaChainAkcId):
            self.akc_id = DeltaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalDeltaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalDeltaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GammaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["GammaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:GammaChain"
    class_name: ClassVar[str] = "GammaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GammaChain

    akc_id: Union[str, GammaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalGammaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, GammaChainAkcId):
            self.akc_id = GammaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalGammaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalGammaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyChain"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyChain"
    class_name: ClassVar[str] = "HeavyChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyChain

    akc_id: Union[str, HeavyChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyChainAkcId):
            self.akc_id = HeavyChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalHeavyChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalHeavyChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class KappaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["KappaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:KappaChain"
    class_name: ClassVar[str] = "KappaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.KappaChain

    akc_id: Union[str, KappaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalKappaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, KappaChainAkcId):
            self.akc_id = KappaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalKappaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalKappaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LambdaChain(Chain):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["LambdaChain"]
    class_class_curie: ClassVar[str] = "ak_schema:LambdaChain"
    class_name: ClassVar[str] = "LambdaChain"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.LambdaChain

    akc_id: Union[str, LambdaChainAkcId] = None
    hash_infer_vdj_sequence_aa: Optional[Union[str, CanonicalLambdaChainAkcId]] = None
    infer_vdj_sequence: Optional[str] = None
    hash_infer_vdj_sequence: Optional[Union[str, URIorCURIE]] = None
    infer_vdj_sequence_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, LambdaChainAkcId):
            self.akc_id = LambdaChainAkcId(self.akc_id)

        if self.hash_infer_vdj_sequence_aa is not None and not isinstance(self.hash_infer_vdj_sequence_aa, CanonicalLambdaChainAkcId):
            self.hash_infer_vdj_sequence_aa = CanonicalLambdaChainAkcId(self.hash_infer_vdj_sequence_aa)

        if self.infer_vdj_sequence is not None and not isinstance(self.infer_vdj_sequence, str):
            self.infer_vdj_sequence = str(self.infer_vdj_sequence)

        if self.hash_infer_vdj_sequence is not None and not isinstance(self.hash_infer_vdj_sequence, URIorCURIE):
            self.hash_infer_vdj_sequence = URIorCURIE(self.hash_infer_vdj_sequence)

        if self.infer_vdj_sequence_aa is not None and not isinstance(self.infer_vdj_sequence_aa, str):
            self.infer_vdj_sequence_aa = str(self.infer_vdj_sequence_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ImmuneReceptor(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ImmuneReceptor"]
    class_class_curie: ClassVar[str] = "ak_schema:ImmuneReceptor"
    class_name: ClassVar[str] = "ImmuneReceptor"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ImmuneReceptor

    akc_id: Union[str, ImmuneReceptorAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    paired_chain: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.paired_chain is not None and not isinstance(self.paired_chain, Bool):
            self.paired_chain = Bool(self.paired_chain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TCellReceptor(ImmuneReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = GO["0042101"]
    class_class_curie: ClassVar[str] = "GO:0042101"
    class_name: ClassVar[str] = "TCellReceptor"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.TCellReceptor

    akc_id: Union[str, TCellReceptorAkcId] = None

@dataclass(repr=False)
class AlphaBetaTCR(TCellReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = GO["0042105"]
    class_class_curie: ClassVar[str] = "GO:0042105"
    class_name: ClassVar[str] = "AlphaBetaTCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlphaBetaTCR

    akc_id: Union[str, AlphaBetaTCRAkcId] = None
    tra_chain: Optional[Union[str, CanonicalAlphaChainAkcId]] = None
    trb_chain: Optional[Union[str, CanonicalBetaChainAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AlphaBetaTCRAkcId):
            self.akc_id = AlphaBetaTCRAkcId(self.akc_id)

        if self.tra_chain is not None and not isinstance(self.tra_chain, CanonicalAlphaChainAkcId):
            self.tra_chain = CanonicalAlphaChainAkcId(self.tra_chain)

        if self.trb_chain is not None and not isinstance(self.trb_chain, CanonicalBetaChainAkcId):
            self.trb_chain = CanonicalBetaChainAkcId(self.trb_chain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GammaDeltaTCR(TCellReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = GO["0042106"]
    class_class_curie: ClassVar[str] = "GO:0042106"
    class_name: ClassVar[str] = "GammaDeltaTCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GammaDeltaTCR

    akc_id: Union[str, GammaDeltaTCRAkcId] = None
    trg_chain: Optional[Union[str, CanonicalGammaChainAkcId]] = None
    trd_chain: Optional[Union[str, CanonicalDeltaChainAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, GammaDeltaTCRAkcId):
            self.akc_id = GammaDeltaTCRAkcId(self.akc_id)

        if self.trg_chain is not None and not isinstance(self.trg_chain, CanonicalGammaChainAkcId):
            self.trg_chain = CanonicalGammaChainAkcId(self.trg_chain)

        if self.trd_chain is not None and not isinstance(self.trd_chain, CanonicalDeltaChainAkcId):
            self.trd_chain = CanonicalDeltaChainAkcId(self.trd_chain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BCellReceptor(ImmuneReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["BCellReceptor"]
    class_class_curie: ClassVar[str] = "ak_schema:BCellReceptor"
    class_name: ClassVar[str] = "BCellReceptor"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.BCellReceptor

    akc_id: Union[str, BCellReceptorAkcId] = None

@dataclass(repr=False)
class HeavyKappaBCR(BCellReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyKappaBCR"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyKappaBCR"
    class_name: ClassVar[str] = "HeavyKappaBCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyKappaBCR

    akc_id: Union[str, HeavyKappaBCRAkcId] = None
    igh_chain: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    igk_chain: Optional[Union[str, CanonicalKappaChainAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyKappaBCRAkcId):
            self.akc_id = HeavyKappaBCRAkcId(self.akc_id)

        if self.igh_chain is not None and not isinstance(self.igh_chain, CanonicalHeavyChainAkcId):
            self.igh_chain = CanonicalHeavyChainAkcId(self.igh_chain)

        if self.igk_chain is not None and not isinstance(self.igk_chain, CanonicalKappaChainAkcId):
            self.igk_chain = CanonicalKappaChainAkcId(self.igk_chain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyLambdaBCR(BCellReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyLambdaBCR"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyLambdaBCR"
    class_name: ClassVar[str] = "HeavyLambdaBCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyLambdaBCR

    akc_id: Union[str, HeavyLambdaBCRAkcId] = None
    igh_chain: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    igl_chain: Optional[Union[str, CanonicalLambdaChainAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyLambdaBCRAkcId):
            self.akc_id = HeavyLambdaBCRAkcId(self.akc_id)

        if self.igh_chain is not None and not isinstance(self.igh_chain, CanonicalHeavyChainAkcId):
            self.igh_chain = CanonicalHeavyChainAkcId(self.igh_chain)

        if self.igl_chain is not None and not isinstance(self.igl_chain, CanonicalLambdaChainAkcId):
            self.igl_chain = CanonicalLambdaChainAkcId(self.igl_chain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Epitope(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["1110001"]
    class_class_curie: ClassVar[str] = "OBI:1110001"
    class_name: ClassVar[str] = "Epitope"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Epitope

    akc_id: Union[str, EpitopeAkcId] = None
    epitope_ref: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, EpitopeAkcId):
            self.akc_id = EpitopeAkcId(self.akc_id)

        if self.epitope_ref is not None and not isinstance(self.epitope_ref, URIorCURIE):
            self.epitope_ref = URIorCURIE(self.epitope_ref)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PeptidicEpitope(Epitope):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PeptidicEpitope"]
    class_class_curie: ClassVar[str] = "ak_schema:PeptidicEpitope"
    class_name: ClassVar[str] = "PeptidicEpitope"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PeptidicEpitope

    akc_id: Union[str, PeptidicEpitopeAkcId] = None
    sequence_aa: Optional[str] = None
    modifications: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, PeptidicEpitopeAkcId):
            self.akc_id = PeptidicEpitopeAkcId(self.akc_id)

        if self.sequence_aa is not None and not isinstance(self.sequence_aa, str):
            self.sequence_aa = str(self.sequence_aa)

        if self.modifications is not None and not isinstance(self.modifications, str):
            self.modifications = str(self.modifications)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DiscontinuousEpitope(Epitope):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DiscontinuousEpitope"]
    class_class_curie: ClassVar[str] = "ak_schema:DiscontinuousEpitope"
    class_name: ClassVar[str] = "DiscontinuousEpitope"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DiscontinuousEpitope

    akc_id: Union[str, DiscontinuousEpitopeAkcId] = None
    positional_residues: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, DiscontinuousEpitopeAkcId):
            self.akc_id = DiscontinuousEpitopeAkcId(self.akc_id)

        if self.positional_residues is not None and not isinstance(self.positional_residues, str):
            self.positional_residues = str(self.positional_residues)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NonPeptidicEpitope(Epitope):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["NonPeptidicEpitope"]
    class_class_curie: ClassVar[str] = "ak_schema:NonPeptidicEpitope"
    class_name: ClassVar[str] = "NonPeptidicEpitope"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.NonPeptidicEpitope

    akc_id: Union[str, NonPeptidicEpitopeAkcId] = None
    epitope_name: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, NonPeptidicEpitopeAkcId):
            self.akc_id = NonPeptidicEpitopeAkcId(self.akc_id)

        if self.epitope_name is not None and not isinstance(self.epitope_name, str):
            self.epitope_name = str(self.epitope_name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Antigen(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["1110034"]
    class_class_curie: ClassVar[str] = "OBI:1110034"
    class_name: ClassVar[str] = "Antigen"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Antigen

    akc_id: Union[str, AntigenAkcId] = None
    source_molecule: Optional[str] = None
    source_molecule_iri: Optional[str] = None
    parent_molecule: Optional[str] = None
    parent_molecule_iri: Optional[str] = None
    source_species: Optional[str] = None
    source_species_iri: Optional[Union[str, TaxonomicSpeciesTermId]] = None
    source_organism: Optional[str] = None
    source_organism_iri: Optional[Union[str, TaxonomicSpeciesTermId]] = None
    epitopes: Optional[Union[Union[str, EpitopeAkcId], List[Union[str, EpitopeAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AntigenAkcId):
            self.akc_id = AntigenAkcId(self.akc_id)

        if self.source_molecule is not None and not isinstance(self.source_molecule, str):
            self.source_molecule = str(self.source_molecule)

        if self.source_molecule_iri is not None and not isinstance(self.source_molecule_iri, str):
            self.source_molecule_iri = str(self.source_molecule_iri)

        if self.parent_molecule is not None and not isinstance(self.parent_molecule, str):
            self.parent_molecule = str(self.parent_molecule)

        if self.parent_molecule_iri is not None and not isinstance(self.parent_molecule_iri, str):
            self.parent_molecule_iri = str(self.parent_molecule_iri)

        if self.source_species is not None and not isinstance(self.source_species, str):
            self.source_species = str(self.source_species)

        if self.source_species_iri is not None and not isinstance(self.source_species_iri, TaxonomicSpeciesTermId):
            self.source_species_iri = TaxonomicSpeciesTermId(self.source_species_iri)

        if self.source_organism is not None and not isinstance(self.source_organism, str):
            self.source_organism = str(self.source_organism)

        if self.source_organism_iri is not None and not isinstance(self.source_organism_iri, TaxonomicSpeciesTermId):
            self.source_organism_iri = TaxonomicSpeciesTermId(self.source_organism_iri)

        if not isinstance(self.epitopes, list):
            self.epitopes = [self.epitopes] if self.epitopes is not None else []
        self.epitopes = [v if isinstance(v, EpitopeAkcId) else EpitopeAkcId(v) for v in self.epitopes]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MajorHistocompatibilityComplex(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = GO["0042611"]
    class_class_curie: ClassVar[str] = "GO:0042611"
    class_name: ClassVar[str] = "MajorHistocompatibilityComplex"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MajorHistocompatibilityComplex

    akc_id: Union[str, MajorHistocompatibilityComplexAkcId] = None
    mhc_ref: Optional[Union[str, MHCRestrictionTermId]] = None
    mhc_class: Optional[Union[str, "MhcClassEnum"]] = None
    mhc_label: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, MajorHistocompatibilityComplexAkcId):
            self.akc_id = MajorHistocompatibilityComplexAkcId(self.akc_id)

        if self.mhc_ref is not None and not isinstance(self.mhc_ref, MHCRestrictionTermId):
            self.mhc_ref = MHCRestrictionTermId(self.mhc_ref)

        if self.mhc_class is not None and not isinstance(self.mhc_class, MhcClassEnum):
            self.mhc_class = MhcClassEnum(self.mhc_class)

        if self.mhc_label is not None and not isinstance(self.mhc_label, str):
            self.mhc_label = str(self.mhc_label)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyKappaBCRAntigenComplex(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0003119"]
    class_class_curie: ClassVar[str] = "OBI:0003119"
    class_name: ClassVar[str] = "HeavyKappaBCRAntigenComplex"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyKappaBCRAntigenComplex

    akc_id: Union[str, HeavyKappaBCRAntigenComplexAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    hk_bcr: Optional[Union[str, HeavyKappaBCRAkcId]] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.hk_bcr is not None and not isinstance(self.hk_bcr, HeavyKappaBCRAkcId):
            self.hk_bcr = HeavyKappaBCRAkcId(self.hk_bcr)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyLambdaBCRAntigenComplex(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0003119"]
    class_class_curie: ClassVar[str] = "OBI:0003119"
    class_name: ClassVar[str] = "HeavyLambdaBCRAntigenComplex"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyLambdaBCRAntigenComplex

    akc_id: Union[str, HeavyLambdaBCRAntigenComplexAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    hl_bcr: Optional[Union[str, HeavyLambdaBCRAkcId]] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.hl_bcr is not None and not isinstance(self.hl_bcr, HeavyLambdaBCRAkcId):
            self.hl_bcr = HeavyLambdaBCRAkcId(self.hl_bcr)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlphaBetaTCRpMHCComplex(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0003119"]
    class_class_curie: ClassVar[str] = "OBI:0003119"
    class_name: ClassVar[str] = "AlphaBetaTCRpMHCComplex"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlphaBetaTCRpMHCComplex

    akc_id: Union[str, AlphaBetaTCRpMHCComplexAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    ab_tcr: Optional[Union[str, AlphaBetaTCRAkcId]] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    mhc: Optional[Union[str, MajorHistocompatibilityComplexAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.ab_tcr is not None and not isinstance(self.ab_tcr, AlphaBetaTCRAkcId):
            self.ab_tcr = AlphaBetaTCRAkcId(self.ab_tcr)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.mhc is not None and not isinstance(self.mhc, MajorHistocompatibilityComplexAkcId):
            self.mhc = MajorHistocompatibilityComplexAkcId(self.mhc)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GammaDeltaTCRpMHCComplex(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0003119"]
    class_class_curie: ClassVar[str] = "OBI:0003119"
    class_name: ClassVar[str] = "GammaDeltaTCRpMHCComplex"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GammaDeltaTCRpMHCComplex

    akc_id: Union[str, GammaDeltaTCRpMHCComplexAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    gd_tcr: Optional[Union[str, GammaDeltaTCRAkcId]] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    mhc: Optional[Union[str, MajorHistocompatibilityComplexAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.gd_tcr is not None and not isinstance(self.gd_tcr, GammaDeltaTCRAkcId):
            self.gd_tcr = GammaDeltaTCRAkcId(self.gd_tcr)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.mhc is not None and not isinstance(self.mhc, MajorHistocompatibilityComplexAkcId):
            self.mhc = MajorHistocompatibilityComplexAkcId(self.mhc)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChainComposite(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:ChainComposite"
    class_name: ClassVar[str] = "ChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ChainComposite

    akc_id: Union[str, ChainCompositeAkcId] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None

@dataclass(repr=False)
class AlphaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AlphaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:AlphaChainComposite"
    class_name: ClassVar[str] = "AlphaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlphaChainComposite

    akc_id: Union[str, AlphaChainCompositeAkcId] = None
    tra_akc_id: Optional[Union[str, CanonicalAlphaChainAkcId]] = None
    tra_sequence: Optional[str] = None
    tra_sequence_aa: Optional[str] = None
    tra_v_call: Optional[str] = None
    tra_v_gene: Optional[str] = None
    tra_v_subgroup: Optional[str] = None
    tra_j_call: Optional[str] = None
    tra_j_gene: Optional[str] = None
    tra_j_subgroup: Optional[str] = None
    tra_c_call: Optional[str] = None
    tra_junction_aa: Optional[str] = None
    tra_cdr1_aa: Optional[str] = None
    tra_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.tra_akc_id is not None and not isinstance(self.tra_akc_id, CanonicalAlphaChainAkcId):
            self.tra_akc_id = CanonicalAlphaChainAkcId(self.tra_akc_id)

        if self.tra_sequence is not None and not isinstance(self.tra_sequence, str):
            self.tra_sequence = str(self.tra_sequence)

        if self.tra_sequence_aa is not None and not isinstance(self.tra_sequence_aa, str):
            self.tra_sequence_aa = str(self.tra_sequence_aa)

        if self.tra_v_call is not None and not isinstance(self.tra_v_call, str):
            self.tra_v_call = str(self.tra_v_call)

        if self.tra_v_gene is not None and not isinstance(self.tra_v_gene, str):
            self.tra_v_gene = str(self.tra_v_gene)

        if self.tra_v_subgroup is not None and not isinstance(self.tra_v_subgroup, str):
            self.tra_v_subgroup = str(self.tra_v_subgroup)

        if self.tra_j_call is not None and not isinstance(self.tra_j_call, str):
            self.tra_j_call = str(self.tra_j_call)

        if self.tra_j_gene is not None and not isinstance(self.tra_j_gene, str):
            self.tra_j_gene = str(self.tra_j_gene)

        if self.tra_j_subgroup is not None and not isinstance(self.tra_j_subgroup, str):
            self.tra_j_subgroup = str(self.tra_j_subgroup)

        if self.tra_c_call is not None and not isinstance(self.tra_c_call, str):
            self.tra_c_call = str(self.tra_c_call)

        if self.tra_junction_aa is not None and not isinstance(self.tra_junction_aa, str):
            self.tra_junction_aa = str(self.tra_junction_aa)

        if self.tra_cdr1_aa is not None and not isinstance(self.tra_cdr1_aa, str):
            self.tra_cdr1_aa = str(self.tra_cdr1_aa)

        if self.tra_cdr2_aa is not None and not isinstance(self.tra_cdr2_aa, str):
            self.tra_cdr2_aa = str(self.tra_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BetaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["BetaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:BetaChainComposite"
    class_name: ClassVar[str] = "BetaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.BetaChainComposite

    akc_id: Union[str, BetaChainCompositeAkcId] = None
    trb_akc_id: Optional[Union[str, CanonicalBetaChainAkcId]] = None
    trb_sequence: Optional[str] = None
    trb_sequence_aa: Optional[str] = None
    trb_v_call: Optional[str] = None
    trb_v_gene: Optional[str] = None
    trb_v_subgroup: Optional[str] = None
    trb_d_call: Optional[str] = None
    trb_j_call: Optional[str] = None
    trb_j_gene: Optional[str] = None
    trb_j_subgroup: Optional[str] = None
    trb_c_call: Optional[str] = None
    trb_junction_aa: Optional[str] = None
    trb_cdr1_aa: Optional[str] = None
    trb_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.trb_akc_id is not None and not isinstance(self.trb_akc_id, CanonicalBetaChainAkcId):
            self.trb_akc_id = CanonicalBetaChainAkcId(self.trb_akc_id)

        if self.trb_sequence is not None and not isinstance(self.trb_sequence, str):
            self.trb_sequence = str(self.trb_sequence)

        if self.trb_sequence_aa is not None and not isinstance(self.trb_sequence_aa, str):
            self.trb_sequence_aa = str(self.trb_sequence_aa)

        if self.trb_v_call is not None and not isinstance(self.trb_v_call, str):
            self.trb_v_call = str(self.trb_v_call)

        if self.trb_v_gene is not None and not isinstance(self.trb_v_gene, str):
            self.trb_v_gene = str(self.trb_v_gene)

        if self.trb_v_subgroup is not None and not isinstance(self.trb_v_subgroup, str):
            self.trb_v_subgroup = str(self.trb_v_subgroup)

        if self.trb_d_call is not None and not isinstance(self.trb_d_call, str):
            self.trb_d_call = str(self.trb_d_call)

        if self.trb_j_call is not None and not isinstance(self.trb_j_call, str):
            self.trb_j_call = str(self.trb_j_call)

        if self.trb_j_gene is not None and not isinstance(self.trb_j_gene, str):
            self.trb_j_gene = str(self.trb_j_gene)

        if self.trb_j_subgroup is not None and not isinstance(self.trb_j_subgroup, str):
            self.trb_j_subgroup = str(self.trb_j_subgroup)

        if self.trb_c_call is not None and not isinstance(self.trb_c_call, str):
            self.trb_c_call = str(self.trb_c_call)

        if self.trb_junction_aa is not None and not isinstance(self.trb_junction_aa, str):
            self.trb_junction_aa = str(self.trb_junction_aa)

        if self.trb_cdr1_aa is not None and not isinstance(self.trb_cdr1_aa, str):
            self.trb_cdr1_aa = str(self.trb_cdr1_aa)

        if self.trb_cdr2_aa is not None and not isinstance(self.trb_cdr2_aa, str):
            self.trb_cdr2_aa = str(self.trb_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DeltaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DeltaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:DeltaChainComposite"
    class_name: ClassVar[str] = "DeltaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DeltaChainComposite

    akc_id: Union[str, DeltaChainCompositeAkcId] = None
    trd_akc_id: Optional[Union[str, CanonicalDeltaChainAkcId]] = None
    trd_sequence: Optional[str] = None
    trd_sequence_aa: Optional[str] = None
    trd_v_call: Optional[str] = None
    trd_v_gene: Optional[str] = None
    trd_v_subgroup: Optional[str] = None
    trd_d_call: Optional[str] = None
    trd_j_call: Optional[str] = None
    trd_j_gene: Optional[str] = None
    trd_j_subgroup: Optional[str] = None
    trd_c_call: Optional[str] = None
    trd_junction_aa: Optional[str] = None
    trd_cdr1_aa: Optional[str] = None
    trd_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.trd_akc_id is not None and not isinstance(self.trd_akc_id, CanonicalDeltaChainAkcId):
            self.trd_akc_id = CanonicalDeltaChainAkcId(self.trd_akc_id)

        if self.trd_sequence is not None and not isinstance(self.trd_sequence, str):
            self.trd_sequence = str(self.trd_sequence)

        if self.trd_sequence_aa is not None and not isinstance(self.trd_sequence_aa, str):
            self.trd_sequence_aa = str(self.trd_sequence_aa)

        if self.trd_v_call is not None and not isinstance(self.trd_v_call, str):
            self.trd_v_call = str(self.trd_v_call)

        if self.trd_v_gene is not None and not isinstance(self.trd_v_gene, str):
            self.trd_v_gene = str(self.trd_v_gene)

        if self.trd_v_subgroup is not None and not isinstance(self.trd_v_subgroup, str):
            self.trd_v_subgroup = str(self.trd_v_subgroup)

        if self.trd_d_call is not None and not isinstance(self.trd_d_call, str):
            self.trd_d_call = str(self.trd_d_call)

        if self.trd_j_call is not None and not isinstance(self.trd_j_call, str):
            self.trd_j_call = str(self.trd_j_call)

        if self.trd_j_gene is not None and not isinstance(self.trd_j_gene, str):
            self.trd_j_gene = str(self.trd_j_gene)

        if self.trd_j_subgroup is not None and not isinstance(self.trd_j_subgroup, str):
            self.trd_j_subgroup = str(self.trd_j_subgroup)

        if self.trd_c_call is not None and not isinstance(self.trd_c_call, str):
            self.trd_c_call = str(self.trd_c_call)

        if self.trd_junction_aa is not None and not isinstance(self.trd_junction_aa, str):
            self.trd_junction_aa = str(self.trd_junction_aa)

        if self.trd_cdr1_aa is not None and not isinstance(self.trd_cdr1_aa, str):
            self.trd_cdr1_aa = str(self.trd_cdr1_aa)

        if self.trd_cdr2_aa is not None and not isinstance(self.trd_cdr2_aa, str):
            self.trd_cdr2_aa = str(self.trd_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GammaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["GammaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:GammaChainComposite"
    class_name: ClassVar[str] = "GammaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GammaChainComposite

    akc_id: Union[str, GammaChainCompositeAkcId] = None
    trg_akc_id: Optional[Union[str, CanonicalGammaChainAkcId]] = None
    trg_sequence: Optional[str] = None
    trg_sequence_aa: Optional[str] = None
    trg_v_call: Optional[str] = None
    trg_v_gene: Optional[str] = None
    trg_v_subgroup: Optional[str] = None
    trg_j_call: Optional[str] = None
    trg_j_gene: Optional[str] = None
    trg_j_subgroup: Optional[str] = None
    trg_c_call: Optional[str] = None
    trg_junction_aa: Optional[str] = None
    trg_cdr1_aa: Optional[str] = None
    trg_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.trg_akc_id is not None and not isinstance(self.trg_akc_id, CanonicalGammaChainAkcId):
            self.trg_akc_id = CanonicalGammaChainAkcId(self.trg_akc_id)

        if self.trg_sequence is not None and not isinstance(self.trg_sequence, str):
            self.trg_sequence = str(self.trg_sequence)

        if self.trg_sequence_aa is not None and not isinstance(self.trg_sequence_aa, str):
            self.trg_sequence_aa = str(self.trg_sequence_aa)

        if self.trg_v_call is not None and not isinstance(self.trg_v_call, str):
            self.trg_v_call = str(self.trg_v_call)

        if self.trg_v_gene is not None and not isinstance(self.trg_v_gene, str):
            self.trg_v_gene = str(self.trg_v_gene)

        if self.trg_v_subgroup is not None and not isinstance(self.trg_v_subgroup, str):
            self.trg_v_subgroup = str(self.trg_v_subgroup)

        if self.trg_j_call is not None and not isinstance(self.trg_j_call, str):
            self.trg_j_call = str(self.trg_j_call)

        if self.trg_j_gene is not None and not isinstance(self.trg_j_gene, str):
            self.trg_j_gene = str(self.trg_j_gene)

        if self.trg_j_subgroup is not None and not isinstance(self.trg_j_subgroup, str):
            self.trg_j_subgroup = str(self.trg_j_subgroup)

        if self.trg_c_call is not None and not isinstance(self.trg_c_call, str):
            self.trg_c_call = str(self.trg_c_call)

        if self.trg_junction_aa is not None and not isinstance(self.trg_junction_aa, str):
            self.trg_junction_aa = str(self.trg_junction_aa)

        if self.trg_cdr1_aa is not None and not isinstance(self.trg_cdr1_aa, str):
            self.trg_cdr1_aa = str(self.trg_cdr1_aa)

        if self.trg_cdr2_aa is not None and not isinstance(self.trg_cdr2_aa, str):
            self.trg_cdr2_aa = str(self.trg_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlphaBetaTCRComplexComposite(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AlphaBetaTCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:AlphaBetaTCRComplexComposite"
    class_name: ClassVar[str] = "AlphaBetaTCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlphaBetaTCRComplexComposite

    akc_id: Union[str, AlphaBetaTCRComplexCompositeAkcId] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    mhc: Optional[Union[str, MajorHistocompatibilityComplexAkcId]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    tra_akc_id: Optional[Union[str, CanonicalAlphaChainAkcId]] = None
    tra_sequence: Optional[str] = None
    tra_sequence_aa: Optional[str] = None
    tra_v_call: Optional[str] = None
    tra_v_gene: Optional[str] = None
    tra_v_subgroup: Optional[str] = None
    tra_j_call: Optional[str] = None
    tra_j_gene: Optional[str] = None
    tra_j_subgroup: Optional[str] = None
    tra_c_call: Optional[str] = None
    tra_junction_aa: Optional[str] = None
    tra_cdr1_aa: Optional[str] = None
    tra_cdr2_aa: Optional[str] = None
    trb_akc_id: Optional[Union[str, CanonicalBetaChainAkcId]] = None
    trb_sequence: Optional[str] = None
    trb_sequence_aa: Optional[str] = None
    trb_v_call: Optional[str] = None
    trb_v_gene: Optional[str] = None
    trb_v_subgroup: Optional[str] = None
    trb_d_call: Optional[str] = None
    trb_j_call: Optional[str] = None
    trb_j_gene: Optional[str] = None
    trb_j_subgroup: Optional[str] = None
    trb_c_call: Optional[str] = None
    trb_junction_aa: Optional[str] = None
    trb_cdr1_aa: Optional[str] = None
    trb_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, AlphaBetaTCRComplexCompositeAkcId):
            self.akc_id = AlphaBetaTCRComplexCompositeAkcId(self.akc_id)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.mhc is not None and not isinstance(self.mhc, MajorHistocompatibilityComplexAkcId):
            self.mhc = MajorHistocompatibilityComplexAkcId(self.mhc)

        if self.tra_akc_id is not None and not isinstance(self.tra_akc_id, CanonicalAlphaChainAkcId):
            self.tra_akc_id = CanonicalAlphaChainAkcId(self.tra_akc_id)

        if self.tra_sequence is not None and not isinstance(self.tra_sequence, str):
            self.tra_sequence = str(self.tra_sequence)

        if self.tra_sequence_aa is not None and not isinstance(self.tra_sequence_aa, str):
            self.tra_sequence_aa = str(self.tra_sequence_aa)

        if self.tra_v_call is not None and not isinstance(self.tra_v_call, str):
            self.tra_v_call = str(self.tra_v_call)

        if self.tra_v_gene is not None and not isinstance(self.tra_v_gene, str):
            self.tra_v_gene = str(self.tra_v_gene)

        if self.tra_v_subgroup is not None and not isinstance(self.tra_v_subgroup, str):
            self.tra_v_subgroup = str(self.tra_v_subgroup)

        if self.tra_j_call is not None and not isinstance(self.tra_j_call, str):
            self.tra_j_call = str(self.tra_j_call)

        if self.tra_j_gene is not None and not isinstance(self.tra_j_gene, str):
            self.tra_j_gene = str(self.tra_j_gene)

        if self.tra_j_subgroup is not None and not isinstance(self.tra_j_subgroup, str):
            self.tra_j_subgroup = str(self.tra_j_subgroup)

        if self.tra_c_call is not None and not isinstance(self.tra_c_call, str):
            self.tra_c_call = str(self.tra_c_call)

        if self.tra_junction_aa is not None and not isinstance(self.tra_junction_aa, str):
            self.tra_junction_aa = str(self.tra_junction_aa)

        if self.tra_cdr1_aa is not None and not isinstance(self.tra_cdr1_aa, str):
            self.tra_cdr1_aa = str(self.tra_cdr1_aa)

        if self.tra_cdr2_aa is not None and not isinstance(self.tra_cdr2_aa, str):
            self.tra_cdr2_aa = str(self.tra_cdr2_aa)

        if self.trb_akc_id is not None and not isinstance(self.trb_akc_id, CanonicalBetaChainAkcId):
            self.trb_akc_id = CanonicalBetaChainAkcId(self.trb_akc_id)

        if self.trb_sequence is not None and not isinstance(self.trb_sequence, str):
            self.trb_sequence = str(self.trb_sequence)

        if self.trb_sequence_aa is not None and not isinstance(self.trb_sequence_aa, str):
            self.trb_sequence_aa = str(self.trb_sequence_aa)

        if self.trb_v_call is not None and not isinstance(self.trb_v_call, str):
            self.trb_v_call = str(self.trb_v_call)

        if self.trb_v_gene is not None and not isinstance(self.trb_v_gene, str):
            self.trb_v_gene = str(self.trb_v_gene)

        if self.trb_v_subgroup is not None and not isinstance(self.trb_v_subgroup, str):
            self.trb_v_subgroup = str(self.trb_v_subgroup)

        if self.trb_d_call is not None and not isinstance(self.trb_d_call, str):
            self.trb_d_call = str(self.trb_d_call)

        if self.trb_j_call is not None and not isinstance(self.trb_j_call, str):
            self.trb_j_call = str(self.trb_j_call)

        if self.trb_j_gene is not None and not isinstance(self.trb_j_gene, str):
            self.trb_j_gene = str(self.trb_j_gene)

        if self.trb_j_subgroup is not None and not isinstance(self.trb_j_subgroup, str):
            self.trb_j_subgroup = str(self.trb_j_subgroup)

        if self.trb_c_call is not None and not isinstance(self.trb_c_call, str):
            self.trb_c_call = str(self.trb_c_call)

        if self.trb_junction_aa is not None and not isinstance(self.trb_junction_aa, str):
            self.trb_junction_aa = str(self.trb_junction_aa)

        if self.trb_cdr1_aa is not None and not isinstance(self.trb_cdr1_aa, str):
            self.trb_cdr1_aa = str(self.trb_cdr1_aa)

        if self.trb_cdr2_aa is not None and not isinstance(self.trb_cdr2_aa, str):
            self.trb_cdr2_aa = str(self.trb_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GammaDeltaTCRComplexComposite(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["GammaDeltaTCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:GammaDeltaTCRComplexComposite"
    class_name: ClassVar[str] = "GammaDeltaTCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GammaDeltaTCRComplexComposite

    akc_id: Union[str, GammaDeltaTCRComplexCompositeAkcId] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    mhc: Optional[Union[str, MajorHistocompatibilityComplexAkcId]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    trg_akc_id: Optional[Union[str, CanonicalGammaChainAkcId]] = None
    trg_sequence: Optional[str] = None
    trg_sequence_aa: Optional[str] = None
    trg_v_call: Optional[str] = None
    trg_v_gene: Optional[str] = None
    trg_v_subgroup: Optional[str] = None
    trg_j_call: Optional[str] = None
    trg_j_gene: Optional[str] = None
    trg_j_subgroup: Optional[str] = None
    trg_c_call: Optional[str] = None
    trg_junction_aa: Optional[str] = None
    trg_cdr1_aa: Optional[str] = None
    trg_cdr2_aa: Optional[str] = None
    trd_akc_id: Optional[Union[str, CanonicalDeltaChainAkcId]] = None
    trd_sequence: Optional[str] = None
    trd_sequence_aa: Optional[str] = None
    trd_v_call: Optional[str] = None
    trd_v_gene: Optional[str] = None
    trd_v_subgroup: Optional[str] = None
    trd_d_call: Optional[str] = None
    trd_j_call: Optional[str] = None
    trd_j_gene: Optional[str] = None
    trd_j_subgroup: Optional[str] = None
    trd_c_call: Optional[str] = None
    trd_junction_aa: Optional[str] = None
    trd_cdr1_aa: Optional[str] = None
    trd_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, GammaDeltaTCRComplexCompositeAkcId):
            self.akc_id = GammaDeltaTCRComplexCompositeAkcId(self.akc_id)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.mhc is not None and not isinstance(self.mhc, MajorHistocompatibilityComplexAkcId):
            self.mhc = MajorHistocompatibilityComplexAkcId(self.mhc)

        if self.trg_akc_id is not None and not isinstance(self.trg_akc_id, CanonicalGammaChainAkcId):
            self.trg_akc_id = CanonicalGammaChainAkcId(self.trg_akc_id)

        if self.trg_sequence is not None and not isinstance(self.trg_sequence, str):
            self.trg_sequence = str(self.trg_sequence)

        if self.trg_sequence_aa is not None and not isinstance(self.trg_sequence_aa, str):
            self.trg_sequence_aa = str(self.trg_sequence_aa)

        if self.trg_v_call is not None and not isinstance(self.trg_v_call, str):
            self.trg_v_call = str(self.trg_v_call)

        if self.trg_v_gene is not None and not isinstance(self.trg_v_gene, str):
            self.trg_v_gene = str(self.trg_v_gene)

        if self.trg_v_subgroup is not None and not isinstance(self.trg_v_subgroup, str):
            self.trg_v_subgroup = str(self.trg_v_subgroup)

        if self.trg_j_call is not None and not isinstance(self.trg_j_call, str):
            self.trg_j_call = str(self.trg_j_call)

        if self.trg_j_gene is not None and not isinstance(self.trg_j_gene, str):
            self.trg_j_gene = str(self.trg_j_gene)

        if self.trg_j_subgroup is not None and not isinstance(self.trg_j_subgroup, str):
            self.trg_j_subgroup = str(self.trg_j_subgroup)

        if self.trg_c_call is not None and not isinstance(self.trg_c_call, str):
            self.trg_c_call = str(self.trg_c_call)

        if self.trg_junction_aa is not None and not isinstance(self.trg_junction_aa, str):
            self.trg_junction_aa = str(self.trg_junction_aa)

        if self.trg_cdr1_aa is not None and not isinstance(self.trg_cdr1_aa, str):
            self.trg_cdr1_aa = str(self.trg_cdr1_aa)

        if self.trg_cdr2_aa is not None and not isinstance(self.trg_cdr2_aa, str):
            self.trg_cdr2_aa = str(self.trg_cdr2_aa)

        if self.trd_akc_id is not None and not isinstance(self.trd_akc_id, CanonicalDeltaChainAkcId):
            self.trd_akc_id = CanonicalDeltaChainAkcId(self.trd_akc_id)

        if self.trd_sequence is not None and not isinstance(self.trd_sequence, str):
            self.trd_sequence = str(self.trd_sequence)

        if self.trd_sequence_aa is not None and not isinstance(self.trd_sequence_aa, str):
            self.trd_sequence_aa = str(self.trd_sequence_aa)

        if self.trd_v_call is not None and not isinstance(self.trd_v_call, str):
            self.trd_v_call = str(self.trd_v_call)

        if self.trd_v_gene is not None and not isinstance(self.trd_v_gene, str):
            self.trd_v_gene = str(self.trd_v_gene)

        if self.trd_v_subgroup is not None and not isinstance(self.trd_v_subgroup, str):
            self.trd_v_subgroup = str(self.trd_v_subgroup)

        if self.trd_d_call is not None and not isinstance(self.trd_d_call, str):
            self.trd_d_call = str(self.trd_d_call)

        if self.trd_j_call is not None and not isinstance(self.trd_j_call, str):
            self.trd_j_call = str(self.trd_j_call)

        if self.trd_j_gene is not None and not isinstance(self.trd_j_gene, str):
            self.trd_j_gene = str(self.trd_j_gene)

        if self.trd_j_subgroup is not None and not isinstance(self.trd_j_subgroup, str):
            self.trd_j_subgroup = str(self.trd_j_subgroup)

        if self.trd_c_call is not None and not isinstance(self.trd_c_call, str):
            self.trd_c_call = str(self.trd_c_call)

        if self.trd_junction_aa is not None and not isinstance(self.trd_junction_aa, str):
            self.trd_junction_aa = str(self.trd_junction_aa)

        if self.trd_cdr1_aa is not None and not isinstance(self.trd_cdr1_aa, str):
            self.trd_cdr1_aa = str(self.trd_cdr1_aa)

        if self.trd_cdr2_aa is not None and not isinstance(self.trd_cdr2_aa, str):
            self.trd_cdr2_aa = str(self.trd_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyChainComposite"
    class_name: ClassVar[str] = "HeavyChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyChainComposite

    akc_id: Union[str, HeavyChainCompositeAkcId] = None
    igh_akc_id: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    igh_sequence: Optional[str] = None
    igh_sequence_aa: Optional[str] = None
    igh_v_call: Optional[str] = None
    igh_v_gene: Optional[str] = None
    igh_v_subgroup: Optional[str] = None
    igh_d_call: Optional[str] = None
    igh_j_call: Optional[str] = None
    igh_j_gene: Optional[str] = None
    igh_j_subgroup: Optional[str] = None
    igh_c_call: Optional[str] = None
    igh_junction_aa: Optional[str] = None
    igh_cdr1_aa: Optional[str] = None
    igh_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyChainCompositeAkcId):
            self.akc_id = HeavyChainCompositeAkcId(self.akc_id)

        if self.igh_akc_id is not None and not isinstance(self.igh_akc_id, CanonicalHeavyChainAkcId):
            self.igh_akc_id = CanonicalHeavyChainAkcId(self.igh_akc_id)

        if self.igh_sequence is not None and not isinstance(self.igh_sequence, str):
            self.igh_sequence = str(self.igh_sequence)

        if self.igh_sequence_aa is not None and not isinstance(self.igh_sequence_aa, str):
            self.igh_sequence_aa = str(self.igh_sequence_aa)

        if self.igh_v_call is not None and not isinstance(self.igh_v_call, str):
            self.igh_v_call = str(self.igh_v_call)

        if self.igh_v_gene is not None and not isinstance(self.igh_v_gene, str):
            self.igh_v_gene = str(self.igh_v_gene)

        if self.igh_v_subgroup is not None and not isinstance(self.igh_v_subgroup, str):
            self.igh_v_subgroup = str(self.igh_v_subgroup)

        if self.igh_d_call is not None and not isinstance(self.igh_d_call, str):
            self.igh_d_call = str(self.igh_d_call)

        if self.igh_j_call is not None and not isinstance(self.igh_j_call, str):
            self.igh_j_call = str(self.igh_j_call)

        if self.igh_j_gene is not None and not isinstance(self.igh_j_gene, str):
            self.igh_j_gene = str(self.igh_j_gene)

        if self.igh_j_subgroup is not None and not isinstance(self.igh_j_subgroup, str):
            self.igh_j_subgroup = str(self.igh_j_subgroup)

        if self.igh_c_call is not None and not isinstance(self.igh_c_call, str):
            self.igh_c_call = str(self.igh_c_call)

        if self.igh_junction_aa is not None and not isinstance(self.igh_junction_aa, str):
            self.igh_junction_aa = str(self.igh_junction_aa)

        if self.igh_cdr1_aa is not None and not isinstance(self.igh_cdr1_aa, str):
            self.igh_cdr1_aa = str(self.igh_cdr1_aa)

        if self.igh_cdr2_aa is not None and not isinstance(self.igh_cdr2_aa, str):
            self.igh_cdr2_aa = str(self.igh_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class KappaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["KappaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:KappaChainComposite"
    class_name: ClassVar[str] = "KappaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.KappaChainComposite

    akc_id: Union[str, KappaChainCompositeAkcId] = None
    igk_akc_id: Optional[Union[str, CanonicalKappaChainAkcId]] = None
    igk_sequence: Optional[str] = None
    igk_sequence_aa: Optional[str] = None
    igk_v_call: Optional[str] = None
    igk_v_gene: Optional[str] = None
    igk_v_subgroup: Optional[str] = None
    igk_j_call: Optional[str] = None
    igk_j_gene: Optional[str] = None
    igk_j_subgroup: Optional[str] = None
    igk_c_call: Optional[str] = None
    igk_junction_aa: Optional[str] = None
    igk_cdr1_aa: Optional[str] = None
    igk_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, KappaChainCompositeAkcId):
            self.akc_id = KappaChainCompositeAkcId(self.akc_id)

        if self.igk_akc_id is not None and not isinstance(self.igk_akc_id, CanonicalKappaChainAkcId):
            self.igk_akc_id = CanonicalKappaChainAkcId(self.igk_akc_id)

        if self.igk_sequence is not None and not isinstance(self.igk_sequence, str):
            self.igk_sequence = str(self.igk_sequence)

        if self.igk_sequence_aa is not None and not isinstance(self.igk_sequence_aa, str):
            self.igk_sequence_aa = str(self.igk_sequence_aa)

        if self.igk_v_call is not None and not isinstance(self.igk_v_call, str):
            self.igk_v_call = str(self.igk_v_call)

        if self.igk_v_gene is not None and not isinstance(self.igk_v_gene, str):
            self.igk_v_gene = str(self.igk_v_gene)

        if self.igk_v_subgroup is not None and not isinstance(self.igk_v_subgroup, str):
            self.igk_v_subgroup = str(self.igk_v_subgroup)

        if self.igk_j_call is not None and not isinstance(self.igk_j_call, str):
            self.igk_j_call = str(self.igk_j_call)

        if self.igk_j_gene is not None and not isinstance(self.igk_j_gene, str):
            self.igk_j_gene = str(self.igk_j_gene)

        if self.igk_j_subgroup is not None and not isinstance(self.igk_j_subgroup, str):
            self.igk_j_subgroup = str(self.igk_j_subgroup)

        if self.igk_c_call is not None and not isinstance(self.igk_c_call, str):
            self.igk_c_call = str(self.igk_c_call)

        if self.igk_junction_aa is not None and not isinstance(self.igk_junction_aa, str):
            self.igk_junction_aa = str(self.igk_junction_aa)

        if self.igk_cdr1_aa is not None and not isinstance(self.igk_cdr1_aa, str):
            self.igk_cdr1_aa = str(self.igk_cdr1_aa)

        if self.igk_cdr2_aa is not None and not isinstance(self.igk_cdr2_aa, str):
            self.igk_cdr2_aa = str(self.igk_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LambdaChainComposite(ChainComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["LambdaChainComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:LambdaChainComposite"
    class_name: ClassVar[str] = "LambdaChainComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.LambdaChainComposite

    akc_id: Union[str, LambdaChainCompositeAkcId] = None
    igl_akc_id: Optional[Union[str, CanonicalLambdaChainAkcId]] = None
    igl_sequence: Optional[str] = None
    igl_sequence_aa: Optional[str] = None
    igl_v_call: Optional[str] = None
    igl_v_gene: Optional[str] = None
    igl_v_subgroup: Optional[str] = None
    igl_j_call: Optional[str] = None
    igl_j_gene: Optional[str] = None
    igl_j_subgroup: Optional[str] = None
    igl_c_call: Optional[str] = None
    igl_junction_aa: Optional[str] = None
    igl_cdr1_aa: Optional[str] = None
    igl_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, LambdaChainCompositeAkcId):
            self.akc_id = LambdaChainCompositeAkcId(self.akc_id)

        if self.igl_akc_id is not None and not isinstance(self.igl_akc_id, CanonicalLambdaChainAkcId):
            self.igl_akc_id = CanonicalLambdaChainAkcId(self.igl_akc_id)

        if self.igl_sequence is not None and not isinstance(self.igl_sequence, str):
            self.igl_sequence = str(self.igl_sequence)

        if self.igl_sequence_aa is not None and not isinstance(self.igl_sequence_aa, str):
            self.igl_sequence_aa = str(self.igl_sequence_aa)

        if self.igl_v_call is not None and not isinstance(self.igl_v_call, str):
            self.igl_v_call = str(self.igl_v_call)

        if self.igl_v_gene is not None and not isinstance(self.igl_v_gene, str):
            self.igl_v_gene = str(self.igl_v_gene)

        if self.igl_v_subgroup is not None and not isinstance(self.igl_v_subgroup, str):
            self.igl_v_subgroup = str(self.igl_v_subgroup)

        if self.igl_j_call is not None and not isinstance(self.igl_j_call, str):
            self.igl_j_call = str(self.igl_j_call)

        if self.igl_j_gene is not None and not isinstance(self.igl_j_gene, str):
            self.igl_j_gene = str(self.igl_j_gene)

        if self.igl_j_subgroup is not None and not isinstance(self.igl_j_subgroup, str):
            self.igl_j_subgroup = str(self.igl_j_subgroup)

        if self.igl_c_call is not None and not isinstance(self.igl_c_call, str):
            self.igl_c_call = str(self.igl_c_call)

        if self.igl_junction_aa is not None and not isinstance(self.igl_junction_aa, str):
            self.igl_junction_aa = str(self.igl_junction_aa)

        if self.igl_cdr1_aa is not None and not isinstance(self.igl_cdr1_aa, str):
            self.igl_cdr1_aa = str(self.igl_cdr1_aa)

        if self.igl_cdr2_aa is not None and not isinstance(self.igl_cdr2_aa, str):
            self.igl_cdr2_aa = str(self.igl_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyKappaBCRComplexComposite(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyKappaBCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyKappaBCRComplexComposite"
    class_name: ClassVar[str] = "HeavyKappaBCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyKappaBCRComplexComposite

    akc_id: Union[str, HeavyKappaBCRComplexCompositeAkcId] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    igh_akc_id: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    igh_sequence: Optional[str] = None
    igh_sequence_aa: Optional[str] = None
    igh_v_call: Optional[str] = None
    igh_v_gene: Optional[str] = None
    igh_v_subgroup: Optional[str] = None
    igh_d_call: Optional[str] = None
    igh_j_call: Optional[str] = None
    igh_j_gene: Optional[str] = None
    igh_j_subgroup: Optional[str] = None
    igh_c_call: Optional[str] = None
    igh_junction_aa: Optional[str] = None
    igh_cdr1_aa: Optional[str] = None
    igh_cdr2_aa: Optional[str] = None
    igk_akc_id: Optional[Union[str, CanonicalKappaChainAkcId]] = None
    igk_sequence: Optional[str] = None
    igk_sequence_aa: Optional[str] = None
    igk_v_call: Optional[str] = None
    igk_v_gene: Optional[str] = None
    igk_v_subgroup: Optional[str] = None
    igk_j_call: Optional[str] = None
    igk_j_gene: Optional[str] = None
    igk_j_subgroup: Optional[str] = None
    igk_c_call: Optional[str] = None
    igk_junction_aa: Optional[str] = None
    igk_cdr1_aa: Optional[str] = None
    igk_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyKappaBCRComplexCompositeAkcId):
            self.akc_id = HeavyKappaBCRComplexCompositeAkcId(self.akc_id)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.igh_akc_id is not None and not isinstance(self.igh_akc_id, CanonicalHeavyChainAkcId):
            self.igh_akc_id = CanonicalHeavyChainAkcId(self.igh_akc_id)

        if self.igh_sequence is not None and not isinstance(self.igh_sequence, str):
            self.igh_sequence = str(self.igh_sequence)

        if self.igh_sequence_aa is not None and not isinstance(self.igh_sequence_aa, str):
            self.igh_sequence_aa = str(self.igh_sequence_aa)

        if self.igh_v_call is not None and not isinstance(self.igh_v_call, str):
            self.igh_v_call = str(self.igh_v_call)

        if self.igh_v_gene is not None and not isinstance(self.igh_v_gene, str):
            self.igh_v_gene = str(self.igh_v_gene)

        if self.igh_v_subgroup is not None and not isinstance(self.igh_v_subgroup, str):
            self.igh_v_subgroup = str(self.igh_v_subgroup)

        if self.igh_d_call is not None and not isinstance(self.igh_d_call, str):
            self.igh_d_call = str(self.igh_d_call)

        if self.igh_j_call is not None and not isinstance(self.igh_j_call, str):
            self.igh_j_call = str(self.igh_j_call)

        if self.igh_j_gene is not None and not isinstance(self.igh_j_gene, str):
            self.igh_j_gene = str(self.igh_j_gene)

        if self.igh_j_subgroup is not None and not isinstance(self.igh_j_subgroup, str):
            self.igh_j_subgroup = str(self.igh_j_subgroup)

        if self.igh_c_call is not None and not isinstance(self.igh_c_call, str):
            self.igh_c_call = str(self.igh_c_call)

        if self.igh_junction_aa is not None and not isinstance(self.igh_junction_aa, str):
            self.igh_junction_aa = str(self.igh_junction_aa)

        if self.igh_cdr1_aa is not None and not isinstance(self.igh_cdr1_aa, str):
            self.igh_cdr1_aa = str(self.igh_cdr1_aa)

        if self.igh_cdr2_aa is not None and not isinstance(self.igh_cdr2_aa, str):
            self.igh_cdr2_aa = str(self.igh_cdr2_aa)

        if self.igk_akc_id is not None and not isinstance(self.igk_akc_id, CanonicalKappaChainAkcId):
            self.igk_akc_id = CanonicalKappaChainAkcId(self.igk_akc_id)

        if self.igk_sequence is not None and not isinstance(self.igk_sequence, str):
            self.igk_sequence = str(self.igk_sequence)

        if self.igk_sequence_aa is not None and not isinstance(self.igk_sequence_aa, str):
            self.igk_sequence_aa = str(self.igk_sequence_aa)

        if self.igk_v_call is not None and not isinstance(self.igk_v_call, str):
            self.igk_v_call = str(self.igk_v_call)

        if self.igk_v_gene is not None and not isinstance(self.igk_v_gene, str):
            self.igk_v_gene = str(self.igk_v_gene)

        if self.igk_v_subgroup is not None and not isinstance(self.igk_v_subgroup, str):
            self.igk_v_subgroup = str(self.igk_v_subgroup)

        if self.igk_j_call is not None and not isinstance(self.igk_j_call, str):
            self.igk_j_call = str(self.igk_j_call)

        if self.igk_j_gene is not None and not isinstance(self.igk_j_gene, str):
            self.igk_j_gene = str(self.igk_j_gene)

        if self.igk_j_subgroup is not None and not isinstance(self.igk_j_subgroup, str):
            self.igk_j_subgroup = str(self.igk_j_subgroup)

        if self.igk_c_call is not None and not isinstance(self.igk_c_call, str):
            self.igk_c_call = str(self.igk_c_call)

        if self.igk_junction_aa is not None and not isinstance(self.igk_junction_aa, str):
            self.igk_junction_aa = str(self.igk_junction_aa)

        if self.igk_cdr1_aa is not None and not isinstance(self.igk_cdr1_aa, str):
            self.igk_cdr1_aa = str(self.igk_cdr1_aa)

        if self.igk_cdr2_aa is not None and not isinstance(self.igk_cdr2_aa, str):
            self.igk_cdr2_aa = str(self.igk_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeavyLambdaBCRComplexComposite(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["HeavyLambdaBCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:HeavyLambdaBCRComplexComposite"
    class_name: ClassVar[str] = "HeavyLambdaBCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.HeavyLambdaBCRComplexComposite

    akc_id: Union[str, HeavyLambdaBCRComplexCompositeAkcId] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    epitope: Optional[Union[str, EpitopeAkcId]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    igh_akc_id: Optional[Union[str, CanonicalHeavyChainAkcId]] = None
    igh_sequence: Optional[str] = None
    igh_sequence_aa: Optional[str] = None
    igh_v_call: Optional[str] = None
    igh_v_gene: Optional[str] = None
    igh_v_subgroup: Optional[str] = None
    igh_d_call: Optional[str] = None
    igh_j_call: Optional[str] = None
    igh_j_gene: Optional[str] = None
    igh_j_subgroup: Optional[str] = None
    igh_c_call: Optional[str] = None
    igh_junction_aa: Optional[str] = None
    igh_cdr1_aa: Optional[str] = None
    igh_cdr2_aa: Optional[str] = None
    igl_akc_id: Optional[Union[str, CanonicalLambdaChainAkcId]] = None
    igl_sequence: Optional[str] = None
    igl_sequence_aa: Optional[str] = None
    igl_v_call: Optional[str] = None
    igl_v_gene: Optional[str] = None
    igl_v_subgroup: Optional[str] = None
    igl_j_call: Optional[str] = None
    igl_j_gene: Optional[str] = None
    igl_j_subgroup: Optional[str] = None
    igl_c_call: Optional[str] = None
    igl_junction_aa: Optional[str] = None
    igl_cdr1_aa: Optional[str] = None
    igl_cdr2_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, HeavyLambdaBCRComplexCompositeAkcId):
            self.akc_id = HeavyLambdaBCRComplexCompositeAkcId(self.akc_id)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.epitope is not None and not isinstance(self.epitope, EpitopeAkcId):
            self.epitope = EpitopeAkcId(self.epitope)

        if self.igh_akc_id is not None and not isinstance(self.igh_akc_id, CanonicalHeavyChainAkcId):
            self.igh_akc_id = CanonicalHeavyChainAkcId(self.igh_akc_id)

        if self.igh_sequence is not None and not isinstance(self.igh_sequence, str):
            self.igh_sequence = str(self.igh_sequence)

        if self.igh_sequence_aa is not None and not isinstance(self.igh_sequence_aa, str):
            self.igh_sequence_aa = str(self.igh_sequence_aa)

        if self.igh_v_call is not None and not isinstance(self.igh_v_call, str):
            self.igh_v_call = str(self.igh_v_call)

        if self.igh_v_gene is not None and not isinstance(self.igh_v_gene, str):
            self.igh_v_gene = str(self.igh_v_gene)

        if self.igh_v_subgroup is not None and not isinstance(self.igh_v_subgroup, str):
            self.igh_v_subgroup = str(self.igh_v_subgroup)

        if self.igh_d_call is not None and not isinstance(self.igh_d_call, str):
            self.igh_d_call = str(self.igh_d_call)

        if self.igh_j_call is not None and not isinstance(self.igh_j_call, str):
            self.igh_j_call = str(self.igh_j_call)

        if self.igh_j_gene is not None and not isinstance(self.igh_j_gene, str):
            self.igh_j_gene = str(self.igh_j_gene)

        if self.igh_j_subgroup is not None and not isinstance(self.igh_j_subgroup, str):
            self.igh_j_subgroup = str(self.igh_j_subgroup)

        if self.igh_c_call is not None and not isinstance(self.igh_c_call, str):
            self.igh_c_call = str(self.igh_c_call)

        if self.igh_junction_aa is not None and not isinstance(self.igh_junction_aa, str):
            self.igh_junction_aa = str(self.igh_junction_aa)

        if self.igh_cdr1_aa is not None and not isinstance(self.igh_cdr1_aa, str):
            self.igh_cdr1_aa = str(self.igh_cdr1_aa)

        if self.igh_cdr2_aa is not None and not isinstance(self.igh_cdr2_aa, str):
            self.igh_cdr2_aa = str(self.igh_cdr2_aa)

        if self.igl_akc_id is not None and not isinstance(self.igl_akc_id, CanonicalLambdaChainAkcId):
            self.igl_akc_id = CanonicalLambdaChainAkcId(self.igl_akc_id)

        if self.igl_sequence is not None and not isinstance(self.igl_sequence, str):
            self.igl_sequence = str(self.igl_sequence)

        if self.igl_sequence_aa is not None and not isinstance(self.igl_sequence_aa, str):
            self.igl_sequence_aa = str(self.igl_sequence_aa)

        if self.igl_v_call is not None and not isinstance(self.igl_v_call, str):
            self.igl_v_call = str(self.igl_v_call)

        if self.igl_v_gene is not None and not isinstance(self.igl_v_gene, str):
            self.igl_v_gene = str(self.igl_v_gene)

        if self.igl_v_subgroup is not None and not isinstance(self.igl_v_subgroup, str):
            self.igl_v_subgroup = str(self.igl_v_subgroup)

        if self.igl_j_call is not None and not isinstance(self.igl_j_call, str):
            self.igl_j_call = str(self.igl_j_call)

        if self.igl_j_gene is not None and not isinstance(self.igl_j_gene, str):
            self.igl_j_gene = str(self.igl_j_gene)

        if self.igl_j_subgroup is not None and not isinstance(self.igl_j_subgroup, str):
            self.igl_j_subgroup = str(self.igl_j_subgroup)

        if self.igl_c_call is not None and not isinstance(self.igl_c_call, str):
            self.igl_c_call = str(self.igl_c_call)

        if self.igl_junction_aa is not None and not isinstance(self.igl_junction_aa, str):
            self.igl_junction_aa = str(self.igl_junction_aa)

        if self.igl_cdr1_aa is not None and not isinstance(self.igl_cdr1_aa, str):
            self.igl_cdr1_aa = str(self.igl_cdr1_aa)

        if self.igl_cdr2_aa is not None and not isinstance(self.igl_cdr2_aa, str):
            self.igl_cdr2_aa = str(self.igl_cdr2_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PairedAlphaBetaTCRComplexComposite(AlphaBetaTCRComplexComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PairedAlphaBetaTCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:PairedAlphaBetaTCRComplexComposite"
    class_name: ClassVar[str] = "PairedAlphaBetaTCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PairedAlphaBetaTCRComplexComposite

    akc_id: Union[str, PairedAlphaBetaTCRComplexCompositeAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, PairedAlphaBetaTCRComplexCompositeAkcId):
            self.akc_id = PairedAlphaBetaTCRComplexCompositeAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PairedGammaDeltaTCRComplexComposite(GammaDeltaTCRComplexComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PairedGammaDeltaTCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:PairedGammaDeltaTCRComplexComposite"
    class_name: ClassVar[str] = "PairedGammaDeltaTCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PairedGammaDeltaTCRComplexComposite

    akc_id: Union[str, PairedGammaDeltaTCRComplexCompositeAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, PairedGammaDeltaTCRComplexCompositeAkcId):
            self.akc_id = PairedGammaDeltaTCRComplexCompositeAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PairedHeavyKappaBCRComplexComposite(HeavyKappaBCRComplexComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PairedHeavyKappaBCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:PairedHeavyKappaBCRComplexComposite"
    class_name: ClassVar[str] = "PairedHeavyKappaBCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PairedHeavyKappaBCRComplexComposite

    akc_id: Union[str, PairedHeavyKappaBCRComplexCompositeAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, PairedHeavyKappaBCRComplexCompositeAkcId):
            self.akc_id = PairedHeavyKappaBCRComplexCompositeAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PairedHeavyLambdaBCRComplexComposite(HeavyLambdaBCRComplexComposite):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PairedHeavyLambdaBCRComplexComposite"]
    class_class_curie: ClassVar[str] = "ak_schema:PairedHeavyLambdaBCRComplexComposite"
    class_name: ClassVar[str] = "PairedHeavyLambdaBCRComplexComposite"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PairedHeavyLambdaBCRComplexComposite

    akc_id: Union[str, PairedHeavyLambdaBCRComplexCompositeAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, PairedHeavyLambdaBCRComplexCompositeAkcId):
            self.akc_id = PairedHeavyLambdaBCRComplexCompositeAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Model(NamedThing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = EXO["0000072"]
    class_class_curie: ClassVar[str] = "EXO:0000072"
    class_name: ClassVar[str] = "Model"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Model

    akc_id: Union[str, ModelAkcId] = None

@dataclass(repr=False)
class ConceptualModel(Model):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = EXO["0000073"]
    class_class_curie: ClassVar[str] = "EXO:0000073"
    class_name: ClassVar[str] = "ConceptualModel"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ConceptualModel

    akc_id: Union[str, ConceptualModelAkcId] = None

@dataclass(repr=False)
class CommunicativeModel(Model):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CommunicativeModel"]
    class_class_curie: ClassVar[str] = "ak_schema:CommunicativeModel"
    class_name: ClassVar[str] = "CommunicativeModel"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CommunicativeModel

    akc_id: Union[str, CommunicativeModelAkcId] = None

@dataclass(repr=False)
class ModelSpecification(PlanSpecification):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ModelSpecification"]
    class_class_curie: ClassVar[str] = "ak_schema:ModelSpecification"
    class_name: ClassVar[str] = "ModelSpecification"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ModelSpecification

    akc_id: Union[str, ModelSpecificationAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ModelSpecificationAkcId):
            self.akc_id = ModelSpecificationAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModelingFramework(NamedThing):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = SBO["0000004"]
    class_class_curie: ClassVar[str] = "SBO:0000004"
    class_name: ClassVar[str] = "ModelingFramework"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ModelingFramework

    akc_id: Union[str, ModelingFrameworkAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ModelingFrameworkAkcId):
            self.akc_id = ModelingFrameworkAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Simulation(Process):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = APOLLO_SV["00000070"]
    class_class_curie: ClassVar[str] = "APOLLO_SV:00000070"
    class_name: ClassVar[str] = "Simulation"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Simulation

    akc_id: Union[str, SimulationAkcId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SimulationAkcId):
            self.akc_id = SimulationAkcId(self.akc_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SimilarityCalculation(AKObject):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0200113"]
    class_class_curie: ClassVar[str] = "OBI:0200113"
    class_name: ClassVar[str] = "SimilarityCalculation"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SimilarityCalculation

    akc_id: Union[str, SimilarityCalculationAkcId] = None
    chain_domain: Optional[Union[str, ChainAkcId]] = None
    chain_codomain: Optional[Union[str, ChainAkcId]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, SimilarityCalculationAkcId):
            self.akc_id = SimilarityCalculationAkcId(self.akc_id)

        if self.chain_domain is not None and not isinstance(self.chain_domain, ChainAkcId):
            self.chain_domain = ChainAkcId(self.chain_domain)

        if self.chain_codomain is not None and not isinstance(self.chain_codomain, ChainAkcId):
            self.chain_codomain = ChainAkcId(self.chain_codomain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChainSimilarity(SimilarityCalculation):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ChainSimilarity"]
    class_class_curie: ClassVar[str] = "ak_schema:ChainSimilarity"
    class_name: ClassVar[str] = "ChainSimilarity"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ChainSimilarity

    akc_id: Union[str, ChainSimilarityAkcId] = None
    chain_similarity_type: Optional[Union[str, "ChainSimilarityTypeEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, ChainSimilarityAkcId):
            self.akc_id = ChainSimilarityAkcId(self.akc_id)

        if self.chain_similarity_type is not None and not isinstance(self.chain_similarity_type, ChainSimilarityTypeEnum):
            self.chain_similarity_type = ChainSimilarityTypeEnum(self.chain_similarity_type)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SummaryStatistics(YAMLRoot):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SummaryStatistics"]
    class_class_curie: ClassVar[str] = "ak_schema:SummaryStatistics"
    class_name: ClassVar[str] = "SummaryStatistics"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SummaryStatistics

    host_species: Optional[Union[str, TaxonomicSpeciesTermId]] = None
    receptor_key: Optional[Union[str, "ReceptorKeyEnum"]] = None
    num_of_complexes: Optional[int] = None
    num_of_receptors: Optional[int] = None
    num_of_paired_chains: Optional[int] = None
    num_of_alpha_chains: Optional[int] = None
    num_of_beta_chains: Optional[int] = None
    num_of_gamma_chains: Optional[int] = None
    num_of_delta_chains: Optional[int] = None
    num_of_heavy_chains: Optional[int] = None
    num_of_kappa_chains: Optional[int] = None
    num_of_lambda_chains: Optional[int] = None
    num_of_antigens: Optional[int] = None
    num_of_epitopes: Optional[int] = None
    num_of_epitope_antigens: Optional[int] = None
    num_of_assays: Optional[int] = None
    num_of_investigations: Optional[int] = None
    num_of_participants: Optional[int] = None
    num_of_specimens: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.host_species is not None and not isinstance(self.host_species, TaxonomicSpeciesTermId):
            self.host_species = TaxonomicSpeciesTermId(self.host_species)

        if self.receptor_key is not None and not isinstance(self.receptor_key, ReceptorKeyEnum):
            self.receptor_key = ReceptorKeyEnum(self.receptor_key)

        if self.num_of_complexes is not None and not isinstance(self.num_of_complexes, int):
            self.num_of_complexes = int(self.num_of_complexes)

        if self.num_of_receptors is not None and not isinstance(self.num_of_receptors, int):
            self.num_of_receptors = int(self.num_of_receptors)

        if self.num_of_paired_chains is not None and not isinstance(self.num_of_paired_chains, int):
            self.num_of_paired_chains = int(self.num_of_paired_chains)

        if self.num_of_alpha_chains is not None and not isinstance(self.num_of_alpha_chains, int):
            self.num_of_alpha_chains = int(self.num_of_alpha_chains)

        if self.num_of_beta_chains is not None and not isinstance(self.num_of_beta_chains, int):
            self.num_of_beta_chains = int(self.num_of_beta_chains)

        if self.num_of_gamma_chains is not None and not isinstance(self.num_of_gamma_chains, int):
            self.num_of_gamma_chains = int(self.num_of_gamma_chains)

        if self.num_of_delta_chains is not None and not isinstance(self.num_of_delta_chains, int):
            self.num_of_delta_chains = int(self.num_of_delta_chains)

        if self.num_of_heavy_chains is not None and not isinstance(self.num_of_heavy_chains, int):
            self.num_of_heavy_chains = int(self.num_of_heavy_chains)

        if self.num_of_kappa_chains is not None and not isinstance(self.num_of_kappa_chains, int):
            self.num_of_kappa_chains = int(self.num_of_kappa_chains)

        if self.num_of_lambda_chains is not None and not isinstance(self.num_of_lambda_chains, int):
            self.num_of_lambda_chains = int(self.num_of_lambda_chains)

        if self.num_of_antigens is not None and not isinstance(self.num_of_antigens, int):
            self.num_of_antigens = int(self.num_of_antigens)

        if self.num_of_epitopes is not None and not isinstance(self.num_of_epitopes, int):
            self.num_of_epitopes = int(self.num_of_epitopes)

        if self.num_of_epitope_antigens is not None and not isinstance(self.num_of_epitope_antigens, int):
            self.num_of_epitope_antigens = int(self.num_of_epitope_antigens)

        if self.num_of_assays is not None and not isinstance(self.num_of_assays, int):
            self.num_of_assays = int(self.num_of_assays)

        if self.num_of_investigations is not None and not isinstance(self.num_of_investigations, int):
            self.num_of_investigations = int(self.num_of_investigations)

        if self.num_of_participants is not None and not isinstance(self.num_of_participants, int):
            self.num_of_participants = int(self.num_of_participants)

        if self.num_of_specimens is not None and not isinstance(self.num_of_specimens, int):
            self.num_of_specimens = int(self.num_of_specimens)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimePoint(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["TimePoint"]
    class_class_curie: ClassVar[str] = "ak_schema:TimePoint"
    class_name: ClassVar[str] = "TimePoint"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.TimePoint

    time_point_label: Optional[str] = None
    time_point_value: Optional[float] = None
    time_point_unit: Optional[Union[str, "TimePointUnitOntology"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.time_point_label is not None and not isinstance(self.time_point_label, str):
            self.time_point_label = str(self.time_point_label)

        if self.time_point_value is not None and not isinstance(self.time_point_value, float):
            self.time_point_value = float(self.time_point_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Acknowledgement(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Acknowledgement"]
    class_class_curie: ClassVar[str] = "ak_schema:Acknowledgement"
    class_name: ClassVar[str] = "Acknowledgement"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Acknowledgement

    acknowledgement_id: Union[str, AcknowledgementAcknowledgementId] = None
    individual_full_name: Optional[str] = None
    institution_name: Optional[str] = None
    orcid_id: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.acknowledgement_id):
            self.MissingRequiredField("acknowledgement_id")
        if not isinstance(self.acknowledgement_id, AcknowledgementAcknowledgementId):
            self.acknowledgement_id = AcknowledgementAcknowledgementId(self.acknowledgement_id)

        if self.individual_full_name is not None and not isinstance(self.individual_full_name, str):
            self.individual_full_name = str(self.individual_full_name)

        if self.institution_name is not None and not isinstance(self.institution_name, str):
            self.institution_name = str(self.institution_name)

        if self.orcid_id is not None and not isinstance(self.orcid_id, str):
            self.orcid_id = str(self.orcid_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RearrangedSequence(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["RearrangedSequence"]
    class_class_curie: ClassVar[str] = "ak_schema:RearrangedSequence"
    class_name: ClassVar[str] = "RearrangedSequence"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.RearrangedSequence

    sequence_id: Union[str, RearrangedSequenceSequenceId] = None
    sequence: Optional[str] = None
    derivation: Optional[Union[str, "DerivationEnum"]] = None
    observation_type: Optional[Union[str, "ObservationTypeEnum"]] = None
    curation: Optional[str] = None
    repository_name: Optional[str] = None
    repository_ref: Optional[str] = None
    deposited_version: Optional[str] = None
    sequence_start: Optional[int] = None
    sequence_end: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequence_id):
            self.MissingRequiredField("sequence_id")
        if not isinstance(self.sequence_id, RearrangedSequenceSequenceId):
            self.sequence_id = RearrangedSequenceSequenceId(self.sequence_id)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.derivation is not None and not isinstance(self.derivation, DerivationEnum):
            self.derivation = DerivationEnum(self.derivation)

        if self.observation_type is not None and not isinstance(self.observation_type, ObservationTypeEnum):
            self.observation_type = ObservationTypeEnum(self.observation_type)

        if self.curation is not None and not isinstance(self.curation, str):
            self.curation = str(self.curation)

        if self.repository_name is not None and not isinstance(self.repository_name, str):
            self.repository_name = str(self.repository_name)

        if self.repository_ref is not None and not isinstance(self.repository_ref, str):
            self.repository_ref = str(self.repository_ref)

        if self.deposited_version is not None and not isinstance(self.deposited_version, str):
            self.deposited_version = str(self.deposited_version)

        if self.sequence_start is not None and not isinstance(self.sequence_start, int):
            self.sequence_start = int(self.sequence_start)

        if self.sequence_end is not None and not isinstance(self.sequence_end, int):
            self.sequence_end = int(self.sequence_end)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnrearrangedSequence(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["UnrearrangedSequence"]
    class_class_curie: ClassVar[str] = "ak_schema:UnrearrangedSequence"
    class_name: ClassVar[str] = "UnrearrangedSequence"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.UnrearrangedSequence

    sequence_id: Union[str, UnrearrangedSequenceSequenceId] = None
    sequence: Optional[str] = None
    curation: Optional[str] = None
    repository_name: Optional[str] = None
    repository_ref: Optional[str] = None
    patch_no: Optional[str] = None
    gff_seqid: Optional[str] = None
    gff_start: Optional[int] = None
    gff_end: Optional[int] = None
    strand: Optional[Union[str, "StrandEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequence_id):
            self.MissingRequiredField("sequence_id")
        if not isinstance(self.sequence_id, UnrearrangedSequenceSequenceId):
            self.sequence_id = UnrearrangedSequenceSequenceId(self.sequence_id)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.curation is not None and not isinstance(self.curation, str):
            self.curation = str(self.curation)

        if self.repository_name is not None and not isinstance(self.repository_name, str):
            self.repository_name = str(self.repository_name)

        if self.repository_ref is not None and not isinstance(self.repository_ref, str):
            self.repository_ref = str(self.repository_ref)

        if self.patch_no is not None and not isinstance(self.patch_no, str):
            self.patch_no = str(self.patch_no)

        if self.gff_seqid is not None and not isinstance(self.gff_seqid, str):
            self.gff_seqid = str(self.gff_seqid)

        if self.gff_start is not None and not isinstance(self.gff_start, int):
            self.gff_start = int(self.gff_start)

        if self.gff_end is not None and not isinstance(self.gff_end, int):
            self.gff_end = int(self.gff_end)

        if self.strand is not None and not isinstance(self.strand, StrandEnum):
            self.strand = StrandEnum(self.strand)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceDelineationV(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SequenceDelineationV"]
    class_class_curie: ClassVar[str] = "ak_schema:SequenceDelineationV"
    class_name: ClassVar[str] = "SequenceDelineationV"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SequenceDelineationV

    sequence_delineation_id: Union[str, SequenceDelineationVSequenceDelineationId] = None
    delineation_scheme: Optional[str] = None
    unaligned_sequence: Optional[str] = None
    aligned_sequence: Optional[str] = None
    fwr1_start: Optional[int] = None
    fwr1_end: Optional[int] = None
    cdr1_start: Optional[int] = None
    cdr1_end: Optional[int] = None
    fwr2_start: Optional[int] = None
    fwr2_end: Optional[int] = None
    cdr2_start: Optional[int] = None
    cdr2_end: Optional[int] = None
    fwr3_start: Optional[int] = None
    fwr3_end: Optional[int] = None
    cdr3_start: Optional[int] = None
    alignment_labels: Optional[Union[str, List[str]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequence_delineation_id):
            self.MissingRequiredField("sequence_delineation_id")
        if not isinstance(self.sequence_delineation_id, SequenceDelineationVSequenceDelineationId):
            self.sequence_delineation_id = SequenceDelineationVSequenceDelineationId(self.sequence_delineation_id)

        if self.delineation_scheme is not None and not isinstance(self.delineation_scheme, str):
            self.delineation_scheme = str(self.delineation_scheme)

        if self.unaligned_sequence is not None and not isinstance(self.unaligned_sequence, str):
            self.unaligned_sequence = str(self.unaligned_sequence)

        if self.aligned_sequence is not None and not isinstance(self.aligned_sequence, str):
            self.aligned_sequence = str(self.aligned_sequence)

        if self.fwr1_start is not None and not isinstance(self.fwr1_start, int):
            self.fwr1_start = int(self.fwr1_start)

        if self.fwr1_end is not None and not isinstance(self.fwr1_end, int):
            self.fwr1_end = int(self.fwr1_end)

        if self.cdr1_start is not None and not isinstance(self.cdr1_start, int):
            self.cdr1_start = int(self.cdr1_start)

        if self.cdr1_end is not None and not isinstance(self.cdr1_end, int):
            self.cdr1_end = int(self.cdr1_end)

        if self.fwr2_start is not None and not isinstance(self.fwr2_start, int):
            self.fwr2_start = int(self.fwr2_start)

        if self.fwr2_end is not None and not isinstance(self.fwr2_end, int):
            self.fwr2_end = int(self.fwr2_end)

        if self.cdr2_start is not None and not isinstance(self.cdr2_start, int):
            self.cdr2_start = int(self.cdr2_start)

        if self.cdr2_end is not None and not isinstance(self.cdr2_end, int):
            self.cdr2_end = int(self.cdr2_end)

        if self.fwr3_start is not None and not isinstance(self.fwr3_start, int):
            self.fwr3_start = int(self.fwr3_start)

        if self.fwr3_end is not None and not isinstance(self.fwr3_end, int):
            self.fwr3_end = int(self.fwr3_end)

        if self.cdr3_start is not None and not isinstance(self.cdr3_start, int):
            self.cdr3_start = int(self.cdr3_start)

        if not isinstance(self.alignment_labels, list):
            self.alignment_labels = [self.alignment_labels] if self.alignment_labels is not None else []
        self.alignment_labels = [v if isinstance(v, str) else str(v) for v in self.alignment_labels]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlleleDescription(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["AlleleDescription"]
    class_class_curie: ClassVar[str] = "ak_schema:AlleleDescription"
    class_name: ClassVar[str] = "AlleleDescription"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.AlleleDescription

    allele_description_id: Union[str, AlleleDescriptionAlleleDescriptionId] = None
    allele_description_ref: Optional[str] = None
    maintainer: Optional[str] = None
    acknowledgements: Optional[Union[Dict[Union[str, AcknowledgementAcknowledgementId], Union[dict, Acknowledgement]], List[Union[dict, Acknowledgement]]]] = empty_dict()
    lab_address: Optional[str] = None
    release_version: Optional[int] = None
    release_date: Optional[Union[str, XSDDateTime]] = None
    release_description: Optional[str] = None
    label: Optional[str] = None
    sequence: Optional[str] = None
    coding_sequence: Optional[str] = None
    aliases: Optional[Union[str, List[str]]] = empty_list()
    locus: Optional[Union[str, "LocusEnum"]] = None
    chromosome: Optional[int] = None
    sequence_type: Optional[Union[str, "SequenceTypeEnum"]] = None
    functional: Optional[Union[bool, Bool]] = None
    inference_type: Optional[Union[str, "InferenceTypeEnum"]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    species_subgroup: Optional[str] = None
    species_subgroup_type: Optional[Union[str, "SpeciesSubgroupTypeEnum"]] = None
    status: Optional[Union[str, "StatusEnum"]] = None
    subgroup_designation: Optional[str] = None
    gene_designation: Optional[str] = None
    allele_designation: Optional[str] = None
    allele_similarity_cluster_designation: Optional[str] = None
    allele_similarity_cluster_member_id: Optional[str] = None
    j_codon_frame: Optional[Union[str, "JCodonFrameEnum"]] = None
    gene_start: Optional[int] = None
    gene_end: Optional[int] = None
    utr_5_prime_start: Optional[int] = None
    utr_5_prime_end: Optional[int] = None
    leader_1_start: Optional[int] = None
    leader_1_end: Optional[int] = None
    leader_2_start: Optional[int] = None
    leader_2_end: Optional[int] = None
    v_rs_start: Optional[int] = None
    v_rs_end: Optional[int] = None
    d_rs_3_prime_start: Optional[int] = None
    d_rs_3_prime_end: Optional[int] = None
    d_rs_5_prime_start: Optional[int] = None
    d_rs_5_prime_end: Optional[int] = None
    j_cdr3_end: Optional[int] = None
    j_rs_start: Optional[int] = None
    j_rs_end: Optional[int] = None
    j_donor_splice: Optional[int] = None
    v_gene_delineations: Optional[Union[Dict[Union[str, SequenceDelineationVSequenceDelineationId], Union[dict, SequenceDelineationV]], List[Union[dict, SequenceDelineationV]]]] = empty_dict()
    unrearranged_support: Optional[Union[Dict[Union[str, UnrearrangedSequenceSequenceId], Union[dict, UnrearrangedSequence]], List[Union[dict, UnrearrangedSequence]]]] = empty_dict()
    rearranged_support: Optional[Union[Dict[Union[str, RearrangedSequenceSequenceId], Union[dict, RearrangedSequence]], List[Union[dict, RearrangedSequence]]]] = empty_dict()
    paralogs: Optional[Union[str, List[str]]] = empty_list()
    curation: Optional[str] = None
    curational_tags: Optional[Union[Union[str, "CurationalTagsEnum"], List[Union[str, "CurationalTagsEnum"]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.allele_description_id):
            self.MissingRequiredField("allele_description_id")
        if not isinstance(self.allele_description_id, AlleleDescriptionAlleleDescriptionId):
            self.allele_description_id = AlleleDescriptionAlleleDescriptionId(self.allele_description_id)

        if self.allele_description_ref is not None and not isinstance(self.allele_description_ref, str):
            self.allele_description_ref = str(self.allele_description_ref)

        if self.maintainer is not None and not isinstance(self.maintainer, str):
            self.maintainer = str(self.maintainer)

        self._normalize_inlined_as_list(slot_name="acknowledgements", slot_type=Acknowledgement, key_name="acknowledgement_id", keyed=True)

        if self.lab_address is not None and not isinstance(self.lab_address, str):
            self.lab_address = str(self.lab_address)

        if self.release_version is not None and not isinstance(self.release_version, int):
            self.release_version = int(self.release_version)

        if self.release_date is not None and not isinstance(self.release_date, XSDDateTime):
            self.release_date = XSDDateTime(self.release_date)

        if self.release_description is not None and not isinstance(self.release_description, str):
            self.release_description = str(self.release_description)

        if self.label is not None and not isinstance(self.label, str):
            self.label = str(self.label)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.coding_sequence is not None and not isinstance(self.coding_sequence, str):
            self.coding_sequence = str(self.coding_sequence)

        if not isinstance(self.aliases, list):
            self.aliases = [self.aliases] if self.aliases is not None else []
        self.aliases = [v if isinstance(v, str) else str(v) for v in self.aliases]

        if self.locus is not None and not isinstance(self.locus, LocusEnum):
            self.locus = LocusEnum(self.locus)

        if self.chromosome is not None and not isinstance(self.chromosome, int):
            self.chromosome = int(self.chromosome)

        if self.sequence_type is not None and not isinstance(self.sequence_type, SequenceTypeEnum):
            self.sequence_type = SequenceTypeEnum(self.sequence_type)

        if self.functional is not None and not isinstance(self.functional, Bool):
            self.functional = Bool(self.functional)

        if self.inference_type is not None and not isinstance(self.inference_type, InferenceTypeEnum):
            self.inference_type = InferenceTypeEnum(self.inference_type)

        if self.species_subgroup is not None and not isinstance(self.species_subgroup, str):
            self.species_subgroup = str(self.species_subgroup)

        if self.species_subgroup_type is not None and not isinstance(self.species_subgroup_type, SpeciesSubgroupTypeEnum):
            self.species_subgroup_type = SpeciesSubgroupTypeEnum(self.species_subgroup_type)

        if self.status is not None and not isinstance(self.status, StatusEnum):
            self.status = StatusEnum(self.status)

        if self.subgroup_designation is not None and not isinstance(self.subgroup_designation, str):
            self.subgroup_designation = str(self.subgroup_designation)

        if self.gene_designation is not None and not isinstance(self.gene_designation, str):
            self.gene_designation = str(self.gene_designation)

        if self.allele_designation is not None and not isinstance(self.allele_designation, str):
            self.allele_designation = str(self.allele_designation)

        if self.allele_similarity_cluster_designation is not None and not isinstance(self.allele_similarity_cluster_designation, str):
            self.allele_similarity_cluster_designation = str(self.allele_similarity_cluster_designation)

        if self.allele_similarity_cluster_member_id is not None and not isinstance(self.allele_similarity_cluster_member_id, str):
            self.allele_similarity_cluster_member_id = str(self.allele_similarity_cluster_member_id)

        if self.j_codon_frame is not None and not isinstance(self.j_codon_frame, JCodonFrameEnum):
            self.j_codon_frame = JCodonFrameEnum(self.j_codon_frame)

        if self.gene_start is not None and not isinstance(self.gene_start, int):
            self.gene_start = int(self.gene_start)

        if self.gene_end is not None and not isinstance(self.gene_end, int):
            self.gene_end = int(self.gene_end)

        if self.utr_5_prime_start is not None and not isinstance(self.utr_5_prime_start, int):
            self.utr_5_prime_start = int(self.utr_5_prime_start)

        if self.utr_5_prime_end is not None and not isinstance(self.utr_5_prime_end, int):
            self.utr_5_prime_end = int(self.utr_5_prime_end)

        if self.leader_1_start is not None and not isinstance(self.leader_1_start, int):
            self.leader_1_start = int(self.leader_1_start)

        if self.leader_1_end is not None and not isinstance(self.leader_1_end, int):
            self.leader_1_end = int(self.leader_1_end)

        if self.leader_2_start is not None and not isinstance(self.leader_2_start, int):
            self.leader_2_start = int(self.leader_2_start)

        if self.leader_2_end is not None and not isinstance(self.leader_2_end, int):
            self.leader_2_end = int(self.leader_2_end)

        if self.v_rs_start is not None and not isinstance(self.v_rs_start, int):
            self.v_rs_start = int(self.v_rs_start)

        if self.v_rs_end is not None and not isinstance(self.v_rs_end, int):
            self.v_rs_end = int(self.v_rs_end)

        if self.d_rs_3_prime_start is not None and not isinstance(self.d_rs_3_prime_start, int):
            self.d_rs_3_prime_start = int(self.d_rs_3_prime_start)

        if self.d_rs_3_prime_end is not None and not isinstance(self.d_rs_3_prime_end, int):
            self.d_rs_3_prime_end = int(self.d_rs_3_prime_end)

        if self.d_rs_5_prime_start is not None and not isinstance(self.d_rs_5_prime_start, int):
            self.d_rs_5_prime_start = int(self.d_rs_5_prime_start)

        if self.d_rs_5_prime_end is not None and not isinstance(self.d_rs_5_prime_end, int):
            self.d_rs_5_prime_end = int(self.d_rs_5_prime_end)

        if self.j_cdr3_end is not None and not isinstance(self.j_cdr3_end, int):
            self.j_cdr3_end = int(self.j_cdr3_end)

        if self.j_rs_start is not None and not isinstance(self.j_rs_start, int):
            self.j_rs_start = int(self.j_rs_start)

        if self.j_rs_end is not None and not isinstance(self.j_rs_end, int):
            self.j_rs_end = int(self.j_rs_end)

        if self.j_donor_splice is not None and not isinstance(self.j_donor_splice, int):
            self.j_donor_splice = int(self.j_donor_splice)

        self._normalize_inlined_as_list(slot_name="v_gene_delineations", slot_type=SequenceDelineationV, key_name="sequence_delineation_id", keyed=True)

        self._normalize_inlined_as_list(slot_name="unrearranged_support", slot_type=UnrearrangedSequence, key_name="sequence_id", keyed=True)

        self._normalize_inlined_as_list(slot_name="rearranged_support", slot_type=RearrangedSequence, key_name="sequence_id", keyed=True)

        if not isinstance(self.paralogs, list):
            self.paralogs = [self.paralogs] if self.paralogs is not None else []
        self.paralogs = [v if isinstance(v, str) else str(v) for v in self.paralogs]

        if self.curation is not None and not isinstance(self.curation, str):
            self.curation = str(self.curation)

        if not isinstance(self.curational_tags, list):
            self.curational_tags = [self.curational_tags] if self.curational_tags is not None else []
        self.curational_tags = [v if isinstance(v, CurationalTagsEnum) else CurationalTagsEnum(v) for v in self.curational_tags]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GermlineSet(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["GermlineSet"]
    class_class_curie: ClassVar[str] = "ak_schema:GermlineSet"
    class_name: ClassVar[str] = "GermlineSet"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GermlineSet

    germline_set_id: Union[str, GermlineSetGermlineSetId] = None
    author: Optional[str] = None
    lab_name: Optional[str] = None
    lab_address: Optional[str] = None
    acknowledgements: Optional[Union[Dict[Union[str, AcknowledgementAcknowledgementId], Union[dict, Acknowledgement]], List[Union[dict, Acknowledgement]]]] = empty_dict()
    release_version: Optional[int] = None
    release_description: Optional[str] = None
    release_date: Optional[Union[str, XSDDateTime]] = None
    germline_set_name: Optional[str] = None
    germline_set_ref: Optional[str] = None
    pub_ids: Optional[str] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    species_subgroup: Optional[str] = None
    species_subgroup_type: Optional[Union[str, "SpeciesSubgroupTypeEnum"]] = None
    locus: Optional[Union[str, "LocusEnum"]] = None
    allele_descriptions: Optional[Union[Dict[Union[str, AlleleDescriptionAlleleDescriptionId], Union[dict, AlleleDescription]], List[Union[dict, AlleleDescription]]]] = empty_dict()
    curation: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.germline_set_id):
            self.MissingRequiredField("germline_set_id")
        if not isinstance(self.germline_set_id, GermlineSetGermlineSetId):
            self.germline_set_id = GermlineSetGermlineSetId(self.germline_set_id)

        if self.author is not None and not isinstance(self.author, str):
            self.author = str(self.author)

        if self.lab_name is not None and not isinstance(self.lab_name, str):
            self.lab_name = str(self.lab_name)

        if self.lab_address is not None and not isinstance(self.lab_address, str):
            self.lab_address = str(self.lab_address)

        self._normalize_inlined_as_list(slot_name="acknowledgements", slot_type=Acknowledgement, key_name="acknowledgement_id", keyed=True)

        if self.release_version is not None and not isinstance(self.release_version, int):
            self.release_version = int(self.release_version)

        if self.release_description is not None and not isinstance(self.release_description, str):
            self.release_description = str(self.release_description)

        if self.release_date is not None and not isinstance(self.release_date, XSDDateTime):
            self.release_date = XSDDateTime(self.release_date)

        if self.germline_set_name is not None and not isinstance(self.germline_set_name, str):
            self.germline_set_name = str(self.germline_set_name)

        if self.germline_set_ref is not None and not isinstance(self.germline_set_ref, str):
            self.germline_set_ref = str(self.germline_set_ref)

        if self.pub_ids is not None and not isinstance(self.pub_ids, str):
            self.pub_ids = str(self.pub_ids)

        if self.species_subgroup is not None and not isinstance(self.species_subgroup, str):
            self.species_subgroup = str(self.species_subgroup)

        if self.species_subgroup_type is not None and not isinstance(self.species_subgroup_type, SpeciesSubgroupTypeEnum):
            self.species_subgroup_type = SpeciesSubgroupTypeEnum(self.species_subgroup_type)

        if self.locus is not None and not isinstance(self.locus, LocusEnum):
            self.locus = LocusEnum(self.locus)

        self._normalize_inlined_as_list(slot_name="allele_descriptions", slot_type=AlleleDescription, key_name="allele_description_id", keyed=True)

        if self.curation is not None and not isinstance(self.curation, str):
            self.curation = str(self.curation)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GenotypeSet(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["GenotypeSet"]
    class_class_curie: ClassVar[str] = "ak_schema:GenotypeSet"
    class_name: ClassVar[str] = "GenotypeSet"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.GenotypeSet

    receptor_genotype_set_id: Union[str, GenotypeSetReceptorGenotypeSetId] = None
    genotype_class_list: Optional[Union[Dict[Union[str, GenotypeReceptorGenotypeId], Union[dict, "Genotype"]], List[Union[dict, "Genotype"]]]] = empty_dict()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.receptor_genotype_set_id):
            self.MissingRequiredField("receptor_genotype_set_id")
        if not isinstance(self.receptor_genotype_set_id, GenotypeSetReceptorGenotypeSetId):
            self.receptor_genotype_set_id = GenotypeSetReceptorGenotypeSetId(self.receptor_genotype_set_id)

        self._normalize_inlined_as_list(slot_name="genotype_class_list", slot_type=Genotype, key_name="receptor_genotype_id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Genotype(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Genotype"]
    class_class_curie: ClassVar[str] = "ak_schema:Genotype"
    class_name: ClassVar[str] = "Genotype"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Genotype

    receptor_genotype_id: Union[str, GenotypeReceptorGenotypeId] = None
    locus: Optional[Union[str, "LocusEnum"]] = None
    documented_alleles: Optional[Union[Union[dict, "DocumentedAllele"], List[Union[dict, "DocumentedAllele"]]]] = empty_list()
    undocumented_alleles: Optional[Union[Union[dict, "UndocumentedAllele"], List[Union[dict, "UndocumentedAllele"]]]] = empty_list()
    deleted_genes: Optional[Union[Union[dict, "DeletedGene"], List[Union[dict, "DeletedGene"]]]] = empty_list()
    inference_process: Optional[Union[str, "InferenceProcessEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.receptor_genotype_id):
            self.MissingRequiredField("receptor_genotype_id")
        if not isinstance(self.receptor_genotype_id, GenotypeReceptorGenotypeId):
            self.receptor_genotype_id = GenotypeReceptorGenotypeId(self.receptor_genotype_id)

        if self.locus is not None and not isinstance(self.locus, LocusEnum):
            self.locus = LocusEnum(self.locus)

        if not isinstance(self.documented_alleles, list):
            self.documented_alleles = [self.documented_alleles] if self.documented_alleles is not None else []
        self.documented_alleles = [v if isinstance(v, DocumentedAllele) else DocumentedAllele(**as_dict(v)) for v in self.documented_alleles]

        if not isinstance(self.undocumented_alleles, list):
            self.undocumented_alleles = [self.undocumented_alleles] if self.undocumented_alleles is not None else []
        self.undocumented_alleles = [v if isinstance(v, UndocumentedAllele) else UndocumentedAllele(**as_dict(v)) for v in self.undocumented_alleles]

        if not isinstance(self.deleted_genes, list):
            self.deleted_genes = [self.deleted_genes] if self.deleted_genes is not None else []
        self.deleted_genes = [v if isinstance(v, DeletedGene) else DeletedGene(**as_dict(v)) for v in self.deleted_genes]

        if self.inference_process is not None and not isinstance(self.inference_process, InferenceProcessEnum):
            self.inference_process = InferenceProcessEnum(self.inference_process)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DocumentedAllele(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DocumentedAllele"]
    class_class_curie: ClassVar[str] = "ak_schema:DocumentedAllele"
    class_name: ClassVar[str] = "DocumentedAllele"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DocumentedAllele

    label: Optional[str] = None
    germline_set_ref: Optional[str] = None
    phasing: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.label is not None and not isinstance(self.label, str):
            self.label = str(self.label)

        if self.germline_set_ref is not None and not isinstance(self.germline_set_ref, str):
            self.germline_set_ref = str(self.germline_set_ref)

        if self.phasing is not None and not isinstance(self.phasing, int):
            self.phasing = int(self.phasing)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UndocumentedAllele(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["UndocumentedAllele"]
    class_class_curie: ClassVar[str] = "ak_schema:UndocumentedAllele"
    class_name: ClassVar[str] = "UndocumentedAllele"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.UndocumentedAllele

    allele_name: Optional[str] = None
    sequence: Optional[str] = None
    phasing: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.allele_name is not None and not isinstance(self.allele_name, str):
            self.allele_name = str(self.allele_name)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.phasing is not None and not isinstance(self.phasing, int):
            self.phasing = int(self.phasing)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DeletedGene(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DeletedGene"]
    class_class_curie: ClassVar[str] = "ak_schema:DeletedGene"
    class_name: ClassVar[str] = "DeletedGene"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DeletedGene

    label: Optional[str] = None
    germline_set_ref: Optional[str] = None
    phasing: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.label is not None and not isinstance(self.label, str):
            self.label = str(self.label)

        if self.germline_set_ref is not None and not isinstance(self.germline_set_ref, str):
            self.germline_set_ref = str(self.germline_set_ref)

        if self.phasing is not None and not isinstance(self.phasing, int):
            self.phasing = int(self.phasing)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MHCGenotypeSet(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["MHCGenotypeSet"]
    class_class_curie: ClassVar[str] = "ak_schema:MHCGenotypeSet"
    class_name: ClassVar[str] = "MHCGenotypeSet"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MHCGenotypeSet

    mhc_genotype_set_id: Union[str, MHCGenotypeSetMhcGenotypeSetId] = None
    mhc_genotype_list: Optional[Union[Dict[Union[str, MHCGenotypeMhcGenotypeId], Union[dict, "MHCGenotype"]], List[Union[dict, "MHCGenotype"]]]] = empty_dict()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.mhc_genotype_set_id):
            self.MissingRequiredField("mhc_genotype_set_id")
        if not isinstance(self.mhc_genotype_set_id, MHCGenotypeSetMhcGenotypeSetId):
            self.mhc_genotype_set_id = MHCGenotypeSetMhcGenotypeSetId(self.mhc_genotype_set_id)

        self._normalize_inlined_as_list(slot_name="mhc_genotype_list", slot_type=MHCGenotype, key_name="mhc_genotype_id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MHCGenotype(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["MHCGenotype"]
    class_class_curie: ClassVar[str] = "ak_schema:MHCGenotype"
    class_name: ClassVar[str] = "MHCGenotype"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MHCGenotype

    mhc_genotype_id: Union[str, MHCGenotypeMhcGenotypeId] = None
    mhc_class: Optional[Union[str, "MhcClassEnum"]] = None
    mhc_alleles: Optional[Union[Dict[Union[str, MHCAlleleAlleleDesignation], Union[dict, "MHCAllele"]], List[Union[dict, "MHCAllele"]]]] = empty_dict()
    mhc_genotyping_method: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.mhc_genotype_id):
            self.MissingRequiredField("mhc_genotype_id")
        if not isinstance(self.mhc_genotype_id, MHCGenotypeMhcGenotypeId):
            self.mhc_genotype_id = MHCGenotypeMhcGenotypeId(self.mhc_genotype_id)

        if self.mhc_class is not None and not isinstance(self.mhc_class, MhcClassEnum):
            self.mhc_class = MhcClassEnum(self.mhc_class)

        self._normalize_inlined_as_list(slot_name="mhc_alleles", slot_type=MHCAllele, key_name="allele_designation", keyed=True)

        if self.mhc_genotyping_method is not None and not isinstance(self.mhc_genotyping_method, str):
            self.mhc_genotyping_method = str(self.mhc_genotyping_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MHCAllele(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["MHCAllele"]
    class_class_curie: ClassVar[str] = "ak_schema:MHCAllele"
    class_name: ClassVar[str] = "MHCAllele"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.MHCAllele

    allele_designation: Union[str, MHCAlleleAlleleDesignation] = None
    gene: Optional[Union[str, "GeneOntology"]] = None
    reference_set_ref: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.allele_designation):
            self.MissingRequiredField("allele_designation")
        if not isinstance(self.allele_designation, MHCAlleleAlleleDesignation):
            self.allele_designation = MHCAlleleAlleleDesignation(self.allele_designation)

        if self.reference_set_ref is not None and not isinstance(self.reference_set_ref, str):
            self.reference_set_ref = str(self.reference_set_ref)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SubjectGenotype(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SubjectGenotype"]
    class_class_curie: ClassVar[str] = "ak_schema:SubjectGenotype"
    class_name: ClassVar[str] = "SubjectGenotype"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SubjectGenotype

    receptor_genotype_set: Optional[Union[dict, GenotypeSet]] = None
    mhc_genotype_set: Optional[Union[dict, MHCGenotypeSet]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.receptor_genotype_set is not None and not isinstance(self.receptor_genotype_set, GenotypeSet):
            self.receptor_genotype_set = GenotypeSet(**as_dict(self.receptor_genotype_set))

        if self.mhc_genotype_set is not None and not isinstance(self.mhc_genotype_set, MHCGenotypeSet):
            self.mhc_genotype_set = MHCGenotypeSet(**as_dict(self.mhc_genotype_set))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Study(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Study"]
    class_class_curie: ClassVar[str] = "ak_schema:Study"
    class_name: ClassVar[str] = "Study"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Study

    study_id: Union[str, StudyStudyId] = None
    study_title: Optional[str] = None
    study_type: Optional[Union[str, "StudyTypeOntology"]] = None
    study_description: Optional[str] = None
    inclusion_exclusion_criteria: Optional[str] = None
    grants: Optional[str] = None
    study_contact: Optional[str] = None
    collected_by: Optional[str] = None
    lab_name: Optional[str] = None
    lab_address: Optional[str] = None
    submitted_by: Optional[str] = None
    pub_ids: Optional[str] = None
    keywords_study: Optional[Union[Union[str, "KeywordsStudyEnum"], List[Union[str, "KeywordsStudyEnum"]]]] = empty_list()
    adc_publish_date: Optional[Union[str, XSDDateTime]] = None
    adc_update_date: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyStudyId):
            self.study_id = StudyStudyId(self.study_id)

        if self.study_title is not None and not isinstance(self.study_title, str):
            self.study_title = str(self.study_title)

        if self.study_description is not None and not isinstance(self.study_description, str):
            self.study_description = str(self.study_description)

        if self.inclusion_exclusion_criteria is not None and not isinstance(self.inclusion_exclusion_criteria, str):
            self.inclusion_exclusion_criteria = str(self.inclusion_exclusion_criteria)

        if self.grants is not None and not isinstance(self.grants, str):
            self.grants = str(self.grants)

        if self.study_contact is not None and not isinstance(self.study_contact, str):
            self.study_contact = str(self.study_contact)

        if self.collected_by is not None and not isinstance(self.collected_by, str):
            self.collected_by = str(self.collected_by)

        if self.lab_name is not None and not isinstance(self.lab_name, str):
            self.lab_name = str(self.lab_name)

        if self.lab_address is not None and not isinstance(self.lab_address, str):
            self.lab_address = str(self.lab_address)

        if self.submitted_by is not None and not isinstance(self.submitted_by, str):
            self.submitted_by = str(self.submitted_by)

        if self.pub_ids is not None and not isinstance(self.pub_ids, str):
            self.pub_ids = str(self.pub_ids)

        if not isinstance(self.keywords_study, list):
            self.keywords_study = [self.keywords_study] if self.keywords_study is not None else []
        self.keywords_study = [v if isinstance(v, KeywordsStudyEnum) else KeywordsStudyEnum(v) for v in self.keywords_study]

        if self.adc_publish_date is not None and not isinstance(self.adc_publish_date, XSDDateTime):
            self.adc_publish_date = XSDDateTime(self.adc_publish_date)

        if self.adc_update_date is not None and not isinstance(self.adc_update_date, XSDDateTime):
            self.adc_update_date = XSDDateTime(self.adc_update_date)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Subject(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Subject"]
    class_class_curie: ClassVar[str] = "ak_schema:Subject"
    class_name: ClassVar[str] = "Subject"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Subject

    subject_id: Optional[str] = None
    synthetic: Optional[Union[bool, Bool]] = None
    species: Optional[Union[str, "SpeciesOntology"]] = None
    sex: Optional[Union[str, "SexEnum"]] = None
    age_min: Optional[float] = None
    age_max: Optional[float] = None
    age_unit: Optional[Union[str, "AgeUnitOntology"]] = None
    age_event: Optional[str] = None
    ancestry_population: Optional[str] = None
    ethnicity: Optional[str] = None
    race: Optional[str] = None
    strain_name: Optional[str] = None
    linked_subjects: Optional[str] = None
    link_type: Optional[str] = None
    diagnosis: Optional[Union[Union[dict, "Diagnosis"], List[Union[dict, "Diagnosis"]]]] = empty_list()
    genotype: Optional[Union[dict, SubjectGenotype]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.subject_id is not None and not isinstance(self.subject_id, str):
            self.subject_id = str(self.subject_id)

        if self.synthetic is not None and not isinstance(self.synthetic, Bool):
            self.synthetic = Bool(self.synthetic)

        if self.sex is not None and not isinstance(self.sex, SexEnum):
            self.sex = SexEnum(self.sex)

        if self.age_min is not None and not isinstance(self.age_min, float):
            self.age_min = float(self.age_min)

        if self.age_max is not None and not isinstance(self.age_max, float):
            self.age_max = float(self.age_max)

        if self.age_event is not None and not isinstance(self.age_event, str):
            self.age_event = str(self.age_event)

        if self.ancestry_population is not None and not isinstance(self.ancestry_population, str):
            self.ancestry_population = str(self.ancestry_population)

        if self.ethnicity is not None and not isinstance(self.ethnicity, str):
            self.ethnicity = str(self.ethnicity)

        if self.race is not None and not isinstance(self.race, str):
            self.race = str(self.race)

        if self.strain_name is not None and not isinstance(self.strain_name, str):
            self.strain_name = str(self.strain_name)

        if self.linked_subjects is not None and not isinstance(self.linked_subjects, str):
            self.linked_subjects = str(self.linked_subjects)

        if self.link_type is not None and not isinstance(self.link_type, str):
            self.link_type = str(self.link_type)

        if not isinstance(self.diagnosis, list):
            self.diagnosis = [self.diagnosis] if self.diagnosis is not None else []
        self.diagnosis = [v if isinstance(v, Diagnosis) else Diagnosis(**as_dict(v)) for v in self.diagnosis]

        if self.genotype is not None and not isinstance(self.genotype, SubjectGenotype):
            self.genotype = SubjectGenotype(**as_dict(self.genotype))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Diagnosis(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Diagnosis"]
    class_class_curie: ClassVar[str] = "ak_schema:Diagnosis"
    class_name: ClassVar[str] = "Diagnosis"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Diagnosis

    study_group_description: Optional[str] = None
    disease_diagnosis: Optional[Union[str, "DiseaseDiagnosisOntology"]] = None
    disease_length: Optional[str] = None
    disease_stage: Optional[str] = None
    prior_therapies: Optional[str] = None
    immunogen: Optional[str] = None
    intervention: Optional[str] = None
    medical_history: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.study_group_description is not None and not isinstance(self.study_group_description, str):
            self.study_group_description = str(self.study_group_description)

        if self.disease_length is not None and not isinstance(self.disease_length, str):
            self.disease_length = str(self.disease_length)

        if self.disease_stage is not None and not isinstance(self.disease_stage, str):
            self.disease_stage = str(self.disease_stage)

        if self.prior_therapies is not None and not isinstance(self.prior_therapies, str):
            self.prior_therapies = str(self.prior_therapies)

        if self.immunogen is not None and not isinstance(self.immunogen, str):
            self.immunogen = str(self.immunogen)

        if self.intervention is not None and not isinstance(self.intervention, str):
            self.intervention = str(self.intervention)

        if self.medical_history is not None and not isinstance(self.medical_history, str):
            self.medical_history = str(self.medical_history)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Sample(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Sample"]
    class_class_curie: ClassVar[str] = "ak_schema:Sample"
    class_name: ClassVar[str] = "Sample"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Sample

    sample_id: Optional[str] = None
    sample_type: Optional[str] = None
    tissue: Optional[Union[str, "TissueOntology"]] = None
    anatomic_site: Optional[str] = None
    disease_state_sample: Optional[str] = None
    collection_time_point_relative: Optional[float] = None
    collection_time_point_relative_unit: Optional[Union[str, "CollectionTimePointRelativeUnitOntology"]] = None
    collection_time_point_reference: Optional[str] = None
    biomaterial_provider: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.sample_id is not None and not isinstance(self.sample_id, str):
            self.sample_id = str(self.sample_id)

        if self.sample_type is not None and not isinstance(self.sample_type, str):
            self.sample_type = str(self.sample_type)

        if self.anatomic_site is not None and not isinstance(self.anatomic_site, str):
            self.anatomic_site = str(self.anatomic_site)

        if self.disease_state_sample is not None and not isinstance(self.disease_state_sample, str):
            self.disease_state_sample = str(self.disease_state_sample)

        if self.collection_time_point_relative is not None and not isinstance(self.collection_time_point_relative, float):
            self.collection_time_point_relative = float(self.collection_time_point_relative)

        if self.collection_time_point_reference is not None and not isinstance(self.collection_time_point_reference, str):
            self.collection_time_point_reference = str(self.collection_time_point_reference)

        if self.biomaterial_provider is not None and not isinstance(self.biomaterial_provider, str):
            self.biomaterial_provider = str(self.biomaterial_provider)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellProcessing(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CellProcessing"]
    class_class_curie: ClassVar[str] = "ak_schema:CellProcessing"
    class_name: ClassVar[str] = "CellProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CellProcessing

    tissue_processing: Optional[str] = None
    cell_subset: Optional[Union[str, "CellSubsetOntology"]] = None
    cell_phenotype: Optional[str] = None
    cell_species: Optional[Union[str, "CellSpeciesOntology"]] = None
    single_cell: Optional[Union[bool, Bool]] = None
    cell_number: Optional[int] = None
    cells_per_reaction: Optional[int] = None
    cell_storage: Optional[Union[bool, Bool]] = None
    cell_quality: Optional[str] = None
    cell_isolation: Optional[str] = None
    cell_processing_protocol: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.tissue_processing is not None and not isinstance(self.tissue_processing, str):
            self.tissue_processing = str(self.tissue_processing)

        if self.cell_phenotype is not None and not isinstance(self.cell_phenotype, str):
            self.cell_phenotype = str(self.cell_phenotype)

        if self.single_cell is not None and not isinstance(self.single_cell, Bool):
            self.single_cell = Bool(self.single_cell)

        if self.cell_number is not None and not isinstance(self.cell_number, int):
            self.cell_number = int(self.cell_number)

        if self.cells_per_reaction is not None and not isinstance(self.cells_per_reaction, int):
            self.cells_per_reaction = int(self.cells_per_reaction)

        if self.cell_storage is not None and not isinstance(self.cell_storage, Bool):
            self.cell_storage = Bool(self.cell_storage)

        if self.cell_quality is not None and not isinstance(self.cell_quality, str):
            self.cell_quality = str(self.cell_quality)

        if self.cell_isolation is not None and not isinstance(self.cell_isolation, str):
            self.cell_isolation = str(self.cell_isolation)

        if self.cell_processing_protocol is not None and not isinstance(self.cell_processing_protocol, str):
            self.cell_processing_protocol = str(self.cell_processing_protocol)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PCRTarget(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["PCRTarget"]
    class_class_curie: ClassVar[str] = "ak_schema:PCRTarget"
    class_name: ClassVar[str] = "PCRTarget"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.PCRTarget

    pcr_target_locus: Optional[Union[str, "PcrTargetLocusEnum"]] = None
    forward_pcr_primer_target_location: Optional[str] = None
    reverse_pcr_primer_target_location: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.pcr_target_locus is not None and not isinstance(self.pcr_target_locus, PcrTargetLocusEnum):
            self.pcr_target_locus = PcrTargetLocusEnum(self.pcr_target_locus)

        if self.forward_pcr_primer_target_location is not None and not isinstance(self.forward_pcr_primer_target_location, str):
            self.forward_pcr_primer_target_location = str(self.forward_pcr_primer_target_location)

        if self.reverse_pcr_primer_target_location is not None and not isinstance(self.reverse_pcr_primer_target_location, str):
            self.reverse_pcr_primer_target_location = str(self.reverse_pcr_primer_target_location)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NucleicAcidProcessing(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["NucleicAcidProcessing"]
    class_class_curie: ClassVar[str] = "ak_schema:NucleicAcidProcessing"
    class_name: ClassVar[str] = "NucleicAcidProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.NucleicAcidProcessing

    template_class: Optional[Union[str, "TemplateClassEnum"]] = None
    template_quality: Optional[str] = None
    template_amount: Optional[float] = None
    template_amount_unit: Optional[Union[str, "TemplateAmountUnitOntology"]] = None
    library_generation_method: Optional[Union[str, "LibraryGenerationMethodEnum"]] = None
    library_generation_protocol: Optional[str] = None
    library_generation_kit_version: Optional[str] = None
    pcr_target: Optional[Union[Union[dict, PCRTarget], List[Union[dict, PCRTarget]]]] = empty_list()
    complete_sequences: Optional[Union[str, "CompleteSequencesEnum"]] = None
    physical_linkage: Optional[Union[str, "PhysicalLinkageEnum"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.template_class is not None and not isinstance(self.template_class, TemplateClassEnum):
            self.template_class = TemplateClassEnum(self.template_class)

        if self.template_quality is not None and not isinstance(self.template_quality, str):
            self.template_quality = str(self.template_quality)

        if self.template_amount is not None and not isinstance(self.template_amount, float):
            self.template_amount = float(self.template_amount)

        if self.library_generation_method is not None and not isinstance(self.library_generation_method, LibraryGenerationMethodEnum):
            self.library_generation_method = LibraryGenerationMethodEnum(self.library_generation_method)

        if self.library_generation_protocol is not None and not isinstance(self.library_generation_protocol, str):
            self.library_generation_protocol = str(self.library_generation_protocol)

        if self.library_generation_kit_version is not None and not isinstance(self.library_generation_kit_version, str):
            self.library_generation_kit_version = str(self.library_generation_kit_version)

        if not isinstance(self.pcr_target, list):
            self.pcr_target = [self.pcr_target] if self.pcr_target is not None else []
        self.pcr_target = [v if isinstance(v, PCRTarget) else PCRTarget(**as_dict(v)) for v in self.pcr_target]

        if self.complete_sequences is not None and not isinstance(self.complete_sequences, CompleteSequencesEnum):
            self.complete_sequences = CompleteSequencesEnum(self.complete_sequences)

        if self.physical_linkage is not None and not isinstance(self.physical_linkage, PhysicalLinkageEnum):
            self.physical_linkage = PhysicalLinkageEnum(self.physical_linkage)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequencingRun(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SequencingRun"]
    class_class_curie: ClassVar[str] = "ak_schema:SequencingRun"
    class_name: ClassVar[str] = "SequencingRun"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SequencingRun

    sequencing_run_id: Optional[str] = None
    total_reads_passing_qc_filter: Optional[int] = None
    sequencing_platform: Optional[str] = None
    sequencing_facility: Optional[str] = None
    sequencing_run_date: Optional[Union[str, XSDDateTime]] = None
    sequencing_kit: Optional[str] = None
    sequencing_files: Optional[Union[dict, "SequencingData"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.sequencing_run_id is not None and not isinstance(self.sequencing_run_id, str):
            self.sequencing_run_id = str(self.sequencing_run_id)

        if self.total_reads_passing_qc_filter is not None and not isinstance(self.total_reads_passing_qc_filter, int):
            self.total_reads_passing_qc_filter = int(self.total_reads_passing_qc_filter)

        if self.sequencing_platform is not None and not isinstance(self.sequencing_platform, str):
            self.sequencing_platform = str(self.sequencing_platform)

        if self.sequencing_facility is not None and not isinstance(self.sequencing_facility, str):
            self.sequencing_facility = str(self.sequencing_facility)

        if self.sequencing_run_date is not None and not isinstance(self.sequencing_run_date, XSDDateTime):
            self.sequencing_run_date = XSDDateTime(self.sequencing_run_date)

        if self.sequencing_kit is not None and not isinstance(self.sequencing_kit, str):
            self.sequencing_kit = str(self.sequencing_kit)

        if self.sequencing_files is not None and not isinstance(self.sequencing_files, SequencingData):
            self.sequencing_files = SequencingData(**as_dict(self.sequencing_files))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequencingData(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SequencingData"]
    class_class_curie: ClassVar[str] = "ak_schema:SequencingData"
    class_name: ClassVar[str] = "SequencingData"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SequencingData

    sequencing_data_id: Union[str, SequencingDataSequencingDataId] = None
    file_type: Optional[Union[str, "FileTypeEnum"]] = None
    filename: Optional[str] = None
    read_direction: Optional[Union[str, "ReadDirectionEnum"]] = None
    read_length: Optional[int] = None
    paired_filename: Optional[str] = None
    paired_read_direction: Optional[Union[str, "PairedReadDirectionEnum"]] = None
    paired_read_length: Optional[int] = None
    index_filename: Optional[str] = None
    index_length: Optional[int] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequencing_data_id):
            self.MissingRequiredField("sequencing_data_id")
        if not isinstance(self.sequencing_data_id, SequencingDataSequencingDataId):
            self.sequencing_data_id = SequencingDataSequencingDataId(self.sequencing_data_id)

        if self.file_type is not None and not isinstance(self.file_type, FileTypeEnum):
            self.file_type = FileTypeEnum(self.file_type)

        if self.filename is not None and not isinstance(self.filename, str):
            self.filename = str(self.filename)

        if self.read_direction is not None and not isinstance(self.read_direction, ReadDirectionEnum):
            self.read_direction = ReadDirectionEnum(self.read_direction)

        if self.read_length is not None and not isinstance(self.read_length, int):
            self.read_length = int(self.read_length)

        if self.paired_filename is not None and not isinstance(self.paired_filename, str):
            self.paired_filename = str(self.paired_filename)

        if self.paired_read_direction is not None and not isinstance(self.paired_read_direction, PairedReadDirectionEnum):
            self.paired_read_direction = PairedReadDirectionEnum(self.paired_read_direction)

        if self.paired_read_length is not None and not isinstance(self.paired_read_length, int):
            self.paired_read_length = int(self.paired_read_length)

        if self.index_filename is not None and not isinstance(self.index_filename, str):
            self.index_filename = str(self.index_filename)

        if self.index_length is not None and not isinstance(self.index_length, int):
            self.index_length = int(self.index_length)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataProcessing(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["DataProcessing"]
    class_class_curie: ClassVar[str] = "ak_schema:DataProcessing"
    class_name: ClassVar[str] = "DataProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.DataProcessing

    data_processing_id: Union[str, DataProcessingDataProcessingId] = None
    primary_annotation: Optional[Union[bool, Bool]] = None
    software_versions: Optional[str] = None
    paired_reads_assembly: Optional[str] = None
    quality_thresholds: Optional[str] = None
    primer_match_cutoffs: Optional[str] = None
    collapsing_method: Optional[str] = None
    data_processing_protocols: Optional[str] = None
    data_processing_files: Optional[Union[str, List[str]]] = empty_list()
    germline_database: Optional[str] = None
    germline_set_ref: Optional[str] = None
    analysis_provenance_id: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.data_processing_id):
            self.MissingRequiredField("data_processing_id")
        if not isinstance(self.data_processing_id, DataProcessingDataProcessingId):
            self.data_processing_id = DataProcessingDataProcessingId(self.data_processing_id)

        if self.primary_annotation is not None and not isinstance(self.primary_annotation, Bool):
            self.primary_annotation = Bool(self.primary_annotation)

        if self.software_versions is not None and not isinstance(self.software_versions, str):
            self.software_versions = str(self.software_versions)

        if self.paired_reads_assembly is not None and not isinstance(self.paired_reads_assembly, str):
            self.paired_reads_assembly = str(self.paired_reads_assembly)

        if self.quality_thresholds is not None and not isinstance(self.quality_thresholds, str):
            self.quality_thresholds = str(self.quality_thresholds)

        if self.primer_match_cutoffs is not None and not isinstance(self.primer_match_cutoffs, str):
            self.primer_match_cutoffs = str(self.primer_match_cutoffs)

        if self.collapsing_method is not None and not isinstance(self.collapsing_method, str):
            self.collapsing_method = str(self.collapsing_method)

        if self.data_processing_protocols is not None and not isinstance(self.data_processing_protocols, str):
            self.data_processing_protocols = str(self.data_processing_protocols)

        if not isinstance(self.data_processing_files, list):
            self.data_processing_files = [self.data_processing_files] if self.data_processing_files is not None else []
        self.data_processing_files = [v if isinstance(v, str) else str(v) for v in self.data_processing_files]

        if self.germline_database is not None and not isinstance(self.germline_database, str):
            self.germline_database = str(self.germline_database)

        if self.germline_set_ref is not None and not isinstance(self.germline_set_ref, str):
            self.germline_set_ref = str(self.germline_set_ref)

        if self.analysis_provenance_id is not None and not isinstance(self.analysis_provenance_id, str):
            self.analysis_provenance_id = str(self.analysis_provenance_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Repertoire(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Repertoire"]
    class_class_curie: ClassVar[str] = "ak_schema:Repertoire"
    class_name: ClassVar[str] = "Repertoire"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Repertoire

    repertoire_id: Union[str, RepertoireRepertoireId] = None
    repertoire_name: Optional[str] = None
    repertoire_description: Optional[str] = None
    study: Optional[Union[dict, Study]] = None
    subject: Optional[Union[dict, Subject]] = None
    sample: Optional[Union[Dict[Union[str, SampleProcessingSampleProcessingId], Union[dict, "SampleProcessing"]], List[Union[dict, "SampleProcessing"]]]] = empty_dict()
    data_processing: Optional[Union[Dict[Union[str, DataProcessingDataProcessingId], Union[dict, DataProcessing]], List[Union[dict, DataProcessing]]]] = empty_dict()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.repertoire_id):
            self.MissingRequiredField("repertoire_id")
        if not isinstance(self.repertoire_id, RepertoireRepertoireId):
            self.repertoire_id = RepertoireRepertoireId(self.repertoire_id)

        if self.repertoire_name is not None and not isinstance(self.repertoire_name, str):
            self.repertoire_name = str(self.repertoire_name)

        if self.repertoire_description is not None and not isinstance(self.repertoire_description, str):
            self.repertoire_description = str(self.repertoire_description)

        if self.study is not None and not isinstance(self.study, Study):
            self.study = Study(**as_dict(self.study))

        if self.subject is not None and not isinstance(self.subject, Subject):
            self.subject = Subject(**as_dict(self.subject))

        self._normalize_inlined_as_list(slot_name="sample", slot_type=SampleProcessing, key_name="sample_processing_id", keyed=True)

        self._normalize_inlined_as_list(slot_name="data_processing", slot_type=DataProcessing, key_name="data_processing_id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RepertoireFilter(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["RepertoireFilter"]
    class_class_curie: ClassVar[str] = "ak_schema:RepertoireFilter"
    class_name: ClassVar[str] = "RepertoireFilter"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.RepertoireFilter

    repertoire_id: Optional[str] = None
    repertoire_description: Optional[str] = None
    time_point: Optional[Union[dict, TimePoint]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.repertoire_description is not None and not isinstance(self.repertoire_description, str):
            self.repertoire_description = str(self.repertoire_description)

        if self.time_point is not None and not isinstance(self.time_point, TimePoint):
            self.time_point = TimePoint(**as_dict(self.time_point))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RepertoireGroup(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["RepertoireGroup"]
    class_class_curie: ClassVar[str] = "ak_schema:RepertoireGroup"
    class_name: ClassVar[str] = "RepertoireGroup"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.RepertoireGroup

    repertoire_group_id: Union[str, RepertoireGroupRepertoireGroupId] = None
    repertoire_group_name: Optional[str] = None
    repertoire_group_description: Optional[str] = None
    repertoires: Optional[Union[Union[dict, RepertoireFilter], List[Union[dict, RepertoireFilter]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.repertoire_group_id):
            self.MissingRequiredField("repertoire_group_id")
        if not isinstance(self.repertoire_group_id, RepertoireGroupRepertoireGroupId):
            self.repertoire_group_id = RepertoireGroupRepertoireGroupId(self.repertoire_group_id)

        if self.repertoire_group_name is not None and not isinstance(self.repertoire_group_name, str):
            self.repertoire_group_name = str(self.repertoire_group_name)

        if self.repertoire_group_description is not None and not isinstance(self.repertoire_group_description, str):
            self.repertoire_group_description = str(self.repertoire_group_description)

        if not isinstance(self.repertoires, list):
            self.repertoires = [self.repertoires] if self.repertoires is not None else []
        self.repertoires = [v if isinstance(v, RepertoireFilter) else RepertoireFilter(**as_dict(v)) for v in self.repertoires]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Alignment(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Alignment"]
    class_class_curie: ClassVar[str] = "ak_schema:Alignment"
    class_name: ClassVar[str] = "Alignment"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Alignment

    sequence_id: Union[str, AlignmentSequenceId] = None
    segment: Optional[str] = None
    rev_comp: Optional[Union[bool, Bool]] = None
    call: Optional[str] = None
    score: Optional[float] = None
    identity: Optional[float] = None
    support: Optional[float] = None
    cigar: Optional[str] = None
    sequence_start: Optional[int] = None
    sequence_end: Optional[int] = None
    germline_start: Optional[int] = None
    germline_end: Optional[int] = None
    rank: Optional[int] = None
    data_processing_id: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequence_id):
            self.MissingRequiredField("sequence_id")
        if not isinstance(self.sequence_id, AlignmentSequenceId):
            self.sequence_id = AlignmentSequenceId(self.sequence_id)

        if self.segment is not None and not isinstance(self.segment, str):
            self.segment = str(self.segment)

        if self.rev_comp is not None and not isinstance(self.rev_comp, Bool):
            self.rev_comp = Bool(self.rev_comp)

        if self.call is not None and not isinstance(self.call, str):
            self.call = str(self.call)

        if self.score is not None and not isinstance(self.score, float):
            self.score = float(self.score)

        if self.identity is not None and not isinstance(self.identity, float):
            self.identity = float(self.identity)

        if self.support is not None and not isinstance(self.support, float):
            self.support = float(self.support)

        if self.cigar is not None and not isinstance(self.cigar, str):
            self.cigar = str(self.cigar)

        if self.sequence_start is not None and not isinstance(self.sequence_start, int):
            self.sequence_start = int(self.sequence_start)

        if self.sequence_end is not None and not isinstance(self.sequence_end, int):
            self.sequence_end = int(self.sequence_end)

        if self.germline_start is not None and not isinstance(self.germline_start, int):
            self.germline_start = int(self.germline_start)

        if self.germline_end is not None and not isinstance(self.germline_end, int):
            self.germline_end = int(self.germline_end)

        if self.rank is not None and not isinstance(self.rank, int):
            self.rank = int(self.rank)

        if self.data_processing_id is not None and not isinstance(self.data_processing_id, str):
            self.data_processing_id = str(self.data_processing_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Rearrangement(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Rearrangement"]
    class_class_curie: ClassVar[str] = "ak_schema:Rearrangement"
    class_name: ClassVar[str] = "Rearrangement"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Rearrangement

    sequence_id: Union[str, RearrangementSequenceId] = None
    sequence: Optional[str] = None
    quality: Optional[str] = None
    sequence_aa: Optional[str] = None
    rev_comp: Optional[Union[bool, Bool]] = None
    productive: Optional[Union[bool, Bool]] = None
    vj_in_frame: Optional[Union[bool, Bool]] = None
    stop_codon: Optional[Union[bool, Bool]] = None
    complete_vdj: Optional[Union[bool, Bool]] = None
    locus: Optional[Union[str, "LocusEnum"]] = None
    v_call: Optional[str] = None
    d_call: Optional[str] = None
    d2_call: Optional[str] = None
    j_call: Optional[str] = None
    c_call: Optional[str] = None
    sequence_alignment: Optional[str] = None
    quality_alignment: Optional[str] = None
    sequence_alignment_aa: Optional[str] = None
    germline_alignment: Optional[str] = None
    germline_alignment_aa: Optional[str] = None
    junction: Optional[str] = None
    junction_aa: Optional[str] = None
    np1: Optional[str] = None
    np1_aa: Optional[str] = None
    np2: Optional[str] = None
    np2_aa: Optional[str] = None
    np3: Optional[str] = None
    np3_aa: Optional[str] = None
    cdr1: Optional[str] = None
    cdr1_aa: Optional[str] = None
    cdr2: Optional[str] = None
    cdr2_aa: Optional[str] = None
    cdr3: Optional[str] = None
    cdr3_aa: Optional[str] = None
    fwr1: Optional[str] = None
    fwr1_aa: Optional[str] = None
    fwr2: Optional[str] = None
    fwr2_aa: Optional[str] = None
    fwr3: Optional[str] = None
    fwr3_aa: Optional[str] = None
    fwr4: Optional[str] = None
    fwr4_aa: Optional[str] = None
    v_score: Optional[float] = None
    v_identity: Optional[float] = None
    v_support: Optional[float] = None
    v_cigar: Optional[str] = None
    d_score: Optional[float] = None
    d_identity: Optional[float] = None
    d_support: Optional[float] = None
    d_cigar: Optional[str] = None
    d2_score: Optional[float] = None
    d2_identity: Optional[float] = None
    d2_support: Optional[float] = None
    d2_cigar: Optional[str] = None
    j_score: Optional[float] = None
    j_identity: Optional[float] = None
    j_support: Optional[float] = None
    j_cigar: Optional[str] = None
    c_score: Optional[float] = None
    c_identity: Optional[float] = None
    c_support: Optional[float] = None
    c_cigar: Optional[str] = None
    v_sequence_start: Optional[int] = None
    v_sequence_end: Optional[int] = None
    v_germline_start: Optional[int] = None
    v_germline_end: Optional[int] = None
    v_alignment_start: Optional[int] = None
    v_alignment_end: Optional[int] = None
    d_sequence_start: Optional[int] = None
    d_sequence_end: Optional[int] = None
    d_germline_start: Optional[int] = None
    d_germline_end: Optional[int] = None
    d_alignment_start: Optional[int] = None
    d_alignment_end: Optional[int] = None
    d2_sequence_start: Optional[int] = None
    d2_sequence_end: Optional[int] = None
    d2_germline_start: Optional[int] = None
    d2_germline_end: Optional[int] = None
    d2_alignment_start: Optional[int] = None
    d2_alignment_end: Optional[int] = None
    j_sequence_start: Optional[int] = None
    j_sequence_end: Optional[int] = None
    j_germline_start: Optional[int] = None
    j_germline_end: Optional[int] = None
    j_alignment_start: Optional[int] = None
    j_alignment_end: Optional[int] = None
    c_sequence_start: Optional[int] = None
    c_sequence_end: Optional[int] = None
    c_germline_start: Optional[int] = None
    c_germline_end: Optional[int] = None
    c_alignment_start: Optional[int] = None
    c_alignment_end: Optional[int] = None
    cdr1_start: Optional[int] = None
    cdr1_end: Optional[int] = None
    cdr2_start: Optional[int] = None
    cdr2_end: Optional[int] = None
    cdr3_start: Optional[int] = None
    cdr3_end: Optional[int] = None
    fwr1_start: Optional[int] = None
    fwr1_end: Optional[int] = None
    fwr2_start: Optional[int] = None
    fwr2_end: Optional[int] = None
    fwr3_start: Optional[int] = None
    fwr3_end: Optional[int] = None
    fwr4_start: Optional[int] = None
    fwr4_end: Optional[int] = None
    v_sequence_alignment: Optional[str] = None
    v_sequence_alignment_aa: Optional[str] = None
    d_sequence_alignment: Optional[str] = None
    d_sequence_alignment_aa: Optional[str] = None
    d2_sequence_alignment: Optional[str] = None
    d2_sequence_alignment_aa: Optional[str] = None
    j_sequence_alignment: Optional[str] = None
    j_sequence_alignment_aa: Optional[str] = None
    c_sequence_alignment: Optional[str] = None
    c_sequence_alignment_aa: Optional[str] = None
    v_germline_alignment: Optional[str] = None
    v_germline_alignment_aa: Optional[str] = None
    d_germline_alignment: Optional[str] = None
    d_germline_alignment_aa: Optional[str] = None
    d2_germline_alignment: Optional[str] = None
    d2_germline_alignment_aa: Optional[str] = None
    j_germline_alignment: Optional[str] = None
    j_germline_alignment_aa: Optional[str] = None
    c_germline_alignment: Optional[str] = None
    c_germline_alignment_aa: Optional[str] = None
    junction_length: Optional[int] = None
    junction_aa_length: Optional[int] = None
    np1_length: Optional[int] = None
    np2_length: Optional[int] = None
    np3_length: Optional[int] = None
    n1_length: Optional[int] = None
    n2_length: Optional[int] = None
    n3_length: Optional[int] = None
    p3v_length: Optional[int] = None
    p5d_length: Optional[int] = None
    p3d_length: Optional[int] = None
    p5d2_length: Optional[int] = None
    p3d2_length: Optional[int] = None
    p5j_length: Optional[int] = None
    v_frameshift: Optional[Union[bool, Bool]] = None
    j_frameshift: Optional[Union[bool, Bool]] = None
    d_frame: Optional[int] = None
    d2_frame: Optional[int] = None
    consensus_count: Optional[int] = None
    duplicate_count: Optional[int] = None
    umi_count: Optional[int] = None
    cell_id: Optional[str] = None
    clone_id: Optional[str] = None
    repertoire_id: Optional[str] = None
    sample_processing_id: Optional[str] = None
    data_processing_id: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sequence_id):
            self.MissingRequiredField("sequence_id")
        if not isinstance(self.sequence_id, RearrangementSequenceId):
            self.sequence_id = RearrangementSequenceId(self.sequence_id)

        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        if self.quality is not None and not isinstance(self.quality, str):
            self.quality = str(self.quality)

        if self.sequence_aa is not None and not isinstance(self.sequence_aa, str):
            self.sequence_aa = str(self.sequence_aa)

        if self.rev_comp is not None and not isinstance(self.rev_comp, Bool):
            self.rev_comp = Bool(self.rev_comp)

        if self.productive is not None and not isinstance(self.productive, Bool):
            self.productive = Bool(self.productive)

        if self.vj_in_frame is not None and not isinstance(self.vj_in_frame, Bool):
            self.vj_in_frame = Bool(self.vj_in_frame)

        if self.stop_codon is not None and not isinstance(self.stop_codon, Bool):
            self.stop_codon = Bool(self.stop_codon)

        if self.complete_vdj is not None and not isinstance(self.complete_vdj, Bool):
            self.complete_vdj = Bool(self.complete_vdj)

        if self.locus is not None and not isinstance(self.locus, LocusEnum):
            self.locus = LocusEnum(self.locus)

        if self.v_call is not None and not isinstance(self.v_call, str):
            self.v_call = str(self.v_call)

        if self.d_call is not None and not isinstance(self.d_call, str):
            self.d_call = str(self.d_call)

        if self.d2_call is not None and not isinstance(self.d2_call, str):
            self.d2_call = str(self.d2_call)

        if self.j_call is not None and not isinstance(self.j_call, str):
            self.j_call = str(self.j_call)

        if self.c_call is not None and not isinstance(self.c_call, str):
            self.c_call = str(self.c_call)

        if self.sequence_alignment is not None and not isinstance(self.sequence_alignment, str):
            self.sequence_alignment = str(self.sequence_alignment)

        if self.quality_alignment is not None and not isinstance(self.quality_alignment, str):
            self.quality_alignment = str(self.quality_alignment)

        if self.sequence_alignment_aa is not None and not isinstance(self.sequence_alignment_aa, str):
            self.sequence_alignment_aa = str(self.sequence_alignment_aa)

        if self.germline_alignment is not None and not isinstance(self.germline_alignment, str):
            self.germline_alignment = str(self.germline_alignment)

        if self.germline_alignment_aa is not None and not isinstance(self.germline_alignment_aa, str):
            self.germline_alignment_aa = str(self.germline_alignment_aa)

        if self.junction is not None and not isinstance(self.junction, str):
            self.junction = str(self.junction)

        if self.junction_aa is not None and not isinstance(self.junction_aa, str):
            self.junction_aa = str(self.junction_aa)

        if self.np1 is not None and not isinstance(self.np1, str):
            self.np1 = str(self.np1)

        if self.np1_aa is not None and not isinstance(self.np1_aa, str):
            self.np1_aa = str(self.np1_aa)

        if self.np2 is not None and not isinstance(self.np2, str):
            self.np2 = str(self.np2)

        if self.np2_aa is not None and not isinstance(self.np2_aa, str):
            self.np2_aa = str(self.np2_aa)

        if self.np3 is not None and not isinstance(self.np3, str):
            self.np3 = str(self.np3)

        if self.np3_aa is not None and not isinstance(self.np3_aa, str):
            self.np3_aa = str(self.np3_aa)

        if self.cdr1 is not None and not isinstance(self.cdr1, str):
            self.cdr1 = str(self.cdr1)

        if self.cdr1_aa is not None and not isinstance(self.cdr1_aa, str):
            self.cdr1_aa = str(self.cdr1_aa)

        if self.cdr2 is not None and not isinstance(self.cdr2, str):
            self.cdr2 = str(self.cdr2)

        if self.cdr2_aa is not None and not isinstance(self.cdr2_aa, str):
            self.cdr2_aa = str(self.cdr2_aa)

        if self.cdr3 is not None and not isinstance(self.cdr3, str):
            self.cdr3 = str(self.cdr3)

        if self.cdr3_aa is not None and not isinstance(self.cdr3_aa, str):
            self.cdr3_aa = str(self.cdr3_aa)

        if self.fwr1 is not None and not isinstance(self.fwr1, str):
            self.fwr1 = str(self.fwr1)

        if self.fwr1_aa is not None and not isinstance(self.fwr1_aa, str):
            self.fwr1_aa = str(self.fwr1_aa)

        if self.fwr2 is not None and not isinstance(self.fwr2, str):
            self.fwr2 = str(self.fwr2)

        if self.fwr2_aa is not None and not isinstance(self.fwr2_aa, str):
            self.fwr2_aa = str(self.fwr2_aa)

        if self.fwr3 is not None and not isinstance(self.fwr3, str):
            self.fwr3 = str(self.fwr3)

        if self.fwr3_aa is not None and not isinstance(self.fwr3_aa, str):
            self.fwr3_aa = str(self.fwr3_aa)

        if self.fwr4 is not None and not isinstance(self.fwr4, str):
            self.fwr4 = str(self.fwr4)

        if self.fwr4_aa is not None and not isinstance(self.fwr4_aa, str):
            self.fwr4_aa = str(self.fwr4_aa)

        if self.v_score is not None and not isinstance(self.v_score, float):
            self.v_score = float(self.v_score)

        if self.v_identity is not None and not isinstance(self.v_identity, float):
            self.v_identity = float(self.v_identity)

        if self.v_support is not None and not isinstance(self.v_support, float):
            self.v_support = float(self.v_support)

        if self.v_cigar is not None and not isinstance(self.v_cigar, str):
            self.v_cigar = str(self.v_cigar)

        if self.d_score is not None and not isinstance(self.d_score, float):
            self.d_score = float(self.d_score)

        if self.d_identity is not None and not isinstance(self.d_identity, float):
            self.d_identity = float(self.d_identity)

        if self.d_support is not None and not isinstance(self.d_support, float):
            self.d_support = float(self.d_support)

        if self.d_cigar is not None and not isinstance(self.d_cigar, str):
            self.d_cigar = str(self.d_cigar)

        if self.d2_score is not None and not isinstance(self.d2_score, float):
            self.d2_score = float(self.d2_score)

        if self.d2_identity is not None and not isinstance(self.d2_identity, float):
            self.d2_identity = float(self.d2_identity)

        if self.d2_support is not None and not isinstance(self.d2_support, float):
            self.d2_support = float(self.d2_support)

        if self.d2_cigar is not None and not isinstance(self.d2_cigar, str):
            self.d2_cigar = str(self.d2_cigar)

        if self.j_score is not None and not isinstance(self.j_score, float):
            self.j_score = float(self.j_score)

        if self.j_identity is not None and not isinstance(self.j_identity, float):
            self.j_identity = float(self.j_identity)

        if self.j_support is not None and not isinstance(self.j_support, float):
            self.j_support = float(self.j_support)

        if self.j_cigar is not None and not isinstance(self.j_cigar, str):
            self.j_cigar = str(self.j_cigar)

        if self.c_score is not None and not isinstance(self.c_score, float):
            self.c_score = float(self.c_score)

        if self.c_identity is not None and not isinstance(self.c_identity, float):
            self.c_identity = float(self.c_identity)

        if self.c_support is not None and not isinstance(self.c_support, float):
            self.c_support = float(self.c_support)

        if self.c_cigar is not None and not isinstance(self.c_cigar, str):
            self.c_cigar = str(self.c_cigar)

        if self.v_sequence_start is not None and not isinstance(self.v_sequence_start, int):
            self.v_sequence_start = int(self.v_sequence_start)

        if self.v_sequence_end is not None and not isinstance(self.v_sequence_end, int):
            self.v_sequence_end = int(self.v_sequence_end)

        if self.v_germline_start is not None and not isinstance(self.v_germline_start, int):
            self.v_germline_start = int(self.v_germline_start)

        if self.v_germline_end is not None and not isinstance(self.v_germline_end, int):
            self.v_germline_end = int(self.v_germline_end)

        if self.v_alignment_start is not None and not isinstance(self.v_alignment_start, int):
            self.v_alignment_start = int(self.v_alignment_start)

        if self.v_alignment_end is not None and not isinstance(self.v_alignment_end, int):
            self.v_alignment_end = int(self.v_alignment_end)

        if self.d_sequence_start is not None and not isinstance(self.d_sequence_start, int):
            self.d_sequence_start = int(self.d_sequence_start)

        if self.d_sequence_end is not None and not isinstance(self.d_sequence_end, int):
            self.d_sequence_end = int(self.d_sequence_end)

        if self.d_germline_start is not None and not isinstance(self.d_germline_start, int):
            self.d_germline_start = int(self.d_germline_start)

        if self.d_germline_end is not None and not isinstance(self.d_germline_end, int):
            self.d_germline_end = int(self.d_germline_end)

        if self.d_alignment_start is not None and not isinstance(self.d_alignment_start, int):
            self.d_alignment_start = int(self.d_alignment_start)

        if self.d_alignment_end is not None and not isinstance(self.d_alignment_end, int):
            self.d_alignment_end = int(self.d_alignment_end)

        if self.d2_sequence_start is not None and not isinstance(self.d2_sequence_start, int):
            self.d2_sequence_start = int(self.d2_sequence_start)

        if self.d2_sequence_end is not None and not isinstance(self.d2_sequence_end, int):
            self.d2_sequence_end = int(self.d2_sequence_end)

        if self.d2_germline_start is not None and not isinstance(self.d2_germline_start, int):
            self.d2_germline_start = int(self.d2_germline_start)

        if self.d2_germline_end is not None and not isinstance(self.d2_germline_end, int):
            self.d2_germline_end = int(self.d2_germline_end)

        if self.d2_alignment_start is not None and not isinstance(self.d2_alignment_start, int):
            self.d2_alignment_start = int(self.d2_alignment_start)

        if self.d2_alignment_end is not None and not isinstance(self.d2_alignment_end, int):
            self.d2_alignment_end = int(self.d2_alignment_end)

        if self.j_sequence_start is not None and not isinstance(self.j_sequence_start, int):
            self.j_sequence_start = int(self.j_sequence_start)

        if self.j_sequence_end is not None and not isinstance(self.j_sequence_end, int):
            self.j_sequence_end = int(self.j_sequence_end)

        if self.j_germline_start is not None and not isinstance(self.j_germline_start, int):
            self.j_germline_start = int(self.j_germline_start)

        if self.j_germline_end is not None and not isinstance(self.j_germline_end, int):
            self.j_germline_end = int(self.j_germline_end)

        if self.j_alignment_start is not None and not isinstance(self.j_alignment_start, int):
            self.j_alignment_start = int(self.j_alignment_start)

        if self.j_alignment_end is not None and not isinstance(self.j_alignment_end, int):
            self.j_alignment_end = int(self.j_alignment_end)

        if self.c_sequence_start is not None and not isinstance(self.c_sequence_start, int):
            self.c_sequence_start = int(self.c_sequence_start)

        if self.c_sequence_end is not None and not isinstance(self.c_sequence_end, int):
            self.c_sequence_end = int(self.c_sequence_end)

        if self.c_germline_start is not None and not isinstance(self.c_germline_start, int):
            self.c_germline_start = int(self.c_germline_start)

        if self.c_germline_end is not None and not isinstance(self.c_germline_end, int):
            self.c_germline_end = int(self.c_germline_end)

        if self.c_alignment_start is not None and not isinstance(self.c_alignment_start, int):
            self.c_alignment_start = int(self.c_alignment_start)

        if self.c_alignment_end is not None and not isinstance(self.c_alignment_end, int):
            self.c_alignment_end = int(self.c_alignment_end)

        if self.cdr1_start is not None and not isinstance(self.cdr1_start, int):
            self.cdr1_start = int(self.cdr1_start)

        if self.cdr1_end is not None and not isinstance(self.cdr1_end, int):
            self.cdr1_end = int(self.cdr1_end)

        if self.cdr2_start is not None and not isinstance(self.cdr2_start, int):
            self.cdr2_start = int(self.cdr2_start)

        if self.cdr2_end is not None and not isinstance(self.cdr2_end, int):
            self.cdr2_end = int(self.cdr2_end)

        if self.cdr3_start is not None and not isinstance(self.cdr3_start, int):
            self.cdr3_start = int(self.cdr3_start)

        if self.cdr3_end is not None and not isinstance(self.cdr3_end, int):
            self.cdr3_end = int(self.cdr3_end)

        if self.fwr1_start is not None and not isinstance(self.fwr1_start, int):
            self.fwr1_start = int(self.fwr1_start)

        if self.fwr1_end is not None and not isinstance(self.fwr1_end, int):
            self.fwr1_end = int(self.fwr1_end)

        if self.fwr2_start is not None and not isinstance(self.fwr2_start, int):
            self.fwr2_start = int(self.fwr2_start)

        if self.fwr2_end is not None and not isinstance(self.fwr2_end, int):
            self.fwr2_end = int(self.fwr2_end)

        if self.fwr3_start is not None and not isinstance(self.fwr3_start, int):
            self.fwr3_start = int(self.fwr3_start)

        if self.fwr3_end is not None and not isinstance(self.fwr3_end, int):
            self.fwr3_end = int(self.fwr3_end)

        if self.fwr4_start is not None and not isinstance(self.fwr4_start, int):
            self.fwr4_start = int(self.fwr4_start)

        if self.fwr4_end is not None and not isinstance(self.fwr4_end, int):
            self.fwr4_end = int(self.fwr4_end)

        if self.v_sequence_alignment is not None and not isinstance(self.v_sequence_alignment, str):
            self.v_sequence_alignment = str(self.v_sequence_alignment)

        if self.v_sequence_alignment_aa is not None and not isinstance(self.v_sequence_alignment_aa, str):
            self.v_sequence_alignment_aa = str(self.v_sequence_alignment_aa)

        if self.d_sequence_alignment is not None and not isinstance(self.d_sequence_alignment, str):
            self.d_sequence_alignment = str(self.d_sequence_alignment)

        if self.d_sequence_alignment_aa is not None and not isinstance(self.d_sequence_alignment_aa, str):
            self.d_sequence_alignment_aa = str(self.d_sequence_alignment_aa)

        if self.d2_sequence_alignment is not None and not isinstance(self.d2_sequence_alignment, str):
            self.d2_sequence_alignment = str(self.d2_sequence_alignment)

        if self.d2_sequence_alignment_aa is not None and not isinstance(self.d2_sequence_alignment_aa, str):
            self.d2_sequence_alignment_aa = str(self.d2_sequence_alignment_aa)

        if self.j_sequence_alignment is not None and not isinstance(self.j_sequence_alignment, str):
            self.j_sequence_alignment = str(self.j_sequence_alignment)

        if self.j_sequence_alignment_aa is not None and not isinstance(self.j_sequence_alignment_aa, str):
            self.j_sequence_alignment_aa = str(self.j_sequence_alignment_aa)

        if self.c_sequence_alignment is not None and not isinstance(self.c_sequence_alignment, str):
            self.c_sequence_alignment = str(self.c_sequence_alignment)

        if self.c_sequence_alignment_aa is not None and not isinstance(self.c_sequence_alignment_aa, str):
            self.c_sequence_alignment_aa = str(self.c_sequence_alignment_aa)

        if self.v_germline_alignment is not None and not isinstance(self.v_germline_alignment, str):
            self.v_germline_alignment = str(self.v_germline_alignment)

        if self.v_germline_alignment_aa is not None and not isinstance(self.v_germline_alignment_aa, str):
            self.v_germline_alignment_aa = str(self.v_germline_alignment_aa)

        if self.d_germline_alignment is not None and not isinstance(self.d_germline_alignment, str):
            self.d_germline_alignment = str(self.d_germline_alignment)

        if self.d_germline_alignment_aa is not None and not isinstance(self.d_germline_alignment_aa, str):
            self.d_germline_alignment_aa = str(self.d_germline_alignment_aa)

        if self.d2_germline_alignment is not None and not isinstance(self.d2_germline_alignment, str):
            self.d2_germline_alignment = str(self.d2_germline_alignment)

        if self.d2_germline_alignment_aa is not None and not isinstance(self.d2_germline_alignment_aa, str):
            self.d2_germline_alignment_aa = str(self.d2_germline_alignment_aa)

        if self.j_germline_alignment is not None and not isinstance(self.j_germline_alignment, str):
            self.j_germline_alignment = str(self.j_germline_alignment)

        if self.j_germline_alignment_aa is not None and not isinstance(self.j_germline_alignment_aa, str):
            self.j_germline_alignment_aa = str(self.j_germline_alignment_aa)

        if self.c_germline_alignment is not None and not isinstance(self.c_germline_alignment, str):
            self.c_germline_alignment = str(self.c_germline_alignment)

        if self.c_germline_alignment_aa is not None and not isinstance(self.c_germline_alignment_aa, str):
            self.c_germline_alignment_aa = str(self.c_germline_alignment_aa)

        if self.junction_length is not None and not isinstance(self.junction_length, int):
            self.junction_length = int(self.junction_length)

        if self.junction_aa_length is not None and not isinstance(self.junction_aa_length, int):
            self.junction_aa_length = int(self.junction_aa_length)

        if self.np1_length is not None and not isinstance(self.np1_length, int):
            self.np1_length = int(self.np1_length)

        if self.np2_length is not None and not isinstance(self.np2_length, int):
            self.np2_length = int(self.np2_length)

        if self.np3_length is not None and not isinstance(self.np3_length, int):
            self.np3_length = int(self.np3_length)

        if self.n1_length is not None and not isinstance(self.n1_length, int):
            self.n1_length = int(self.n1_length)

        if self.n2_length is not None and not isinstance(self.n2_length, int):
            self.n2_length = int(self.n2_length)

        if self.n3_length is not None and not isinstance(self.n3_length, int):
            self.n3_length = int(self.n3_length)

        if self.p3v_length is not None and not isinstance(self.p3v_length, int):
            self.p3v_length = int(self.p3v_length)

        if self.p5d_length is not None and not isinstance(self.p5d_length, int):
            self.p5d_length = int(self.p5d_length)

        if self.p3d_length is not None and not isinstance(self.p3d_length, int):
            self.p3d_length = int(self.p3d_length)

        if self.p5d2_length is not None and not isinstance(self.p5d2_length, int):
            self.p5d2_length = int(self.p5d2_length)

        if self.p3d2_length is not None and not isinstance(self.p3d2_length, int):
            self.p3d2_length = int(self.p3d2_length)

        if self.p5j_length is not None and not isinstance(self.p5j_length, int):
            self.p5j_length = int(self.p5j_length)

        if self.v_frameshift is not None and not isinstance(self.v_frameshift, Bool):
            self.v_frameshift = Bool(self.v_frameshift)

        if self.j_frameshift is not None and not isinstance(self.j_frameshift, Bool):
            self.j_frameshift = Bool(self.j_frameshift)

        if self.d_frame is not None and not isinstance(self.d_frame, int):
            self.d_frame = int(self.d_frame)

        if self.d2_frame is not None and not isinstance(self.d2_frame, int):
            self.d2_frame = int(self.d2_frame)

        if self.consensus_count is not None and not isinstance(self.consensus_count, int):
            self.consensus_count = int(self.consensus_count)

        if self.duplicate_count is not None and not isinstance(self.duplicate_count, int):
            self.duplicate_count = int(self.duplicate_count)

        if self.umi_count is not None and not isinstance(self.umi_count, int):
            self.umi_count = int(self.umi_count)

        if self.cell_id is not None and not isinstance(self.cell_id, str):
            self.cell_id = str(self.cell_id)

        if self.clone_id is not None and not isinstance(self.clone_id, str):
            self.clone_id = str(self.clone_id)

        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.sample_processing_id is not None and not isinstance(self.sample_processing_id, str):
            self.sample_processing_id = str(self.sample_processing_id)

        if self.data_processing_id is not None and not isinstance(self.data_processing_id, str):
            self.data_processing_id = str(self.data_processing_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Clone(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Clone"]
    class_class_curie: ClassVar[str] = "ak_schema:Clone"
    class_name: ClassVar[str] = "Clone"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Clone

    clone_id: Union[str, CloneCloneId] = None
    repertoire_id: Optional[str] = None
    data_processing_id: Optional[str] = None
    sequences: Optional[Union[str, List[str]]] = empty_list()
    v_call: Optional[str] = None
    d_call: Optional[str] = None
    j_call: Optional[str] = None
    junction: Optional[str] = None
    junction_aa: Optional[str] = None
    junction_length: Optional[int] = None
    junction_aa_length: Optional[int] = None
    germline_alignment: Optional[str] = None
    germline_alignment_aa: Optional[str] = None
    v_alignment_start: Optional[int] = None
    v_alignment_end: Optional[int] = None
    d_alignment_start: Optional[int] = None
    d_alignment_end: Optional[int] = None
    j_alignment_start: Optional[int] = None
    j_alignment_end: Optional[int] = None
    junction_start: Optional[int] = None
    junction_end: Optional[int] = None
    umi_count: Optional[int] = None
    clone_count: Optional[int] = None
    seed_id: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.clone_id):
            self.MissingRequiredField("clone_id")
        if not isinstance(self.clone_id, CloneCloneId):
            self.clone_id = CloneCloneId(self.clone_id)

        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.data_processing_id is not None and not isinstance(self.data_processing_id, str):
            self.data_processing_id = str(self.data_processing_id)

        if not isinstance(self.sequences, list):
            self.sequences = [self.sequences] if self.sequences is not None else []
        self.sequences = [v if isinstance(v, str) else str(v) for v in self.sequences]

        if self.v_call is not None and not isinstance(self.v_call, str):
            self.v_call = str(self.v_call)

        if self.d_call is not None and not isinstance(self.d_call, str):
            self.d_call = str(self.d_call)

        if self.j_call is not None and not isinstance(self.j_call, str):
            self.j_call = str(self.j_call)

        if self.junction is not None and not isinstance(self.junction, str):
            self.junction = str(self.junction)

        if self.junction_aa is not None and not isinstance(self.junction_aa, str):
            self.junction_aa = str(self.junction_aa)

        if self.junction_length is not None and not isinstance(self.junction_length, int):
            self.junction_length = int(self.junction_length)

        if self.junction_aa_length is not None and not isinstance(self.junction_aa_length, int):
            self.junction_aa_length = int(self.junction_aa_length)

        if self.germline_alignment is not None and not isinstance(self.germline_alignment, str):
            self.germline_alignment = str(self.germline_alignment)

        if self.germline_alignment_aa is not None and not isinstance(self.germline_alignment_aa, str):
            self.germline_alignment_aa = str(self.germline_alignment_aa)

        if self.v_alignment_start is not None and not isinstance(self.v_alignment_start, int):
            self.v_alignment_start = int(self.v_alignment_start)

        if self.v_alignment_end is not None and not isinstance(self.v_alignment_end, int):
            self.v_alignment_end = int(self.v_alignment_end)

        if self.d_alignment_start is not None and not isinstance(self.d_alignment_start, int):
            self.d_alignment_start = int(self.d_alignment_start)

        if self.d_alignment_end is not None and not isinstance(self.d_alignment_end, int):
            self.d_alignment_end = int(self.d_alignment_end)

        if self.j_alignment_start is not None and not isinstance(self.j_alignment_start, int):
            self.j_alignment_start = int(self.j_alignment_start)

        if self.j_alignment_end is not None and not isinstance(self.j_alignment_end, int):
            self.j_alignment_end = int(self.j_alignment_end)

        if self.junction_start is not None and not isinstance(self.junction_start, int):
            self.junction_start = int(self.junction_start)

        if self.junction_end is not None and not isinstance(self.junction_end, int):
            self.junction_end = int(self.junction_end)

        if self.umi_count is not None and not isinstance(self.umi_count, int):
            self.umi_count = int(self.umi_count)

        if self.clone_count is not None and not isinstance(self.clone_count, int):
            self.clone_count = int(self.clone_count)

        if self.seed_id is not None and not isinstance(self.seed_id, str):
            self.seed_id = str(self.seed_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Tree(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Tree"]
    class_class_curie: ClassVar[str] = "ak_schema:Tree"
    class_name: ClassVar[str] = "Tree"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Tree

    tree_id: Union[str, TreeTreeId] = None
    clone_id: Optional[str] = None
    newick: Optional[str] = None
    nodes: Optional[Union[Union[dict, "Node"], List[Union[dict, "Node"]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.tree_id):
            self.MissingRequiredField("tree_id")
        if not isinstance(self.tree_id, TreeTreeId):
            self.tree_id = TreeTreeId(self.tree_id)

        if self.clone_id is not None and not isinstance(self.clone_id, str):
            self.clone_id = str(self.clone_id)

        if self.newick is not None and not isinstance(self.newick, str):
            self.newick = str(self.newick)

        if not isinstance(self.nodes, list):
            self.nodes = [self.nodes] if self.nodes is not None else []
        self.nodes = [v if isinstance(v, Node) else Node(**as_dict(v)) for v in self.nodes]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Node(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Node"]
    class_class_curie: ClassVar[str] = "ak_schema:Node"
    class_name: ClassVar[str] = "Node"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Node

    sequence_id: Optional[str] = None
    sequence_alignment: Optional[str] = None
    junction: Optional[str] = None
    junction_aa: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.sequence_id is not None and not isinstance(self.sequence_id, str):
            self.sequence_id = str(self.sequence_id)

        if self.sequence_alignment is not None and not isinstance(self.sequence_alignment, str):
            self.sequence_alignment = str(self.sequence_alignment)

        if self.junction is not None and not isinstance(self.junction, str):
            self.junction = str(self.junction)

        if self.junction_aa is not None and not isinstance(self.junction_aa, str):
            self.junction_aa = str(self.junction_aa)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Cell(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Cell"]
    class_class_curie: ClassVar[str] = "ak_schema:Cell"
    class_name: ClassVar[str] = "Cell"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Cell

    cell_id: Union[str, CellCellId] = None
    rearrangements: Optional[Union[str, List[str]]] = empty_list()
    receptors: Optional[Union[str, List[str]]] = empty_list()
    repertoire_id: Optional[str] = None
    data_processing_id: Optional[str] = None
    expression_study_method: Optional[Union[str, "ExpressionStudyMethodEnum"]] = None
    expression_raw_doi: Optional[str] = None
    expression_index: Optional[str] = None
    virtual_pairing: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.cell_id):
            self.MissingRequiredField("cell_id")
        if not isinstance(self.cell_id, CellCellId):
            self.cell_id = CellCellId(self.cell_id)

        if not isinstance(self.rearrangements, list):
            self.rearrangements = [self.rearrangements] if self.rearrangements is not None else []
        self.rearrangements = [v if isinstance(v, str) else str(v) for v in self.rearrangements]

        if not isinstance(self.receptors, list):
            self.receptors = [self.receptors] if self.receptors is not None else []
        self.receptors = [v if isinstance(v, str) else str(v) for v in self.receptors]

        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.data_processing_id is not None and not isinstance(self.data_processing_id, str):
            self.data_processing_id = str(self.data_processing_id)

        if self.expression_study_method is not None and not isinstance(self.expression_study_method, ExpressionStudyMethodEnum):
            self.expression_study_method = ExpressionStudyMethodEnum(self.expression_study_method)

        if self.expression_raw_doi is not None and not isinstance(self.expression_raw_doi, str):
            self.expression_raw_doi = str(self.expression_raw_doi)

        if self.expression_index is not None and not isinstance(self.expression_index, str):
            self.expression_index = str(self.expression_index)

        if self.virtual_pairing is not None and not isinstance(self.virtual_pairing, Bool):
            self.virtual_pairing = Bool(self.virtual_pairing)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellExpression(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["CellExpression"]
    class_class_curie: ClassVar[str] = "ak_schema:CellExpression"
    class_name: ClassVar[str] = "CellExpression"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.CellExpression

    expression_id: Union[str, CellExpressionExpressionId] = None
    cell_id: Optional[str] = None
    repertoire_id: Optional[str] = None
    data_processing_id: Optional[str] = None
    property_type: Optional[str] = None
    property: Optional[str] = None
    property_value: Optional[float] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.expression_id):
            self.MissingRequiredField("expression_id")
        if not isinstance(self.expression_id, CellExpressionExpressionId):
            self.expression_id = CellExpressionExpressionId(self.expression_id)

        if self.cell_id is not None and not isinstance(self.cell_id, str):
            self.cell_id = str(self.cell_id)

        if self.repertoire_id is not None and not isinstance(self.repertoire_id, str):
            self.repertoire_id = str(self.repertoire_id)

        if self.data_processing_id is not None and not isinstance(self.data_processing_id, str):
            self.data_processing_id = str(self.data_processing_id)

        if self.property_type is not None and not isinstance(self.property_type, str):
            self.property_type = str(self.property_type)

        if self.property is not None and not isinstance(self.property, str):
            self.property = str(self.property)

        if self.property_value is not None and not isinstance(self.property_value, float):
            self.property_value = float(self.property_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Receptor(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["Receptor"]
    class_class_curie: ClassVar[str] = "ak_schema:Receptor"
    class_name: ClassVar[str] = "Receptor"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.Receptor

    receptor_id: Union[str, ReceptorReceptorId] = None
    receptor_hash: Optional[str] = None
    receptor_type: Optional[Union[str, "ReceptorTypeEnum"]] = None
    receptor_variable_domain_1_aa: Optional[str] = None
    receptor_variable_domain_1_locus: Optional[Union[str, "ReceptorVariableDomain1LocusEnum"]] = None
    receptor_variable_domain_2_aa: Optional[str] = None
    receptor_variable_domain_2_locus: Optional[Union[str, "ReceptorVariableDomain2LocusEnum"]] = None
    receptor_ref: Optional[Union[str, List[str]]] = empty_list()
    reactivity_measurements: Optional[Union[Union[dict, "ReceptorReactivity"], List[Union[dict, "ReceptorReactivity"]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.receptor_id):
            self.MissingRequiredField("receptor_id")
        if not isinstance(self.receptor_id, ReceptorReceptorId):
            self.receptor_id = ReceptorReceptorId(self.receptor_id)

        if self.receptor_hash is not None and not isinstance(self.receptor_hash, str):
            self.receptor_hash = str(self.receptor_hash)

        if self.receptor_type is not None and not isinstance(self.receptor_type, ReceptorTypeEnum):
            self.receptor_type = ReceptorTypeEnum(self.receptor_type)

        if self.receptor_variable_domain_1_aa is not None and not isinstance(self.receptor_variable_domain_1_aa, str):
            self.receptor_variable_domain_1_aa = str(self.receptor_variable_domain_1_aa)

        if self.receptor_variable_domain_1_locus is not None and not isinstance(self.receptor_variable_domain_1_locus, ReceptorVariableDomain1LocusEnum):
            self.receptor_variable_domain_1_locus = ReceptorVariableDomain1LocusEnum(self.receptor_variable_domain_1_locus)

        if self.receptor_variable_domain_2_aa is not None and not isinstance(self.receptor_variable_domain_2_aa, str):
            self.receptor_variable_domain_2_aa = str(self.receptor_variable_domain_2_aa)

        if self.receptor_variable_domain_2_locus is not None and not isinstance(self.receptor_variable_domain_2_locus, ReceptorVariableDomain2LocusEnum):
            self.receptor_variable_domain_2_locus = ReceptorVariableDomain2LocusEnum(self.receptor_variable_domain_2_locus)

        if not isinstance(self.receptor_ref, list):
            self.receptor_ref = [self.receptor_ref] if self.receptor_ref is not None else []
        self.receptor_ref = [v if isinstance(v, str) else str(v) for v in self.receptor_ref]

        if not isinstance(self.reactivity_measurements, list):
            self.reactivity_measurements = [self.reactivity_measurements] if self.reactivity_measurements is not None else []
        self.reactivity_measurements = [v if isinstance(v, ReceptorReactivity) else ReceptorReactivity(**as_dict(v)) for v in self.reactivity_measurements]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ReceptorReactivity(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["ReceptorReactivity"]
    class_class_curie: ClassVar[str] = "ak_schema:ReceptorReactivity"
    class_name: ClassVar[str] = "ReceptorReactivity"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.ReceptorReactivity

    ligand_type: Optional[Union[str, "LigandTypeEnum"]] = None
    antigen_type: Optional[Union[str, "AntigenTypeEnum"]] = None
    antigen: Optional[Union[str, AntigenAkcId]] = None
    antigen_source_species: Optional[Union[str, "AntigenSourceSpeciesOntology"]] = None
    peptide_start: Optional[int] = None
    peptide_end: Optional[int] = None
    mhc_class: Optional[Union[str, "MhcClassEnum"]] = None
    mhc_gene_1: Optional[Union[str, "MhcGene1Ontology"]] = None
    mhc_allele_1: Optional[str] = None
    mhc_gene_2: Optional[Union[str, "MhcGene2Ontology"]] = None
    mhc_allele_2: Optional[str] = None
    reactivity_method: Optional[Union[str, "ReactivityMethodEnum"]] = None
    reactivity_readout: Optional[Union[str, "ReactivityReadoutEnum"]] = None
    reactivity_value: Optional[float] = None
    reactivity_unit: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.ligand_type is not None and not isinstance(self.ligand_type, LigandTypeEnum):
            self.ligand_type = LigandTypeEnum(self.ligand_type)

        if self.antigen_type is not None and not isinstance(self.antigen_type, AntigenTypeEnum):
            self.antigen_type = AntigenTypeEnum(self.antigen_type)

        if self.antigen is not None and not isinstance(self.antigen, AntigenAkcId):
            self.antigen = AntigenAkcId(self.antigen)

        if self.peptide_start is not None and not isinstance(self.peptide_start, int):
            self.peptide_start = int(self.peptide_start)

        if self.peptide_end is not None and not isinstance(self.peptide_end, int):
            self.peptide_end = int(self.peptide_end)

        if self.mhc_class is not None and not isinstance(self.mhc_class, MhcClassEnum):
            self.mhc_class = MhcClassEnum(self.mhc_class)

        if self.mhc_allele_1 is not None and not isinstance(self.mhc_allele_1, str):
            self.mhc_allele_1 = str(self.mhc_allele_1)

        if self.mhc_allele_2 is not None and not isinstance(self.mhc_allele_2, str):
            self.mhc_allele_2 = str(self.mhc_allele_2)

        if self.reactivity_method is not None and not isinstance(self.reactivity_method, ReactivityMethodEnum):
            self.reactivity_method = ReactivityMethodEnum(self.reactivity_method)

        if self.reactivity_readout is not None and not isinstance(self.reactivity_readout, ReactivityReadoutEnum):
            self.reactivity_readout = ReactivityReadoutEnum(self.reactivity_readout)

        if self.reactivity_value is not None and not isinstance(self.reactivity_value, float):
            self.reactivity_value = float(self.reactivity_value)

        if self.reactivity_unit is not None and not isinstance(self.reactivity_unit, str):
            self.reactivity_unit = str(self.reactivity_unit)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SampleProcessing(AIRRStandards):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["SampleProcessing"]
    class_class_curie: ClassVar[str] = "ak_schema:SampleProcessing"
    class_name: ClassVar[str] = "SampleProcessing"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.SampleProcessing

    sample_processing_id: Union[str, SampleProcessingSampleProcessingId] = None
    sample_id: Optional[str] = None
    sample_type: Optional[str] = None
    tissue: Optional[Union[str, "TissueOntology"]] = None
    anatomic_site: Optional[str] = None
    disease_state_sample: Optional[str] = None
    collection_time_point_relative: Optional[float] = None
    collection_time_point_relative_unit: Optional[Union[str, "CollectionTimePointRelativeUnitOntology"]] = None
    collection_time_point_reference: Optional[str] = None
    biomaterial_provider: Optional[str] = None
    tissue_processing: Optional[str] = None
    cell_subset: Optional[Union[str, "CellSubsetOntology"]] = None
    cell_phenotype: Optional[str] = None
    cell_species: Optional[Union[str, "CellSpeciesOntology"]] = None
    single_cell: Optional[Union[bool, Bool]] = None
    cell_number: Optional[int] = None
    cells_per_reaction: Optional[int] = None
    cell_storage: Optional[Union[bool, Bool]] = None
    cell_quality: Optional[str] = None
    cell_isolation: Optional[str] = None
    cell_processing_protocol: Optional[str] = None
    template_class: Optional[Union[str, "TemplateClassEnum"]] = None
    template_quality: Optional[str] = None
    template_amount: Optional[float] = None
    template_amount_unit: Optional[Union[str, "TemplateAmountUnitOntology"]] = None
    library_generation_method: Optional[Union[str, "LibraryGenerationMethodEnum"]] = None
    library_generation_protocol: Optional[str] = None
    library_generation_kit_version: Optional[str] = None
    pcr_target: Optional[Union[Union[dict, PCRTarget], List[Union[dict, PCRTarget]]]] = empty_list()
    complete_sequences: Optional[Union[str, "CompleteSequencesEnum"]] = None
    physical_linkage: Optional[Union[str, "PhysicalLinkageEnum"]] = None
    sequencing_run_id: Optional[str] = None
    total_reads_passing_qc_filter: Optional[int] = None
    sequencing_platform: Optional[str] = None
    sequencing_facility: Optional[str] = None
    sequencing_run_date: Optional[Union[str, XSDDateTime]] = None
    sequencing_kit: Optional[str] = None
    sequencing_files: Optional[Union[dict, SequencingData]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.sample_processing_id):
            self.MissingRequiredField("sample_processing_id")
        if not isinstance(self.sample_processing_id, SampleProcessingSampleProcessingId):
            self.sample_processing_id = SampleProcessingSampleProcessingId(self.sample_processing_id)

        if self.sample_id is not None and not isinstance(self.sample_id, str):
            self.sample_id = str(self.sample_id)

        if self.sample_type is not None and not isinstance(self.sample_type, str):
            self.sample_type = str(self.sample_type)

        if self.anatomic_site is not None and not isinstance(self.anatomic_site, str):
            self.anatomic_site = str(self.anatomic_site)

        if self.disease_state_sample is not None and not isinstance(self.disease_state_sample, str):
            self.disease_state_sample = str(self.disease_state_sample)

        if self.collection_time_point_relative is not None and not isinstance(self.collection_time_point_relative, float):
            self.collection_time_point_relative = float(self.collection_time_point_relative)

        if self.collection_time_point_reference is not None and not isinstance(self.collection_time_point_reference, str):
            self.collection_time_point_reference = str(self.collection_time_point_reference)

        if self.biomaterial_provider is not None and not isinstance(self.biomaterial_provider, str):
            self.biomaterial_provider = str(self.biomaterial_provider)

        if self.tissue_processing is not None and not isinstance(self.tissue_processing, str):
            self.tissue_processing = str(self.tissue_processing)

        if self.cell_phenotype is not None and not isinstance(self.cell_phenotype, str):
            self.cell_phenotype = str(self.cell_phenotype)

        if self.single_cell is not None and not isinstance(self.single_cell, Bool):
            self.single_cell = Bool(self.single_cell)

        if self.cell_number is not None and not isinstance(self.cell_number, int):
            self.cell_number = int(self.cell_number)

        if self.cells_per_reaction is not None and not isinstance(self.cells_per_reaction, int):
            self.cells_per_reaction = int(self.cells_per_reaction)

        if self.cell_storage is not None and not isinstance(self.cell_storage, Bool):
            self.cell_storage = Bool(self.cell_storage)

        if self.cell_quality is not None and not isinstance(self.cell_quality, str):
            self.cell_quality = str(self.cell_quality)

        if self.cell_isolation is not None and not isinstance(self.cell_isolation, str):
            self.cell_isolation = str(self.cell_isolation)

        if self.cell_processing_protocol is not None and not isinstance(self.cell_processing_protocol, str):
            self.cell_processing_protocol = str(self.cell_processing_protocol)

        if self.template_class is not None and not isinstance(self.template_class, TemplateClassEnum):
            self.template_class = TemplateClassEnum(self.template_class)

        if self.template_quality is not None and not isinstance(self.template_quality, str):
            self.template_quality = str(self.template_quality)

        if self.template_amount is not None and not isinstance(self.template_amount, float):
            self.template_amount = float(self.template_amount)

        if self.library_generation_method is not None and not isinstance(self.library_generation_method, LibraryGenerationMethodEnum):
            self.library_generation_method = LibraryGenerationMethodEnum(self.library_generation_method)

        if self.library_generation_protocol is not None and not isinstance(self.library_generation_protocol, str):
            self.library_generation_protocol = str(self.library_generation_protocol)

        if self.library_generation_kit_version is not None and not isinstance(self.library_generation_kit_version, str):
            self.library_generation_kit_version = str(self.library_generation_kit_version)

        if not isinstance(self.pcr_target, list):
            self.pcr_target = [self.pcr_target] if self.pcr_target is not None else []
        self.pcr_target = [v if isinstance(v, PCRTarget) else PCRTarget(**as_dict(v)) for v in self.pcr_target]

        if self.complete_sequences is not None and not isinstance(self.complete_sequences, CompleteSequencesEnum):
            self.complete_sequences = CompleteSequencesEnum(self.complete_sequences)

        if self.physical_linkage is not None and not isinstance(self.physical_linkage, PhysicalLinkageEnum):
            self.physical_linkage = PhysicalLinkageEnum(self.physical_linkage)

        if self.sequencing_run_id is not None and not isinstance(self.sequencing_run_id, str):
            self.sequencing_run_id = str(self.sequencing_run_id)

        if self.total_reads_passing_qc_filter is not None and not isinstance(self.total_reads_passing_qc_filter, int):
            self.total_reads_passing_qc_filter = int(self.total_reads_passing_qc_filter)

        if self.sequencing_platform is not None and not isinstance(self.sequencing_platform, str):
            self.sequencing_platform = str(self.sequencing_platform)

        if self.sequencing_facility is not None and not isinstance(self.sequencing_facility, str):
            self.sequencing_facility = str(self.sequencing_facility)

        if self.sequencing_run_date is not None and not isinstance(self.sequencing_run_date, XSDDateTime):
            self.sequencing_run_date = XSDDateTime(self.sequencing_run_date)

        if self.sequencing_kit is not None and not isinstance(self.sequencing_kit, str):
            self.sequencing_kit = str(self.sequencing_kit)

        if self.sequencing_files is not None and not isinstance(self.sequencing_files, SequencingData):
            self.sequencing_files = SequencingData(**as_dict(self.sequencing_files))

        super().__post_init__(**kwargs)


class QueryAPI(YAMLRoot):
    """
    class hierarchy for ak-web-api
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryAPI"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryAPI"
    class_name: ClassVar[str] = "QueryAPI"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryAPI


@dataclass(repr=False)
class QueryObject(QueryAPI):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryObject"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryObject"
    class_name: ClassVar[str] = "QueryObject"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryObject

    tcr: Optional[Union[dict, "QueryTCR"]] = None
    bcr: Optional[Union[dict, "QueryIG"]] = None
    assay: Optional[Union[dict, "QueryExperiment"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.tcr is not None and not isinstance(self.tcr, QueryTCR):
            self.tcr = QueryTCR(**as_dict(self.tcr))

        if self.bcr is not None and not isinstance(self.bcr, QueryIG):
            self.bcr = QueryIG(**as_dict(self.bcr))

        if self.assay is not None and not isinstance(self.assay, QueryExperiment):
            self.assay = QueryExperiment(**as_dict(self.assay))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QueryTCR(QueryAPI):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryTCR"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryTCR"
    class_name: ClassVar[str] = "QueryTCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryTCR

    receptor: Optional[Union[dict, TCellReceptor]] = None
    mhc: Optional[str] = None
    epitope: Optional[Union[dict, Epitope]] = None
    antigen: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.receptor is not None and not isinstance(self.receptor, TCellReceptor):
            self.receptor = TCellReceptor(**as_dict(self.receptor))

        if self.mhc is not None and not isinstance(self.mhc, str):
            self.mhc = str(self.mhc)

        if self.epitope is not None and not isinstance(self.epitope, Epitope):
            self.epitope = Epitope(**as_dict(self.epitope))

        if self.antigen is not None and not isinstance(self.antigen, str):
            self.antigen = str(self.antigen)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QueryAlphaBetaTCR(TCellReceptor):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryAlphaBetaTCR"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryAlphaBetaTCR"
    class_name: ClassVar[str] = "QueryAlphaBetaTCR"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryAlphaBetaTCR

    akc_id: Union[str, QueryAlphaBetaTCRAkcId] = None
    tra_chain: Optional[Union[dict, Chain]] = None
    trb_chain: Optional[Union[dict, Chain]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, QueryAlphaBetaTCRAkcId):
            self.akc_id = QueryAlphaBetaTCRAkcId(self.akc_id)

        if self.tra_chain is not None and not isinstance(self.tra_chain, Chain):
            self.tra_chain = Chain(**as_dict(self.tra_chain))

        if self.trb_chain is not None and not isinstance(self.trb_chain, Chain):
            self.trb_chain = Chain(**as_dict(self.trb_chain))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QueryIG(YAMLRoot):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryIG"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryIG"
    class_name: ClassVar[str] = "QueryIG"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryIG

    receptor: Optional[Union[dict, BCellReceptor]] = None
    antigen: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.receptor is not None and not isinstance(self.receptor, BCellReceptor):
            self.receptor = BCellReceptor(**as_dict(self.receptor))

        if self.antigen is not None and not isinstance(self.antigen, str):
            self.antigen = str(self.antigen)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QueryExperiment(QueryAPI):
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AK_SCHEMA["QueryExperiment"]
    class_class_curie: ClassVar[str] = "ak_schema:QueryExperiment"
    class_name: ClassVar[str] = "QueryExperiment"
    class_model_uri: ClassVar[URIRef] = AK_SCHEMA.QueryExperiment

    akc_id: Union[str, QueryExperimentAkcId] = None
    specimen: Optional[Union[dict, Specimen]] = None
    participant: Optional[Union[dict, Participant]] = None
    investigation: Optional[Union[dict, Investigation]] = None
    life_events: Optional[Union[Dict[Union[str, LifeEventAkcId], Union[dict, LifeEvent]], List[Union[dict, LifeEvent]]]] = empty_dict()
    specimen_processing: Optional[Union[Dict[Union[str, SpecimenProcessingAkcId], Union[dict, SpecimenProcessing]], List[Union[dict, SpecimenProcessing]]]] = empty_dict()
    name: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    assay_type: Optional[Union[str, "AssayTypeOntology"]] = None
    has_specified_output: Optional[Union[str, AKDataItemAkcId]] = None
    ab_tcell_complexes: Optional[Union[Union[str, AlphaBetaTCRpMHCComplexAkcId], List[Union[str, AlphaBetaTCRpMHCComplexAkcId]]]] = empty_list()
    gd_tcell_complexes: Optional[Union[Union[str, GammaDeltaTCRpMHCComplexAkcId], List[Union[str, GammaDeltaTCRpMHCComplexAkcId]]]] = empty_list()
    hk_bcell_complexes: Optional[Union[Union[str, HeavyKappaBCRAntigenComplexAkcId], List[Union[str, HeavyKappaBCRAntigenComplexAkcId]]]] = empty_list()
    hl_bcell_complexes: Optional[Union[Union[str, HeavyLambdaBCRAntigenComplexAkcId], List[Union[str, HeavyLambdaBCRAntigenComplexAkcId]]]] = empty_list()

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.akc_id):
            self.MissingRequiredField("akc_id")
        if not isinstance(self.akc_id, QueryExperimentAkcId):
            self.akc_id = QueryExperimentAkcId(self.akc_id)

        if self.specimen is not None and not isinstance(self.specimen, Specimen):
            self.specimen = Specimen(**as_dict(self.specimen))

        if self.participant is not None and not isinstance(self.participant, Participant):
            self.participant = Participant(**as_dict(self.participant))

        if self.investigation is not None and not isinstance(self.investigation, Investigation):
            self.investigation = Investigation(**as_dict(self.investigation))

        self._normalize_inlined_as_dict(slot_name="life_events", slot_type=LifeEvent, key_name="akc_id", keyed=True)

        self._normalize_inlined_as_list(slot_name="specimen_processing", slot_type=SpecimenProcessing, key_name="akc_id", keyed=True)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self.type = str(self.class_name)

        if self.has_specified_output is not None and not isinstance(self.has_specified_output, AKDataItemAkcId):
            self.has_specified_output = AKDataItemAkcId(self.has_specified_output)

        if not isinstance(self.ab_tcell_complexes, list):
            self.ab_tcell_complexes = [self.ab_tcell_complexes] if self.ab_tcell_complexes is not None else []
        self.ab_tcell_complexes = [v if isinstance(v, AlphaBetaTCRpMHCComplexAkcId) else AlphaBetaTCRpMHCComplexAkcId(v) for v in self.ab_tcell_complexes]

        if not isinstance(self.gd_tcell_complexes, list):
            self.gd_tcell_complexes = [self.gd_tcell_complexes] if self.gd_tcell_complexes is not None else []
        self.gd_tcell_complexes = [v if isinstance(v, GammaDeltaTCRpMHCComplexAkcId) else GammaDeltaTCRpMHCComplexAkcId(v) for v in self.gd_tcell_complexes]

        if not isinstance(self.hk_bcell_complexes, list):
            self.hk_bcell_complexes = [self.hk_bcell_complexes] if self.hk_bcell_complexes is not None else []
        self.hk_bcell_complexes = [v if isinstance(v, HeavyKappaBCRAntigenComplexAkcId) else HeavyKappaBCRAntigenComplexAkcId(v) for v in self.hk_bcell_complexes]

        if not isinstance(self.hl_bcell_complexes, list):
            self.hl_bcell_complexes = [self.hl_bcell_complexes] if self.hl_bcell_complexes is not None else []
        self.hl_bcell_complexes = [v if isinstance(v, HeavyLambdaBCRAntigenComplexAkcId) else HeavyLambdaBCRAntigenComplexAkcId(v) for v in self.hl_bcell_complexes]

        super().__post_init__(**kwargs)


# Enumerations
class BiomedicalInvestigationsOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="BiomedicalInvestigationsOntology",
    )

class BiologicalSexOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="BiologicalSexOntology",
    )

class LifeEventProcessOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="LifeEventProcessOntology",
    )

class ExposureMaterialOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="ExposureMaterialOntology",
    )

class MHCRestrictionOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="MHCRestrictionOntology",
    )

class UnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="UnitOntology",
    )

class RaceOntology(EnumDefinitionImpl):

    Asian = PermissibleValue(
        text="Asian",
        meaning=OMRSE["00000216"])
    White = PermissibleValue(
        text="White",
        meaning=OMRSE["00000219"])
    Other = PermissibleValue(
        text="Other",
        meaning=OMRSE["00000214"])
    Black = PermissibleValue(text="Black")
    Brazilian = PermissibleValue(text="Brazilian")
    Chinese = PermissibleValue(text="Chinese")
    Hispanic = PermissibleValue(text="Hispanic")
    Indian = PermissibleValue(text="Indian")
    Korean = PermissibleValue(text="Korean")
    Mixed = PermissibleValue(text="Mixed")
    NR = PermissibleValue(text="NR")
    Native = PermissibleValue(text="Native")

    _defn = EnumDefinition(
        name="RaceOntology",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "American Indian or Alaska Native",
            PermissibleValue(
                text="American Indian or Alaska Native",
                meaning=OMRSE["00000215"]))
        setattr(cls, "Black or African American",
            PermissibleValue(
                text="Black or African American",
                meaning=OMRSE["00000217"]))
        setattr(cls, "Native Hawaiian or Other Pacific Islander",
            PermissibleValue(
                text="Native Hawaiian or Other Pacific Islander",
                meaning=OMRSE["00000218"]))
        setattr(cls, "race: not specified",
            PermissibleValue(text="race: not specified"))
        setattr(cls, "race: other",
            PermissibleValue(
                text="race: other",
                meaning=OMRSE["00000214"]))
        setattr(cls, "race: unknown",
            PermissibleValue(text="race: unknown"))
        setattr(cls, "African American",
            PermissibleValue(text="African American"))
        setattr(cls, "Asian or Pacific Islander",
            PermissibleValue(text="Asian or Pacific Islander"))
        setattr(cls, "German/East Indian",
            PermissibleValue(text="German/East Indian"))
        setattr(cls, "Hispanic or Latino",
            PermissibleValue(text="Hispanic or Latino"))
        setattr(cls, "Indian- Irish- French- polish",
            PermissibleValue(text="Indian- Irish- French- polish"))
        setattr(cls, "Middle Eastern European",
            PermissibleValue(text="Middle Eastern European"))
        setattr(cls, "Middle Eastern",
            PermissibleValue(text="Middle Eastern"))
        setattr(cls, "Mixed racial group",
            PermissibleValue(text="Mixed racial group"))
        setattr(cls, "Native American or Alaska Native",
            PermissibleValue(text="Native American or Alaska Native"))
        setattr(cls, "Unknown racial group",
            PermissibleValue(text="Unknown racial group"))
        setattr(cls, "White, Asian",
            PermissibleValue(text="White, Asian"))
        setattr(cls, "White, Asian, Black",
            PermissibleValue(text="White, Asian, Black"))
        setattr(cls, "White, Caucasian",
            PermissibleValue(text="White, Caucasian"))
        setattr(cls, "White-British",
            PermissibleValue(text="White-British"))

class EthnicityOntology(EnumDefinitionImpl):

    Other = PermissibleValue(
        text="Other",
        meaning=OMRSE["00000206"])
    African = PermissibleValue(text="African")
    Arab = PermissibleValue(text="Arab")
    Arabigan = PermissibleValue(text="Arabigan")
    Asian = PermissibleValue(text="Asian")
    Black = PermissibleValue(text="Black")
    Caucasian = PermissibleValue(text="Caucasian")
    Declined = PermissibleValue(text="Declined")
    Han = PermissibleValue(text="Han")
    Hispanic = PermissibleValue(text="Hispanic")
    Italian = PermissibleValue(text="Italian")
    Latin = PermissibleValue(text="Latin")
    NR = PermissibleValue(text="NR")
    White = PermissibleValue(text="White")

    _defn = EnumDefinition(
        name="EthnicityOntology",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "Hispanic or Latino",
            PermissibleValue(
                text="Hispanic or Latino",
                meaning=OMRSE["00000207"]))
        setattr(cls, "Not Hispanic or Latino",
            PermissibleValue(
                text="Not Hispanic or Latino",
                meaning=OMRSE["00000208"]))
        setattr(cls, "ethnicity: not specified",
            PermissibleValue(text="ethnicity: not specified"))
        setattr(cls, "ethnicity: other",
            PermissibleValue(
                text="ethnicity: other",
                meaning=OMRSE["00000206"]))
        setattr(cls, "African-American",
            PermissibleValue(text="African-American"))
        setattr(cls, "Black or Black British - African",
            PermissibleValue(text="Black or Black British - African"))
        setattr(cls, "Non-Hispanic or Latino",
            PermissibleValue(text="Non-Hispanic or Latino"))
        setattr(cls, "Non-Hispanic",
            PermissibleValue(text="Non-Hispanic"))
        setattr(cls, "Other - Not Stated",
            PermissibleValue(text="Other - Not Stated"))
        setattr(cls, "SE Asian",
            PermissibleValue(text="SE Asian"))
        setattr(cls, "Unknown Ethnicity",
            PermissibleValue(text="Unknown Ethnicity"))

class GeolocationOntology(EnumDefinitionImpl):

    Italy = PermissibleValue(
        text="Italy",
        meaning=GAZ["00002650"])
    Russia = PermissibleValue(
        text="Russia",
        meaning=GAZ["00002721"])
    Germany = PermissibleValue(
        text="Germany",
        meaning=GAZ["00002646"])
    England = PermissibleValue(
        text="England",
        meaning=GAZ["00002641"])
    Mali = PermissibleValue(
        text="Mali",
        meaning=GAZ["00000584"])
    India = PermissibleValue(
        text="India",
        meaning=GAZ["00002839"])
    Austria = PermissibleValue(
        text="Austria",
        meaning=GAZ["00002942"])
    Chile = PermissibleValue(
        text="Chile",
        meaning=GAZ["00002825"])
    China = PermissibleValue(
        text="China",
        meaning=GAZ["00002845"])
    Africa = PermissibleValue(
        text="Africa",
        meaning=GAZ["00000457"])
    Colombia = PermissibleValue(
        text="Colombia",
        meaning=GAZ["00002929"])
    Mexico = PermissibleValue(
        text="Mexico",
        meaning=GAZ["00002852"])
    Sweden = PermissibleValue(
        text="Sweden",
        meaning=GAZ["00002729"])
    Cambodia = PermissibleValue(
        text="Cambodia",
        meaning=GAZ["00006888"])
    Guinea = PermissibleValue(
        text="Guinea",
        meaning=GAZ["00000909"])
    Kenya = PermissibleValue(
        text="Kenya",
        meaning=GAZ["00001101"])
    Tanzania = PermissibleValue(
        text="Tanzania",
        meaning=GAZ["00001103"])
    Malawi = PermissibleValue(
        text="Malawi",
        meaning=GAZ["00001105"])
    Gabon = PermissibleValue(
        text="Gabon",
        meaning=GAZ["00001092"])
    Angola = PermissibleValue(
        text="Angola",
        meaning=GAZ["00001095"])
    Brazil = PermissibleValue(
        text="Brazil",
        meaning=GAZ["00002828"])
    Australia = PermissibleValue(
        text="Australia",
        meaning=GAZ["00000463"])
    Turkey = PermissibleValue(
        text="Turkey",
        meaning=GAZ["00000558"])
    Venezuela = PermissibleValue(
        text="Venezuela",
        meaning=GAZ["00002931"])
    Singapore = PermissibleValue(
        text="Singapore",
        meaning=GAZ["00003923"])
    Nigeria = PermissibleValue(
        text="Nigeria",
        meaning=GAZ["00000912"])
    Japan = PermissibleValue(
        text="Japan",
        meaning=GAZ["00002747"])
    Haiti = PermissibleValue(
        text="Haiti",
        meaning=GAZ["00003953"])
    Uganda = PermissibleValue(
        text="Uganda",
        meaning=GAZ["00001102"])
    Indonesia = PermissibleValue(
        text="Indonesia",
        meaning=GAZ["00003727"])
    Nicaragua = PermissibleValue(
        text="Nicaragua",
        meaning=GAZ["00002978"])
    Switzerland = PermissibleValue(
        text="Switzerland",
        meaning=GAZ["00002941"])
    Europe = PermissibleValue(
        text="Europe",
        meaning=GAZ["00000464"])
    Israel = PermissibleValue(
        text="Israel",
        meaning=GAZ["00002476"])
    Thailand = PermissibleValue(
        text="Thailand",
        meaning=GAZ["00003744"])
    Poland = PermissibleValue(
        text="Poland",
        meaning=GAZ["00002939"])

    _defn = EnumDefinition(
        name="GeolocationOntology",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "Sierra Leone",
            PermissibleValue(
                text="Sierra Leone",
                meaning=GAZ["00000914"]))
        setattr(cls, "United Kingdom",
            PermissibleValue(
                text="United Kingdom",
                meaning=GAZ["00002637"]))
        setattr(cls, "Southwest Asia",
            PermissibleValue(
                text="Southwest Asia",
                meaning=GAZ["00002464"]))
        setattr(cls, "West Africa",
            PermissibleValue(
                text="West Africa",
                meaning=GAZ["00000554"]))
        setattr(cls, "South America",
            PermissibleValue(
                text="South America",
                meaning=GAZ["00000459"]))
        setattr(cls, "contiguous United States of America",
            PermissibleValue(
                text="contiguous United States of America",
                meaning=GAZ["00003937"]))
        setattr(cls, "South Africa",
            PermissibleValue(
                text="South Africa",
                meaning=GAZ["00000553"]))
        setattr(cls, "Democratic Republic of the Congo",
            PermissibleValue(
                text="Democratic Republic of the Congo",
                meaning=GAZ["00001086"]))
        setattr(cls, "Viet Nam",
            PermissibleValue(
                text="Viet Nam",
                meaning=GAZ["00003756"]))
        setattr(cls, "The Netherlands",
            PermissibleValue(
                text="The Netherlands",
                meaning=GAZ["00002946"]))
        setattr(cls, "Czech Republic",
            PermissibleValue(
                text="Czech Republic",
                meaning=GAZ["00002954"]))
        setattr(cls, "Republic of Congo",
            PermissibleValue(
                text="Republic of Congo",
                meaning=GAZ["00001088"]))
        setattr(cls, "Saudi Arabia",
            PermissibleValue(
                text="Saudi Arabia",
                meaning=GAZ["00005279"]))
        setattr(cls, "South Korea",
            PermissibleValue(
                text="South Korea",
                meaning=GAZ["00002802"]))

class StrainEnum(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="StrainEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "1D2beta",
            PermissibleValue(text="1D2beta"))
        setattr(cls, "BALB/cByJ",
            PermissibleValue(text="BALB/cByJ"))
        setattr(cls, "Balb/c",
            PermissibleValue(text="Balb/c"))
        setattr(cls, "C57BL/6",
            PermissibleValue(text="C57BL/6"))
        setattr(cls, "C57BL/6J",
            PermissibleValue(text="C57BL/6J"))
        setattr(cls, "JHD-/- MRL/MpJ-Faslp",
            PermissibleValue(text="JHD-/- MRL/MpJ-Faslp"))
        setattr(cls, "LDLR+/+",
            PermissibleValue(text="LDLR+/+"))
        setattr(cls, "LDLR-/-",
            PermissibleValue(text="LDLR-/-"))
        setattr(cls, "pet shop mouse",
            PermissibleValue(text="pet shop mouse"))

class DiseaseStageOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="DiseaseStageOntology",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "acute disease course",
            PermissibleValue(
                text="acute disease course",
                meaning=OGMS["0000094"]))
        setattr(cls, "post disease course",
            PermissibleValue(
                text="post disease course",
                meaning=ONTIE["0003544"]))
        setattr(cls, "unknown disease course",
            PermissibleValue(
                text="unknown disease course",
                meaning=ONTIE["0003545"]))
        setattr(cls, "chronic disease course",
            PermissibleValue(
                text="chronic disease course",
                meaning=OGMS["0000064"]))
        setattr(cls, "other disease course",
            PermissibleValue(
                text="other disease course",
                meaning=ONTIE["0003547"]))

class AssayTypeOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="AssayTypeOntology",
    )

class MeasurementUnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="MeasurementUnitOntology",
    )

class CategoricalSpecificityEnum(EnumDefinitionImpl):

    Positive = PermissibleValue(text="Positive")
    Negative = PermissibleValue(text="Negative")

    _defn = EnumDefinition(
        name="CategoricalSpecificityEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "Positive-Low",
            PermissibleValue(text="Positive-Low"))
        setattr(cls, "Positive-High",
            PermissibleValue(text="Positive-High"))
        setattr(cls, "Positive-Intermediate",
            PermissibleValue(text="Positive-Intermediate"))

class DataItemTypeEnum(EnumDefinitionImpl):

    sequence_reads = PermissibleValue(text="sequence_reads")
    sequence_quality = PermissibleValue(text="sequence_quality")
    sequence_forward_paired_reads = PermissibleValue(text="sequence_forward_paired_reads")
    sequence_reverse_paired_reads = PermissibleValue(text="sequence_reverse_paired_reads")
    sequence = PermissibleValue(text="sequence")
    primer_sequence = PermissibleValue(text="primer_sequence")
    forward_primer_sequence = PermissibleValue(text="forward_primer_sequence")
    reverse_primer_sequence = PermissibleValue(text="reverse_primer_sequence")
    barcode_sequence = PermissibleValue(text="barcode_sequence")
    vdj_sequence_annotation = PermissibleValue(text="vdj_sequence_annotation")
    genotype = PermissibleValue(text="genotype")
    quality_statistics = PermissibleValue(text="quality_statistics")
    annotation_statistics = PermissibleValue(text="annotation_statistics")
    assigned_clones = PermissibleValue(text="assigned_clones")
    physiochemical_annotation = PermissibleValue(text="physiochemical_annotation")
    gene_usage = PermissibleValue(text="gene_usage")
    gene_combo_usage = PermissibleValue(text="gene_combo_usage")
    length_distribution = PermissibleValue(text="length_distribution")
    diversity_profile = PermissibleValue(text="diversity_profile")
    mutational_profile = PermissibleValue(text="mutational_profile")
    similarity_comparison = PermissibleValue(text="similarity_comparison")
    study_arm_comparison = PermissibleValue(text="study_arm_comparison")
    archive = PermissibleValue(text="archive")
    compressed = PermissibleValue(text="compressed")

    _defn = EnumDefinition(
        name="DataItemTypeEnum",
    )

class DataTransformationTypeEnum(EnumDefinitionImpl):

    merge_reads = PermissibleValue(text="merge_reads")
    barcode_matching = PermissibleValue(text="barcode_matching")
    primer_matching = PermissibleValue(text="primer_matching")
    length_filter = PermissibleValue(text="length_filter")
    quality_filter = PermissibleValue(text="quality_filter")
    homopolymer_filter = PermissibleValue(text="homopolymer_filter")
    collapse_unique_sequences = PermissibleValue(text="collapse_unique_sequences")
    vdj_annotation = PermissibleValue(text="vdj_annotation")
    clonal_assignment = PermissibleValue(text="clonal_assignment")
    germline_allele_inference = PermissibleValue(text="germline_allele_inference")
    genotype_inference = PermissibleValue(text="genotype_inference")
    gene_usage = PermissibleValue(text="gene_usage")
    gene_combo_usage = PermissibleValue(text="gene_combo_usage")
    length_distribution = PermissibleValue(text="length_distribution")
    diversity = PermissibleValue(text="diversity")
    observed_mutations = PermissibleValue(text="observed_mutations")

    _defn = EnumDefinition(
        name="DataTransformationTypeEnum",
    )

class AKFileFormatEnum(EnumDefinitionImpl):

    tsv = PermissibleValue(text="tsv")
    csv = PermissibleValue(text="csv")
    json = PermissibleValue(text="json")
    jsonl = PermissibleValue(text="jsonl")
    airr_tsv = PermissibleValue(text="airr_tsv")
    airr_json = PermissibleValue(text="airr_json")
    airr_jsonl = PermissibleValue(text="airr_jsonl")

    _defn = EnumDefinition(
        name="AKFileFormatEnum",
    )

class ChainSimilarityTypeEnum(EnumDefinitionImpl):

    exact_match = PermissibleValue(text="exact_match")
    exact_aa_match = PermissibleValue(text="exact_aa_match")
    cdr3_exact_match = PermissibleValue(text="cdr3_exact_match")
    cdr3_exact_aa_match = PermissibleValue(text="cdr3_exact_aa_match")
    cdr3_exact_aa_and_vj_match = PermissibleValue(text="cdr3_exact_aa_and_vj_match")

    _defn = EnumDefinition(
        name="ChainSimilarityTypeEnum",
    )

class ReceptorKeyEnum(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="ReceptorKeyEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "alpha-beta",
            PermissibleValue(text="alpha-beta"))
        setattr(cls, "gamma-delta",
            PermissibleValue(text="gamma-delta"))
        setattr(cls, "heavy-kappa",
            PermissibleValue(text="heavy-kappa"))
        setattr(cls, "heavy-lambda",
            PermissibleValue(text="heavy-lambda"))

class TimePointUnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="TimePointUnitOntology",
    )

class DerivationEnum(EnumDefinitionImpl):

    DNA = PermissibleValue(text="DNA")
    RNA = PermissibleValue(text="RNA")

    _defn = EnumDefinition(
        name="DerivationEnum",
    )

class ObservationTypeEnum(EnumDefinitionImpl):

    direct_sequencing = PermissibleValue(text="direct_sequencing")
    inference_from_repertoire = PermissibleValue(text="inference_from_repertoire")

    _defn = EnumDefinition(
        name="ObservationTypeEnum",
    )

class StrandEnum(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="StrandEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "+",
            PermissibleValue(text="+"))
        setattr(cls, "-",
            PermissibleValue(text="-"))

class LocusEnum(EnumDefinitionImpl):

    IGH = PermissibleValue(text="IGH")
    IGI = PermissibleValue(text="IGI")
    IGK = PermissibleValue(text="IGK")
    IGL = PermissibleValue(text="IGL")
    TRA = PermissibleValue(text="TRA")
    TRB = PermissibleValue(text="TRB")
    TRG = PermissibleValue(text="TRG")
    TRD = PermissibleValue(text="TRD")

    _defn = EnumDefinition(
        name="LocusEnum",
    )

class SequenceTypeEnum(EnumDefinitionImpl):

    V = PermissibleValue(text="V")
    D = PermissibleValue(text="D")
    J = PermissibleValue(text="J")
    C = PermissibleValue(text="C")

    _defn = EnumDefinition(
        name="SequenceTypeEnum",
    )

class InferenceTypeEnum(EnumDefinitionImpl):

    genomic_and_rearranged = PermissibleValue(text="genomic_and_rearranged")
    genomic_only = PermissibleValue(text="genomic_only")
    rearranged_only = PermissibleValue(text="rearranged_only")

    _defn = EnumDefinition(
        name="InferenceTypeEnum",
    )

class SpeciesOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="SpeciesOntology",
    )

class SpeciesSubgroupTypeEnum(EnumDefinitionImpl):

    breed = PermissibleValue(text="breed")
    strain = PermissibleValue(text="strain")
    inbred = PermissibleValue(text="inbred")
    outbred = PermissibleValue(text="outbred")
    locational = PermissibleValue(text="locational")

    _defn = EnumDefinition(
        name="SpeciesSubgroupTypeEnum",
    )

class StatusEnum(EnumDefinitionImpl):

    active = PermissibleValue(text="active")
    draft = PermissibleValue(text="draft")
    retired = PermissibleValue(text="retired")
    withdrawn = PermissibleValue(text="withdrawn")

    _defn = EnumDefinition(
        name="StatusEnum",
    )

class JCodonFrameEnum(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="JCodonFrameEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "1",
            PermissibleValue(text="1"))
        setattr(cls, "2",
            PermissibleValue(text="2"))
        setattr(cls, "3",
            PermissibleValue(text="3"))

class CurationalTagsEnum(EnumDefinitionImpl):

    likely_truncated = PermissibleValue(text="likely_truncated")
    likely_full_length = PermissibleValue(text="likely_full_length")

    _defn = EnumDefinition(
        name="CurationalTagsEnum",
    )

class InferenceProcessEnum(EnumDefinitionImpl):

    genomic_sequencing = PermissibleValue(text="genomic_sequencing")
    repertoire_sequencing = PermissibleValue(text="repertoire_sequencing")

    _defn = EnumDefinition(
        name="InferenceProcessEnum",
    )

class MhcClassEnum(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="MhcClassEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "MHC-I",
            PermissibleValue(text="MHC-I"))
        setattr(cls, "MHC-II",
            PermissibleValue(text="MHC-II"))
        setattr(cls, "MHC-nonclassical",
            PermissibleValue(text="MHC-nonclassical"))

class GeneOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="GeneOntology",
    )

class StudyTypeOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="StudyTypeOntology",
    )

class KeywordsStudyEnum(EnumDefinitionImpl):

    contains_ig = PermissibleValue(text="contains_ig")
    contains_tr = PermissibleValue(text="contains_tr")
    contains_paired_chain = PermissibleValue(text="contains_paired_chain")
    contains_schema_rearrangement = PermissibleValue(text="contains_schema_rearrangement")
    contains_schema_clone = PermissibleValue(text="contains_schema_clone")
    contains_schema_cell = PermissibleValue(text="contains_schema_cell")
    contains_schema_receptor = PermissibleValue(text="contains_schema_receptor")

    _defn = EnumDefinition(
        name="KeywordsStudyEnum",
    )

class SexEnum(EnumDefinitionImpl):

    male = PermissibleValue(text="male")
    female = PermissibleValue(text="female")
    pooled = PermissibleValue(text="pooled")
    hermaphrodite = PermissibleValue(text="hermaphrodite")
    intersex = PermissibleValue(text="intersex")

    _defn = EnumDefinition(
        name="SexEnum",
    )

class AgeUnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="AgeUnitOntology",
    )

class DiseaseDiagnosisOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="DiseaseDiagnosisOntology",
    )

class TissueOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="TissueOntology",
    )

class CollectionTimePointRelativeUnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="CollectionTimePointRelativeUnitOntology",
    )

class CellSubsetOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="CellSubsetOntology",
    )

class CellSpeciesOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="CellSpeciesOntology",
    )

class PcrTargetLocusEnum(EnumDefinitionImpl):

    IGH = PermissibleValue(text="IGH")
    IGI = PermissibleValue(text="IGI")
    IGK = PermissibleValue(text="IGK")
    IGL = PermissibleValue(text="IGL")
    TRA = PermissibleValue(text="TRA")
    TRB = PermissibleValue(text="TRB")
    TRD = PermissibleValue(text="TRD")
    TRG = PermissibleValue(text="TRG")

    _defn = EnumDefinition(
        name="PcrTargetLocusEnum",
    )

class TemplateClassEnum(EnumDefinitionImpl):

    DNA = PermissibleValue(text="DNA")
    RNA = PermissibleValue(text="RNA")

    _defn = EnumDefinition(
        name="TemplateClassEnum",
    )

class TemplateAmountUnitOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="TemplateAmountUnitOntology",
    )

class LibraryGenerationMethodEnum(EnumDefinitionImpl):

    PCR = PermissibleValue(text="PCR")
    other = PermissibleValue(text="other")

    _defn = EnumDefinition(
        name="LibraryGenerationMethodEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "RT(RHP)+PCR",
            PermissibleValue(text="RT(RHP)+PCR"))
        setattr(cls, "RT(oligo-dT)+PCR",
            PermissibleValue(text="RT(oligo-dT)+PCR"))
        setattr(cls, "RT(oligo-dT)+TS+PCR",
            PermissibleValue(text="RT(oligo-dT)+TS+PCR"))
        setattr(cls, "RT(oligo-dT)+TS(UMI)+PCR",
            PermissibleValue(text="RT(oligo-dT)+TS(UMI)+PCR"))
        setattr(cls, "RT(specific)+PCR",
            PermissibleValue(text="RT(specific)+PCR"))
        setattr(cls, "RT(specific)+TS+PCR",
            PermissibleValue(text="RT(specific)+TS+PCR"))
        setattr(cls, "RT(specific)+TS(UMI)+PCR",
            PermissibleValue(text="RT(specific)+TS(UMI)+PCR"))
        setattr(cls, "RT(specific+UMI)+PCR",
            PermissibleValue(text="RT(specific+UMI)+PCR"))
        setattr(cls, "RT(specific+UMI)+TS+PCR",
            PermissibleValue(text="RT(specific+UMI)+TS+PCR"))
        setattr(cls, "RT(specific)+TS",
            PermissibleValue(text="RT(specific)+TS"))

class CompleteSequencesEnum(EnumDefinitionImpl):

    partial = PermissibleValue(text="partial")
    complete = PermissibleValue(text="complete")
    mixed = PermissibleValue(text="mixed")

    _defn = EnumDefinition(
        name="CompleteSequencesEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "complete+untemplated",
            PermissibleValue(text="complete+untemplated"))

class PhysicalLinkageEnum(EnumDefinitionImpl):

    none = PermissibleValue(text="none")
    hetero_prelinked = PermissibleValue(text="hetero_prelinked")

    _defn = EnumDefinition(
        name="PhysicalLinkageEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "hetero_head-head",
            PermissibleValue(text="hetero_head-head"))
        setattr(cls, "hetero_tail-head",
            PermissibleValue(text="hetero_tail-head"))

class FileTypeEnum(EnumDefinitionImpl):

    fasta = PermissibleValue(text="fasta")
    fastq = PermissibleValue(text="fastq")

    _defn = EnumDefinition(
        name="FileTypeEnum",
    )

class ReadDirectionEnum(EnumDefinitionImpl):

    forward = PermissibleValue(text="forward")
    reverse = PermissibleValue(text="reverse")
    mixed = PermissibleValue(text="mixed")

    _defn = EnumDefinition(
        name="ReadDirectionEnum",
    )

class PairedReadDirectionEnum(EnumDefinitionImpl):

    forward = PermissibleValue(text="forward")
    reverse = PermissibleValue(text="reverse")
    mixed = PermissibleValue(text="mixed")

    _defn = EnumDefinition(
        name="PairedReadDirectionEnum",
    )

class ExpressionStudyMethodEnum(EnumDefinitionImpl):

    flow_cytometry = PermissibleValue(text="flow_cytometry")

    _defn = EnumDefinition(
        name="ExpressionStudyMethodEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "single-cell_transcriptome",
            PermissibleValue(text="single-cell_transcriptome"))

class ReceptorTypeEnum(EnumDefinitionImpl):

    Ig = PermissibleValue(text="Ig")
    TCR = PermissibleValue(text="TCR")

    _defn = EnumDefinition(
        name="ReceptorTypeEnum",
    )

class ReceptorVariableDomain1LocusEnum(EnumDefinitionImpl):

    IGH = PermissibleValue(text="IGH")
    TRB = PermissibleValue(text="TRB")
    TRD = PermissibleValue(text="TRD")

    _defn = EnumDefinition(
        name="ReceptorVariableDomain1LocusEnum",
    )

class ReceptorVariableDomain2LocusEnum(EnumDefinitionImpl):

    IGI = PermissibleValue(text="IGI")
    IGK = PermissibleValue(text="IGK")
    IGL = PermissibleValue(text="IGL")
    TRA = PermissibleValue(text="TRA")
    TRG = PermissibleValue(text="TRG")

    _defn = EnumDefinition(
        name="ReceptorVariableDomain2LocusEnum",
    )

class LigandTypeEnum(EnumDefinitionImpl):

    protein = PermissibleValue(text="protein")
    peptide = PermissibleValue(text="peptide")

    _defn = EnumDefinition(
        name="LigandTypeEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "MHC:peptide",
            PermissibleValue(text="MHC:peptide"))
        setattr(cls, "MHC:non-peptide",
            PermissibleValue(text="MHC:non-peptide"))
        setattr(cls, "non-peptidic",
            PermissibleValue(text="non-peptidic"))

class AntigenTypeEnum(EnumDefinitionImpl):

    protein = PermissibleValue(text="protein")
    peptide = PermissibleValue(text="peptide")

    _defn = EnumDefinition(
        name="AntigenTypeEnum",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "non-peptidic",
            PermissibleValue(text="non-peptidic"))

class AntigenSourceSpeciesOntology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="AntigenSourceSpeciesOntology",
    )

class MhcGene1Ontology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="MhcGene1Ontology",
    )

class MhcGene2Ontology(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="MhcGene2Ontology",
    )

class ReactivityMethodEnum(EnumDefinitionImpl):

    SPR = PermissibleValue(text="SPR")
    ITC = PermissibleValue(text="ITC")
    ELISA = PermissibleValue(text="ELISA")
    cytometry = PermissibleValue(text="cytometry")
    biological_activity = PermissibleValue(text="biological_activity")

    _defn = EnumDefinition(
        name="ReactivityMethodEnum",
    )

class ReactivityReadoutEnum(EnumDefinitionImpl):

    binding_strength = PermissibleValue(text="binding_strength")
    cytokine_release = PermissibleValue(text="cytokine_release")
    dissociation_constant_kd = PermissibleValue(text="dissociation_constant_kd")
    on_rate = PermissibleValue(text="on_rate")
    off_rate = PermissibleValue(text="off_rate")
    pathogen_inhibition = PermissibleValue(text="pathogen_inhibition")

    _defn = EnumDefinition(
        name="ReactivityReadoutEnum",
    )

# Slots
class slots:
    pass

slots.akc_id = Slot(uri=SCHEMA.identifier, name="akc_id", curie=SCHEMA.curie('identifier'),
                   model_uri=AK_SCHEMA.akc_id, domain=None, range=URIRef)

slots.source_uri = Slot(uri=SCHEMA.identifier, name="source_uri", curie=SCHEMA.curie('identifier'),
                   model_uri=AK_SCHEMA.source_uri, domain=None, range=URIRef)

slots.name = Slot(uri=SCHEMA.name, name="name", curie=SCHEMA.curie('name'),
                   model_uri=AK_SCHEMA.name, domain=None, range=Optional[str])

slots.description = Slot(uri=SCHEMA.description, name="description", curie=SCHEMA.curie('description'),
                   model_uri=AK_SCHEMA.description, domain=None, range=Optional[str])

slots.type = Slot(uri=AK_SCHEMA.type, name="type", curie=AK_SCHEMA.curie('type'),
                   model_uri=AK_SCHEMA.type, domain=None, range=Optional[str])

slots.term_id = Slot(uri=AK_SCHEMA.term_id, name="term_id", curie=AK_SCHEMA.curie('term_id'),
                   model_uri=AK_SCHEMA.term_id, domain=None, range=URIRef)

slots.term_label = Slot(uri=AK_SCHEMA.term_label, name="term_label", curie=AK_SCHEMA.curie('term_label'),
                   model_uri=AK_SCHEMA.term_label, domain=None, range=Optional[str])

slots.parent = Slot(uri=AK_SCHEMA.parent, name="parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.parent, domain=None, range=Optional[Union[Union[str, OntologyTableTermId], List[Union[str, OntologyTableTermId]]]])

slots.investigation_type = Slot(uri=AK_SCHEMA.investigation_type, name="investigation_type", curie=AK_SCHEMA.curie('investigation_type'),
                   model_uri=AK_SCHEMA.investigation_type, domain=None, range=Optional[Union[str, BiomedicalInvestigationsTermId]])

slots.archival_id = Slot(uri=SCHEMA.identifier, name="archival_id", curie=SCHEMA.curie('identifier'),
                   model_uri=AK_SCHEMA.archival_id, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.inclusion_criteria = Slot(uri=AK_SCHEMA.inclusion_criteria, name="inclusion_criteria", curie=AK_SCHEMA.curie('inclusion_criteria'),
                   model_uri=AK_SCHEMA.inclusion_criteria, domain=None, range=Optional[Union[str, List[str]]])

slots.exclusion_criteria = Slot(uri=AK_SCHEMA.exclusion_criteria, name="exclusion_criteria", curie=AK_SCHEMA.curie('exclusion_criteria'),
                   model_uri=AK_SCHEMA.exclusion_criteria, domain=None, range=Optional[Union[str, List[str]]])

slots.update_date = Slot(uri=AK_SCHEMA.update_date, name="update_date", curie=AK_SCHEMA.curie('update_date'),
                   model_uri=AK_SCHEMA.update_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.participants = Slot(uri=RO['0000057'], name="participants", curie=RO.curie('0000057'),
                   model_uri=AK_SCHEMA.participants, domain=None, range=Optional[Union[Union[str, ParticipantAkcId], List[Union[str, ParticipantAkcId]]]])

slots.assays = Slot(uri=AK_SCHEMA.assays, name="assays", curie=AK_SCHEMA.curie('assays'),
                   model_uri=AK_SCHEMA.assays, domain=None, range=Optional[Union[Union[str, AssayAkcId], List[Union[str, AssayAkcId]]]])

slots.simulations = Slot(uri=AK_SCHEMA.simulations, name="simulations", curie=AK_SCHEMA.curie('simulations'),
                   model_uri=AK_SCHEMA.simulations, domain=None, range=Optional[Union[Union[str, SimulationAkcId], List[Union[str, SimulationAkcId]]]])

slots.documents = Slot(uri=AK_SCHEMA.documents, name="documents", curie=AK_SCHEMA.curie('documents'),
                   model_uri=AK_SCHEMA.documents, domain=None, range=Optional[Union[Union[str, ReferenceSourceUri], List[Union[str, ReferenceSourceUri]]]])

slots.conclusions = Slot(uri=AK_SCHEMA.conclusions, name="conclusions", curie=AK_SCHEMA.curie('conclusions'),
                   model_uri=AK_SCHEMA.conclusions, domain=None, range=Optional[Union[Union[str, ConclusionAkcId], List[Union[str, ConclusionAkcId]]]])

slots.sources = Slot(uri=SCHEMA.identifier, name="sources", curie=SCHEMA.curie('identifier'),
                   model_uri=AK_SCHEMA.sources, domain=None, range=Optional[Union[Union[str, URIorCURIE], List[Union[str, URIorCURIE]]]])

slots.investigations = Slot(uri=IAO['0000136'], name="investigations", curie=IAO.curie('0000136'),
                   model_uri=AK_SCHEMA.investigations, domain=None, range=Optional[Union[Union[str, InvestigationAkcId], List[Union[str, InvestigationAkcId]]]])

slots.title = Slot(uri=SCHEMA.name, name="title", curie=SCHEMA.curie('name'),
                   model_uri=AK_SCHEMA.title, domain=None, range=Optional[str])

slots.authors = Slot(uri=SCHEMA.author, name="authors", curie=SCHEMA.curie('author'),
                   model_uri=AK_SCHEMA.authors, domain=None, range=Optional[Union[str, List[str]]])

slots.journal = Slot(uri=AK_SCHEMA.journal, name="journal", curie=AK_SCHEMA.curie('journal'),
                   model_uri=AK_SCHEMA.journal, domain=None, range=Optional[str])

slots.issue = Slot(uri=SCHEMA.issueNumber, name="issue", curie=SCHEMA.curie('issueNumber'),
                   model_uri=AK_SCHEMA.issue, domain=None, range=Optional[str])

slots.month = Slot(uri=AK_SCHEMA.month, name="month", curie=AK_SCHEMA.curie('month'),
                   model_uri=AK_SCHEMA.month, domain=None, range=Optional[str])

slots.year = Slot(uri=AK_SCHEMA.year, name="year", curie=AK_SCHEMA.curie('year'),
                   model_uri=AK_SCHEMA.year, domain=None, range=Optional[int],
                   pattern=re.compile(r'19\d\d|20\d\d'))

slots.pages = Slot(uri=AK_SCHEMA.pages, name="pages", curie=AK_SCHEMA.curie('pages'),
                   model_uri=AK_SCHEMA.pages, domain=None, range=Optional[str])

slots.investigation = Slot(uri=RO['0000056'], name="investigation", curie=RO.curie('0000056'),
                   model_uri=AK_SCHEMA.investigation, domain=None, range=Optional[Union[str, InvestigationAkcId]])

slots.study_arm = Slot(uri=RO['0002350'], name="study_arm", curie=RO.curie('0002350'),
                   model_uri=AK_SCHEMA.study_arm, domain=None, range=Optional[Union[str, StudyArmAkcId]])

slots.age = Slot(uri=AK_SCHEMA.age, name="age", curie=AK_SCHEMA.curie('age'),
                   model_uri=AK_SCHEMA.age, domain=None, range=Optional[str])

slots.geolocation = Slot(uri=RO['0001025'], name="geolocation", curie=RO.curie('0001025'),
                   model_uri=AK_SCHEMA.geolocation, domain=None, range=Optional[Union[str, "GeolocationOntology"]])

slots.strain = Slot(uri=AK_SCHEMA.strain, name="strain", curie=AK_SCHEMA.curie('strain'),
                   model_uri=AK_SCHEMA.strain, domain=None, range=Optional[Union[str, "StrainEnum"]])

slots.life_events = Slot(uri=AK_SCHEMA.life_events, name="life_events", curie=AK_SCHEMA.curie('life_events'),
                   model_uri=AK_SCHEMA.life_events, domain=None, range=Optional[Union[Union[str, LifeEventAkcId], List[Union[str, LifeEventAkcId]]]])

slots.genotype_set = Slot(uri=AK_SCHEMA.genotype_set, name="genotype_set", curie=AK_SCHEMA.curie('genotype_set'),
                   model_uri=AK_SCHEMA.genotype_set, domain=None, range=Optional[Union[str, AIRRGenotypeDataAkcId]])

slots.study_arms = Slot(uri=AK_SCHEMA.study_arms, name="study_arms", curie=AK_SCHEMA.curie('study_arms'),
                   model_uri=AK_SCHEMA.study_arms, domain=None, range=Optional[Union[Union[str, StudyArmAkcId], List[Union[str, StudyArmAkcId]]]])

slots.participant = Slot(uri=RO['0000057'], name="participant", curie=RO.curie('0000057'),
                   model_uri=AK_SCHEMA.participant, domain=None, range=Optional[Union[str, ParticipantAkcId]])

slots.study_event = Slot(uri=AK_SCHEMA.study_event, name="study_event", curie=AK_SCHEMA.curie('study_event'),
                   model_uri=AK_SCHEMA.study_event, domain=None, range=Optional[Union[str, StudyEventAkcId]])

slots.life_event_type = Slot(uri=RDF.type, name="life_event_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.life_event_type, domain=None, range=Optional[Union[str, "LifeEventProcessOntology"]])

slots.t0_event = Slot(uri=AK_SCHEMA.t0_event, name="t0_event", curie=AK_SCHEMA.curie('t0_event'),
                   model_uri=AK_SCHEMA.t0_event, domain=None, range=Optional[Union[str, LifeEventAkcId]])

slots.start = Slot(uri=AK_SCHEMA.start, name="start", curie=AK_SCHEMA.curie('start'),
                   model_uri=AK_SCHEMA.start, domain=None, range=Optional[Decimal])

slots.duration = Slot(uri=AK_SCHEMA.duration, name="duration", curie=AK_SCHEMA.curie('duration'),
                   model_uri=AK_SCHEMA.duration, domain=None, range=Optional[Decimal])

slots.time_unit = Slot(uri=AK_SCHEMA.time_unit, name="time_unit", curie=AK_SCHEMA.curie('time_unit'),
                   model_uri=AK_SCHEMA.time_unit, domain=None, range=Optional[str])

slots.life_event = Slot(uri=AK_SCHEMA.life_event, name="life_event", curie=AK_SCHEMA.curie('life_event'),
                   model_uri=AK_SCHEMA.life_event, domain=None, range=Optional[Union[str, LifeEventAkcId]])

slots.exposure_material = Slot(uri=RO['0000057'], name="exposure_material", curie=RO.curie('0000057'),
                   model_uri=AK_SCHEMA.exposure_material, domain=None, range=Optional[Union[str, "ExposureMaterialOntology"]])

slots.disease = Slot(uri=AK_SCHEMA.disease, name="disease", curie=AK_SCHEMA.curie('disease'),
                   model_uri=AK_SCHEMA.disease, domain=None, range=Optional[Union[str, DiseasesTermId]])

slots.disease_severity = Slot(uri=AK_SCHEMA.disease_severity, name="disease_severity", curie=AK_SCHEMA.curie('disease_severity'),
                   model_uri=AK_SCHEMA.disease_severity, domain=None, range=Optional[str])

slots.assessment_type = Slot(uri=RDF.type, name="assessment_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.assessment_type, domain=None, range=Optional[str])

slots.specimen = Slot(uri=OBI['0000293'], name="specimen", curie=OBI.curie('0000293'),
                   model_uri=AK_SCHEMA.specimen, domain=None, range=Optional[Union[str, SpecimenAkcId]])

slots.specimen_processing = Slot(uri=BFO['0000051'], name="specimen_processing", curie=BFO.curie('0000051'),
                   model_uri=AK_SCHEMA.specimen_processing, domain=None, range=Optional[Union[Union[str, SpecimenProcessingAkcId], List[Union[str, SpecimenProcessingAkcId]]]])

slots.assay_type = Slot(uri=RDF.type, name="assay_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.assay_type, domain=None, range=Optional[Union[str, "AssayTypeOntology"]])

slots.target_entity_type = Slot(uri=AK_SCHEMA.target_entity_type, name="target_entity_type", curie=AK_SCHEMA.curie('target_entity_type'),
                   model_uri=AK_SCHEMA.target_entity_type, domain=None, range=Optional[str])

slots.ab_tcell_complexes = Slot(uri=AK_SCHEMA.ab_tcell_complexes, name="ab_tcell_complexes", curie=AK_SCHEMA.curie('ab_tcell_complexes'),
                   model_uri=AK_SCHEMA.ab_tcell_complexes, domain=None, range=Optional[Union[Union[str, AlphaBetaTCRpMHCComplexAkcId], List[Union[str, AlphaBetaTCRpMHCComplexAkcId]]]])

slots.gd_tcell_complexes = Slot(uri=AK_SCHEMA.gd_tcell_complexes, name="gd_tcell_complexes", curie=AK_SCHEMA.curie('gd_tcell_complexes'),
                   model_uri=AK_SCHEMA.gd_tcell_complexes, domain=None, range=Optional[Union[Union[str, GammaDeltaTCRpMHCComplexAkcId], List[Union[str, GammaDeltaTCRpMHCComplexAkcId]]]])

slots.hk_bcell_complexes = Slot(uri=AK_SCHEMA.hk_bcell_complexes, name="hk_bcell_complexes", curie=AK_SCHEMA.curie('hk_bcell_complexes'),
                   model_uri=AK_SCHEMA.hk_bcell_complexes, domain=None, range=Optional[Union[Union[str, HeavyKappaBCRAntigenComplexAkcId], List[Union[str, HeavyKappaBCRAntigenComplexAkcId]]]])

slots.hl_bcell_complexes = Slot(uri=AK_SCHEMA.hl_bcell_complexes, name="hl_bcell_complexes", curie=AK_SCHEMA.curie('hl_bcell_complexes'),
                   model_uri=AK_SCHEMA.hl_bcell_complexes, domain=None, range=Optional[Union[Union[str, HeavyLambdaBCRAntigenComplexAkcId], List[Union[str, HeavyLambdaBCRAntigenComplexAkcId]]]])

slots.mhc_evidence = Slot(uri=AK_SCHEMA.mhc_evidence, name="mhc_evidence", curie=AK_SCHEMA.curie('mhc_evidence'),
                   model_uri=AK_SCHEMA.mhc_evidence, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.sequence_files = Slot(uri=AK_SCHEMA.sequence_files, name="sequence_files", curie=AK_SCHEMA.curie('sequence_files'),
                   model_uri=AK_SCHEMA.sequence_files, domain=None, range=Optional[Union[str, AIRRSequencingDataAkcId]])

slots.measurement_value = Slot(uri=AK_SCHEMA.measurement_value, name="measurement_value", curie=AK_SCHEMA.curie('measurement_value'),
                   model_uri=AK_SCHEMA.measurement_value, domain=None, range=Optional[Decimal])

slots.measurement_unit = Slot(uri=AK_SCHEMA.measurement_unit, name="measurement_unit", curie=AK_SCHEMA.curie('measurement_unit'),
                   model_uri=AK_SCHEMA.measurement_unit, domain=None, range=Optional[Union[str, "MeasurementUnitOntology"]])

slots.measurement_category = Slot(uri=AK_SCHEMA.measurement_category, name="measurement_category", curie=AK_SCHEMA.curie('measurement_category'),
                   model_uri=AK_SCHEMA.measurement_category, domain=None, range=Optional[str])

slots.data_items = Slot(uri=AK_SCHEMA.data_items, name="data_items", curie=AK_SCHEMA.curie('data_items'),
                   model_uri=AK_SCHEMA.data_items, domain=None, range=Optional[Union[Union[str, AKObjectAkcId], List[Union[str, AKObjectAkcId]]]])

slots.data_item_types = Slot(uri=AK_SCHEMA.data_item_types, name="data_item_types", curie=AK_SCHEMA.curie('data_item_types'),
                   model_uri=AK_SCHEMA.data_item_types, domain=None, range=Optional[Union[Union[str, "DataItemTypeEnum"], List[Union[str, "DataItemTypeEnum"]]]])

slots.file_format = Slot(uri=AK_SCHEMA.file_format, name="file_format", curie=AK_SCHEMA.curie('file_format'),
                   model_uri=AK_SCHEMA.file_format, domain=None, range=Optional[Union[str, "AKFileFormatEnum"]])

slots.data_transformation = Slot(uri=AK_SCHEMA.data_transformation, name="data_transformation", curie=AK_SCHEMA.curie('data_transformation'),
                   model_uri=AK_SCHEMA.data_transformation, domain=None, range=Optional[Union[str, DataTransformationAkcId]])

slots.has_specified_input = Slot(uri=AK_SCHEMA.has_specified_input, name="has_specified_input", curie=AK_SCHEMA.curie('has_specified_input'),
                   model_uri=AK_SCHEMA.has_specified_input, domain=None, range=Optional[Union[str, AKDataItemAkcId]])

slots.has_specified_output = Slot(uri=AK_SCHEMA.has_specified_output, name="has_specified_output", curie=AK_SCHEMA.curie('has_specified_output'),
                   model_uri=AK_SCHEMA.has_specified_output, domain=None, range=Optional[Union[str, AKDataItemAkcId]])

slots.was_generated_by = Slot(uri=AK_SCHEMA.was_generated_by, name="was_generated_by", curie=AK_SCHEMA.curie('was_generated_by'),
                   model_uri=AK_SCHEMA.was_generated_by, domain=None, range=Optional[Union[Union[dict, InputOutputDataMap], List[Union[dict, InputOutputDataMap]]]])

slots.data_transformation_types = Slot(uri=AK_SCHEMA.data_transformation_types, name="data_transformation_types", curie=AK_SCHEMA.curie('data_transformation_types'),
                   model_uri=AK_SCHEMA.data_transformation_types, domain=None, range=Optional[Union[Union[str, "DataTransformationTypeEnum"], List[Union[str, "DataTransformationTypeEnum"]]]])

slots.datasets = Slot(uri=AK_SCHEMA.datasets, name="datasets", curie=AK_SCHEMA.curie('datasets'),
                   model_uri=AK_SCHEMA.datasets, domain=None, range=Optional[Union[Union[str, AKDataSetAkcId], List[Union[str, AKDataSetAkcId]]]])

slots.result = Slot(uri=AK_SCHEMA.result, name="result", curie=AK_SCHEMA.curie('result'),
                   model_uri=AK_SCHEMA.result, domain=None, range=Optional[str])

slots.data_location_type = Slot(uri=AK_SCHEMA.data_location_type, name="data_location_type", curie=AK_SCHEMA.curie('data_location_type'),
                   model_uri=AK_SCHEMA.data_location_type, domain=None, range=Optional[str])

slots.data_location_value = Slot(uri=AK_SCHEMA.data_location_value, name="data_location_value", curie=AK_SCHEMA.curie('data_location_value'),
                   model_uri=AK_SCHEMA.data_location_value, domain=None, range=Optional[str])

slots.organism = Slot(uri=IAO['0000136'], name="organism", curie=IAO.curie('0000136'),
                   model_uri=AK_SCHEMA.organism, domain=None, range=Optional[Union[str, "SpeciesOntology"]])

slots.experiment_type = Slot(uri=AK_SCHEMA.experiment_type, name="experiment_type", curie=AK_SCHEMA.curie('experiment_type'),
                   model_uri=AK_SCHEMA.experiment_type, domain=None, range=Optional[str])

slots.paired_chain = Slot(uri=AK_SCHEMA.paired_chain, name="paired_chain", curie=AK_SCHEMA.curie('paired_chain'),
                   model_uri=AK_SCHEMA.paired_chain, domain=None, range=Optional[Union[bool, Bool]])

slots.complete_vdj = Slot(uri=AK_SCHEMA.complete_vdj, name="complete_vdj", curie=AK_SCHEMA.curie('complete_vdj'),
                   model_uri=AK_SCHEMA.complete_vdj, domain=None, range=Optional[Union[bool, Bool]])

slots.sequence = Slot(uri=AK_SCHEMA.sequence, name="sequence", curie=AK_SCHEMA.curie('sequence'),
                   model_uri=AK_SCHEMA.sequence, domain=None, range=Optional[str])

slots.infer_vdj_sequence = Slot(uri=AK_SCHEMA.infer_vdj_sequence, name="infer_vdj_sequence", curie=AK_SCHEMA.curie('infer_vdj_sequence'),
                   model_uri=AK_SCHEMA.infer_vdj_sequence, domain=None, range=Optional[str])

slots.hash_infer_vdj_sequence = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence, name="hash_infer_vdj_sequence", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence'),
                   model_uri=AK_SCHEMA.hash_infer_vdj_sequence, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.infer_vdj_sequence_aa, name="infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.infer_vdj_sequence_aa, domain=None, range=Optional[str])

slots.hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.v_gene = Slot(uri=AK_SCHEMA.v_gene, name="v_gene", curie=AK_SCHEMA.curie('v_gene'),
                   model_uri=AK_SCHEMA.v_gene, domain=None, range=Optional[str])

slots.v_subgroup = Slot(uri=AK_SCHEMA.v_subgroup, name="v_subgroup", curie=AK_SCHEMA.curie('v_subgroup'),
                   model_uri=AK_SCHEMA.v_subgroup, domain=None, range=Optional[str])

slots.j_gene = Slot(uri=AK_SCHEMA.j_gene, name="j_gene", curie=AK_SCHEMA.curie('j_gene'),
                   model_uri=AK_SCHEMA.j_gene, domain=None, range=Optional[str])

slots.j_subgroup = Slot(uri=AK_SCHEMA.j_subgroup, name="j_subgroup", curie=AK_SCHEMA.curie('j_subgroup'),
                   model_uri=AK_SCHEMA.j_subgroup, domain=None, range=Optional[str])

slots.isotype = Slot(uri=AK_SCHEMA.isotype, name="isotype", curie=AK_SCHEMA.curie('isotype'),
                   model_uri=AK_SCHEMA.isotype, domain=None, range=Optional[str])

slots.igh_chain = Slot(uri=AK_SCHEMA.igh_chain, name="igh_chain", curie=AK_SCHEMA.curie('igh_chain'),
                   model_uri=AK_SCHEMA.igh_chain, domain=None, range=Optional[Union[str, CanonicalHeavyChainAkcId]])

slots.igl_chain = Slot(uri=AK_SCHEMA.igl_chain, name="igl_chain", curie=AK_SCHEMA.curie('igl_chain'),
                   model_uri=AK_SCHEMA.igl_chain, domain=None, range=Optional[Union[str, CanonicalLambdaChainAkcId]])

slots.igk_chain = Slot(uri=AK_SCHEMA.igk_chain, name="igk_chain", curie=AK_SCHEMA.curie('igk_chain'),
                   model_uri=AK_SCHEMA.igk_chain, domain=None, range=Optional[Union[str, CanonicalKappaChainAkcId]])

slots.tra_chain = Slot(uri=AK_SCHEMA.tra_chain, name="tra_chain", curie=AK_SCHEMA.curie('tra_chain'),
                   model_uri=AK_SCHEMA.tra_chain, domain=None, range=Optional[Union[str, CanonicalAlphaChainAkcId]])

slots.trb_chain = Slot(uri=AK_SCHEMA.trb_chain, name="trb_chain", curie=AK_SCHEMA.curie('trb_chain'),
                   model_uri=AK_SCHEMA.trb_chain, domain=None, range=Optional[Union[str, CanonicalBetaChainAkcId]])

slots.trd_chain = Slot(uri=AK_SCHEMA.trd_chain, name="trd_chain", curie=AK_SCHEMA.curie('trd_chain'),
                   model_uri=AK_SCHEMA.trd_chain, domain=None, range=Optional[Union[str, CanonicalDeltaChainAkcId]])

slots.trg_chain = Slot(uri=AK_SCHEMA.trg_chain, name="trg_chain", curie=AK_SCHEMA.curie('trg_chain'),
                   model_uri=AK_SCHEMA.trg_chain, domain=None, range=Optional[Union[str, CanonicalGammaChainAkcId]])

slots.ab_tcr = Slot(uri=AK_SCHEMA.ab_tcr, name="ab_tcr", curie=AK_SCHEMA.curie('ab_tcr'),
                   model_uri=AK_SCHEMA.ab_tcr, domain=None, range=Optional[Union[str, AlphaBetaTCRAkcId]])

slots.gd_tcr = Slot(uri=AK_SCHEMA.gd_tcr, name="gd_tcr", curie=AK_SCHEMA.curie('gd_tcr'),
                   model_uri=AK_SCHEMA.gd_tcr, domain=None, range=Optional[Union[str, GammaDeltaTCRAkcId]])

slots.hk_bcr = Slot(uri=AK_SCHEMA.hk_bcr, name="hk_bcr", curie=AK_SCHEMA.curie('hk_bcr'),
                   model_uri=AK_SCHEMA.hk_bcr, domain=None, range=Optional[Union[str, HeavyKappaBCRAkcId]])

slots.hl_bcr = Slot(uri=AK_SCHEMA.hl_bcr, name="hl_bcr", curie=AK_SCHEMA.curie('hl_bcr'),
                   model_uri=AK_SCHEMA.hl_bcr, domain=None, range=Optional[Union[str, HeavyLambdaBCRAkcId]])

slots.source_molecule = Slot(uri=AK_SCHEMA.source_molecule, name="source_molecule", curie=AK_SCHEMA.curie('source_molecule'),
                   model_uri=AK_SCHEMA.source_molecule, domain=None, range=Optional[str])

slots.source_molecule_iri = Slot(uri=AK_SCHEMA.source_molecule_iri, name="source_molecule_iri", curie=AK_SCHEMA.curie('source_molecule_iri'),
                   model_uri=AK_SCHEMA.source_molecule_iri, domain=None, range=Optional[str])

slots.parent_molecule = Slot(uri=AK_SCHEMA.parent_molecule, name="parent_molecule", curie=AK_SCHEMA.curie('parent_molecule'),
                   model_uri=AK_SCHEMA.parent_molecule, domain=None, range=Optional[str])

slots.parent_molecule_iri = Slot(uri=AK_SCHEMA.parent_molecule_iri, name="parent_molecule_iri", curie=AK_SCHEMA.curie('parent_molecule_iri'),
                   model_uri=AK_SCHEMA.parent_molecule_iri, domain=None, range=Optional[str])

slots.source_organism = Slot(uri=AK_SCHEMA.source_organism, name="source_organism", curie=AK_SCHEMA.curie('source_organism'),
                   model_uri=AK_SCHEMA.source_organism, domain=None, range=Optional[str])

slots.source_organism_iri = Slot(uri=AK_SCHEMA.source_organism_iri, name="source_organism_iri", curie=AK_SCHEMA.curie('source_organism_iri'),
                   model_uri=AK_SCHEMA.source_organism_iri, domain=None, range=Optional[Union[str, TaxonomicSpeciesTermId]])

slots.source_species = Slot(uri=AK_SCHEMA.source_species, name="source_species", curie=AK_SCHEMA.curie('source_species'),
                   model_uri=AK_SCHEMA.source_species, domain=None, range=Optional[str])

slots.source_species_iri = Slot(uri=AK_SCHEMA.source_species_iri, name="source_species_iri", curie=AK_SCHEMA.curie('source_species_iri'),
                   model_uri=AK_SCHEMA.source_species_iri, domain=None, range=Optional[Union[str, TaxonomicSpeciesTermId]])

slots.antibody = Slot(uri=AK_SCHEMA.antibody, name="antibody", curie=AK_SCHEMA.curie('antibody'),
                   model_uri=AK_SCHEMA.antibody, domain=None, range=Optional[Union[str, BCellReceptorAkcId]])

slots.antigen = Slot(uri=AK_SCHEMA.antigen, name="antigen", curie=AK_SCHEMA.curie('antigen'),
                   model_uri=AK_SCHEMA.antigen, domain=None, range=Optional[Union[str, AntigenAkcId]])

slots.epitope = Slot(uri=AK_SCHEMA.epitope, name="epitope", curie=AK_SCHEMA.curie('epitope'),
                   model_uri=AK_SCHEMA.epitope, domain=None, range=Optional[Union[str, EpitopeAkcId]])

slots.epitopes = Slot(uri=AK_SCHEMA.epitopes, name="epitopes", curie=AK_SCHEMA.curie('epitopes'),
                   model_uri=AK_SCHEMA.epitopes, domain=None, range=Optional[Union[Union[str, EpitopeAkcId], List[Union[str, EpitopeAkcId]]]])

slots.epitope_ref = Slot(uri=AK_SCHEMA.epitope_ref, name="epitope_ref", curie=AK_SCHEMA.curie('epitope_ref'),
                   model_uri=AK_SCHEMA.epitope_ref, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.positional_residues = Slot(uri=AK_SCHEMA.positional_residues, name="positional_residues", curie=AK_SCHEMA.curie('positional_residues'),
                   model_uri=AK_SCHEMA.positional_residues, domain=None, range=Optional[str])

slots.modifications = Slot(uri=AK_SCHEMA.modifications, name="modifications", curie=AK_SCHEMA.curie('modifications'),
                   model_uri=AK_SCHEMA.modifications, domain=None, range=Optional[str])

slots.mhc = Slot(uri=AK_SCHEMA.mhc, name="mhc", curie=AK_SCHEMA.curie('mhc'),
                   model_uri=AK_SCHEMA.mhc, domain=None, range=Optional[Union[str, MajorHistocompatibilityComplexAkcId]])

slots.mhc_ref = Slot(uri=AK_SCHEMA.mhc_ref, name="mhc_ref", curie=AK_SCHEMA.curie('mhc_ref'),
                   model_uri=AK_SCHEMA.mhc_ref, domain=None, range=Optional[Union[str, MHCRestrictionTermId]])

slots.epitope_name = Slot(uri=AK_SCHEMA.epitope_name, name="epitope_name", curie=AK_SCHEMA.curie('epitope_name'),
                   model_uri=AK_SCHEMA.epitope_name, domain=None, range=Optional[str])

slots.mhc_label = Slot(uri=AK_SCHEMA.mhc_label, name="mhc_label", curie=AK_SCHEMA.curie('mhc_label'),
                   model_uri=AK_SCHEMA.mhc_label, domain=None, range=Optional[str])

slots.mhc_class = Slot(uri=AK_SCHEMA.mhc_class, name="mhc_class", curie=AK_SCHEMA.curie('mhc_class'),
                   model_uri=AK_SCHEMA.mhc_class, domain=None, range=Optional[Union[str, "MhcClassEnum"]])

slots.tra_akc_id = Slot(uri=AK_SCHEMA.tra_akc_id, name="tra_akc_id", curie=AK_SCHEMA.curie('tra_akc_id'),
                   model_uri=AK_SCHEMA.tra_akc_id, domain=None, range=Optional[Union[str, CanonicalAlphaChainAkcId]])

slots.tra_sequence = Slot(uri=AK_SCHEMA.tra_sequence, name="tra_sequence", curie=AK_SCHEMA.curie('tra_sequence'),
                   model_uri=AK_SCHEMA.tra_sequence, domain=None, range=Optional[str])

slots.tra_sequence_aa = Slot(uri=AK_SCHEMA.tra_sequence_aa, name="tra_sequence_aa", curie=AK_SCHEMA.curie('tra_sequence_aa'),
                   model_uri=AK_SCHEMA.tra_sequence_aa, domain=None, range=Optional[str])

slots.tra_v_call = Slot(uri=AK_SCHEMA.tra_v_call, name="tra_v_call", curie=AK_SCHEMA.curie('tra_v_call'),
                   model_uri=AK_SCHEMA.tra_v_call, domain=None, range=Optional[str])

slots.tra_v_gene = Slot(uri=AK_SCHEMA.tra_v_gene, name="tra_v_gene", curie=AK_SCHEMA.curie('tra_v_gene'),
                   model_uri=AK_SCHEMA.tra_v_gene, domain=None, range=Optional[str])

slots.tra_v_subgroup = Slot(uri=AK_SCHEMA.tra_v_subgroup, name="tra_v_subgroup", curie=AK_SCHEMA.curie('tra_v_subgroup'),
                   model_uri=AK_SCHEMA.tra_v_subgroup, domain=None, range=Optional[str])

slots.tra_j_call = Slot(uri=AK_SCHEMA.tra_j_call, name="tra_j_call", curie=AK_SCHEMA.curie('tra_j_call'),
                   model_uri=AK_SCHEMA.tra_j_call, domain=None, range=Optional[str])

slots.tra_j_gene = Slot(uri=AK_SCHEMA.tra_j_gene, name="tra_j_gene", curie=AK_SCHEMA.curie('tra_j_gene'),
                   model_uri=AK_SCHEMA.tra_j_gene, domain=None, range=Optional[str])

slots.tra_j_subgroup = Slot(uri=AK_SCHEMA.tra_j_subgroup, name="tra_j_subgroup", curie=AK_SCHEMA.curie('tra_j_subgroup'),
                   model_uri=AK_SCHEMA.tra_j_subgroup, domain=None, range=Optional[str])

slots.tra_c_call = Slot(uri=AK_SCHEMA.tra_c_call, name="tra_c_call", curie=AK_SCHEMA.curie('tra_c_call'),
                   model_uri=AK_SCHEMA.tra_c_call, domain=None, range=Optional[str])

slots.tra_junction_aa = Slot(uri=AK_SCHEMA.tra_junction_aa, name="tra_junction_aa", curie=AK_SCHEMA.curie('tra_junction_aa'),
                   model_uri=AK_SCHEMA.tra_junction_aa, domain=None, range=Optional[str])

slots.tra_cdr1_aa = Slot(uri=AK_SCHEMA.tra_cdr1_aa, name="tra_cdr1_aa", curie=AK_SCHEMA.curie('tra_cdr1_aa'),
                   model_uri=AK_SCHEMA.tra_cdr1_aa, domain=None, range=Optional[str])

slots.tra_cdr2_aa = Slot(uri=AK_SCHEMA.tra_cdr2_aa, name="tra_cdr2_aa", curie=AK_SCHEMA.curie('tra_cdr2_aa'),
                   model_uri=AK_SCHEMA.tra_cdr2_aa, domain=None, range=Optional[str])

slots.trb_akc_id = Slot(uri=AK_SCHEMA.trb_akc_id, name="trb_akc_id", curie=AK_SCHEMA.curie('trb_akc_id'),
                   model_uri=AK_SCHEMA.trb_akc_id, domain=None, range=Optional[Union[str, CanonicalBetaChainAkcId]])

slots.trb_sequence = Slot(uri=AK_SCHEMA.trb_sequence, name="trb_sequence", curie=AK_SCHEMA.curie('trb_sequence'),
                   model_uri=AK_SCHEMA.trb_sequence, domain=None, range=Optional[str])

slots.trb_sequence_aa = Slot(uri=AK_SCHEMA.trb_sequence_aa, name="trb_sequence_aa", curie=AK_SCHEMA.curie('trb_sequence_aa'),
                   model_uri=AK_SCHEMA.trb_sequence_aa, domain=None, range=Optional[str])

slots.trb_v_call = Slot(uri=AK_SCHEMA.trb_v_call, name="trb_v_call", curie=AK_SCHEMA.curie('trb_v_call'),
                   model_uri=AK_SCHEMA.trb_v_call, domain=None, range=Optional[str])

slots.trb_v_gene = Slot(uri=AK_SCHEMA.trb_v_gene, name="trb_v_gene", curie=AK_SCHEMA.curie('trb_v_gene'),
                   model_uri=AK_SCHEMA.trb_v_gene, domain=None, range=Optional[str])

slots.trb_v_subgroup = Slot(uri=AK_SCHEMA.trb_v_subgroup, name="trb_v_subgroup", curie=AK_SCHEMA.curie('trb_v_subgroup'),
                   model_uri=AK_SCHEMA.trb_v_subgroup, domain=None, range=Optional[str])

slots.trb_d_call = Slot(uri=AK_SCHEMA.trb_d_call, name="trb_d_call", curie=AK_SCHEMA.curie('trb_d_call'),
                   model_uri=AK_SCHEMA.trb_d_call, domain=None, range=Optional[str])

slots.trb_j_call = Slot(uri=AK_SCHEMA.trb_j_call, name="trb_j_call", curie=AK_SCHEMA.curie('trb_j_call'),
                   model_uri=AK_SCHEMA.trb_j_call, domain=None, range=Optional[str])

slots.trb_j_gene = Slot(uri=AK_SCHEMA.trb_j_gene, name="trb_j_gene", curie=AK_SCHEMA.curie('trb_j_gene'),
                   model_uri=AK_SCHEMA.trb_j_gene, domain=None, range=Optional[str])

slots.trb_j_subgroup = Slot(uri=AK_SCHEMA.trb_j_subgroup, name="trb_j_subgroup", curie=AK_SCHEMA.curie('trb_j_subgroup'),
                   model_uri=AK_SCHEMA.trb_j_subgroup, domain=None, range=Optional[str])

slots.trb_c_call = Slot(uri=AK_SCHEMA.trb_c_call, name="trb_c_call", curie=AK_SCHEMA.curie('trb_c_call'),
                   model_uri=AK_SCHEMA.trb_c_call, domain=None, range=Optional[str])

slots.trb_junction_aa = Slot(uri=AK_SCHEMA.trb_junction_aa, name="trb_junction_aa", curie=AK_SCHEMA.curie('trb_junction_aa'),
                   model_uri=AK_SCHEMA.trb_junction_aa, domain=None, range=Optional[str])

slots.trb_cdr1_aa = Slot(uri=AK_SCHEMA.trb_cdr1_aa, name="trb_cdr1_aa", curie=AK_SCHEMA.curie('trb_cdr1_aa'),
                   model_uri=AK_SCHEMA.trb_cdr1_aa, domain=None, range=Optional[str])

slots.trb_cdr2_aa = Slot(uri=AK_SCHEMA.trb_cdr2_aa, name="trb_cdr2_aa", curie=AK_SCHEMA.curie('trb_cdr2_aa'),
                   model_uri=AK_SCHEMA.trb_cdr2_aa, domain=None, range=Optional[str])

slots.trd_akc_id = Slot(uri=AK_SCHEMA.trd_akc_id, name="trd_akc_id", curie=AK_SCHEMA.curie('trd_akc_id'),
                   model_uri=AK_SCHEMA.trd_akc_id, domain=None, range=Optional[Union[str, CanonicalDeltaChainAkcId]])

slots.trd_sequence = Slot(uri=AK_SCHEMA.trd_sequence, name="trd_sequence", curie=AK_SCHEMA.curie('trd_sequence'),
                   model_uri=AK_SCHEMA.trd_sequence, domain=None, range=Optional[str])

slots.trd_sequence_aa = Slot(uri=AK_SCHEMA.trd_sequence_aa, name="trd_sequence_aa", curie=AK_SCHEMA.curie('trd_sequence_aa'),
                   model_uri=AK_SCHEMA.trd_sequence_aa, domain=None, range=Optional[str])

slots.trd_v_call = Slot(uri=AK_SCHEMA.trd_v_call, name="trd_v_call", curie=AK_SCHEMA.curie('trd_v_call'),
                   model_uri=AK_SCHEMA.trd_v_call, domain=None, range=Optional[str])

slots.trd_v_gene = Slot(uri=AK_SCHEMA.trd_v_gene, name="trd_v_gene", curie=AK_SCHEMA.curie('trd_v_gene'),
                   model_uri=AK_SCHEMA.trd_v_gene, domain=None, range=Optional[str])

slots.trd_v_subgroup = Slot(uri=AK_SCHEMA.trd_v_subgroup, name="trd_v_subgroup", curie=AK_SCHEMA.curie('trd_v_subgroup'),
                   model_uri=AK_SCHEMA.trd_v_subgroup, domain=None, range=Optional[str])

slots.trd_d_call = Slot(uri=AK_SCHEMA.trd_d_call, name="trd_d_call", curie=AK_SCHEMA.curie('trd_d_call'),
                   model_uri=AK_SCHEMA.trd_d_call, domain=None, range=Optional[str])

slots.trd_j_call = Slot(uri=AK_SCHEMA.trd_j_call, name="trd_j_call", curie=AK_SCHEMA.curie('trd_j_call'),
                   model_uri=AK_SCHEMA.trd_j_call, domain=None, range=Optional[str])

slots.trd_j_gene = Slot(uri=AK_SCHEMA.trd_j_gene, name="trd_j_gene", curie=AK_SCHEMA.curie('trd_j_gene'),
                   model_uri=AK_SCHEMA.trd_j_gene, domain=None, range=Optional[str])

slots.trd_j_subgroup = Slot(uri=AK_SCHEMA.trd_j_subgroup, name="trd_j_subgroup", curie=AK_SCHEMA.curie('trd_j_subgroup'),
                   model_uri=AK_SCHEMA.trd_j_subgroup, domain=None, range=Optional[str])

slots.trd_c_call = Slot(uri=AK_SCHEMA.trd_c_call, name="trd_c_call", curie=AK_SCHEMA.curie('trd_c_call'),
                   model_uri=AK_SCHEMA.trd_c_call, domain=None, range=Optional[str])

slots.trd_junction_aa = Slot(uri=AK_SCHEMA.trd_junction_aa, name="trd_junction_aa", curie=AK_SCHEMA.curie('trd_junction_aa'),
                   model_uri=AK_SCHEMA.trd_junction_aa, domain=None, range=Optional[str])

slots.trd_cdr1_aa = Slot(uri=AK_SCHEMA.trd_cdr1_aa, name="trd_cdr1_aa", curie=AK_SCHEMA.curie('trd_cdr1_aa'),
                   model_uri=AK_SCHEMA.trd_cdr1_aa, domain=None, range=Optional[str])

slots.trd_cdr2_aa = Slot(uri=AK_SCHEMA.trd_cdr2_aa, name="trd_cdr2_aa", curie=AK_SCHEMA.curie('trd_cdr2_aa'),
                   model_uri=AK_SCHEMA.trd_cdr2_aa, domain=None, range=Optional[str])

slots.trg_akc_id = Slot(uri=AK_SCHEMA.trg_akc_id, name="trg_akc_id", curie=AK_SCHEMA.curie('trg_akc_id'),
                   model_uri=AK_SCHEMA.trg_akc_id, domain=None, range=Optional[Union[str, CanonicalGammaChainAkcId]])

slots.trg_sequence = Slot(uri=AK_SCHEMA.trg_sequence, name="trg_sequence", curie=AK_SCHEMA.curie('trg_sequence'),
                   model_uri=AK_SCHEMA.trg_sequence, domain=None, range=Optional[str])

slots.trg_sequence_aa = Slot(uri=AK_SCHEMA.trg_sequence_aa, name="trg_sequence_aa", curie=AK_SCHEMA.curie('trg_sequence_aa'),
                   model_uri=AK_SCHEMA.trg_sequence_aa, domain=None, range=Optional[str])

slots.trg_v_call = Slot(uri=AK_SCHEMA.trg_v_call, name="trg_v_call", curie=AK_SCHEMA.curie('trg_v_call'),
                   model_uri=AK_SCHEMA.trg_v_call, domain=None, range=Optional[str])

slots.trg_v_gene = Slot(uri=AK_SCHEMA.trg_v_gene, name="trg_v_gene", curie=AK_SCHEMA.curie('trg_v_gene'),
                   model_uri=AK_SCHEMA.trg_v_gene, domain=None, range=Optional[str])

slots.trg_v_subgroup = Slot(uri=AK_SCHEMA.trg_v_subgroup, name="trg_v_subgroup", curie=AK_SCHEMA.curie('trg_v_subgroup'),
                   model_uri=AK_SCHEMA.trg_v_subgroup, domain=None, range=Optional[str])

slots.trg_j_call = Slot(uri=AK_SCHEMA.trg_j_call, name="trg_j_call", curie=AK_SCHEMA.curie('trg_j_call'),
                   model_uri=AK_SCHEMA.trg_j_call, domain=None, range=Optional[str])

slots.trg_j_gene = Slot(uri=AK_SCHEMA.trg_j_gene, name="trg_j_gene", curie=AK_SCHEMA.curie('trg_j_gene'),
                   model_uri=AK_SCHEMA.trg_j_gene, domain=None, range=Optional[str])

slots.trg_j_subgroup = Slot(uri=AK_SCHEMA.trg_j_subgroup, name="trg_j_subgroup", curie=AK_SCHEMA.curie('trg_j_subgroup'),
                   model_uri=AK_SCHEMA.trg_j_subgroup, domain=None, range=Optional[str])

slots.trg_c_call = Slot(uri=AK_SCHEMA.trg_c_call, name="trg_c_call", curie=AK_SCHEMA.curie('trg_c_call'),
                   model_uri=AK_SCHEMA.trg_c_call, domain=None, range=Optional[str])

slots.trg_junction_aa = Slot(uri=AK_SCHEMA.trg_junction_aa, name="trg_junction_aa", curie=AK_SCHEMA.curie('trg_junction_aa'),
                   model_uri=AK_SCHEMA.trg_junction_aa, domain=None, range=Optional[str])

slots.trg_cdr1_aa = Slot(uri=AK_SCHEMA.trg_cdr1_aa, name="trg_cdr1_aa", curie=AK_SCHEMA.curie('trg_cdr1_aa'),
                   model_uri=AK_SCHEMA.trg_cdr1_aa, domain=None, range=Optional[str])

slots.trg_cdr2_aa = Slot(uri=AK_SCHEMA.trg_cdr2_aa, name="trg_cdr2_aa", curie=AK_SCHEMA.curie('trg_cdr2_aa'),
                   model_uri=AK_SCHEMA.trg_cdr2_aa, domain=None, range=Optional[str])

slots.igh_akc_id = Slot(uri=AK_SCHEMA.igh_akc_id, name="igh_akc_id", curie=AK_SCHEMA.curie('igh_akc_id'),
                   model_uri=AK_SCHEMA.igh_akc_id, domain=None, range=Optional[Union[str, CanonicalHeavyChainAkcId]])

slots.igh_sequence = Slot(uri=AK_SCHEMA.igh_sequence, name="igh_sequence", curie=AK_SCHEMA.curie('igh_sequence'),
                   model_uri=AK_SCHEMA.igh_sequence, domain=None, range=Optional[str])

slots.igh_sequence_aa = Slot(uri=AK_SCHEMA.igh_sequence_aa, name="igh_sequence_aa", curie=AK_SCHEMA.curie('igh_sequence_aa'),
                   model_uri=AK_SCHEMA.igh_sequence_aa, domain=None, range=Optional[str])

slots.igh_v_call = Slot(uri=AK_SCHEMA.igh_v_call, name="igh_v_call", curie=AK_SCHEMA.curie('igh_v_call'),
                   model_uri=AK_SCHEMA.igh_v_call, domain=None, range=Optional[str])

slots.igh_v_gene = Slot(uri=AK_SCHEMA.igh_v_gene, name="igh_v_gene", curie=AK_SCHEMA.curie('igh_v_gene'),
                   model_uri=AK_SCHEMA.igh_v_gene, domain=None, range=Optional[str])

slots.igh_v_subgroup = Slot(uri=AK_SCHEMA.igh_v_subgroup, name="igh_v_subgroup", curie=AK_SCHEMA.curie('igh_v_subgroup'),
                   model_uri=AK_SCHEMA.igh_v_subgroup, domain=None, range=Optional[str])

slots.igh_d_call = Slot(uri=AK_SCHEMA.igh_d_call, name="igh_d_call", curie=AK_SCHEMA.curie('igh_d_call'),
                   model_uri=AK_SCHEMA.igh_d_call, domain=None, range=Optional[str])

slots.igh_j_call = Slot(uri=AK_SCHEMA.igh_j_call, name="igh_j_call", curie=AK_SCHEMA.curie('igh_j_call'),
                   model_uri=AK_SCHEMA.igh_j_call, domain=None, range=Optional[str])

slots.igh_j_gene = Slot(uri=AK_SCHEMA.igh_j_gene, name="igh_j_gene", curie=AK_SCHEMA.curie('igh_j_gene'),
                   model_uri=AK_SCHEMA.igh_j_gene, domain=None, range=Optional[str])

slots.igh_j_subgroup = Slot(uri=AK_SCHEMA.igh_j_subgroup, name="igh_j_subgroup", curie=AK_SCHEMA.curie('igh_j_subgroup'),
                   model_uri=AK_SCHEMA.igh_j_subgroup, domain=None, range=Optional[str])

slots.igh_c_call = Slot(uri=AK_SCHEMA.igh_c_call, name="igh_c_call", curie=AK_SCHEMA.curie('igh_c_call'),
                   model_uri=AK_SCHEMA.igh_c_call, domain=None, range=Optional[str])

slots.igh_junction_aa = Slot(uri=AK_SCHEMA.igh_junction_aa, name="igh_junction_aa", curie=AK_SCHEMA.curie('igh_junction_aa'),
                   model_uri=AK_SCHEMA.igh_junction_aa, domain=None, range=Optional[str])

slots.igh_cdr1_aa = Slot(uri=AK_SCHEMA.igh_cdr1_aa, name="igh_cdr1_aa", curie=AK_SCHEMA.curie('igh_cdr1_aa'),
                   model_uri=AK_SCHEMA.igh_cdr1_aa, domain=None, range=Optional[str])

slots.igh_cdr2_aa = Slot(uri=AK_SCHEMA.igh_cdr2_aa, name="igh_cdr2_aa", curie=AK_SCHEMA.curie('igh_cdr2_aa'),
                   model_uri=AK_SCHEMA.igh_cdr2_aa, domain=None, range=Optional[str])

slots.igk_akc_id = Slot(uri=AK_SCHEMA.igk_akc_id, name="igk_akc_id", curie=AK_SCHEMA.curie('igk_akc_id'),
                   model_uri=AK_SCHEMA.igk_akc_id, domain=None, range=Optional[Union[str, CanonicalKappaChainAkcId]])

slots.igk_sequence = Slot(uri=AK_SCHEMA.igk_sequence, name="igk_sequence", curie=AK_SCHEMA.curie('igk_sequence'),
                   model_uri=AK_SCHEMA.igk_sequence, domain=None, range=Optional[str])

slots.igk_sequence_aa = Slot(uri=AK_SCHEMA.igk_sequence_aa, name="igk_sequence_aa", curie=AK_SCHEMA.curie('igk_sequence_aa'),
                   model_uri=AK_SCHEMA.igk_sequence_aa, domain=None, range=Optional[str])

slots.igk_v_call = Slot(uri=AK_SCHEMA.igk_v_call, name="igk_v_call", curie=AK_SCHEMA.curie('igk_v_call'),
                   model_uri=AK_SCHEMA.igk_v_call, domain=None, range=Optional[str])

slots.igk_v_gene = Slot(uri=AK_SCHEMA.igk_v_gene, name="igk_v_gene", curie=AK_SCHEMA.curie('igk_v_gene'),
                   model_uri=AK_SCHEMA.igk_v_gene, domain=None, range=Optional[str])

slots.igk_v_subgroup = Slot(uri=AK_SCHEMA.igk_v_subgroup, name="igk_v_subgroup", curie=AK_SCHEMA.curie('igk_v_subgroup'),
                   model_uri=AK_SCHEMA.igk_v_subgroup, domain=None, range=Optional[str])

slots.igk_j_call = Slot(uri=AK_SCHEMA.igk_j_call, name="igk_j_call", curie=AK_SCHEMA.curie('igk_j_call'),
                   model_uri=AK_SCHEMA.igk_j_call, domain=None, range=Optional[str])

slots.igk_j_gene = Slot(uri=AK_SCHEMA.igk_j_gene, name="igk_j_gene", curie=AK_SCHEMA.curie('igk_j_gene'),
                   model_uri=AK_SCHEMA.igk_j_gene, domain=None, range=Optional[str])

slots.igk_j_subgroup = Slot(uri=AK_SCHEMA.igk_j_subgroup, name="igk_j_subgroup", curie=AK_SCHEMA.curie('igk_j_subgroup'),
                   model_uri=AK_SCHEMA.igk_j_subgroup, domain=None, range=Optional[str])

slots.igk_c_call = Slot(uri=AK_SCHEMA.igk_c_call, name="igk_c_call", curie=AK_SCHEMA.curie('igk_c_call'),
                   model_uri=AK_SCHEMA.igk_c_call, domain=None, range=Optional[str])

slots.igk_junction_aa = Slot(uri=AK_SCHEMA.igk_junction_aa, name="igk_junction_aa", curie=AK_SCHEMA.curie('igk_junction_aa'),
                   model_uri=AK_SCHEMA.igk_junction_aa, domain=None, range=Optional[str])

slots.igk_cdr1_aa = Slot(uri=AK_SCHEMA.igk_cdr1_aa, name="igk_cdr1_aa", curie=AK_SCHEMA.curie('igk_cdr1_aa'),
                   model_uri=AK_SCHEMA.igk_cdr1_aa, domain=None, range=Optional[str])

slots.igk_cdr2_aa = Slot(uri=AK_SCHEMA.igk_cdr2_aa, name="igk_cdr2_aa", curie=AK_SCHEMA.curie('igk_cdr2_aa'),
                   model_uri=AK_SCHEMA.igk_cdr2_aa, domain=None, range=Optional[str])

slots.igl_akc_id = Slot(uri=AK_SCHEMA.igl_akc_id, name="igl_akc_id", curie=AK_SCHEMA.curie('igl_akc_id'),
                   model_uri=AK_SCHEMA.igl_akc_id, domain=None, range=Optional[Union[str, CanonicalLambdaChainAkcId]])

slots.igl_sequence = Slot(uri=AK_SCHEMA.igl_sequence, name="igl_sequence", curie=AK_SCHEMA.curie('igl_sequence'),
                   model_uri=AK_SCHEMA.igl_sequence, domain=None, range=Optional[str])

slots.igl_sequence_aa = Slot(uri=AK_SCHEMA.igl_sequence_aa, name="igl_sequence_aa", curie=AK_SCHEMA.curie('igl_sequence_aa'),
                   model_uri=AK_SCHEMA.igl_sequence_aa, domain=None, range=Optional[str])

slots.igl_v_call = Slot(uri=AK_SCHEMA.igl_v_call, name="igl_v_call", curie=AK_SCHEMA.curie('igl_v_call'),
                   model_uri=AK_SCHEMA.igl_v_call, domain=None, range=Optional[str])

slots.igl_v_gene = Slot(uri=AK_SCHEMA.igl_v_gene, name="igl_v_gene", curie=AK_SCHEMA.curie('igl_v_gene'),
                   model_uri=AK_SCHEMA.igl_v_gene, domain=None, range=Optional[str])

slots.igl_v_subgroup = Slot(uri=AK_SCHEMA.igl_v_subgroup, name="igl_v_subgroup", curie=AK_SCHEMA.curie('igl_v_subgroup'),
                   model_uri=AK_SCHEMA.igl_v_subgroup, domain=None, range=Optional[str])

slots.igl_j_call = Slot(uri=AK_SCHEMA.igl_j_call, name="igl_j_call", curie=AK_SCHEMA.curie('igl_j_call'),
                   model_uri=AK_SCHEMA.igl_j_call, domain=None, range=Optional[str])

slots.igl_j_gene = Slot(uri=AK_SCHEMA.igl_j_gene, name="igl_j_gene", curie=AK_SCHEMA.curie('igl_j_gene'),
                   model_uri=AK_SCHEMA.igl_j_gene, domain=None, range=Optional[str])

slots.igl_j_subgroup = Slot(uri=AK_SCHEMA.igl_j_subgroup, name="igl_j_subgroup", curie=AK_SCHEMA.curie('igl_j_subgroup'),
                   model_uri=AK_SCHEMA.igl_j_subgroup, domain=None, range=Optional[str])

slots.igl_c_call = Slot(uri=AK_SCHEMA.igl_c_call, name="igl_c_call", curie=AK_SCHEMA.curie('igl_c_call'),
                   model_uri=AK_SCHEMA.igl_c_call, domain=None, range=Optional[str])

slots.igl_junction_aa = Slot(uri=AK_SCHEMA.igl_junction_aa, name="igl_junction_aa", curie=AK_SCHEMA.curie('igl_junction_aa'),
                   model_uri=AK_SCHEMA.igl_junction_aa, domain=None, range=Optional[str])

slots.igl_cdr1_aa = Slot(uri=AK_SCHEMA.igl_cdr1_aa, name="igl_cdr1_aa", curie=AK_SCHEMA.curie('igl_cdr1_aa'),
                   model_uri=AK_SCHEMA.igl_cdr1_aa, domain=None, range=Optional[str])

slots.igl_cdr2_aa = Slot(uri=AK_SCHEMA.igl_cdr2_aa, name="igl_cdr2_aa", curie=AK_SCHEMA.curie('igl_cdr2_aa'),
                   model_uri=AK_SCHEMA.igl_cdr2_aa, domain=None, range=Optional[str])

slots.chain_domain = Slot(uri=AK_SCHEMA.chain_domain, name="chain_domain", curie=AK_SCHEMA.curie('chain_domain'),
                   model_uri=AK_SCHEMA.chain_domain, domain=None, range=Optional[Union[str, ChainAkcId]])

slots.chain_codomain = Slot(uri=AK_SCHEMA.chain_codomain, name="chain_codomain", curie=AK_SCHEMA.curie('chain_codomain'),
                   model_uri=AK_SCHEMA.chain_codomain, domain=None, range=Optional[Union[str, ChainAkcId]])

slots.chain_similarity_type = Slot(uri=RDF.type, name="chain_similarity_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.chain_similarity_type, domain=None, range=Optional[Union[str, "ChainSimilarityTypeEnum"]])

slots.host_species = Slot(uri=AK_SCHEMA.host_species, name="host_species", curie=AK_SCHEMA.curie('host_species'),
                   model_uri=AK_SCHEMA.host_species, domain=None, range=Optional[Union[str, TaxonomicSpeciesTermId]])

slots.receptor_key = Slot(uri=AK_SCHEMA.receptor_key, name="receptor_key", curie=AK_SCHEMA.curie('receptor_key'),
                   model_uri=AK_SCHEMA.receptor_key, domain=None, range=Optional[Union[str, "ReceptorKeyEnum"]])

slots.num_of_complexes = Slot(uri=AK_SCHEMA.num_of_complexes, name="num_of_complexes", curie=AK_SCHEMA.curie('num_of_complexes'),
                   model_uri=AK_SCHEMA.num_of_complexes, domain=None, range=Optional[int])

slots.num_of_receptors = Slot(uri=AK_SCHEMA.num_of_receptors, name="num_of_receptors", curie=AK_SCHEMA.curie('num_of_receptors'),
                   model_uri=AK_SCHEMA.num_of_receptors, domain=None, range=Optional[int])

slots.num_of_paired_chains = Slot(uri=AK_SCHEMA.num_of_paired_chains, name="num_of_paired_chains", curie=AK_SCHEMA.curie('num_of_paired_chains'),
                   model_uri=AK_SCHEMA.num_of_paired_chains, domain=None, range=Optional[int])

slots.num_of_alpha_chains = Slot(uri=AK_SCHEMA.num_of_alpha_chains, name="num_of_alpha_chains", curie=AK_SCHEMA.curie('num_of_alpha_chains'),
                   model_uri=AK_SCHEMA.num_of_alpha_chains, domain=None, range=Optional[int])

slots.num_of_beta_chains = Slot(uri=AK_SCHEMA.num_of_beta_chains, name="num_of_beta_chains", curie=AK_SCHEMA.curie('num_of_beta_chains'),
                   model_uri=AK_SCHEMA.num_of_beta_chains, domain=None, range=Optional[int])

slots.num_of_gamma_chains = Slot(uri=AK_SCHEMA.num_of_gamma_chains, name="num_of_gamma_chains", curie=AK_SCHEMA.curie('num_of_gamma_chains'),
                   model_uri=AK_SCHEMA.num_of_gamma_chains, domain=None, range=Optional[int])

slots.num_of_delta_chains = Slot(uri=AK_SCHEMA.num_of_delta_chains, name="num_of_delta_chains", curie=AK_SCHEMA.curie('num_of_delta_chains'),
                   model_uri=AK_SCHEMA.num_of_delta_chains, domain=None, range=Optional[int])

slots.num_of_heavy_chains = Slot(uri=AK_SCHEMA.num_of_heavy_chains, name="num_of_heavy_chains", curie=AK_SCHEMA.curie('num_of_heavy_chains'),
                   model_uri=AK_SCHEMA.num_of_heavy_chains, domain=None, range=Optional[int])

slots.num_of_kappa_chains = Slot(uri=AK_SCHEMA.num_of_kappa_chains, name="num_of_kappa_chains", curie=AK_SCHEMA.curie('num_of_kappa_chains'),
                   model_uri=AK_SCHEMA.num_of_kappa_chains, domain=None, range=Optional[int])

slots.num_of_lambda_chains = Slot(uri=AK_SCHEMA.num_of_lambda_chains, name="num_of_lambda_chains", curie=AK_SCHEMA.curie('num_of_lambda_chains'),
                   model_uri=AK_SCHEMA.num_of_lambda_chains, domain=None, range=Optional[int])

slots.num_of_antigens = Slot(uri=AK_SCHEMA.num_of_antigens, name="num_of_antigens", curie=AK_SCHEMA.curie('num_of_antigens'),
                   model_uri=AK_SCHEMA.num_of_antigens, domain=None, range=Optional[int])

slots.num_of_epitopes = Slot(uri=AK_SCHEMA.num_of_epitopes, name="num_of_epitopes", curie=AK_SCHEMA.curie('num_of_epitopes'),
                   model_uri=AK_SCHEMA.num_of_epitopes, domain=None, range=Optional[int])

slots.num_of_epitope_antigens = Slot(uri=AK_SCHEMA.num_of_epitope_antigens, name="num_of_epitope_antigens", curie=AK_SCHEMA.curie('num_of_epitope_antigens'),
                   model_uri=AK_SCHEMA.num_of_epitope_antigens, domain=None, range=Optional[int])

slots.num_of_assays = Slot(uri=AK_SCHEMA.num_of_assays, name="num_of_assays", curie=AK_SCHEMA.curie('num_of_assays'),
                   model_uri=AK_SCHEMA.num_of_assays, domain=None, range=Optional[int])

slots.num_of_investigations = Slot(uri=AK_SCHEMA.num_of_investigations, name="num_of_investigations", curie=AK_SCHEMA.curie('num_of_investigations'),
                   model_uri=AK_SCHEMA.num_of_investigations, domain=None, range=Optional[int])

slots.num_of_participants = Slot(uri=AK_SCHEMA.num_of_participants, name="num_of_participants", curie=AK_SCHEMA.curie('num_of_participants'),
                   model_uri=AK_SCHEMA.num_of_participants, domain=None, range=Optional[int])

slots.num_of_humans = Slot(uri=AK_SCHEMA.num_of_humans, name="num_of_humans", curie=AK_SCHEMA.curie('num_of_humans'),
                   model_uri=AK_SCHEMA.num_of_humans, domain=None, range=Optional[int])

slots.num_of_mice = Slot(uri=AK_SCHEMA.num_of_mice, name="num_of_mice", curie=AK_SCHEMA.curie('num_of_mice'),
                   model_uri=AK_SCHEMA.num_of_mice, domain=None, range=Optional[int])

slots.num_of_specimens = Slot(uri=AK_SCHEMA.num_of_specimens, name="num_of_specimens", curie=AK_SCHEMA.curie('num_of_specimens'),
                   model_uri=AK_SCHEMA.num_of_specimens, domain=None, range=Optional[int])

slots.time_point_label = Slot(uri=AK_SCHEMA.time_point_label, name="time_point_label", curie=AK_SCHEMA.curie('time_point_label'),
                   model_uri=AK_SCHEMA.time_point_label, domain=None, range=Optional[str])

slots.time_point_value = Slot(uri=AK_SCHEMA.time_point_value, name="time_point_value", curie=AK_SCHEMA.curie('time_point_value'),
                   model_uri=AK_SCHEMA.time_point_value, domain=None, range=Optional[float])

slots.time_point_unit = Slot(uri=AK_SCHEMA.time_point_unit, name="time_point_unit", curie=AK_SCHEMA.curie('time_point_unit'),
                   model_uri=AK_SCHEMA.time_point_unit, domain=None, range=Optional[Union[str, "TimePointUnitOntology"]])

slots.acknowledgement_id = Slot(uri=AK_SCHEMA.acknowledgement_id, name="acknowledgement_id", curie=AK_SCHEMA.curie('acknowledgement_id'),
                   model_uri=AK_SCHEMA.acknowledgement_id, domain=None, range=Optional[str])

slots.individual_full_name = Slot(uri=AK_SCHEMA.individual_full_name, name="individual_full_name", curie=AK_SCHEMA.curie('individual_full_name'),
                   model_uri=AK_SCHEMA.individual_full_name, domain=None, range=Optional[str])

slots.institution_name = Slot(uri=AK_SCHEMA.institution_name, name="institution_name", curie=AK_SCHEMA.curie('institution_name'),
                   model_uri=AK_SCHEMA.institution_name, domain=None, range=Optional[str])

slots.orcid_id = Slot(uri=AK_SCHEMA.orcid_id, name="orcid_id", curie=AK_SCHEMA.curie('orcid_id'),
                   model_uri=AK_SCHEMA.orcid_id, domain=None, range=Optional[str])

slots.sequence_id = Slot(uri=AK_SCHEMA.sequence_id, name="sequence_id", curie=AK_SCHEMA.curie('sequence_id'),
                   model_uri=AK_SCHEMA.sequence_id, domain=None, range=Optional[str])

slots.derivation = Slot(uri=AK_SCHEMA.derivation, name="derivation", curie=AK_SCHEMA.curie('derivation'),
                   model_uri=AK_SCHEMA.derivation, domain=None, range=Optional[Union[str, "DerivationEnum"]])

slots.observation_type = Slot(uri=RDF.type, name="observation_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.observation_type, domain=None, range=Optional[Union[str, "ObservationTypeEnum"]])

slots.curation = Slot(uri=AK_SCHEMA.curation, name="curation", curie=AK_SCHEMA.curie('curation'),
                   model_uri=AK_SCHEMA.curation, domain=None, range=Optional[str])

slots.repository_name = Slot(uri=AK_SCHEMA.repository_name, name="repository_name", curie=AK_SCHEMA.curie('repository_name'),
                   model_uri=AK_SCHEMA.repository_name, domain=None, range=Optional[str])

slots.repository_ref = Slot(uri=AK_SCHEMA.repository_ref, name="repository_ref", curie=AK_SCHEMA.curie('repository_ref'),
                   model_uri=AK_SCHEMA.repository_ref, domain=None, range=Optional[str])

slots.deposited_version = Slot(uri=AK_SCHEMA.deposited_version, name="deposited_version", curie=AK_SCHEMA.curie('deposited_version'),
                   model_uri=AK_SCHEMA.deposited_version, domain=None, range=Optional[str])

slots.sequence_start = Slot(uri=AK_SCHEMA.sequence_start, name="sequence_start", curie=AK_SCHEMA.curie('sequence_start'),
                   model_uri=AK_SCHEMA.sequence_start, domain=None, range=Optional[int])

slots.sequence_end = Slot(uri=AK_SCHEMA.sequence_end, name="sequence_end", curie=AK_SCHEMA.curie('sequence_end'),
                   model_uri=AK_SCHEMA.sequence_end, domain=None, range=Optional[int])

slots.patch_no = Slot(uri=AK_SCHEMA.patch_no, name="patch_no", curie=AK_SCHEMA.curie('patch_no'),
                   model_uri=AK_SCHEMA.patch_no, domain=None, range=Optional[str])

slots.gff_seqid = Slot(uri=AK_SCHEMA.gff_seqid, name="gff_seqid", curie=AK_SCHEMA.curie('gff_seqid'),
                   model_uri=AK_SCHEMA.gff_seqid, domain=None, range=Optional[str])

slots.gff_start = Slot(uri=AK_SCHEMA.gff_start, name="gff_start", curie=AK_SCHEMA.curie('gff_start'),
                   model_uri=AK_SCHEMA.gff_start, domain=None, range=Optional[int])

slots.gff_end = Slot(uri=AK_SCHEMA.gff_end, name="gff_end", curie=AK_SCHEMA.curie('gff_end'),
                   model_uri=AK_SCHEMA.gff_end, domain=None, range=Optional[int])

slots.strand = Slot(uri=AK_SCHEMA.strand, name="strand", curie=AK_SCHEMA.curie('strand'),
                   model_uri=AK_SCHEMA.strand, domain=None, range=Optional[Union[str, "StrandEnum"]])

slots.sequence_delineation_id = Slot(uri=AK_SCHEMA.sequence_delineation_id, name="sequence_delineation_id", curie=AK_SCHEMA.curie('sequence_delineation_id'),
                   model_uri=AK_SCHEMA.sequence_delineation_id, domain=None, range=Optional[str])

slots.delineation_scheme = Slot(uri=AK_SCHEMA.delineation_scheme, name="delineation_scheme", curie=AK_SCHEMA.curie('delineation_scheme'),
                   model_uri=AK_SCHEMA.delineation_scheme, domain=None, range=Optional[str])

slots.unaligned_sequence = Slot(uri=AK_SCHEMA.unaligned_sequence, name="unaligned_sequence", curie=AK_SCHEMA.curie('unaligned_sequence'),
                   model_uri=AK_SCHEMA.unaligned_sequence, domain=None, range=Optional[str])

slots.aligned_sequence = Slot(uri=AK_SCHEMA.aligned_sequence, name="aligned_sequence", curie=AK_SCHEMA.curie('aligned_sequence'),
                   model_uri=AK_SCHEMA.aligned_sequence, domain=None, range=Optional[str])

slots.fwr1_start = Slot(uri=AK_SCHEMA.fwr1_start, name="fwr1_start", curie=AK_SCHEMA.curie('fwr1_start'),
                   model_uri=AK_SCHEMA.fwr1_start, domain=None, range=Optional[int])

slots.fwr1_end = Slot(uri=AK_SCHEMA.fwr1_end, name="fwr1_end", curie=AK_SCHEMA.curie('fwr1_end'),
                   model_uri=AK_SCHEMA.fwr1_end, domain=None, range=Optional[int])

slots.cdr1_start = Slot(uri=AK_SCHEMA.cdr1_start, name="cdr1_start", curie=AK_SCHEMA.curie('cdr1_start'),
                   model_uri=AK_SCHEMA.cdr1_start, domain=None, range=Optional[int])

slots.cdr1_end = Slot(uri=AK_SCHEMA.cdr1_end, name="cdr1_end", curie=AK_SCHEMA.curie('cdr1_end'),
                   model_uri=AK_SCHEMA.cdr1_end, domain=None, range=Optional[int])

slots.fwr2_start = Slot(uri=AK_SCHEMA.fwr2_start, name="fwr2_start", curie=AK_SCHEMA.curie('fwr2_start'),
                   model_uri=AK_SCHEMA.fwr2_start, domain=None, range=Optional[int])

slots.fwr2_end = Slot(uri=AK_SCHEMA.fwr2_end, name="fwr2_end", curie=AK_SCHEMA.curie('fwr2_end'),
                   model_uri=AK_SCHEMA.fwr2_end, domain=None, range=Optional[int])

slots.cdr2_start = Slot(uri=AK_SCHEMA.cdr2_start, name="cdr2_start", curie=AK_SCHEMA.curie('cdr2_start'),
                   model_uri=AK_SCHEMA.cdr2_start, domain=None, range=Optional[int])

slots.cdr2_end = Slot(uri=AK_SCHEMA.cdr2_end, name="cdr2_end", curie=AK_SCHEMA.curie('cdr2_end'),
                   model_uri=AK_SCHEMA.cdr2_end, domain=None, range=Optional[int])

slots.fwr3_start = Slot(uri=AK_SCHEMA.fwr3_start, name="fwr3_start", curie=AK_SCHEMA.curie('fwr3_start'),
                   model_uri=AK_SCHEMA.fwr3_start, domain=None, range=Optional[int])

slots.fwr3_end = Slot(uri=AK_SCHEMA.fwr3_end, name="fwr3_end", curie=AK_SCHEMA.curie('fwr3_end'),
                   model_uri=AK_SCHEMA.fwr3_end, domain=None, range=Optional[int])

slots.cdr3_start = Slot(uri=AK_SCHEMA.cdr3_start, name="cdr3_start", curie=AK_SCHEMA.curie('cdr3_start'),
                   model_uri=AK_SCHEMA.cdr3_start, domain=None, range=Optional[int])

slots.alignment_labels = Slot(uri=AK_SCHEMA.alignment_labels, name="alignment_labels", curie=AK_SCHEMA.curie('alignment_labels'),
                   model_uri=AK_SCHEMA.alignment_labels, domain=None, range=Optional[Union[str, List[str]]])

slots.allele_description_id = Slot(uri=AK_SCHEMA.allele_description_id, name="allele_description_id", curie=AK_SCHEMA.curie('allele_description_id'),
                   model_uri=AK_SCHEMA.allele_description_id, domain=None, range=Optional[str])

slots.allele_description_ref = Slot(uri=AK_SCHEMA.allele_description_ref, name="allele_description_ref", curie=AK_SCHEMA.curie('allele_description_ref'),
                   model_uri=AK_SCHEMA.allele_description_ref, domain=None, range=Optional[str])

slots.maintainer = Slot(uri=AK_SCHEMA.maintainer, name="maintainer", curie=AK_SCHEMA.curie('maintainer'),
                   model_uri=AK_SCHEMA.maintainer, domain=None, range=Optional[str])

slots.acknowledgements = Slot(uri=AK_SCHEMA.acknowledgements, name="acknowledgements", curie=AK_SCHEMA.curie('acknowledgements'),
                   model_uri=AK_SCHEMA.acknowledgements, domain=None, range=Optional[Union[Dict[Union[str, AcknowledgementAcknowledgementId], Union[dict, Acknowledgement]], List[Union[dict, Acknowledgement]]]])

slots.lab_address = Slot(uri=AK_SCHEMA.lab_address, name="lab_address", curie=AK_SCHEMA.curie('lab_address'),
                   model_uri=AK_SCHEMA.lab_address, domain=None, range=Optional[str])

slots.release_version = Slot(uri=AK_SCHEMA.release_version, name="release_version", curie=AK_SCHEMA.curie('release_version'),
                   model_uri=AK_SCHEMA.release_version, domain=None, range=Optional[int])

slots.release_date = Slot(uri=AK_SCHEMA.release_date, name="release_date", curie=AK_SCHEMA.curie('release_date'),
                   model_uri=AK_SCHEMA.release_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.release_description = Slot(uri=AK_SCHEMA.release_description, name="release_description", curie=AK_SCHEMA.curie('release_description'),
                   model_uri=AK_SCHEMA.release_description, domain=None, range=Optional[str])

slots.label = Slot(uri=AK_SCHEMA.label, name="label", curie=AK_SCHEMA.curie('label'),
                   model_uri=AK_SCHEMA.label, domain=None, range=Optional[str])

slots.coding_sequence = Slot(uri=AK_SCHEMA.coding_sequence, name="coding_sequence", curie=AK_SCHEMA.curie('coding_sequence'),
                   model_uri=AK_SCHEMA.coding_sequence, domain=None, range=Optional[str])

slots.aliases = Slot(uri=AK_SCHEMA.aliases, name="aliases", curie=AK_SCHEMA.curie('aliases'),
                   model_uri=AK_SCHEMA.aliases, domain=None, range=Optional[Union[str, List[str]]])

slots.locus = Slot(uri=AK_SCHEMA.locus, name="locus", curie=AK_SCHEMA.curie('locus'),
                   model_uri=AK_SCHEMA.locus, domain=None, range=Optional[Union[str, "LocusEnum"]])

slots.chromosome = Slot(uri=AK_SCHEMA.chromosome, name="chromosome", curie=AK_SCHEMA.curie('chromosome'),
                   model_uri=AK_SCHEMA.chromosome, domain=None, range=Optional[int])

slots.sequence_type = Slot(uri=RDF.type, name="sequence_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.sequence_type, domain=None, range=Optional[Union[str, "SequenceTypeEnum"]])

slots.functional = Slot(uri=AK_SCHEMA.functional, name="functional", curie=AK_SCHEMA.curie('functional'),
                   model_uri=AK_SCHEMA.functional, domain=None, range=Optional[Union[bool, Bool]])

slots.inference_type = Slot(uri=RDF.type, name="inference_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.inference_type, domain=None, range=Optional[Union[str, "InferenceTypeEnum"]])

slots.species = Slot(uri=AK_SCHEMA.species, name="species", curie=AK_SCHEMA.curie('species'),
                   model_uri=AK_SCHEMA.species, domain=None, range=Optional[Union[str, "SpeciesOntology"]])

slots.species_subgroup = Slot(uri=AK_SCHEMA.species_subgroup, name="species_subgroup", curie=AK_SCHEMA.curie('species_subgroup'),
                   model_uri=AK_SCHEMA.species_subgroup, domain=None, range=Optional[str])

slots.species_subgroup_type = Slot(uri=RDF.type, name="species_subgroup_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.species_subgroup_type, domain=None, range=Optional[Union[str, "SpeciesSubgroupTypeEnum"]])

slots.status = Slot(uri=AK_SCHEMA.status, name="status", curie=AK_SCHEMA.curie('status'),
                   model_uri=AK_SCHEMA.status, domain=None, range=Optional[Union[str, "StatusEnum"]])

slots.subgroup_designation = Slot(uri=AK_SCHEMA.subgroup_designation, name="subgroup_designation", curie=AK_SCHEMA.curie('subgroup_designation'),
                   model_uri=AK_SCHEMA.subgroup_designation, domain=None, range=Optional[str])

slots.gene_designation = Slot(uri=AK_SCHEMA.gene_designation, name="gene_designation", curie=AK_SCHEMA.curie('gene_designation'),
                   model_uri=AK_SCHEMA.gene_designation, domain=None, range=Optional[str])

slots.allele_designation = Slot(uri=AK_SCHEMA.allele_designation, name="allele_designation", curie=AK_SCHEMA.curie('allele_designation'),
                   model_uri=AK_SCHEMA.allele_designation, domain=None, range=Optional[str])

slots.allele_similarity_cluster_designation = Slot(uri=AK_SCHEMA.allele_similarity_cluster_designation, name="allele_similarity_cluster_designation", curie=AK_SCHEMA.curie('allele_similarity_cluster_designation'),
                   model_uri=AK_SCHEMA.allele_similarity_cluster_designation, domain=None, range=Optional[str])

slots.allele_similarity_cluster_member_id = Slot(uri=AK_SCHEMA.allele_similarity_cluster_member_id, name="allele_similarity_cluster_member_id", curie=AK_SCHEMA.curie('allele_similarity_cluster_member_id'),
                   model_uri=AK_SCHEMA.allele_similarity_cluster_member_id, domain=None, range=Optional[str])

slots.j_codon_frame = Slot(uri=AK_SCHEMA.j_codon_frame, name="j_codon_frame", curie=AK_SCHEMA.curie('j_codon_frame'),
                   model_uri=AK_SCHEMA.j_codon_frame, domain=None, range=Optional[Union[str, "JCodonFrameEnum"]])

slots.gene_start = Slot(uri=AK_SCHEMA.gene_start, name="gene_start", curie=AK_SCHEMA.curie('gene_start'),
                   model_uri=AK_SCHEMA.gene_start, domain=None, range=Optional[int])

slots.gene_end = Slot(uri=AK_SCHEMA.gene_end, name="gene_end", curie=AK_SCHEMA.curie('gene_end'),
                   model_uri=AK_SCHEMA.gene_end, domain=None, range=Optional[int])

slots.utr_5_prime_start = Slot(uri=AK_SCHEMA.utr_5_prime_start, name="utr_5_prime_start", curie=AK_SCHEMA.curie('utr_5_prime_start'),
                   model_uri=AK_SCHEMA.utr_5_prime_start, domain=None, range=Optional[int])

slots.utr_5_prime_end = Slot(uri=AK_SCHEMA.utr_5_prime_end, name="utr_5_prime_end", curie=AK_SCHEMA.curie('utr_5_prime_end'),
                   model_uri=AK_SCHEMA.utr_5_prime_end, domain=None, range=Optional[int])

slots.leader_1_start = Slot(uri=AK_SCHEMA.leader_1_start, name="leader_1_start", curie=AK_SCHEMA.curie('leader_1_start'),
                   model_uri=AK_SCHEMA.leader_1_start, domain=None, range=Optional[int])

slots.leader_1_end = Slot(uri=AK_SCHEMA.leader_1_end, name="leader_1_end", curie=AK_SCHEMA.curie('leader_1_end'),
                   model_uri=AK_SCHEMA.leader_1_end, domain=None, range=Optional[int])

slots.leader_2_start = Slot(uri=AK_SCHEMA.leader_2_start, name="leader_2_start", curie=AK_SCHEMA.curie('leader_2_start'),
                   model_uri=AK_SCHEMA.leader_2_start, domain=None, range=Optional[int])

slots.leader_2_end = Slot(uri=AK_SCHEMA.leader_2_end, name="leader_2_end", curie=AK_SCHEMA.curie('leader_2_end'),
                   model_uri=AK_SCHEMA.leader_2_end, domain=None, range=Optional[int])

slots.v_rs_start = Slot(uri=AK_SCHEMA.v_rs_start, name="v_rs_start", curie=AK_SCHEMA.curie('v_rs_start'),
                   model_uri=AK_SCHEMA.v_rs_start, domain=None, range=Optional[int])

slots.v_rs_end = Slot(uri=AK_SCHEMA.v_rs_end, name="v_rs_end", curie=AK_SCHEMA.curie('v_rs_end'),
                   model_uri=AK_SCHEMA.v_rs_end, domain=None, range=Optional[int])

slots.d_rs_3_prime_start = Slot(uri=AK_SCHEMA.d_rs_3_prime_start, name="d_rs_3_prime_start", curie=AK_SCHEMA.curie('d_rs_3_prime_start'),
                   model_uri=AK_SCHEMA.d_rs_3_prime_start, domain=None, range=Optional[int])

slots.d_rs_3_prime_end = Slot(uri=AK_SCHEMA.d_rs_3_prime_end, name="d_rs_3_prime_end", curie=AK_SCHEMA.curie('d_rs_3_prime_end'),
                   model_uri=AK_SCHEMA.d_rs_3_prime_end, domain=None, range=Optional[int])

slots.d_rs_5_prime_start = Slot(uri=AK_SCHEMA.d_rs_5_prime_start, name="d_rs_5_prime_start", curie=AK_SCHEMA.curie('d_rs_5_prime_start'),
                   model_uri=AK_SCHEMA.d_rs_5_prime_start, domain=None, range=Optional[int])

slots.d_rs_5_prime_end = Slot(uri=AK_SCHEMA.d_rs_5_prime_end, name="d_rs_5_prime_end", curie=AK_SCHEMA.curie('d_rs_5_prime_end'),
                   model_uri=AK_SCHEMA.d_rs_5_prime_end, domain=None, range=Optional[int])

slots.j_cdr3_end = Slot(uri=AK_SCHEMA.j_cdr3_end, name="j_cdr3_end", curie=AK_SCHEMA.curie('j_cdr3_end'),
                   model_uri=AK_SCHEMA.j_cdr3_end, domain=None, range=Optional[int])

slots.j_rs_start = Slot(uri=AK_SCHEMA.j_rs_start, name="j_rs_start", curie=AK_SCHEMA.curie('j_rs_start'),
                   model_uri=AK_SCHEMA.j_rs_start, domain=None, range=Optional[int])

slots.j_rs_end = Slot(uri=AK_SCHEMA.j_rs_end, name="j_rs_end", curie=AK_SCHEMA.curie('j_rs_end'),
                   model_uri=AK_SCHEMA.j_rs_end, domain=None, range=Optional[int])

slots.j_donor_splice = Slot(uri=AK_SCHEMA.j_donor_splice, name="j_donor_splice", curie=AK_SCHEMA.curie('j_donor_splice'),
                   model_uri=AK_SCHEMA.j_donor_splice, domain=None, range=Optional[int])

slots.v_gene_delineations = Slot(uri=AK_SCHEMA.v_gene_delineations, name="v_gene_delineations", curie=AK_SCHEMA.curie('v_gene_delineations'),
                   model_uri=AK_SCHEMA.v_gene_delineations, domain=None, range=Optional[Union[Dict[Union[str, SequenceDelineationVSequenceDelineationId], Union[dict, SequenceDelineationV]], List[Union[dict, SequenceDelineationV]]]])

slots.unrearranged_support = Slot(uri=AK_SCHEMA.unrearranged_support, name="unrearranged_support", curie=AK_SCHEMA.curie('unrearranged_support'),
                   model_uri=AK_SCHEMA.unrearranged_support, domain=None, range=Optional[Union[Dict[Union[str, UnrearrangedSequenceSequenceId], Union[dict, UnrearrangedSequence]], List[Union[dict, UnrearrangedSequence]]]])

slots.rearranged_support = Slot(uri=AK_SCHEMA.rearranged_support, name="rearranged_support", curie=AK_SCHEMA.curie('rearranged_support'),
                   model_uri=AK_SCHEMA.rearranged_support, domain=None, range=Optional[Union[Dict[Union[str, RearrangedSequenceSequenceId], Union[dict, RearrangedSequence]], List[Union[dict, RearrangedSequence]]]])

slots.paralogs = Slot(uri=AK_SCHEMA.paralogs, name="paralogs", curie=AK_SCHEMA.curie('paralogs'),
                   model_uri=AK_SCHEMA.paralogs, domain=None, range=Optional[Union[str, List[str]]])

slots.curational_tags = Slot(uri=AK_SCHEMA.curational_tags, name="curational_tags", curie=AK_SCHEMA.curie('curational_tags'),
                   model_uri=AK_SCHEMA.curational_tags, domain=None, range=Optional[Union[Union[str, "CurationalTagsEnum"], List[Union[str, "CurationalTagsEnum"]]]])

slots.germline_set_id = Slot(uri=AK_SCHEMA.germline_set_id, name="germline_set_id", curie=AK_SCHEMA.curie('germline_set_id'),
                   model_uri=AK_SCHEMA.germline_set_id, domain=None, range=Optional[str])

slots.author = Slot(uri=AK_SCHEMA.author, name="author", curie=AK_SCHEMA.curie('author'),
                   model_uri=AK_SCHEMA.author, domain=None, range=Optional[str])

slots.lab_name = Slot(uri=AK_SCHEMA.lab_name, name="lab_name", curie=AK_SCHEMA.curie('lab_name'),
                   model_uri=AK_SCHEMA.lab_name, domain=None, range=Optional[str])

slots.germline_set_name = Slot(uri=AK_SCHEMA.germline_set_name, name="germline_set_name", curie=AK_SCHEMA.curie('germline_set_name'),
                   model_uri=AK_SCHEMA.germline_set_name, domain=None, range=Optional[str])

slots.germline_set_ref = Slot(uri=AK_SCHEMA.germline_set_ref, name="germline_set_ref", curie=AK_SCHEMA.curie('germline_set_ref'),
                   model_uri=AK_SCHEMA.germline_set_ref, domain=None, range=Optional[str])

slots.pub_ids = Slot(uri=AK_SCHEMA.pub_ids, name="pub_ids", curie=AK_SCHEMA.curie('pub_ids'),
                   model_uri=AK_SCHEMA.pub_ids, domain=None, range=Optional[str])

slots.allele_descriptions = Slot(uri=AK_SCHEMA.allele_descriptions, name="allele_descriptions", curie=AK_SCHEMA.curie('allele_descriptions'),
                   model_uri=AK_SCHEMA.allele_descriptions, domain=None, range=Optional[Union[Dict[Union[str, AlleleDescriptionAlleleDescriptionId], Union[dict, AlleleDescription]], List[Union[dict, AlleleDescription]]]])

slots.receptor_genotype_set_id = Slot(uri=AK_SCHEMA.receptor_genotype_set_id, name="receptor_genotype_set_id", curie=AK_SCHEMA.curie('receptor_genotype_set_id'),
                   model_uri=AK_SCHEMA.receptor_genotype_set_id, domain=None, range=Optional[str])

slots.genotype_class_list = Slot(uri=AK_SCHEMA.genotype_class_list, name="genotype_class_list", curie=AK_SCHEMA.curie('genotype_class_list'),
                   model_uri=AK_SCHEMA.genotype_class_list, domain=None, range=Optional[Union[Dict[Union[str, GenotypeReceptorGenotypeId], Union[dict, Genotype]], List[Union[dict, Genotype]]]])

slots.receptor_genotype_id = Slot(uri=AK_SCHEMA.receptor_genotype_id, name="receptor_genotype_id", curie=AK_SCHEMA.curie('receptor_genotype_id'),
                   model_uri=AK_SCHEMA.receptor_genotype_id, domain=None, range=Optional[str])

slots.documented_alleles = Slot(uri=AK_SCHEMA.documented_alleles, name="documented_alleles", curie=AK_SCHEMA.curie('documented_alleles'),
                   model_uri=AK_SCHEMA.documented_alleles, domain=None, range=Optional[Union[Union[dict, DocumentedAllele], List[Union[dict, DocumentedAllele]]]])

slots.undocumented_alleles = Slot(uri=AK_SCHEMA.undocumented_alleles, name="undocumented_alleles", curie=AK_SCHEMA.curie('undocumented_alleles'),
                   model_uri=AK_SCHEMA.undocumented_alleles, domain=None, range=Optional[Union[Union[dict, UndocumentedAllele], List[Union[dict, UndocumentedAllele]]]])

slots.deleted_genes = Slot(uri=AK_SCHEMA.deleted_genes, name="deleted_genes", curie=AK_SCHEMA.curie('deleted_genes'),
                   model_uri=AK_SCHEMA.deleted_genes, domain=None, range=Optional[Union[Union[dict, DeletedGene], List[Union[dict, DeletedGene]]]])

slots.inference_process = Slot(uri=AK_SCHEMA.inference_process, name="inference_process", curie=AK_SCHEMA.curie('inference_process'),
                   model_uri=AK_SCHEMA.inference_process, domain=None, range=Optional[Union[str, "InferenceProcessEnum"]])

slots.phasing = Slot(uri=AK_SCHEMA.phasing, name="phasing", curie=AK_SCHEMA.curie('phasing'),
                   model_uri=AK_SCHEMA.phasing, domain=None, range=Optional[int])

slots.allele_name = Slot(uri=AK_SCHEMA.allele_name, name="allele_name", curie=AK_SCHEMA.curie('allele_name'),
                   model_uri=AK_SCHEMA.allele_name, domain=None, range=Optional[str])

slots.mhc_genotype_set_id = Slot(uri=AK_SCHEMA.mhc_genotype_set_id, name="mhc_genotype_set_id", curie=AK_SCHEMA.curie('mhc_genotype_set_id'),
                   model_uri=AK_SCHEMA.mhc_genotype_set_id, domain=None, range=Optional[str])

slots.mhc_genotype_list = Slot(uri=AK_SCHEMA.mhc_genotype_list, name="mhc_genotype_list", curie=AK_SCHEMA.curie('mhc_genotype_list'),
                   model_uri=AK_SCHEMA.mhc_genotype_list, domain=None, range=Optional[Union[Dict[Union[str, MHCGenotypeMhcGenotypeId], Union[dict, MHCGenotype]], List[Union[dict, MHCGenotype]]]])

slots.mhc_genotype_id = Slot(uri=AK_SCHEMA.mhc_genotype_id, name="mhc_genotype_id", curie=AK_SCHEMA.curie('mhc_genotype_id'),
                   model_uri=AK_SCHEMA.mhc_genotype_id, domain=None, range=Optional[str])

slots.mhc_alleles = Slot(uri=AK_SCHEMA.mhc_alleles, name="mhc_alleles", curie=AK_SCHEMA.curie('mhc_alleles'),
                   model_uri=AK_SCHEMA.mhc_alleles, domain=None, range=Optional[Union[Dict[Union[str, MHCAlleleAlleleDesignation], Union[dict, MHCAllele]], List[Union[dict, MHCAllele]]]])

slots.mhc_genotyping_method = Slot(uri=AK_SCHEMA.mhc_genotyping_method, name="mhc_genotyping_method", curie=AK_SCHEMA.curie('mhc_genotyping_method'),
                   model_uri=AK_SCHEMA.mhc_genotyping_method, domain=None, range=Optional[str])

slots.gene = Slot(uri=AK_SCHEMA.gene, name="gene", curie=AK_SCHEMA.curie('gene'),
                   model_uri=AK_SCHEMA.gene, domain=None, range=Optional[Union[str, "GeneOntology"]])

slots.reference_set_ref = Slot(uri=AK_SCHEMA.reference_set_ref, name="reference_set_ref", curie=AK_SCHEMA.curie('reference_set_ref'),
                   model_uri=AK_SCHEMA.reference_set_ref, domain=None, range=Optional[str])

slots.receptor_genotype_set = Slot(uri=AK_SCHEMA.receptor_genotype_set, name="receptor_genotype_set", curie=AK_SCHEMA.curie('receptor_genotype_set'),
                   model_uri=AK_SCHEMA.receptor_genotype_set, domain=None, range=Optional[Union[dict, GenotypeSet]])

slots.mhc_genotype_set = Slot(uri=AK_SCHEMA.mhc_genotype_set, name="mhc_genotype_set", curie=AK_SCHEMA.curie('mhc_genotype_set'),
                   model_uri=AK_SCHEMA.mhc_genotype_set, domain=None, range=Optional[Union[dict, MHCGenotypeSet]])

slots.study_id = Slot(uri=AK_SCHEMA.study_id, name="study_id", curie=AK_SCHEMA.curie('study_id'),
                   model_uri=AK_SCHEMA.study_id, domain=None, range=Optional[str])

slots.study_title = Slot(uri=AK_SCHEMA.study_title, name="study_title", curie=AK_SCHEMA.curie('study_title'),
                   model_uri=AK_SCHEMA.study_title, domain=None, range=Optional[str])

slots.study_type = Slot(uri=RDF.type, name="study_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.study_type, domain=None, range=Optional[Union[str, "StudyTypeOntology"]])

slots.study_description = Slot(uri=AK_SCHEMA.study_description, name="study_description", curie=AK_SCHEMA.curie('study_description'),
                   model_uri=AK_SCHEMA.study_description, domain=None, range=Optional[str])

slots.inclusion_exclusion_criteria = Slot(uri=AK_SCHEMA.inclusion_exclusion_criteria, name="inclusion_exclusion_criteria", curie=AK_SCHEMA.curie('inclusion_exclusion_criteria'),
                   model_uri=AK_SCHEMA.inclusion_exclusion_criteria, domain=None, range=Optional[str])

slots.grants = Slot(uri=AK_SCHEMA.grants, name="grants", curie=AK_SCHEMA.curie('grants'),
                   model_uri=AK_SCHEMA.grants, domain=None, range=Optional[str])

slots.study_contact = Slot(uri=AK_SCHEMA.study_contact, name="study_contact", curie=AK_SCHEMA.curie('study_contact'),
                   model_uri=AK_SCHEMA.study_contact, domain=None, range=Optional[str])

slots.collected_by = Slot(uri=AK_SCHEMA.collected_by, name="collected_by", curie=AK_SCHEMA.curie('collected_by'),
                   model_uri=AK_SCHEMA.collected_by, domain=None, range=Optional[str])

slots.submitted_by = Slot(uri=AK_SCHEMA.submitted_by, name="submitted_by", curie=AK_SCHEMA.curie('submitted_by'),
                   model_uri=AK_SCHEMA.submitted_by, domain=None, range=Optional[str])

slots.keywords_study = Slot(uri=AK_SCHEMA.keywords_study, name="keywords_study", curie=AK_SCHEMA.curie('keywords_study'),
                   model_uri=AK_SCHEMA.keywords_study, domain=None, range=Optional[Union[Union[str, "KeywordsStudyEnum"], List[Union[str, "KeywordsStudyEnum"]]]])

slots.adc_publish_date = Slot(uri=AK_SCHEMA.adc_publish_date, name="adc_publish_date", curie=AK_SCHEMA.curie('adc_publish_date'),
                   model_uri=AK_SCHEMA.adc_publish_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.adc_update_date = Slot(uri=AK_SCHEMA.adc_update_date, name="adc_update_date", curie=AK_SCHEMA.curie('adc_update_date'),
                   model_uri=AK_SCHEMA.adc_update_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.subject_id = Slot(uri=AK_SCHEMA.subject_id, name="subject_id", curie=AK_SCHEMA.curie('subject_id'),
                   model_uri=AK_SCHEMA.subject_id, domain=None, range=Optional[str])

slots.synthetic = Slot(uri=AK_SCHEMA.synthetic, name="synthetic", curie=AK_SCHEMA.curie('synthetic'),
                   model_uri=AK_SCHEMA.synthetic, domain=None, range=Optional[Union[bool, Bool]])

slots.sex = Slot(uri=AK_SCHEMA.sex, name="sex", curie=AK_SCHEMA.curie('sex'),
                   model_uri=AK_SCHEMA.sex, domain=None, range=Optional[Union[str, "SexEnum"]])

slots.age_min = Slot(uri=AK_SCHEMA.age_min, name="age_min", curie=AK_SCHEMA.curie('age_min'),
                   model_uri=AK_SCHEMA.age_min, domain=None, range=Optional[float])

slots.age_max = Slot(uri=AK_SCHEMA.age_max, name="age_max", curie=AK_SCHEMA.curie('age_max'),
                   model_uri=AK_SCHEMA.age_max, domain=None, range=Optional[float])

slots.age_unit = Slot(uri=AK_SCHEMA.age_unit, name="age_unit", curie=AK_SCHEMA.curie('age_unit'),
                   model_uri=AK_SCHEMA.age_unit, domain=None, range=Optional[Union[str, "AgeUnitOntology"]])

slots.age_event = Slot(uri=AK_SCHEMA.age_event, name="age_event", curie=AK_SCHEMA.curie('age_event'),
                   model_uri=AK_SCHEMA.age_event, domain=None, range=Optional[str])

slots.ancestry_population = Slot(uri=AK_SCHEMA.ancestry_population, name="ancestry_population", curie=AK_SCHEMA.curie('ancestry_population'),
                   model_uri=AK_SCHEMA.ancestry_population, domain=None, range=Optional[str])

slots.ethnicity = Slot(uri=AK_SCHEMA.ethnicity, name="ethnicity", curie=AK_SCHEMA.curie('ethnicity'),
                   model_uri=AK_SCHEMA.ethnicity, domain=None, range=Optional[str])

slots.race = Slot(uri=AK_SCHEMA.race, name="race", curie=AK_SCHEMA.curie('race'),
                   model_uri=AK_SCHEMA.race, domain=None, range=Optional[str])

slots.strain_name = Slot(uri=AK_SCHEMA.strain_name, name="strain_name", curie=AK_SCHEMA.curie('strain_name'),
                   model_uri=AK_SCHEMA.strain_name, domain=None, range=Optional[str])

slots.linked_subjects = Slot(uri=AK_SCHEMA.linked_subjects, name="linked_subjects", curie=AK_SCHEMA.curie('linked_subjects'),
                   model_uri=AK_SCHEMA.linked_subjects, domain=None, range=Optional[str])

slots.link_type = Slot(uri=RDF.type, name="link_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.link_type, domain=None, range=Optional[str])

slots.diagnosis = Slot(uri=AK_SCHEMA.diagnosis, name="diagnosis", curie=AK_SCHEMA.curie('diagnosis'),
                   model_uri=AK_SCHEMA.diagnosis, domain=None, range=Optional[Union[Union[dict, Diagnosis], List[Union[dict, Diagnosis]]]])

slots.genotype = Slot(uri=AK_SCHEMA.genotype, name="genotype", curie=AK_SCHEMA.curie('genotype'),
                   model_uri=AK_SCHEMA.genotype, domain=None, range=Optional[Union[dict, SubjectGenotype]])

slots.study_group_description = Slot(uri=AK_SCHEMA.study_group_description, name="study_group_description", curie=AK_SCHEMA.curie('study_group_description'),
                   model_uri=AK_SCHEMA.study_group_description, domain=None, range=Optional[str])

slots.disease_diagnosis = Slot(uri=AK_SCHEMA.disease_diagnosis, name="disease_diagnosis", curie=AK_SCHEMA.curie('disease_diagnosis'),
                   model_uri=AK_SCHEMA.disease_diagnosis, domain=None, range=Optional[Union[str, "DiseaseDiagnosisOntology"]])

slots.disease_length = Slot(uri=AK_SCHEMA.disease_length, name="disease_length", curie=AK_SCHEMA.curie('disease_length'),
                   model_uri=AK_SCHEMA.disease_length, domain=None, range=Optional[str])

slots.disease_stage = Slot(uri=AK_SCHEMA.disease_stage, name="disease_stage", curie=AK_SCHEMA.curie('disease_stage'),
                   model_uri=AK_SCHEMA.disease_stage, domain=None, range=Optional[str])

slots.prior_therapies = Slot(uri=AK_SCHEMA.prior_therapies, name="prior_therapies", curie=AK_SCHEMA.curie('prior_therapies'),
                   model_uri=AK_SCHEMA.prior_therapies, domain=None, range=Optional[str])

slots.immunogen = Slot(uri=AK_SCHEMA.immunogen, name="immunogen", curie=AK_SCHEMA.curie('immunogen'),
                   model_uri=AK_SCHEMA.immunogen, domain=None, range=Optional[str])

slots.intervention = Slot(uri=AK_SCHEMA.intervention, name="intervention", curie=AK_SCHEMA.curie('intervention'),
                   model_uri=AK_SCHEMA.intervention, domain=None, range=Optional[str])

slots.medical_history = Slot(uri=AK_SCHEMA.medical_history, name="medical_history", curie=AK_SCHEMA.curie('medical_history'),
                   model_uri=AK_SCHEMA.medical_history, domain=None, range=Optional[str])

slots.sample_id = Slot(uri=AK_SCHEMA.sample_id, name="sample_id", curie=AK_SCHEMA.curie('sample_id'),
                   model_uri=AK_SCHEMA.sample_id, domain=None, range=Optional[str])

slots.sample_type = Slot(uri=RDF.type, name="sample_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.sample_type, domain=None, range=Optional[str])

slots.tissue = Slot(uri=AK_SCHEMA.tissue, name="tissue", curie=AK_SCHEMA.curie('tissue'),
                   model_uri=AK_SCHEMA.tissue, domain=None, range=Optional[Union[str, "TissueOntology"]])

slots.anatomic_site = Slot(uri=AK_SCHEMA.anatomic_site, name="anatomic_site", curie=AK_SCHEMA.curie('anatomic_site'),
                   model_uri=AK_SCHEMA.anatomic_site, domain=None, range=Optional[str])

slots.disease_state_sample = Slot(uri=AK_SCHEMA.disease_state_sample, name="disease_state_sample", curie=AK_SCHEMA.curie('disease_state_sample'),
                   model_uri=AK_SCHEMA.disease_state_sample, domain=None, range=Optional[str])

slots.collection_time_point_relative = Slot(uri=AK_SCHEMA.collection_time_point_relative, name="collection_time_point_relative", curie=AK_SCHEMA.curie('collection_time_point_relative'),
                   model_uri=AK_SCHEMA.collection_time_point_relative, domain=None, range=Optional[float])

slots.collection_time_point_relative_unit = Slot(uri=AK_SCHEMA.collection_time_point_relative_unit, name="collection_time_point_relative_unit", curie=AK_SCHEMA.curie('collection_time_point_relative_unit'),
                   model_uri=AK_SCHEMA.collection_time_point_relative_unit, domain=None, range=Optional[Union[str, "CollectionTimePointRelativeUnitOntology"]])

slots.collection_time_point_reference = Slot(uri=AK_SCHEMA.collection_time_point_reference, name="collection_time_point_reference", curie=AK_SCHEMA.curie('collection_time_point_reference'),
                   model_uri=AK_SCHEMA.collection_time_point_reference, domain=None, range=Optional[str])

slots.biomaterial_provider = Slot(uri=AK_SCHEMA.biomaterial_provider, name="biomaterial_provider", curie=AK_SCHEMA.curie('biomaterial_provider'),
                   model_uri=AK_SCHEMA.biomaterial_provider, domain=None, range=Optional[str])

slots.tissue_processing = Slot(uri=AK_SCHEMA.tissue_processing, name="tissue_processing", curie=AK_SCHEMA.curie('tissue_processing'),
                   model_uri=AK_SCHEMA.tissue_processing, domain=None, range=Optional[str])

slots.cell_subset = Slot(uri=AK_SCHEMA.cell_subset, name="cell_subset", curie=AK_SCHEMA.curie('cell_subset'),
                   model_uri=AK_SCHEMA.cell_subset, domain=None, range=Optional[Union[str, "CellSubsetOntology"]])

slots.cell_phenotype = Slot(uri=AK_SCHEMA.cell_phenotype, name="cell_phenotype", curie=AK_SCHEMA.curie('cell_phenotype'),
                   model_uri=AK_SCHEMA.cell_phenotype, domain=None, range=Optional[str])

slots.cell_species = Slot(uri=AK_SCHEMA.cell_species, name="cell_species", curie=AK_SCHEMA.curie('cell_species'),
                   model_uri=AK_SCHEMA.cell_species, domain=None, range=Optional[Union[str, "CellSpeciesOntology"]])

slots.single_cell = Slot(uri=AK_SCHEMA.single_cell, name="single_cell", curie=AK_SCHEMA.curie('single_cell'),
                   model_uri=AK_SCHEMA.single_cell, domain=None, range=Optional[Union[bool, Bool]])

slots.cell_number = Slot(uri=AK_SCHEMA.cell_number, name="cell_number", curie=AK_SCHEMA.curie('cell_number'),
                   model_uri=AK_SCHEMA.cell_number, domain=None, range=Optional[int])

slots.cells_per_reaction = Slot(uri=AK_SCHEMA.cells_per_reaction, name="cells_per_reaction", curie=AK_SCHEMA.curie('cells_per_reaction'),
                   model_uri=AK_SCHEMA.cells_per_reaction, domain=None, range=Optional[int])

slots.cell_storage = Slot(uri=AK_SCHEMA.cell_storage, name="cell_storage", curie=AK_SCHEMA.curie('cell_storage'),
                   model_uri=AK_SCHEMA.cell_storage, domain=None, range=Optional[Union[bool, Bool]])

slots.cell_quality = Slot(uri=AK_SCHEMA.cell_quality, name="cell_quality", curie=AK_SCHEMA.curie('cell_quality'),
                   model_uri=AK_SCHEMA.cell_quality, domain=None, range=Optional[str])

slots.cell_isolation = Slot(uri=AK_SCHEMA.cell_isolation, name="cell_isolation", curie=AK_SCHEMA.curie('cell_isolation'),
                   model_uri=AK_SCHEMA.cell_isolation, domain=None, range=Optional[str])

slots.cell_processing_protocol = Slot(uri=AK_SCHEMA.cell_processing_protocol, name="cell_processing_protocol", curie=AK_SCHEMA.curie('cell_processing_protocol'),
                   model_uri=AK_SCHEMA.cell_processing_protocol, domain=None, range=Optional[str])

slots.pcr_target_locus = Slot(uri=AK_SCHEMA.pcr_target_locus, name="pcr_target_locus", curie=AK_SCHEMA.curie('pcr_target_locus'),
                   model_uri=AK_SCHEMA.pcr_target_locus, domain=None, range=Optional[Union[str, "PcrTargetLocusEnum"]])

slots.forward_pcr_primer_target_location = Slot(uri=AK_SCHEMA.forward_pcr_primer_target_location, name="forward_pcr_primer_target_location", curie=AK_SCHEMA.curie('forward_pcr_primer_target_location'),
                   model_uri=AK_SCHEMA.forward_pcr_primer_target_location, domain=None, range=Optional[str])

slots.reverse_pcr_primer_target_location = Slot(uri=AK_SCHEMA.reverse_pcr_primer_target_location, name="reverse_pcr_primer_target_location", curie=AK_SCHEMA.curie('reverse_pcr_primer_target_location'),
                   model_uri=AK_SCHEMA.reverse_pcr_primer_target_location, domain=None, range=Optional[str])

slots.template_class = Slot(uri=AK_SCHEMA.template_class, name="template_class", curie=AK_SCHEMA.curie('template_class'),
                   model_uri=AK_SCHEMA.template_class, domain=None, range=Optional[Union[str, "TemplateClassEnum"]])

slots.template_quality = Slot(uri=AK_SCHEMA.template_quality, name="template_quality", curie=AK_SCHEMA.curie('template_quality'),
                   model_uri=AK_SCHEMA.template_quality, domain=None, range=Optional[str])

slots.template_amount = Slot(uri=AK_SCHEMA.template_amount, name="template_amount", curie=AK_SCHEMA.curie('template_amount'),
                   model_uri=AK_SCHEMA.template_amount, domain=None, range=Optional[float])

slots.template_amount_unit = Slot(uri=AK_SCHEMA.template_amount_unit, name="template_amount_unit", curie=AK_SCHEMA.curie('template_amount_unit'),
                   model_uri=AK_SCHEMA.template_amount_unit, domain=None, range=Optional[Union[str, "TemplateAmountUnitOntology"]])

slots.library_generation_method = Slot(uri=AK_SCHEMA.library_generation_method, name="library_generation_method", curie=AK_SCHEMA.curie('library_generation_method'),
                   model_uri=AK_SCHEMA.library_generation_method, domain=None, range=Optional[Union[str, "LibraryGenerationMethodEnum"]])

slots.library_generation_protocol = Slot(uri=AK_SCHEMA.library_generation_protocol, name="library_generation_protocol", curie=AK_SCHEMA.curie('library_generation_protocol'),
                   model_uri=AK_SCHEMA.library_generation_protocol, domain=None, range=Optional[str])

slots.library_generation_kit_version = Slot(uri=AK_SCHEMA.library_generation_kit_version, name="library_generation_kit_version", curie=AK_SCHEMA.curie('library_generation_kit_version'),
                   model_uri=AK_SCHEMA.library_generation_kit_version, domain=None, range=Optional[str])

slots.pcr_target = Slot(uri=AK_SCHEMA.pcr_target, name="pcr_target", curie=AK_SCHEMA.curie('pcr_target'),
                   model_uri=AK_SCHEMA.pcr_target, domain=None, range=Optional[Union[Union[dict, PCRTarget], List[Union[dict, PCRTarget]]]])

slots.complete_sequences = Slot(uri=AK_SCHEMA.complete_sequences, name="complete_sequences", curie=AK_SCHEMA.curie('complete_sequences'),
                   model_uri=AK_SCHEMA.complete_sequences, domain=None, range=Optional[Union[str, "CompleteSequencesEnum"]])

slots.physical_linkage = Slot(uri=AK_SCHEMA.physical_linkage, name="physical_linkage", curie=AK_SCHEMA.curie('physical_linkage'),
                   model_uri=AK_SCHEMA.physical_linkage, domain=None, range=Optional[Union[str, "PhysicalLinkageEnum"]])

slots.sequencing_run_id = Slot(uri=AK_SCHEMA.sequencing_run_id, name="sequencing_run_id", curie=AK_SCHEMA.curie('sequencing_run_id'),
                   model_uri=AK_SCHEMA.sequencing_run_id, domain=None, range=Optional[str])

slots.total_reads_passing_qc_filter = Slot(uri=AK_SCHEMA.total_reads_passing_qc_filter, name="total_reads_passing_qc_filter", curie=AK_SCHEMA.curie('total_reads_passing_qc_filter'),
                   model_uri=AK_SCHEMA.total_reads_passing_qc_filter, domain=None, range=Optional[int])

slots.sequencing_platform = Slot(uri=AK_SCHEMA.sequencing_platform, name="sequencing_platform", curie=AK_SCHEMA.curie('sequencing_platform'),
                   model_uri=AK_SCHEMA.sequencing_platform, domain=None, range=Optional[str])

slots.sequencing_facility = Slot(uri=AK_SCHEMA.sequencing_facility, name="sequencing_facility", curie=AK_SCHEMA.curie('sequencing_facility'),
                   model_uri=AK_SCHEMA.sequencing_facility, domain=None, range=Optional[str])

slots.sequencing_run_date = Slot(uri=AK_SCHEMA.sequencing_run_date, name="sequencing_run_date", curie=AK_SCHEMA.curie('sequencing_run_date'),
                   model_uri=AK_SCHEMA.sequencing_run_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.sequencing_kit = Slot(uri=AK_SCHEMA.sequencing_kit, name="sequencing_kit", curie=AK_SCHEMA.curie('sequencing_kit'),
                   model_uri=AK_SCHEMA.sequencing_kit, domain=None, range=Optional[str])

slots.sequencing_files = Slot(uri=AK_SCHEMA.sequencing_files, name="sequencing_files", curie=AK_SCHEMA.curie('sequencing_files'),
                   model_uri=AK_SCHEMA.sequencing_files, domain=None, range=Optional[Union[dict, SequencingData]])

slots.sequencing_data_id = Slot(uri=AK_SCHEMA.sequencing_data_id, name="sequencing_data_id", curie=AK_SCHEMA.curie('sequencing_data_id'),
                   model_uri=AK_SCHEMA.sequencing_data_id, domain=None, range=Optional[str])

slots.file_type = Slot(uri=RDF.type, name="file_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.file_type, domain=None, range=Optional[Union[str, "FileTypeEnum"]])

slots.filename = Slot(uri=AK_SCHEMA.filename, name="filename", curie=AK_SCHEMA.curie('filename'),
                   model_uri=AK_SCHEMA.filename, domain=None, range=Optional[str])

slots.read_direction = Slot(uri=AK_SCHEMA.read_direction, name="read_direction", curie=AK_SCHEMA.curie('read_direction'),
                   model_uri=AK_SCHEMA.read_direction, domain=None, range=Optional[Union[str, "ReadDirectionEnum"]])

slots.read_length = Slot(uri=AK_SCHEMA.read_length, name="read_length", curie=AK_SCHEMA.curie('read_length'),
                   model_uri=AK_SCHEMA.read_length, domain=None, range=Optional[int])

slots.paired_filename = Slot(uri=AK_SCHEMA.paired_filename, name="paired_filename", curie=AK_SCHEMA.curie('paired_filename'),
                   model_uri=AK_SCHEMA.paired_filename, domain=None, range=Optional[str])

slots.paired_read_direction = Slot(uri=AK_SCHEMA.paired_read_direction, name="paired_read_direction", curie=AK_SCHEMA.curie('paired_read_direction'),
                   model_uri=AK_SCHEMA.paired_read_direction, domain=None, range=Optional[Union[str, "PairedReadDirectionEnum"]])

slots.paired_read_length = Slot(uri=AK_SCHEMA.paired_read_length, name="paired_read_length", curie=AK_SCHEMA.curie('paired_read_length'),
                   model_uri=AK_SCHEMA.paired_read_length, domain=None, range=Optional[int])

slots.index_filename = Slot(uri=AK_SCHEMA.index_filename, name="index_filename", curie=AK_SCHEMA.curie('index_filename'),
                   model_uri=AK_SCHEMA.index_filename, domain=None, range=Optional[str])

slots.index_length = Slot(uri=AK_SCHEMA.index_length, name="index_length", curie=AK_SCHEMA.curie('index_length'),
                   model_uri=AK_SCHEMA.index_length, domain=None, range=Optional[int])

slots.data_processing_id = Slot(uri=AK_SCHEMA.data_processing_id, name="data_processing_id", curie=AK_SCHEMA.curie('data_processing_id'),
                   model_uri=AK_SCHEMA.data_processing_id, domain=None, range=Optional[str])

slots.primary_annotation = Slot(uri=AK_SCHEMA.primary_annotation, name="primary_annotation", curie=AK_SCHEMA.curie('primary_annotation'),
                   model_uri=AK_SCHEMA.primary_annotation, domain=None, range=Optional[Union[bool, Bool]])

slots.software_versions = Slot(uri=AK_SCHEMA.software_versions, name="software_versions", curie=AK_SCHEMA.curie('software_versions'),
                   model_uri=AK_SCHEMA.software_versions, domain=None, range=Optional[str])

slots.paired_reads_assembly = Slot(uri=AK_SCHEMA.paired_reads_assembly, name="paired_reads_assembly", curie=AK_SCHEMA.curie('paired_reads_assembly'),
                   model_uri=AK_SCHEMA.paired_reads_assembly, domain=None, range=Optional[str])

slots.quality_thresholds = Slot(uri=AK_SCHEMA.quality_thresholds, name="quality_thresholds", curie=AK_SCHEMA.curie('quality_thresholds'),
                   model_uri=AK_SCHEMA.quality_thresholds, domain=None, range=Optional[str])

slots.primer_match_cutoffs = Slot(uri=AK_SCHEMA.primer_match_cutoffs, name="primer_match_cutoffs", curie=AK_SCHEMA.curie('primer_match_cutoffs'),
                   model_uri=AK_SCHEMA.primer_match_cutoffs, domain=None, range=Optional[str])

slots.collapsing_method = Slot(uri=AK_SCHEMA.collapsing_method, name="collapsing_method", curie=AK_SCHEMA.curie('collapsing_method'),
                   model_uri=AK_SCHEMA.collapsing_method, domain=None, range=Optional[str])

slots.data_processing_protocols = Slot(uri=AK_SCHEMA.data_processing_protocols, name="data_processing_protocols", curie=AK_SCHEMA.curie('data_processing_protocols'),
                   model_uri=AK_SCHEMA.data_processing_protocols, domain=None, range=Optional[str])

slots.data_processing_files = Slot(uri=AK_SCHEMA.data_processing_files, name="data_processing_files", curie=AK_SCHEMA.curie('data_processing_files'),
                   model_uri=AK_SCHEMA.data_processing_files, domain=None, range=Optional[Union[str, List[str]]])

slots.germline_database = Slot(uri=AK_SCHEMA.germline_database, name="germline_database", curie=AK_SCHEMA.curie('germline_database'),
                   model_uri=AK_SCHEMA.germline_database, domain=None, range=Optional[str])

slots.analysis_provenance_id = Slot(uri=AK_SCHEMA.analysis_provenance_id, name="analysis_provenance_id", curie=AK_SCHEMA.curie('analysis_provenance_id'),
                   model_uri=AK_SCHEMA.analysis_provenance_id, domain=None, range=Optional[str])

slots.repertoire_id = Slot(uri=AK_SCHEMA.repertoire_id, name="repertoire_id", curie=AK_SCHEMA.curie('repertoire_id'),
                   model_uri=AK_SCHEMA.repertoire_id, domain=None, range=Optional[str])

slots.repertoire_name = Slot(uri=AK_SCHEMA.repertoire_name, name="repertoire_name", curie=AK_SCHEMA.curie('repertoire_name'),
                   model_uri=AK_SCHEMA.repertoire_name, domain=None, range=Optional[str])

slots.repertoire_description = Slot(uri=AK_SCHEMA.repertoire_description, name="repertoire_description", curie=AK_SCHEMA.curie('repertoire_description'),
                   model_uri=AK_SCHEMA.repertoire_description, domain=None, range=Optional[str])

slots.study = Slot(uri=AK_SCHEMA.study, name="study", curie=AK_SCHEMA.curie('study'),
                   model_uri=AK_SCHEMA.study, domain=None, range=Optional[Union[dict, Study]])

slots.subject = Slot(uri=AK_SCHEMA.subject, name="subject", curie=AK_SCHEMA.curie('subject'),
                   model_uri=AK_SCHEMA.subject, domain=None, range=Optional[Union[dict, Subject]])

slots.sample = Slot(uri=AK_SCHEMA.sample, name="sample", curie=AK_SCHEMA.curie('sample'),
                   model_uri=AK_SCHEMA.sample, domain=None, range=Optional[Union[Dict[Union[str, SampleProcessingSampleProcessingId], Union[dict, SampleProcessing]], List[Union[dict, SampleProcessing]]]])

slots.data_processing = Slot(uri=AK_SCHEMA.data_processing, name="data_processing", curie=AK_SCHEMA.curie('data_processing'),
                   model_uri=AK_SCHEMA.data_processing, domain=None, range=Optional[Union[Dict[Union[str, DataProcessingDataProcessingId], Union[dict, DataProcessing]], List[Union[dict, DataProcessing]]]])

slots.time_point = Slot(uri=AK_SCHEMA.time_point, name="time_point", curie=AK_SCHEMA.curie('time_point'),
                   model_uri=AK_SCHEMA.time_point, domain=None, range=Optional[Union[dict, TimePoint]])

slots.repertoire_group_id = Slot(uri=AK_SCHEMA.repertoire_group_id, name="repertoire_group_id", curie=AK_SCHEMA.curie('repertoire_group_id'),
                   model_uri=AK_SCHEMA.repertoire_group_id, domain=None, range=Optional[str])

slots.repertoire_group_name = Slot(uri=AK_SCHEMA.repertoire_group_name, name="repertoire_group_name", curie=AK_SCHEMA.curie('repertoire_group_name'),
                   model_uri=AK_SCHEMA.repertoire_group_name, domain=None, range=Optional[str])

slots.repertoire_group_description = Slot(uri=AK_SCHEMA.repertoire_group_description, name="repertoire_group_description", curie=AK_SCHEMA.curie('repertoire_group_description'),
                   model_uri=AK_SCHEMA.repertoire_group_description, domain=None, range=Optional[str])

slots.repertoires = Slot(uri=AK_SCHEMA.repertoires, name="repertoires", curie=AK_SCHEMA.curie('repertoires'),
                   model_uri=AK_SCHEMA.repertoires, domain=None, range=Optional[Union[Union[dict, RepertoireFilter], List[Union[dict, RepertoireFilter]]]])

slots.segment = Slot(uri=AK_SCHEMA.segment, name="segment", curie=AK_SCHEMA.curie('segment'),
                   model_uri=AK_SCHEMA.segment, domain=None, range=Optional[str])

slots.rev_comp = Slot(uri=AK_SCHEMA.rev_comp, name="rev_comp", curie=AK_SCHEMA.curie('rev_comp'),
                   model_uri=AK_SCHEMA.rev_comp, domain=None, range=Optional[Union[bool, Bool]])

slots.call = Slot(uri=AK_SCHEMA.call, name="call", curie=AK_SCHEMA.curie('call'),
                   model_uri=AK_SCHEMA.call, domain=None, range=Optional[str])

slots.score = Slot(uri=AK_SCHEMA.score, name="score", curie=AK_SCHEMA.curie('score'),
                   model_uri=AK_SCHEMA.score, domain=None, range=Optional[float])

slots.identity = Slot(uri=AK_SCHEMA.identity, name="identity", curie=AK_SCHEMA.curie('identity'),
                   model_uri=AK_SCHEMA.identity, domain=None, range=Optional[float])

slots.support = Slot(uri=AK_SCHEMA.support, name="support", curie=AK_SCHEMA.curie('support'),
                   model_uri=AK_SCHEMA.support, domain=None, range=Optional[float])

slots.cigar = Slot(uri=AK_SCHEMA.cigar, name="cigar", curie=AK_SCHEMA.curie('cigar'),
                   model_uri=AK_SCHEMA.cigar, domain=None, range=Optional[str])

slots.germline_start = Slot(uri=AK_SCHEMA.germline_start, name="germline_start", curie=AK_SCHEMA.curie('germline_start'),
                   model_uri=AK_SCHEMA.germline_start, domain=None, range=Optional[int])

slots.germline_end = Slot(uri=AK_SCHEMA.germline_end, name="germline_end", curie=AK_SCHEMA.curie('germline_end'),
                   model_uri=AK_SCHEMA.germline_end, domain=None, range=Optional[int])

slots.rank = Slot(uri=AK_SCHEMA.rank, name="rank", curie=AK_SCHEMA.curie('rank'),
                   model_uri=AK_SCHEMA.rank, domain=None, range=Optional[int])

slots.quality = Slot(uri=AK_SCHEMA.quality, name="quality", curie=AK_SCHEMA.curie('quality'),
                   model_uri=AK_SCHEMA.quality, domain=None, range=Optional[str])

slots.sequence_aa = Slot(uri=AK_SCHEMA.sequence_aa, name="sequence_aa", curie=AK_SCHEMA.curie('sequence_aa'),
                   model_uri=AK_SCHEMA.sequence_aa, domain=None, range=Optional[str])

slots.productive = Slot(uri=AK_SCHEMA.productive, name="productive", curie=AK_SCHEMA.curie('productive'),
                   model_uri=AK_SCHEMA.productive, domain=None, range=Optional[Union[bool, Bool]])

slots.vj_in_frame = Slot(uri=AK_SCHEMA.vj_in_frame, name="vj_in_frame", curie=AK_SCHEMA.curie('vj_in_frame'),
                   model_uri=AK_SCHEMA.vj_in_frame, domain=None, range=Optional[Union[bool, Bool]])

slots.stop_codon = Slot(uri=AK_SCHEMA.stop_codon, name="stop_codon", curie=AK_SCHEMA.curie('stop_codon'),
                   model_uri=AK_SCHEMA.stop_codon, domain=None, range=Optional[Union[bool, Bool]])

slots.v_call = Slot(uri=AK_SCHEMA.v_call, name="v_call", curie=AK_SCHEMA.curie('v_call'),
                   model_uri=AK_SCHEMA.v_call, domain=None, range=Optional[str])

slots.d_call = Slot(uri=AK_SCHEMA.d_call, name="d_call", curie=AK_SCHEMA.curie('d_call'),
                   model_uri=AK_SCHEMA.d_call, domain=None, range=Optional[str])

slots.d2_call = Slot(uri=AK_SCHEMA.d2_call, name="d2_call", curie=AK_SCHEMA.curie('d2_call'),
                   model_uri=AK_SCHEMA.d2_call, domain=None, range=Optional[str])

slots.j_call = Slot(uri=AK_SCHEMA.j_call, name="j_call", curie=AK_SCHEMA.curie('j_call'),
                   model_uri=AK_SCHEMA.j_call, domain=None, range=Optional[str])

slots.c_call = Slot(uri=AK_SCHEMA.c_call, name="c_call", curie=AK_SCHEMA.curie('c_call'),
                   model_uri=AK_SCHEMA.c_call, domain=None, range=Optional[str])

slots.sequence_alignment = Slot(uri=AK_SCHEMA.sequence_alignment, name="sequence_alignment", curie=AK_SCHEMA.curie('sequence_alignment'),
                   model_uri=AK_SCHEMA.sequence_alignment, domain=None, range=Optional[str])

slots.quality_alignment = Slot(uri=AK_SCHEMA.quality_alignment, name="quality_alignment", curie=AK_SCHEMA.curie('quality_alignment'),
                   model_uri=AK_SCHEMA.quality_alignment, domain=None, range=Optional[str])

slots.sequence_alignment_aa = Slot(uri=AK_SCHEMA.sequence_alignment_aa, name="sequence_alignment_aa", curie=AK_SCHEMA.curie('sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.sequence_alignment_aa, domain=None, range=Optional[str])

slots.germline_alignment = Slot(uri=AK_SCHEMA.germline_alignment, name="germline_alignment", curie=AK_SCHEMA.curie('germline_alignment'),
                   model_uri=AK_SCHEMA.germline_alignment, domain=None, range=Optional[str])

slots.germline_alignment_aa = Slot(uri=AK_SCHEMA.germline_alignment_aa, name="germline_alignment_aa", curie=AK_SCHEMA.curie('germline_alignment_aa'),
                   model_uri=AK_SCHEMA.germline_alignment_aa, domain=None, range=Optional[str])

slots.junction = Slot(uri=AK_SCHEMA.junction, name="junction", curie=AK_SCHEMA.curie('junction'),
                   model_uri=AK_SCHEMA.junction, domain=None, range=Optional[str])

slots.junction_aa = Slot(uri=AK_SCHEMA.junction_aa, name="junction_aa", curie=AK_SCHEMA.curie('junction_aa'),
                   model_uri=AK_SCHEMA.junction_aa, domain=None, range=Optional[str])

slots.np1 = Slot(uri=AK_SCHEMA.np1, name="np1", curie=AK_SCHEMA.curie('np1'),
                   model_uri=AK_SCHEMA.np1, domain=None, range=Optional[str])

slots.np1_aa = Slot(uri=AK_SCHEMA.np1_aa, name="np1_aa", curie=AK_SCHEMA.curie('np1_aa'),
                   model_uri=AK_SCHEMA.np1_aa, domain=None, range=Optional[str])

slots.np2 = Slot(uri=AK_SCHEMA.np2, name="np2", curie=AK_SCHEMA.curie('np2'),
                   model_uri=AK_SCHEMA.np2, domain=None, range=Optional[str])

slots.np2_aa = Slot(uri=AK_SCHEMA.np2_aa, name="np2_aa", curie=AK_SCHEMA.curie('np2_aa'),
                   model_uri=AK_SCHEMA.np2_aa, domain=None, range=Optional[str])

slots.np3 = Slot(uri=AK_SCHEMA.np3, name="np3", curie=AK_SCHEMA.curie('np3'),
                   model_uri=AK_SCHEMA.np3, domain=None, range=Optional[str])

slots.np3_aa = Slot(uri=AK_SCHEMA.np3_aa, name="np3_aa", curie=AK_SCHEMA.curie('np3_aa'),
                   model_uri=AK_SCHEMA.np3_aa, domain=None, range=Optional[str])

slots.cdr1 = Slot(uri=AK_SCHEMA.cdr1, name="cdr1", curie=AK_SCHEMA.curie('cdr1'),
                   model_uri=AK_SCHEMA.cdr1, domain=None, range=Optional[str])

slots.cdr1_aa = Slot(uri=AK_SCHEMA.cdr1_aa, name="cdr1_aa", curie=AK_SCHEMA.curie('cdr1_aa'),
                   model_uri=AK_SCHEMA.cdr1_aa, domain=None, range=Optional[str])

slots.cdr2 = Slot(uri=AK_SCHEMA.cdr2, name="cdr2", curie=AK_SCHEMA.curie('cdr2'),
                   model_uri=AK_SCHEMA.cdr2, domain=None, range=Optional[str])

slots.cdr2_aa = Slot(uri=AK_SCHEMA.cdr2_aa, name="cdr2_aa", curie=AK_SCHEMA.curie('cdr2_aa'),
                   model_uri=AK_SCHEMA.cdr2_aa, domain=None, range=Optional[str])

slots.cdr3 = Slot(uri=AK_SCHEMA.cdr3, name="cdr3", curie=AK_SCHEMA.curie('cdr3'),
                   model_uri=AK_SCHEMA.cdr3, domain=None, range=Optional[str])

slots.cdr3_aa = Slot(uri=AK_SCHEMA.cdr3_aa, name="cdr3_aa", curie=AK_SCHEMA.curie('cdr3_aa'),
                   model_uri=AK_SCHEMA.cdr3_aa, domain=None, range=Optional[str])

slots.fwr1 = Slot(uri=AK_SCHEMA.fwr1, name="fwr1", curie=AK_SCHEMA.curie('fwr1'),
                   model_uri=AK_SCHEMA.fwr1, domain=None, range=Optional[str])

slots.fwr1_aa = Slot(uri=AK_SCHEMA.fwr1_aa, name="fwr1_aa", curie=AK_SCHEMA.curie('fwr1_aa'),
                   model_uri=AK_SCHEMA.fwr1_aa, domain=None, range=Optional[str])

slots.fwr2 = Slot(uri=AK_SCHEMA.fwr2, name="fwr2", curie=AK_SCHEMA.curie('fwr2'),
                   model_uri=AK_SCHEMA.fwr2, domain=None, range=Optional[str])

slots.fwr2_aa = Slot(uri=AK_SCHEMA.fwr2_aa, name="fwr2_aa", curie=AK_SCHEMA.curie('fwr2_aa'),
                   model_uri=AK_SCHEMA.fwr2_aa, domain=None, range=Optional[str])

slots.fwr3 = Slot(uri=AK_SCHEMA.fwr3, name="fwr3", curie=AK_SCHEMA.curie('fwr3'),
                   model_uri=AK_SCHEMA.fwr3, domain=None, range=Optional[str])

slots.fwr3_aa = Slot(uri=AK_SCHEMA.fwr3_aa, name="fwr3_aa", curie=AK_SCHEMA.curie('fwr3_aa'),
                   model_uri=AK_SCHEMA.fwr3_aa, domain=None, range=Optional[str])

slots.fwr4 = Slot(uri=AK_SCHEMA.fwr4, name="fwr4", curie=AK_SCHEMA.curie('fwr4'),
                   model_uri=AK_SCHEMA.fwr4, domain=None, range=Optional[str])

slots.fwr4_aa = Slot(uri=AK_SCHEMA.fwr4_aa, name="fwr4_aa", curie=AK_SCHEMA.curie('fwr4_aa'),
                   model_uri=AK_SCHEMA.fwr4_aa, domain=None, range=Optional[str])

slots.v_score = Slot(uri=AK_SCHEMA.v_score, name="v_score", curie=AK_SCHEMA.curie('v_score'),
                   model_uri=AK_SCHEMA.v_score, domain=None, range=Optional[float])

slots.v_identity = Slot(uri=AK_SCHEMA.v_identity, name="v_identity", curie=AK_SCHEMA.curie('v_identity'),
                   model_uri=AK_SCHEMA.v_identity, domain=None, range=Optional[float])

slots.v_support = Slot(uri=AK_SCHEMA.v_support, name="v_support", curie=AK_SCHEMA.curie('v_support'),
                   model_uri=AK_SCHEMA.v_support, domain=None, range=Optional[float])

slots.v_cigar = Slot(uri=AK_SCHEMA.v_cigar, name="v_cigar", curie=AK_SCHEMA.curie('v_cigar'),
                   model_uri=AK_SCHEMA.v_cigar, domain=None, range=Optional[str])

slots.d_score = Slot(uri=AK_SCHEMA.d_score, name="d_score", curie=AK_SCHEMA.curie('d_score'),
                   model_uri=AK_SCHEMA.d_score, domain=None, range=Optional[float])

slots.d_identity = Slot(uri=AK_SCHEMA.d_identity, name="d_identity", curie=AK_SCHEMA.curie('d_identity'),
                   model_uri=AK_SCHEMA.d_identity, domain=None, range=Optional[float])

slots.d_support = Slot(uri=AK_SCHEMA.d_support, name="d_support", curie=AK_SCHEMA.curie('d_support'),
                   model_uri=AK_SCHEMA.d_support, domain=None, range=Optional[float])

slots.d_cigar = Slot(uri=AK_SCHEMA.d_cigar, name="d_cigar", curie=AK_SCHEMA.curie('d_cigar'),
                   model_uri=AK_SCHEMA.d_cigar, domain=None, range=Optional[str])

slots.d2_score = Slot(uri=AK_SCHEMA.d2_score, name="d2_score", curie=AK_SCHEMA.curie('d2_score'),
                   model_uri=AK_SCHEMA.d2_score, domain=None, range=Optional[float])

slots.d2_identity = Slot(uri=AK_SCHEMA.d2_identity, name="d2_identity", curie=AK_SCHEMA.curie('d2_identity'),
                   model_uri=AK_SCHEMA.d2_identity, domain=None, range=Optional[float])

slots.d2_support = Slot(uri=AK_SCHEMA.d2_support, name="d2_support", curie=AK_SCHEMA.curie('d2_support'),
                   model_uri=AK_SCHEMA.d2_support, domain=None, range=Optional[float])

slots.d2_cigar = Slot(uri=AK_SCHEMA.d2_cigar, name="d2_cigar", curie=AK_SCHEMA.curie('d2_cigar'),
                   model_uri=AK_SCHEMA.d2_cigar, domain=None, range=Optional[str])

slots.j_score = Slot(uri=AK_SCHEMA.j_score, name="j_score", curie=AK_SCHEMA.curie('j_score'),
                   model_uri=AK_SCHEMA.j_score, domain=None, range=Optional[float])

slots.j_identity = Slot(uri=AK_SCHEMA.j_identity, name="j_identity", curie=AK_SCHEMA.curie('j_identity'),
                   model_uri=AK_SCHEMA.j_identity, domain=None, range=Optional[float])

slots.j_support = Slot(uri=AK_SCHEMA.j_support, name="j_support", curie=AK_SCHEMA.curie('j_support'),
                   model_uri=AK_SCHEMA.j_support, domain=None, range=Optional[float])

slots.j_cigar = Slot(uri=AK_SCHEMA.j_cigar, name="j_cigar", curie=AK_SCHEMA.curie('j_cigar'),
                   model_uri=AK_SCHEMA.j_cigar, domain=None, range=Optional[str])

slots.c_score = Slot(uri=AK_SCHEMA.c_score, name="c_score", curie=AK_SCHEMA.curie('c_score'),
                   model_uri=AK_SCHEMA.c_score, domain=None, range=Optional[float])

slots.c_identity = Slot(uri=AK_SCHEMA.c_identity, name="c_identity", curie=AK_SCHEMA.curie('c_identity'),
                   model_uri=AK_SCHEMA.c_identity, domain=None, range=Optional[float])

slots.c_support = Slot(uri=AK_SCHEMA.c_support, name="c_support", curie=AK_SCHEMA.curie('c_support'),
                   model_uri=AK_SCHEMA.c_support, domain=None, range=Optional[float])

slots.c_cigar = Slot(uri=AK_SCHEMA.c_cigar, name="c_cigar", curie=AK_SCHEMA.curie('c_cigar'),
                   model_uri=AK_SCHEMA.c_cigar, domain=None, range=Optional[str])

slots.v_sequence_start = Slot(uri=AK_SCHEMA.v_sequence_start, name="v_sequence_start", curie=AK_SCHEMA.curie('v_sequence_start'),
                   model_uri=AK_SCHEMA.v_sequence_start, domain=None, range=Optional[int])

slots.v_sequence_end = Slot(uri=AK_SCHEMA.v_sequence_end, name="v_sequence_end", curie=AK_SCHEMA.curie('v_sequence_end'),
                   model_uri=AK_SCHEMA.v_sequence_end, domain=None, range=Optional[int])

slots.v_germline_start = Slot(uri=AK_SCHEMA.v_germline_start, name="v_germline_start", curie=AK_SCHEMA.curie('v_germline_start'),
                   model_uri=AK_SCHEMA.v_germline_start, domain=None, range=Optional[int])

slots.v_germline_end = Slot(uri=AK_SCHEMA.v_germline_end, name="v_germline_end", curie=AK_SCHEMA.curie('v_germline_end'),
                   model_uri=AK_SCHEMA.v_germline_end, domain=None, range=Optional[int])

slots.v_alignment_start = Slot(uri=AK_SCHEMA.v_alignment_start, name="v_alignment_start", curie=AK_SCHEMA.curie('v_alignment_start'),
                   model_uri=AK_SCHEMA.v_alignment_start, domain=None, range=Optional[int])

slots.v_alignment_end = Slot(uri=AK_SCHEMA.v_alignment_end, name="v_alignment_end", curie=AK_SCHEMA.curie('v_alignment_end'),
                   model_uri=AK_SCHEMA.v_alignment_end, domain=None, range=Optional[int])

slots.d_sequence_start = Slot(uri=AK_SCHEMA.d_sequence_start, name="d_sequence_start", curie=AK_SCHEMA.curie('d_sequence_start'),
                   model_uri=AK_SCHEMA.d_sequence_start, domain=None, range=Optional[int])

slots.d_sequence_end = Slot(uri=AK_SCHEMA.d_sequence_end, name="d_sequence_end", curie=AK_SCHEMA.curie('d_sequence_end'),
                   model_uri=AK_SCHEMA.d_sequence_end, domain=None, range=Optional[int])

slots.d_germline_start = Slot(uri=AK_SCHEMA.d_germline_start, name="d_germline_start", curie=AK_SCHEMA.curie('d_germline_start'),
                   model_uri=AK_SCHEMA.d_germline_start, domain=None, range=Optional[int])

slots.d_germline_end = Slot(uri=AK_SCHEMA.d_germline_end, name="d_germline_end", curie=AK_SCHEMA.curie('d_germline_end'),
                   model_uri=AK_SCHEMA.d_germline_end, domain=None, range=Optional[int])

slots.d_alignment_start = Slot(uri=AK_SCHEMA.d_alignment_start, name="d_alignment_start", curie=AK_SCHEMA.curie('d_alignment_start'),
                   model_uri=AK_SCHEMA.d_alignment_start, domain=None, range=Optional[int])

slots.d_alignment_end = Slot(uri=AK_SCHEMA.d_alignment_end, name="d_alignment_end", curie=AK_SCHEMA.curie('d_alignment_end'),
                   model_uri=AK_SCHEMA.d_alignment_end, domain=None, range=Optional[int])

slots.d2_sequence_start = Slot(uri=AK_SCHEMA.d2_sequence_start, name="d2_sequence_start", curie=AK_SCHEMA.curie('d2_sequence_start'),
                   model_uri=AK_SCHEMA.d2_sequence_start, domain=None, range=Optional[int])

slots.d2_sequence_end = Slot(uri=AK_SCHEMA.d2_sequence_end, name="d2_sequence_end", curie=AK_SCHEMA.curie('d2_sequence_end'),
                   model_uri=AK_SCHEMA.d2_sequence_end, domain=None, range=Optional[int])

slots.d2_germline_start = Slot(uri=AK_SCHEMA.d2_germline_start, name="d2_germline_start", curie=AK_SCHEMA.curie('d2_germline_start'),
                   model_uri=AK_SCHEMA.d2_germline_start, domain=None, range=Optional[int])

slots.d2_germline_end = Slot(uri=AK_SCHEMA.d2_germline_end, name="d2_germline_end", curie=AK_SCHEMA.curie('d2_germline_end'),
                   model_uri=AK_SCHEMA.d2_germline_end, domain=None, range=Optional[int])

slots.d2_alignment_start = Slot(uri=AK_SCHEMA.d2_alignment_start, name="d2_alignment_start", curie=AK_SCHEMA.curie('d2_alignment_start'),
                   model_uri=AK_SCHEMA.d2_alignment_start, domain=None, range=Optional[int])

slots.d2_alignment_end = Slot(uri=AK_SCHEMA.d2_alignment_end, name="d2_alignment_end", curie=AK_SCHEMA.curie('d2_alignment_end'),
                   model_uri=AK_SCHEMA.d2_alignment_end, domain=None, range=Optional[int])

slots.j_sequence_start = Slot(uri=AK_SCHEMA.j_sequence_start, name="j_sequence_start", curie=AK_SCHEMA.curie('j_sequence_start'),
                   model_uri=AK_SCHEMA.j_sequence_start, domain=None, range=Optional[int])

slots.j_sequence_end = Slot(uri=AK_SCHEMA.j_sequence_end, name="j_sequence_end", curie=AK_SCHEMA.curie('j_sequence_end'),
                   model_uri=AK_SCHEMA.j_sequence_end, domain=None, range=Optional[int])

slots.j_germline_start = Slot(uri=AK_SCHEMA.j_germline_start, name="j_germline_start", curie=AK_SCHEMA.curie('j_germline_start'),
                   model_uri=AK_SCHEMA.j_germline_start, domain=None, range=Optional[int])

slots.j_germline_end = Slot(uri=AK_SCHEMA.j_germline_end, name="j_germline_end", curie=AK_SCHEMA.curie('j_germline_end'),
                   model_uri=AK_SCHEMA.j_germline_end, domain=None, range=Optional[int])

slots.j_alignment_start = Slot(uri=AK_SCHEMA.j_alignment_start, name="j_alignment_start", curie=AK_SCHEMA.curie('j_alignment_start'),
                   model_uri=AK_SCHEMA.j_alignment_start, domain=None, range=Optional[int])

slots.j_alignment_end = Slot(uri=AK_SCHEMA.j_alignment_end, name="j_alignment_end", curie=AK_SCHEMA.curie('j_alignment_end'),
                   model_uri=AK_SCHEMA.j_alignment_end, domain=None, range=Optional[int])

slots.c_sequence_start = Slot(uri=AK_SCHEMA.c_sequence_start, name="c_sequence_start", curie=AK_SCHEMA.curie('c_sequence_start'),
                   model_uri=AK_SCHEMA.c_sequence_start, domain=None, range=Optional[int])

slots.c_sequence_end = Slot(uri=AK_SCHEMA.c_sequence_end, name="c_sequence_end", curie=AK_SCHEMA.curie('c_sequence_end'),
                   model_uri=AK_SCHEMA.c_sequence_end, domain=None, range=Optional[int])

slots.c_germline_start = Slot(uri=AK_SCHEMA.c_germline_start, name="c_germline_start", curie=AK_SCHEMA.curie('c_germline_start'),
                   model_uri=AK_SCHEMA.c_germline_start, domain=None, range=Optional[int])

slots.c_germline_end = Slot(uri=AK_SCHEMA.c_germline_end, name="c_germline_end", curie=AK_SCHEMA.curie('c_germline_end'),
                   model_uri=AK_SCHEMA.c_germline_end, domain=None, range=Optional[int])

slots.c_alignment_start = Slot(uri=AK_SCHEMA.c_alignment_start, name="c_alignment_start", curie=AK_SCHEMA.curie('c_alignment_start'),
                   model_uri=AK_SCHEMA.c_alignment_start, domain=None, range=Optional[int])

slots.c_alignment_end = Slot(uri=AK_SCHEMA.c_alignment_end, name="c_alignment_end", curie=AK_SCHEMA.curie('c_alignment_end'),
                   model_uri=AK_SCHEMA.c_alignment_end, domain=None, range=Optional[int])

slots.cdr3_end = Slot(uri=AK_SCHEMA.cdr3_end, name="cdr3_end", curie=AK_SCHEMA.curie('cdr3_end'),
                   model_uri=AK_SCHEMA.cdr3_end, domain=None, range=Optional[int])

slots.fwr4_start = Slot(uri=AK_SCHEMA.fwr4_start, name="fwr4_start", curie=AK_SCHEMA.curie('fwr4_start'),
                   model_uri=AK_SCHEMA.fwr4_start, domain=None, range=Optional[int])

slots.fwr4_end = Slot(uri=AK_SCHEMA.fwr4_end, name="fwr4_end", curie=AK_SCHEMA.curie('fwr4_end'),
                   model_uri=AK_SCHEMA.fwr4_end, domain=None, range=Optional[int])

slots.v_sequence_alignment = Slot(uri=AK_SCHEMA.v_sequence_alignment, name="v_sequence_alignment", curie=AK_SCHEMA.curie('v_sequence_alignment'),
                   model_uri=AK_SCHEMA.v_sequence_alignment, domain=None, range=Optional[str])

slots.v_sequence_alignment_aa = Slot(uri=AK_SCHEMA.v_sequence_alignment_aa, name="v_sequence_alignment_aa", curie=AK_SCHEMA.curie('v_sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.v_sequence_alignment_aa, domain=None, range=Optional[str])

slots.d_sequence_alignment = Slot(uri=AK_SCHEMA.d_sequence_alignment, name="d_sequence_alignment", curie=AK_SCHEMA.curie('d_sequence_alignment'),
                   model_uri=AK_SCHEMA.d_sequence_alignment, domain=None, range=Optional[str])

slots.d_sequence_alignment_aa = Slot(uri=AK_SCHEMA.d_sequence_alignment_aa, name="d_sequence_alignment_aa", curie=AK_SCHEMA.curie('d_sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.d_sequence_alignment_aa, domain=None, range=Optional[str])

slots.d2_sequence_alignment = Slot(uri=AK_SCHEMA.d2_sequence_alignment, name="d2_sequence_alignment", curie=AK_SCHEMA.curie('d2_sequence_alignment'),
                   model_uri=AK_SCHEMA.d2_sequence_alignment, domain=None, range=Optional[str])

slots.d2_sequence_alignment_aa = Slot(uri=AK_SCHEMA.d2_sequence_alignment_aa, name="d2_sequence_alignment_aa", curie=AK_SCHEMA.curie('d2_sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.d2_sequence_alignment_aa, domain=None, range=Optional[str])

slots.j_sequence_alignment = Slot(uri=AK_SCHEMA.j_sequence_alignment, name="j_sequence_alignment", curie=AK_SCHEMA.curie('j_sequence_alignment'),
                   model_uri=AK_SCHEMA.j_sequence_alignment, domain=None, range=Optional[str])

slots.j_sequence_alignment_aa = Slot(uri=AK_SCHEMA.j_sequence_alignment_aa, name="j_sequence_alignment_aa", curie=AK_SCHEMA.curie('j_sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.j_sequence_alignment_aa, domain=None, range=Optional[str])

slots.c_sequence_alignment = Slot(uri=AK_SCHEMA.c_sequence_alignment, name="c_sequence_alignment", curie=AK_SCHEMA.curie('c_sequence_alignment'),
                   model_uri=AK_SCHEMA.c_sequence_alignment, domain=None, range=Optional[str])

slots.c_sequence_alignment_aa = Slot(uri=AK_SCHEMA.c_sequence_alignment_aa, name="c_sequence_alignment_aa", curie=AK_SCHEMA.curie('c_sequence_alignment_aa'),
                   model_uri=AK_SCHEMA.c_sequence_alignment_aa, domain=None, range=Optional[str])

slots.v_germline_alignment = Slot(uri=AK_SCHEMA.v_germline_alignment, name="v_germline_alignment", curie=AK_SCHEMA.curie('v_germline_alignment'),
                   model_uri=AK_SCHEMA.v_germline_alignment, domain=None, range=Optional[str])

slots.v_germline_alignment_aa = Slot(uri=AK_SCHEMA.v_germline_alignment_aa, name="v_germline_alignment_aa", curie=AK_SCHEMA.curie('v_germline_alignment_aa'),
                   model_uri=AK_SCHEMA.v_germline_alignment_aa, domain=None, range=Optional[str])

slots.d_germline_alignment = Slot(uri=AK_SCHEMA.d_germline_alignment, name="d_germline_alignment", curie=AK_SCHEMA.curie('d_germline_alignment'),
                   model_uri=AK_SCHEMA.d_germline_alignment, domain=None, range=Optional[str])

slots.d_germline_alignment_aa = Slot(uri=AK_SCHEMA.d_germline_alignment_aa, name="d_germline_alignment_aa", curie=AK_SCHEMA.curie('d_germline_alignment_aa'),
                   model_uri=AK_SCHEMA.d_germline_alignment_aa, domain=None, range=Optional[str])

slots.d2_germline_alignment = Slot(uri=AK_SCHEMA.d2_germline_alignment, name="d2_germline_alignment", curie=AK_SCHEMA.curie('d2_germline_alignment'),
                   model_uri=AK_SCHEMA.d2_germline_alignment, domain=None, range=Optional[str])

slots.d2_germline_alignment_aa = Slot(uri=AK_SCHEMA.d2_germline_alignment_aa, name="d2_germline_alignment_aa", curie=AK_SCHEMA.curie('d2_germline_alignment_aa'),
                   model_uri=AK_SCHEMA.d2_germline_alignment_aa, domain=None, range=Optional[str])

slots.j_germline_alignment = Slot(uri=AK_SCHEMA.j_germline_alignment, name="j_germline_alignment", curie=AK_SCHEMA.curie('j_germline_alignment'),
                   model_uri=AK_SCHEMA.j_germline_alignment, domain=None, range=Optional[str])

slots.j_germline_alignment_aa = Slot(uri=AK_SCHEMA.j_germline_alignment_aa, name="j_germline_alignment_aa", curie=AK_SCHEMA.curie('j_germline_alignment_aa'),
                   model_uri=AK_SCHEMA.j_germline_alignment_aa, domain=None, range=Optional[str])

slots.c_germline_alignment = Slot(uri=AK_SCHEMA.c_germline_alignment, name="c_germline_alignment", curie=AK_SCHEMA.curie('c_germline_alignment'),
                   model_uri=AK_SCHEMA.c_germline_alignment, domain=None, range=Optional[str])

slots.c_germline_alignment_aa = Slot(uri=AK_SCHEMA.c_germline_alignment_aa, name="c_germline_alignment_aa", curie=AK_SCHEMA.curie('c_germline_alignment_aa'),
                   model_uri=AK_SCHEMA.c_germline_alignment_aa, domain=None, range=Optional[str])

slots.junction_length = Slot(uri=AK_SCHEMA.junction_length, name="junction_length", curie=AK_SCHEMA.curie('junction_length'),
                   model_uri=AK_SCHEMA.junction_length, domain=None, range=Optional[int])

slots.junction_aa_length = Slot(uri=AK_SCHEMA.junction_aa_length, name="junction_aa_length", curie=AK_SCHEMA.curie('junction_aa_length'),
                   model_uri=AK_SCHEMA.junction_aa_length, domain=None, range=Optional[int])

slots.np1_length = Slot(uri=AK_SCHEMA.np1_length, name="np1_length", curie=AK_SCHEMA.curie('np1_length'),
                   model_uri=AK_SCHEMA.np1_length, domain=None, range=Optional[int])

slots.np2_length = Slot(uri=AK_SCHEMA.np2_length, name="np2_length", curie=AK_SCHEMA.curie('np2_length'),
                   model_uri=AK_SCHEMA.np2_length, domain=None, range=Optional[int])

slots.np3_length = Slot(uri=AK_SCHEMA.np3_length, name="np3_length", curie=AK_SCHEMA.curie('np3_length'),
                   model_uri=AK_SCHEMA.np3_length, domain=None, range=Optional[int])

slots.n1_length = Slot(uri=AK_SCHEMA.n1_length, name="n1_length", curie=AK_SCHEMA.curie('n1_length'),
                   model_uri=AK_SCHEMA.n1_length, domain=None, range=Optional[int])

slots.n2_length = Slot(uri=AK_SCHEMA.n2_length, name="n2_length", curie=AK_SCHEMA.curie('n2_length'),
                   model_uri=AK_SCHEMA.n2_length, domain=None, range=Optional[int])

slots.n3_length = Slot(uri=AK_SCHEMA.n3_length, name="n3_length", curie=AK_SCHEMA.curie('n3_length'),
                   model_uri=AK_SCHEMA.n3_length, domain=None, range=Optional[int])

slots.p3v_length = Slot(uri=AK_SCHEMA.p3v_length, name="p3v_length", curie=AK_SCHEMA.curie('p3v_length'),
                   model_uri=AK_SCHEMA.p3v_length, domain=None, range=Optional[int])

slots.p5d_length = Slot(uri=AK_SCHEMA.p5d_length, name="p5d_length", curie=AK_SCHEMA.curie('p5d_length'),
                   model_uri=AK_SCHEMA.p5d_length, domain=None, range=Optional[int])

slots.p3d_length = Slot(uri=AK_SCHEMA.p3d_length, name="p3d_length", curie=AK_SCHEMA.curie('p3d_length'),
                   model_uri=AK_SCHEMA.p3d_length, domain=None, range=Optional[int])

slots.p5d2_length = Slot(uri=AK_SCHEMA.p5d2_length, name="p5d2_length", curie=AK_SCHEMA.curie('p5d2_length'),
                   model_uri=AK_SCHEMA.p5d2_length, domain=None, range=Optional[int])

slots.p3d2_length = Slot(uri=AK_SCHEMA.p3d2_length, name="p3d2_length", curie=AK_SCHEMA.curie('p3d2_length'),
                   model_uri=AK_SCHEMA.p3d2_length, domain=None, range=Optional[int])

slots.p5j_length = Slot(uri=AK_SCHEMA.p5j_length, name="p5j_length", curie=AK_SCHEMA.curie('p5j_length'),
                   model_uri=AK_SCHEMA.p5j_length, domain=None, range=Optional[int])

slots.v_frameshift = Slot(uri=AK_SCHEMA.v_frameshift, name="v_frameshift", curie=AK_SCHEMA.curie('v_frameshift'),
                   model_uri=AK_SCHEMA.v_frameshift, domain=None, range=Optional[Union[bool, Bool]])

slots.j_frameshift = Slot(uri=AK_SCHEMA.j_frameshift, name="j_frameshift", curie=AK_SCHEMA.curie('j_frameshift'),
                   model_uri=AK_SCHEMA.j_frameshift, domain=None, range=Optional[Union[bool, Bool]])

slots.d_frame = Slot(uri=AK_SCHEMA.d_frame, name="d_frame", curie=AK_SCHEMA.curie('d_frame'),
                   model_uri=AK_SCHEMA.d_frame, domain=None, range=Optional[int])

slots.d2_frame = Slot(uri=AK_SCHEMA.d2_frame, name="d2_frame", curie=AK_SCHEMA.curie('d2_frame'),
                   model_uri=AK_SCHEMA.d2_frame, domain=None, range=Optional[int])

slots.consensus_count = Slot(uri=AK_SCHEMA.consensus_count, name="consensus_count", curie=AK_SCHEMA.curie('consensus_count'),
                   model_uri=AK_SCHEMA.consensus_count, domain=None, range=Optional[int])

slots.duplicate_count = Slot(uri=AK_SCHEMA.duplicate_count, name="duplicate_count", curie=AK_SCHEMA.curie('duplicate_count'),
                   model_uri=AK_SCHEMA.duplicate_count, domain=None, range=Optional[int])

slots.umi_count = Slot(uri=AK_SCHEMA.umi_count, name="umi_count", curie=AK_SCHEMA.curie('umi_count'),
                   model_uri=AK_SCHEMA.umi_count, domain=None, range=Optional[int])

slots.cell_id = Slot(uri=AK_SCHEMA.cell_id, name="cell_id", curie=AK_SCHEMA.curie('cell_id'),
                   model_uri=AK_SCHEMA.cell_id, domain=None, range=Optional[str])

slots.clone_id = Slot(uri=AK_SCHEMA.clone_id, name="clone_id", curie=AK_SCHEMA.curie('clone_id'),
                   model_uri=AK_SCHEMA.clone_id, domain=None, range=Optional[str])

slots.sample_processing_id = Slot(uri=AK_SCHEMA.sample_processing_id, name="sample_processing_id", curie=AK_SCHEMA.curie('sample_processing_id'),
                   model_uri=AK_SCHEMA.sample_processing_id, domain=None, range=Optional[str])

slots.sequences = Slot(uri=AK_SCHEMA.sequences, name="sequences", curie=AK_SCHEMA.curie('sequences'),
                   model_uri=AK_SCHEMA.sequences, domain=None, range=Optional[Union[str, List[str]]])

slots.junction_start = Slot(uri=AK_SCHEMA.junction_start, name="junction_start", curie=AK_SCHEMA.curie('junction_start'),
                   model_uri=AK_SCHEMA.junction_start, domain=None, range=Optional[int])

slots.junction_end = Slot(uri=AK_SCHEMA.junction_end, name="junction_end", curie=AK_SCHEMA.curie('junction_end'),
                   model_uri=AK_SCHEMA.junction_end, domain=None, range=Optional[int])

slots.clone_count = Slot(uri=AK_SCHEMA.clone_count, name="clone_count", curie=AK_SCHEMA.curie('clone_count'),
                   model_uri=AK_SCHEMA.clone_count, domain=None, range=Optional[int])

slots.seed_id = Slot(uri=AK_SCHEMA.seed_id, name="seed_id", curie=AK_SCHEMA.curie('seed_id'),
                   model_uri=AK_SCHEMA.seed_id, domain=None, range=Optional[str])

slots.tree_id = Slot(uri=AK_SCHEMA.tree_id, name="tree_id", curie=AK_SCHEMA.curie('tree_id'),
                   model_uri=AK_SCHEMA.tree_id, domain=None, range=Optional[str])

slots.newick = Slot(uri=AK_SCHEMA.newick, name="newick", curie=AK_SCHEMA.curie('newick'),
                   model_uri=AK_SCHEMA.newick, domain=None, range=Optional[str])

slots.nodes = Slot(uri=AK_SCHEMA.nodes, name="nodes", curie=AK_SCHEMA.curie('nodes'),
                   model_uri=AK_SCHEMA.nodes, domain=None, range=Optional[Union[Union[dict, Node], List[Union[dict, Node]]]])

slots.rearrangements = Slot(uri=AK_SCHEMA.rearrangements, name="rearrangements", curie=AK_SCHEMA.curie('rearrangements'),
                   model_uri=AK_SCHEMA.rearrangements, domain=None, range=Optional[Union[str, List[str]]])

slots.receptors = Slot(uri=AK_SCHEMA.receptors, name="receptors", curie=AK_SCHEMA.curie('receptors'),
                   model_uri=AK_SCHEMA.receptors, domain=None, range=Optional[Union[str, List[str]]])

slots.expression_study_method = Slot(uri=AK_SCHEMA.expression_study_method, name="expression_study_method", curie=AK_SCHEMA.curie('expression_study_method'),
                   model_uri=AK_SCHEMA.expression_study_method, domain=None, range=Optional[Union[str, "ExpressionStudyMethodEnum"]])

slots.expression_raw_doi = Slot(uri=AK_SCHEMA.expression_raw_doi, name="expression_raw_doi", curie=AK_SCHEMA.curie('expression_raw_doi'),
                   model_uri=AK_SCHEMA.expression_raw_doi, domain=None, range=Optional[str])

slots.expression_index = Slot(uri=AK_SCHEMA.expression_index, name="expression_index", curie=AK_SCHEMA.curie('expression_index'),
                   model_uri=AK_SCHEMA.expression_index, domain=None, range=Optional[str])

slots.virtual_pairing = Slot(uri=AK_SCHEMA.virtual_pairing, name="virtual_pairing", curie=AK_SCHEMA.curie('virtual_pairing'),
                   model_uri=AK_SCHEMA.virtual_pairing, domain=None, range=Optional[Union[bool, Bool]])

slots.expression_id = Slot(uri=AK_SCHEMA.expression_id, name="expression_id", curie=AK_SCHEMA.curie('expression_id'),
                   model_uri=AK_SCHEMA.expression_id, domain=None, range=Optional[str])

slots.property_type = Slot(uri=RDF.type, name="property_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.property_type, domain=None, range=Optional[str])

slots.property = Slot(uri=AK_SCHEMA.property, name="property", curie=AK_SCHEMA.curie('property'),
                   model_uri=AK_SCHEMA.property, domain=None, range=Optional[str])

slots.property_value = Slot(uri=AK_SCHEMA.property_value, name="property_value", curie=AK_SCHEMA.curie('property_value'),
                   model_uri=AK_SCHEMA.property_value, domain=None, range=Optional[float])

slots.receptor_id = Slot(uri=AK_SCHEMA.receptor_id, name="receptor_id", curie=AK_SCHEMA.curie('receptor_id'),
                   model_uri=AK_SCHEMA.receptor_id, domain=None, range=Optional[str])

slots.receptor_hash = Slot(uri=AK_SCHEMA.receptor_hash, name="receptor_hash", curie=AK_SCHEMA.curie('receptor_hash'),
                   model_uri=AK_SCHEMA.receptor_hash, domain=None, range=Optional[str])

slots.receptor_type = Slot(uri=RDF.type, name="receptor_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.receptor_type, domain=None, range=Optional[Union[str, "ReceptorTypeEnum"]])

slots.receptor_variable_domain_1_aa = Slot(uri=AK_SCHEMA.receptor_variable_domain_1_aa, name="receptor_variable_domain_1_aa", curie=AK_SCHEMA.curie('receptor_variable_domain_1_aa'),
                   model_uri=AK_SCHEMA.receptor_variable_domain_1_aa, domain=None, range=Optional[str])

slots.receptor_variable_domain_1_locus = Slot(uri=AK_SCHEMA.receptor_variable_domain_1_locus, name="receptor_variable_domain_1_locus", curie=AK_SCHEMA.curie('receptor_variable_domain_1_locus'),
                   model_uri=AK_SCHEMA.receptor_variable_domain_1_locus, domain=None, range=Optional[Union[str, "ReceptorVariableDomain1LocusEnum"]])

slots.receptor_variable_domain_2_aa = Slot(uri=AK_SCHEMA.receptor_variable_domain_2_aa, name="receptor_variable_domain_2_aa", curie=AK_SCHEMA.curie('receptor_variable_domain_2_aa'),
                   model_uri=AK_SCHEMA.receptor_variable_domain_2_aa, domain=None, range=Optional[str])

slots.receptor_variable_domain_2_locus = Slot(uri=AK_SCHEMA.receptor_variable_domain_2_locus, name="receptor_variable_domain_2_locus", curie=AK_SCHEMA.curie('receptor_variable_domain_2_locus'),
                   model_uri=AK_SCHEMA.receptor_variable_domain_2_locus, domain=None, range=Optional[Union[str, "ReceptorVariableDomain2LocusEnum"]])

slots.receptor_ref = Slot(uri=AK_SCHEMA.receptor_ref, name="receptor_ref", curie=AK_SCHEMA.curie('receptor_ref'),
                   model_uri=AK_SCHEMA.receptor_ref, domain=None, range=Optional[Union[str, List[str]]])

slots.reactivity_measurements = Slot(uri=AK_SCHEMA.reactivity_measurements, name="reactivity_measurements", curie=AK_SCHEMA.curie('reactivity_measurements'),
                   model_uri=AK_SCHEMA.reactivity_measurements, domain=None, range=Optional[Union[Union[dict, ReceptorReactivity], List[Union[dict, ReceptorReactivity]]]])

slots.ligand_type = Slot(uri=RDF.type, name="ligand_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.ligand_type, domain=None, range=Optional[Union[str, "LigandTypeEnum"]])

slots.antigen_type = Slot(uri=RDF.type, name="antigen_type", curie=RDF.curie('type'),
                   model_uri=AK_SCHEMA.antigen_type, domain=None, range=Optional[Union[str, "AntigenTypeEnum"]])

slots.antigen_source_species = Slot(uri=AK_SCHEMA.antigen_source_species, name="antigen_source_species", curie=AK_SCHEMA.curie('antigen_source_species'),
                   model_uri=AK_SCHEMA.antigen_source_species, domain=None, range=Optional[Union[str, "AntigenSourceSpeciesOntology"]])

slots.peptide_start = Slot(uri=AK_SCHEMA.peptide_start, name="peptide_start", curie=AK_SCHEMA.curie('peptide_start'),
                   model_uri=AK_SCHEMA.peptide_start, domain=None, range=Optional[int])

slots.peptide_end = Slot(uri=AK_SCHEMA.peptide_end, name="peptide_end", curie=AK_SCHEMA.curie('peptide_end'),
                   model_uri=AK_SCHEMA.peptide_end, domain=None, range=Optional[int])

slots.mhc_gene_1 = Slot(uri=AK_SCHEMA.mhc_gene_1, name="mhc_gene_1", curie=AK_SCHEMA.curie('mhc_gene_1'),
                   model_uri=AK_SCHEMA.mhc_gene_1, domain=None, range=Optional[Union[str, "MhcGene1Ontology"]])

slots.mhc_allele_1 = Slot(uri=AK_SCHEMA.mhc_allele_1, name="mhc_allele_1", curie=AK_SCHEMA.curie('mhc_allele_1'),
                   model_uri=AK_SCHEMA.mhc_allele_1, domain=None, range=Optional[str])

slots.mhc_gene_2 = Slot(uri=AK_SCHEMA.mhc_gene_2, name="mhc_gene_2", curie=AK_SCHEMA.curie('mhc_gene_2'),
                   model_uri=AK_SCHEMA.mhc_gene_2, domain=None, range=Optional[Union[str, "MhcGene2Ontology"]])

slots.mhc_allele_2 = Slot(uri=AK_SCHEMA.mhc_allele_2, name="mhc_allele_2", curie=AK_SCHEMA.curie('mhc_allele_2'),
                   model_uri=AK_SCHEMA.mhc_allele_2, domain=None, range=Optional[str])

slots.reactivity_method = Slot(uri=AK_SCHEMA.reactivity_method, name="reactivity_method", curie=AK_SCHEMA.curie('reactivity_method'),
                   model_uri=AK_SCHEMA.reactivity_method, domain=None, range=Optional[Union[str, "ReactivityMethodEnum"]])

slots.reactivity_readout = Slot(uri=AK_SCHEMA.reactivity_readout, name="reactivity_readout", curie=AK_SCHEMA.curie('reactivity_readout'),
                   model_uri=AK_SCHEMA.reactivity_readout, domain=None, range=Optional[Union[str, "ReactivityReadoutEnum"]])

slots.reactivity_value = Slot(uri=AK_SCHEMA.reactivity_value, name="reactivity_value", curie=AK_SCHEMA.curie('reactivity_value'),
                   model_uri=AK_SCHEMA.reactivity_value, domain=None, range=Optional[float])

slots.reactivity_unit = Slot(uri=AK_SCHEMA.reactivity_unit, name="reactivity_unit", curie=AK_SCHEMA.curie('reactivity_unit'),
                   model_uri=AK_SCHEMA.reactivity_unit, domain=None, range=Optional[str])

slots.aIRRKnowledgeCommons__investigations = Slot(uri=AK_SCHEMA.investigations, name="aIRRKnowledgeCommons__investigations", curie=AK_SCHEMA.curie('investigations'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__investigations, domain=None, range=Optional[Union[Dict[Union[str, InvestigationAkcId], Union[dict, Investigation]], List[Union[dict, Investigation]]]])

slots.aIRRKnowledgeCommons__references = Slot(uri=AK_SCHEMA.references, name="aIRRKnowledgeCommons__references", curie=AK_SCHEMA.curie('references'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__references, domain=None, range=Optional[Union[Dict[Union[str, ReferenceSourceUri], Union[dict, Reference]], List[Union[dict, Reference]]]])

slots.aIRRKnowledgeCommons__study_arms = Slot(uri=AK_SCHEMA.study_arms, name="aIRRKnowledgeCommons__study_arms", curie=AK_SCHEMA.curie('study_arms'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__study_arms, domain=None, range=Optional[Union[Dict[Union[str, StudyArmAkcId], Union[dict, StudyArm]], List[Union[dict, StudyArm]]]])

slots.aIRRKnowledgeCommons__study_events = Slot(uri=AK_SCHEMA.study_events, name="aIRRKnowledgeCommons__study_events", curie=AK_SCHEMA.curie('study_events'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__study_events, domain=None, range=Optional[Union[Dict[Union[str, StudyEventAkcId], Union[dict, StudyEvent]], List[Union[dict, StudyEvent]]]])

slots.aIRRKnowledgeCommons__participants = Slot(uri=AK_SCHEMA.participants, name="aIRRKnowledgeCommons__participants", curie=AK_SCHEMA.curie('participants'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__participants, domain=None, range=Optional[Union[Dict[Union[str, ParticipantAkcId], Union[dict, Participant]], List[Union[dict, Participant]]]])

slots.aIRRKnowledgeCommons__life_events = Slot(uri=AK_SCHEMA.life_events, name="aIRRKnowledgeCommons__life_events", curie=AK_SCHEMA.curie('life_events'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__life_events, domain=None, range=Optional[Union[Dict[Union[str, LifeEventAkcId], Union[dict, LifeEvent]], List[Union[dict, LifeEvent]]]])

slots.aIRRKnowledgeCommons__immune_exposures = Slot(uri=AK_SCHEMA.immune_exposures, name="aIRRKnowledgeCommons__immune_exposures", curie=AK_SCHEMA.curie('immune_exposures'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__immune_exposures, domain=None, range=Optional[Union[Dict[Union[str, ImmuneExposureAkcId], Union[dict, ImmuneExposure]], List[Union[dict, ImmuneExposure]]]])

slots.aIRRKnowledgeCommons__assessments = Slot(uri=AK_SCHEMA.assessments, name="aIRRKnowledgeCommons__assessments", curie=AK_SCHEMA.curie('assessments'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__assessments, domain=None, range=Optional[Union[Dict[Union[str, AssessmentAkcId], Union[dict, Assessment]], List[Union[dict, Assessment]]]])

slots.aIRRKnowledgeCommons__specimens = Slot(uri=AK_SCHEMA.specimens, name="aIRRKnowledgeCommons__specimens", curie=AK_SCHEMA.curie('specimens'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__specimens, domain=None, range=Optional[Union[Dict[Union[str, SpecimenAkcId], Union[dict, Specimen]], List[Union[dict, Specimen]]]])

slots.aIRRKnowledgeCommons__specimen_collections = Slot(uri=AK_SCHEMA.specimen_collections, name="aIRRKnowledgeCommons__specimen_collections", curie=AK_SCHEMA.curie('specimen_collections'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__specimen_collections, domain=None, range=Optional[Union[Dict[Union[str, SpecimenCollectionAkcId], Union[dict, SpecimenCollection]], List[Union[dict, SpecimenCollection]]]])

slots.aIRRKnowledgeCommons__specimen_processings = Slot(uri=AK_SCHEMA.specimen_processings, name="aIRRKnowledgeCommons__specimen_processings", curie=AK_SCHEMA.curie('specimen_processings'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__specimen_processings, domain=None, range=Optional[Union[Dict[Union[str, SpecimenProcessingAkcId], Union[dict, SpecimenProcessing]], List[Union[dict, SpecimenProcessing]]]])

slots.aIRRKnowledgeCommons__assays = Slot(uri=AK_SCHEMA.assays, name="aIRRKnowledgeCommons__assays", curie=AK_SCHEMA.curie('assays'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__assays, domain=None, range=Optional[Union[Dict[Union[str, AssayAkcId], Union[dict, Assay]], List[Union[dict, Assay]]]])

slots.aIRRKnowledgeCommons__datasets = Slot(uri=AK_SCHEMA.datasets, name="aIRRKnowledgeCommons__datasets", curie=AK_SCHEMA.curie('datasets'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__datasets, domain=None, range=Optional[Union[Dict[Union[str, AKDataSetAkcId], Union[dict, AKDataSet]], List[Union[dict, AKDataSet]]]])

slots.aIRRKnowledgeCommons__sequence_data = Slot(uri=AK_SCHEMA.sequence_data, name="aIRRKnowledgeCommons__sequence_data", curie=AK_SCHEMA.curie('sequence_data'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__sequence_data, domain=None, range=Optional[Union[Dict[Union[str, SequenceDataAkcId], Union[dict, SequenceData]], List[Union[dict, SequenceData]]]])

slots.aIRRKnowledgeCommons__transformations = Slot(uri=AK_SCHEMA.transformations, name="aIRRKnowledgeCommons__transformations", curie=AK_SCHEMA.curie('transformations'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__transformations, domain=None, range=Optional[Union[Dict[Union[str, DataTransformationAkcId], Union[dict, DataTransformation]], List[Union[dict, DataTransformation]]]])

slots.aIRRKnowledgeCommons__input_output_map = Slot(uri=AK_SCHEMA.input_output_map, name="aIRRKnowledgeCommons__input_output_map", curie=AK_SCHEMA.curie('input_output_map'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__input_output_map, domain=None, range=Optional[Union[Union[dict, InputOutputDataMap], List[Union[dict, InputOutputDataMap]]]])

slots.aIRRKnowledgeCommons__conclusions = Slot(uri=AK_SCHEMA.conclusions, name="aIRRKnowledgeCommons__conclusions", curie=AK_SCHEMA.curie('conclusions'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__conclusions, domain=None, range=Optional[Union[Dict[Union[str, ConclusionAkcId], Union[dict, Conclusion]], List[Union[dict, Conclusion]]]])

slots.aIRRKnowledgeCommons__alpha_chains = Slot(uri=AK_SCHEMA.alpha_chains, name="aIRRKnowledgeCommons__alpha_chains", curie=AK_SCHEMA.curie('alpha_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__alpha_chains, domain=None, range=Optional[Union[Dict[Union[str, AlphaChainAkcId], Union[dict, AlphaChain]], List[Union[dict, AlphaChain]]]])

slots.aIRRKnowledgeCommons__canonical_alpha_chains = Slot(uri=AK_SCHEMA.canonical_alpha_chains, name="aIRRKnowledgeCommons__canonical_alpha_chains", curie=AK_SCHEMA.curie('canonical_alpha_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_alpha_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalAlphaChainAkcId], Union[dict, CanonicalAlphaChain]], List[Union[dict, CanonicalAlphaChain]]]])

slots.aIRRKnowledgeCommons__beta_chains = Slot(uri=AK_SCHEMA.beta_chains, name="aIRRKnowledgeCommons__beta_chains", curie=AK_SCHEMA.curie('beta_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__beta_chains, domain=None, range=Optional[Union[Dict[Union[str, BetaChainAkcId], Union[dict, BetaChain]], List[Union[dict, BetaChain]]]])

slots.aIRRKnowledgeCommons__canonical_beta_chains = Slot(uri=AK_SCHEMA.canonical_beta_chains, name="aIRRKnowledgeCommons__canonical_beta_chains", curie=AK_SCHEMA.curie('canonical_beta_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_beta_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalBetaChainAkcId], Union[dict, CanonicalBetaChain]], List[Union[dict, CanonicalBetaChain]]]])

slots.aIRRKnowledgeCommons__ab_tcell_receptors = Slot(uri=AK_SCHEMA.ab_tcell_receptors, name="aIRRKnowledgeCommons__ab_tcell_receptors", curie=AK_SCHEMA.curie('ab_tcell_receptors'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__ab_tcell_receptors, domain=None, range=Optional[Union[Dict[Union[str, AlphaBetaTCRAkcId], Union[dict, AlphaBetaTCR]], List[Union[dict, AlphaBetaTCR]]]])

slots.aIRRKnowledgeCommons__gamma_chains = Slot(uri=AK_SCHEMA.gamma_chains, name="aIRRKnowledgeCommons__gamma_chains", curie=AK_SCHEMA.curie('gamma_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__gamma_chains, domain=None, range=Optional[Union[Dict[Union[str, GammaChainAkcId], Union[dict, GammaChain]], List[Union[dict, GammaChain]]]])

slots.aIRRKnowledgeCommons__canonical_gamma_chains = Slot(uri=AK_SCHEMA.canonical_gamma_chains, name="aIRRKnowledgeCommons__canonical_gamma_chains", curie=AK_SCHEMA.curie('canonical_gamma_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_gamma_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalGammaChainAkcId], Union[dict, CanonicalGammaChain]], List[Union[dict, CanonicalGammaChain]]]])

slots.aIRRKnowledgeCommons__delta_chains = Slot(uri=AK_SCHEMA.delta_chains, name="aIRRKnowledgeCommons__delta_chains", curie=AK_SCHEMA.curie('delta_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__delta_chains, domain=None, range=Optional[Union[Dict[Union[str, DeltaChainAkcId], Union[dict, DeltaChain]], List[Union[dict, DeltaChain]]]])

slots.aIRRKnowledgeCommons__canonical_delta_chains = Slot(uri=AK_SCHEMA.canonical_delta_chains, name="aIRRKnowledgeCommons__canonical_delta_chains", curie=AK_SCHEMA.curie('canonical_delta_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_delta_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalDeltaChainAkcId], Union[dict, CanonicalDeltaChain]], List[Union[dict, CanonicalDeltaChain]]]])

slots.aIRRKnowledgeCommons__gd_tcell_receptors = Slot(uri=AK_SCHEMA.gd_tcell_receptors, name="aIRRKnowledgeCommons__gd_tcell_receptors", curie=AK_SCHEMA.curie('gd_tcell_receptors'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__gd_tcell_receptors, domain=None, range=Optional[Union[Dict[Union[str, GammaDeltaTCRAkcId], Union[dict, GammaDeltaTCR]], List[Union[dict, GammaDeltaTCR]]]])

slots.aIRRKnowledgeCommons__heavy_chains = Slot(uri=AK_SCHEMA.heavy_chains, name="aIRRKnowledgeCommons__heavy_chains", curie=AK_SCHEMA.curie('heavy_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__heavy_chains, domain=None, range=Optional[Union[Dict[Union[str, HeavyChainAkcId], Union[dict, HeavyChain]], List[Union[dict, HeavyChain]]]])

slots.aIRRKnowledgeCommons__canonical_heavy_chains = Slot(uri=AK_SCHEMA.canonical_heavy_chains, name="aIRRKnowledgeCommons__canonical_heavy_chains", curie=AK_SCHEMA.curie('canonical_heavy_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_heavy_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalHeavyChainAkcId], Union[dict, CanonicalHeavyChain]], List[Union[dict, CanonicalHeavyChain]]]])

slots.aIRRKnowledgeCommons__kappa_chains = Slot(uri=AK_SCHEMA.kappa_chains, name="aIRRKnowledgeCommons__kappa_chains", curie=AK_SCHEMA.curie('kappa_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__kappa_chains, domain=None, range=Optional[Union[Dict[Union[str, KappaChainAkcId], Union[dict, KappaChain]], List[Union[dict, KappaChain]]]])

slots.aIRRKnowledgeCommons__canonical_kappa_chains = Slot(uri=AK_SCHEMA.canonical_kappa_chains, name="aIRRKnowledgeCommons__canonical_kappa_chains", curie=AK_SCHEMA.curie('canonical_kappa_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_kappa_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalKappaChainAkcId], Union[dict, CanonicalKappaChain]], List[Union[dict, CanonicalKappaChain]]]])

slots.aIRRKnowledgeCommons__lambda_chains = Slot(uri=AK_SCHEMA.lambda_chains, name="aIRRKnowledgeCommons__lambda_chains", curie=AK_SCHEMA.curie('lambda_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__lambda_chains, domain=None, range=Optional[Union[Dict[Union[str, LambdaChainAkcId], Union[dict, LambdaChain]], List[Union[dict, LambdaChain]]]])

slots.aIRRKnowledgeCommons__canonical_lambda_chains = Slot(uri=AK_SCHEMA.canonical_lambda_chains, name="aIRRKnowledgeCommons__canonical_lambda_chains", curie=AK_SCHEMA.curie('canonical_lambda_chains'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__canonical_lambda_chains, domain=None, range=Optional[Union[Dict[Union[str, CanonicalLambdaChainAkcId], Union[dict, CanonicalLambdaChain]], List[Union[dict, CanonicalLambdaChain]]]])

slots.aIRRKnowledgeCommons__hk_bcell_receptors = Slot(uri=AK_SCHEMA.hk_bcell_receptors, name="aIRRKnowledgeCommons__hk_bcell_receptors", curie=AK_SCHEMA.curie('hk_bcell_receptors'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hk_bcell_receptors, domain=None, range=Optional[Union[Dict[Union[str, HeavyKappaBCRAkcId], Union[dict, HeavyKappaBCR]], List[Union[dict, HeavyKappaBCR]]]])

slots.aIRRKnowledgeCommons__hl_bcell_receptors = Slot(uri=AK_SCHEMA.hl_bcell_receptors, name="aIRRKnowledgeCommons__hl_bcell_receptors", curie=AK_SCHEMA.curie('hl_bcell_receptors'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hl_bcell_receptors, domain=None, range=Optional[Union[Dict[Union[str, HeavyLambdaBCRAkcId], Union[dict, HeavyLambdaBCR]], List[Union[dict, HeavyLambdaBCR]]]])

slots.aIRRKnowledgeCommons__antigens = Slot(uri=AK_SCHEMA.antigens, name="aIRRKnowledgeCommons__antigens", curie=AK_SCHEMA.curie('antigens'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__antigens, domain=None, range=Optional[Union[Dict[Union[str, AntigenAkcId], Union[dict, Antigen]], List[Union[dict, Antigen]]]])

slots.aIRRKnowledgeCommons__epitopes = Slot(uri=AK_SCHEMA.epitopes, name="aIRRKnowledgeCommons__epitopes", curie=AK_SCHEMA.curie('epitopes'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__epitopes, domain=None, range=Optional[Union[Dict[Union[str, EpitopeAkcId], Union[dict, Epitope]], List[Union[dict, Epitope]]]])

slots.aIRRKnowledgeCommons__mhcs = Slot(uri=AK_SCHEMA.mhcs, name="aIRRKnowledgeCommons__mhcs", curie=AK_SCHEMA.curie('mhcs'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__mhcs, domain=None, range=Optional[Union[Dict[Union[str, MajorHistocompatibilityComplexAkcId], Union[dict, MajorHistocompatibilityComplex]], List[Union[dict, MajorHistocompatibilityComplex]]]])

slots.aIRRKnowledgeCommons__ab_tcell_complexes = Slot(uri=AK_SCHEMA.ab_tcell_complexes, name="aIRRKnowledgeCommons__ab_tcell_complexes", curie=AK_SCHEMA.curie('ab_tcell_complexes'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__ab_tcell_complexes, domain=None, range=Optional[Union[Dict[Union[str, AlphaBetaTCRpMHCComplexAkcId], Union[dict, AlphaBetaTCRpMHCComplex]], List[Union[dict, AlphaBetaTCRpMHCComplex]]]])

slots.aIRRKnowledgeCommons__gd_tcell_complexes = Slot(uri=AK_SCHEMA.gd_tcell_complexes, name="aIRRKnowledgeCommons__gd_tcell_complexes", curie=AK_SCHEMA.curie('gd_tcell_complexes'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__gd_tcell_complexes, domain=None, range=Optional[Union[Dict[Union[str, GammaDeltaTCRpMHCComplexAkcId], Union[dict, GammaDeltaTCRpMHCComplex]], List[Union[dict, GammaDeltaTCRpMHCComplex]]]])

slots.aIRRKnowledgeCommons__hk_bcell_complexes = Slot(uri=AK_SCHEMA.hk_bcell_complexes, name="aIRRKnowledgeCommons__hk_bcell_complexes", curie=AK_SCHEMA.curie('hk_bcell_complexes'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hk_bcell_complexes, domain=None, range=Optional[Union[Dict[Union[str, HeavyKappaBCRAntigenComplexAkcId], Union[dict, HeavyKappaBCRAntigenComplex]], List[Union[dict, HeavyKappaBCRAntigenComplex]]]])

slots.aIRRKnowledgeCommons__hl_bcell_complexes = Slot(uri=AK_SCHEMA.hl_bcell_complexes, name="aIRRKnowledgeCommons__hl_bcell_complexes", curie=AK_SCHEMA.curie('hl_bcell_complexes'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hl_bcell_complexes, domain=None, range=Optional[Union[Dict[Union[str, HeavyLambdaBCRAntigenComplexAkcId], Union[dict, HeavyLambdaBCRAntigenComplex]], List[Union[dict, HeavyLambdaBCRAntigenComplex]]]])

slots.aIRRKnowledgeCommons__ab_complex_composites = Slot(uri=AK_SCHEMA.ab_complex_composites, name="aIRRKnowledgeCommons__ab_complex_composites", curie=AK_SCHEMA.curie('ab_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__ab_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, AlphaBetaTCRComplexCompositeAkcId], Union[dict, AlphaBetaTCRComplexComposite]], List[Union[dict, AlphaBetaTCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__gd_complex_composites = Slot(uri=AK_SCHEMA.gd_complex_composites, name="aIRRKnowledgeCommons__gd_complex_composites", curie=AK_SCHEMA.curie('gd_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__gd_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, GammaDeltaTCRComplexCompositeAkcId], Union[dict, GammaDeltaTCRComplexComposite]], List[Union[dict, GammaDeltaTCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__hk_complex_composites = Slot(uri=AK_SCHEMA.hk_complex_composites, name="aIRRKnowledgeCommons__hk_complex_composites", curie=AK_SCHEMA.curie('hk_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hk_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, HeavyKappaBCRComplexCompositeAkcId], Union[dict, HeavyKappaBCRComplexComposite]], List[Union[dict, HeavyKappaBCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__hl_complex_composites = Slot(uri=AK_SCHEMA.hl_complex_composites, name="aIRRKnowledgeCommons__hl_complex_composites", curie=AK_SCHEMA.curie('hl_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__hl_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, HeavyLambdaBCRComplexCompositeAkcId], Union[dict, HeavyLambdaBCRComplexComposite]], List[Union[dict, HeavyLambdaBCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__paired_ab_complex_composites = Slot(uri=AK_SCHEMA.paired_ab_complex_composites, name="aIRRKnowledgeCommons__paired_ab_complex_composites", curie=AK_SCHEMA.curie('paired_ab_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__paired_ab_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, PairedAlphaBetaTCRComplexCompositeAkcId], Union[dict, PairedAlphaBetaTCRComplexComposite]], List[Union[dict, PairedAlphaBetaTCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__paired_gd_complex_composites = Slot(uri=AK_SCHEMA.paired_gd_complex_composites, name="aIRRKnowledgeCommons__paired_gd_complex_composites", curie=AK_SCHEMA.curie('paired_gd_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__paired_gd_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, PairedGammaDeltaTCRComplexCompositeAkcId], Union[dict, PairedGammaDeltaTCRComplexComposite]], List[Union[dict, PairedGammaDeltaTCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__paired_hk_complex_composites = Slot(uri=AK_SCHEMA.paired_hk_complex_composites, name="aIRRKnowledgeCommons__paired_hk_complex_composites", curie=AK_SCHEMA.curie('paired_hk_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__paired_hk_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, PairedHeavyKappaBCRComplexCompositeAkcId], Union[dict, PairedHeavyKappaBCRComplexComposite]], List[Union[dict, PairedHeavyKappaBCRComplexComposite]]]])

slots.aIRRKnowledgeCommons__paired_hl_complex_composites = Slot(uri=AK_SCHEMA.paired_hl_complex_composites, name="aIRRKnowledgeCommons__paired_hl_complex_composites", curie=AK_SCHEMA.curie('paired_hl_complex_composites'),
                   model_uri=AK_SCHEMA.aIRRKnowledgeCommons__paired_hl_complex_composites, domain=None, range=Optional[Union[Dict[Union[str, PairedHeavyLambdaBCRComplexCompositeAkcId], Union[dict, PairedHeavyLambdaBCRComplexComposite]], List[Union[dict, PairedHeavyLambdaBCRComplexComposite]]]])

slots.queryObject__tcr = Slot(uri=AK_SCHEMA.tcr, name="queryObject__tcr", curie=AK_SCHEMA.curie('tcr'),
                   model_uri=AK_SCHEMA.queryObject__tcr, domain=None, range=Optional[Union[dict, QueryTCR]])

slots.queryObject__bcr = Slot(uri=AK_SCHEMA.bcr, name="queryObject__bcr", curie=AK_SCHEMA.curie('bcr'),
                   model_uri=AK_SCHEMA.queryObject__bcr, domain=None, range=Optional[Union[dict, QueryIG]])

slots.queryObject__assay = Slot(uri=AK_SCHEMA.assay, name="queryObject__assay", curie=AK_SCHEMA.curie('assay'),
                   model_uri=AK_SCHEMA.queryObject__assay, domain=None, range=Optional[Union[dict, QueryExperiment]])

slots.queryTCR__receptor = Slot(uri=AK_SCHEMA.receptor, name="queryTCR__receptor", curie=AK_SCHEMA.curie('receptor'),
                   model_uri=AK_SCHEMA.queryTCR__receptor, domain=None, range=Optional[Union[dict, TCellReceptor]])

slots.queryTCR__mhc = Slot(uri=AK_SCHEMA.mhc, name="queryTCR__mhc", curie=AK_SCHEMA.curie('mhc'),
                   model_uri=AK_SCHEMA.queryTCR__mhc, domain=None, range=Optional[str])

slots.queryTCR__epitope = Slot(uri=AK_SCHEMA.epitope, name="queryTCR__epitope", curie=AK_SCHEMA.curie('epitope'),
                   model_uri=AK_SCHEMA.queryTCR__epitope, domain=None, range=Optional[Union[dict, Epitope]])

slots.queryTCR__antigen = Slot(uri=AK_SCHEMA.antigen, name="queryTCR__antigen", curie=AK_SCHEMA.curie('antigen'),
                   model_uri=AK_SCHEMA.queryTCR__antigen, domain=None, range=Optional[str])

slots.queryAlphaBetaTCR__tra_chain = Slot(uri=AK_SCHEMA.tra_chain, name="queryAlphaBetaTCR__tra_chain", curie=AK_SCHEMA.curie('tra_chain'),
                   model_uri=AK_SCHEMA.queryAlphaBetaTCR__tra_chain, domain=None, range=Optional[Union[dict, Chain]])

slots.queryAlphaBetaTCR__trb_chain = Slot(uri=AK_SCHEMA.trb_chain, name="queryAlphaBetaTCR__trb_chain", curie=AK_SCHEMA.curie('trb_chain'),
                   model_uri=AK_SCHEMA.queryAlphaBetaTCR__trb_chain, domain=None, range=Optional[Union[dict, Chain]])

slots.queryIG__receptor = Slot(uri=AK_SCHEMA.receptor, name="queryIG__receptor", curie=AK_SCHEMA.curie('receptor'),
                   model_uri=AK_SCHEMA.queryIG__receptor, domain=None, range=Optional[Union[dict, BCellReceptor]])

slots.queryIG__antigen = Slot(uri=AK_SCHEMA.antigen, name="queryIG__antigen", curie=AK_SCHEMA.curie('antigen'),
                   model_uri=AK_SCHEMA.queryIG__antigen, domain=None, range=Optional[str])

slots.queryExperiment__specimen = Slot(uri=AK_SCHEMA.specimen, name="queryExperiment__specimen", curie=AK_SCHEMA.curie('specimen'),
                   model_uri=AK_SCHEMA.queryExperiment__specimen, domain=None, range=Optional[Union[dict, Specimen]])

slots.queryExperiment__participant = Slot(uri=AK_SCHEMA.participant, name="queryExperiment__participant", curie=AK_SCHEMA.curie('participant'),
                   model_uri=AK_SCHEMA.queryExperiment__participant, domain=None, range=Optional[Union[dict, Participant]])

slots.queryExperiment__investigation = Slot(uri=AK_SCHEMA.investigation, name="queryExperiment__investigation", curie=AK_SCHEMA.curie('investigation'),
                   model_uri=AK_SCHEMA.queryExperiment__investigation, domain=None, range=Optional[Union[dict, Investigation]])

slots.queryExperiment__life_events = Slot(uri=AK_SCHEMA.life_events, name="queryExperiment__life_events", curie=AK_SCHEMA.curie('life_events'),
                   model_uri=AK_SCHEMA.queryExperiment__life_events, domain=None, range=Optional[Union[Dict[Union[str, LifeEventAkcId], Union[dict, LifeEvent]], List[Union[dict, LifeEvent]]]])

slots.queryExperiment__specimen_processing = Slot(uri=AK_SCHEMA.specimen_processing, name="queryExperiment__specimen_processing", curie=AK_SCHEMA.curie('specimen_processing'),
                   model_uri=AK_SCHEMA.queryExperiment__specimen_processing, domain=None, range=Optional[Union[Dict[Union[str, SpecimenProcessingAkcId], Union[dict, SpecimenProcessing]], List[Union[dict, SpecimenProcessing]]]])

slots.BiomedicalInvestigations_parent = Slot(uri=AK_SCHEMA.parent, name="BiomedicalInvestigations_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.BiomedicalInvestigations_parent, domain=BiomedicalInvestigations, range=Optional[Union[Union[str, BiomedicalInvestigationsTermId], List[Union[str, BiomedicalInvestigationsTermId]]]])

slots.PhenotypeAndTraits_parent = Slot(uri=AK_SCHEMA.parent, name="PhenotypeAndTraits_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.PhenotypeAndTraits_parent, domain=PhenotypeAndTraits, range=Optional[Union[Union[str, PhenotypeAndTraitsTermId], List[Union[str, PhenotypeAndTraitsTermId]]]])

slots.Diseases_parent = Slot(uri=AK_SCHEMA.parent, name="Diseases_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.Diseases_parent, domain=Diseases, range=Optional[Union[Union[str, DiseasesTermId], List[Union[str, DiseasesTermId]]]])

slots.Cells_parent = Slot(uri=AK_SCHEMA.parent, name="Cells_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.Cells_parent, domain=Cells, range=Optional[Union[Union[str, CellsTermId], List[Union[str, CellsTermId]]]])

slots.MHCRestriction_parent = Slot(uri=AK_SCHEMA.parent, name="MHCRestriction_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.MHCRestriction_parent, domain=MHCRestriction, range=Optional[Union[Union[str, MHCRestrictionTermId], List[Union[str, MHCRestrictionTermId]]]])

slots.TaxonomicSpecies_parent = Slot(uri=AK_SCHEMA.parent, name="TaxonomicSpecies_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.TaxonomicSpecies_parent, domain=TaxonomicSpecies, range=Optional[Union[Union[str, TaxonomicSpeciesTermId], List[Union[str, TaxonomicSpeciesTermId]]]])

slots.UberAnatomy_parent = Slot(uri=AK_SCHEMA.parent, name="UberAnatomy_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.UberAnatomy_parent, domain=UberAnatomy, range=Optional[Union[Union[str, UberAnatomyTermId], List[Union[str, UberAnatomyTermId]]]])

slots.Units_parent = Slot(uri=AK_SCHEMA.parent, name="Units_parent", curie=AK_SCHEMA.curie('parent'),
                   model_uri=AK_SCHEMA.Units_parent, domain=Units, range=Optional[Union[Union[str, UnitsTermId], List[Union[str, UnitsTermId]]]])

slots.Participant_species = Slot(uri=AK_SCHEMA.species, name="Participant_species", curie=AK_SCHEMA.curie('species'),
                   model_uri=AK_SCHEMA.Participant_species, domain=Participant, range=Optional[Union[str, TaxonomicSpeciesTermId]])

slots.Participant_sex = Slot(uri=AK_SCHEMA.sex, name="Participant_sex", curie=AK_SCHEMA.curie('sex'),
                   model_uri=AK_SCHEMA.Participant_sex, domain=Participant, range=Optional[Union[str, PhenotypeAndTraitsTermId]])

slots.Participant_age_unit = Slot(uri=AK_SCHEMA.age_unit, name="Participant_age_unit", curie=AK_SCHEMA.curie('age_unit'),
                   model_uri=AK_SCHEMA.Participant_age_unit, domain=Participant, range=Optional[Union[str, UnitsTermId]])

slots.Specimen_tissue = Slot(uri=AK_SCHEMA.tissue, name="Specimen_tissue", curie=AK_SCHEMA.curie('tissue'),
                   model_uri=AK_SCHEMA.Specimen_tissue, domain=Specimen, range=Optional[Union[str, UberAnatomyTermId]])

slots.CellIsolationProcessing_cell_subset = Slot(uri=AK_SCHEMA.cell_subset, name="CellIsolationProcessing_cell_subset", curie=AK_SCHEMA.curie('cell_subset'),
                   model_uri=AK_SCHEMA.CellIsolationProcessing_cell_subset, domain=CellIsolationProcessing, range=Optional[Union[str, CellsTermId]])

slots.CellIsolationProcessing_cell_species = Slot(uri=AK_SCHEMA.cell_species, name="CellIsolationProcessing_cell_species", curie=AK_SCHEMA.curie('cell_species'),
                   model_uri=AK_SCHEMA.CellIsolationProcessing_cell_species, domain=CellIsolationProcessing, range=Optional[Union[str, TaxonomicSpeciesTermId]])

slots.TCellReceptorEpitopeSpecificityMeasurement_measurement_category = Slot(uri=AK_SCHEMA.measurement_category, name="TCellReceptorEpitopeSpecificityMeasurement_measurement_category", curie=AK_SCHEMA.curie('measurement_category'),
                   model_uri=AK_SCHEMA.TCellReceptorEpitopeSpecificityMeasurement_measurement_category, domain=TCellReceptorEpitopeSpecificityMeasurement, range=Optional[Union[str, "CategoricalSpecificityEnum"]])

slots.AIRRSequencingData_sequencing_data_id = Slot(uri=AK_SCHEMA.sequencing_data_id, name="AIRRSequencingData_sequencing_data_id", curie=AK_SCHEMA.curie('sequencing_data_id'),
                   model_uri=AK_SCHEMA.AIRRSequencingData_sequencing_data_id, domain=AIRRSequencingData, range=Optional[str])

slots.AIRRGenotypeData_receptor_genotype_set_id = Slot(uri=AK_SCHEMA.receptor_genotype_set_id, name="AIRRGenotypeData_receptor_genotype_set_id", curie=AK_SCHEMA.curie('receptor_genotype_set_id'),
                   model_uri=AK_SCHEMA.AIRRGenotypeData_receptor_genotype_set_id, domain=AIRRGenotypeData, range=Optional[str])

slots.Chain_sequence_aa = Slot(uri=AK_SCHEMA.sequence_aa, name="Chain_sequence_aa", curie=AK_SCHEMA.curie('sequence_aa'),
                   model_uri=AK_SCHEMA.Chain_sequence_aa, domain=Chain, range=Optional[str],
                   pattern=re.compile(r'^[ACDEFGHIKLMNPQRSTVWY]+$'))

slots.Chain_junction_aa = Slot(uri=AK_SCHEMA.junction_aa, name="Chain_junction_aa", curie=AK_SCHEMA.curie('junction_aa'),
                   model_uri=AK_SCHEMA.Chain_junction_aa, domain=Chain, range=Optional[str],
                   pattern=re.compile(r'^C[ACDEFGHIKLMNPQRSTVWY]+$'))

slots.AlphaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="AlphaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.AlphaChain_hash_infer_vdj_sequence_aa, domain=AlphaChain, range=Optional[Union[str, CanonicalAlphaChainAkcId]])

slots.BetaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="BetaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.BetaChain_hash_infer_vdj_sequence_aa, domain=BetaChain, range=Optional[Union[str, CanonicalBetaChainAkcId]])

slots.DeltaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="DeltaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.DeltaChain_hash_infer_vdj_sequence_aa, domain=DeltaChain, range=Optional[Union[str, CanonicalDeltaChainAkcId]])

slots.GammaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="GammaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.GammaChain_hash_infer_vdj_sequence_aa, domain=GammaChain, range=Optional[Union[str, CanonicalGammaChainAkcId]])

slots.HeavyChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="HeavyChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.HeavyChain_hash_infer_vdj_sequence_aa, domain=HeavyChain, range=Optional[Union[str, CanonicalHeavyChainAkcId]])

slots.KappaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="KappaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.KappaChain_hash_infer_vdj_sequence_aa, domain=KappaChain, range=Optional[Union[str, CanonicalKappaChainAkcId]])

slots.LambdaChain_hash_infer_vdj_sequence_aa = Slot(uri=AK_SCHEMA.hash_infer_vdj_sequence_aa, name="LambdaChain_hash_infer_vdj_sequence_aa", curie=AK_SCHEMA.curie('hash_infer_vdj_sequence_aa'),
                   model_uri=AK_SCHEMA.LambdaChain_hash_infer_vdj_sequence_aa, domain=LambdaChain, range=Optional[Union[str, CanonicalLambdaChainAkcId]])

slots.PeptidicEpitope_sequence_aa = Slot(uri=AK_SCHEMA.sequence_aa, name="PeptidicEpitope_sequence_aa", curie=AK_SCHEMA.curie('sequence_aa'),
                   model_uri=AK_SCHEMA.PeptidicEpitope_sequence_aa, domain=PeptidicEpitope, range=Optional[str],
                   pattern=re.compile(r'^[ACDEFGHIKLMNPQRSTVWY]+$'))

slots.DiscontinuousEpitope_positional_residues = Slot(uri=AK_SCHEMA.positional_residues, name="DiscontinuousEpitope_positional_residues", curie=AK_SCHEMA.curie('positional_residues'),
                   model_uri=AK_SCHEMA.DiscontinuousEpitope_positional_residues, domain=DiscontinuousEpitope, range=Optional[str],
                   pattern=re.compile(r'^([ACDEFGHIKLMNPQRSTVWY]\d{1,}, ){0,}[ACDEFGHIKLMNPQRSTVWY]\d{1,}$'))

slots.MajorHistocompatibilityComplex_mhc_ref = Slot(uri=AK_SCHEMA.mhc_ref, name="MajorHistocompatibilityComplex_mhc_ref", curie=AK_SCHEMA.curie('mhc_ref'),
                   model_uri=AK_SCHEMA.MajorHistocompatibilityComplex_mhc_ref, domain=MajorHistocompatibilityComplex, range=Optional[Union[str, MHCRestrictionTermId]])

slots.Acknowledgement_acknowledgement_id = Slot(uri=AK_SCHEMA.acknowledgement_id, name="Acknowledgement_acknowledgement_id", curie=AK_SCHEMA.curie('acknowledgement_id'),
                   model_uri=AK_SCHEMA.Acknowledgement_acknowledgement_id, domain=Acknowledgement, range=Union[str, AcknowledgementAcknowledgementId])

slots.RearrangedSequence_sequence_id = Slot(uri=AK_SCHEMA.sequence_id, name="RearrangedSequence_sequence_id", curie=AK_SCHEMA.curie('sequence_id'),
                   model_uri=AK_SCHEMA.RearrangedSequence_sequence_id, domain=RearrangedSequence, range=Union[str, RearrangedSequenceSequenceId])

slots.UnrearrangedSequence_sequence_id = Slot(uri=AK_SCHEMA.sequence_id, name="UnrearrangedSequence_sequence_id", curie=AK_SCHEMA.curie('sequence_id'),
                   model_uri=AK_SCHEMA.UnrearrangedSequence_sequence_id, domain=UnrearrangedSequence, range=Union[str, UnrearrangedSequenceSequenceId])

slots.SequenceDelineationV_sequence_delineation_id = Slot(uri=AK_SCHEMA.sequence_delineation_id, name="SequenceDelineationV_sequence_delineation_id", curie=AK_SCHEMA.curie('sequence_delineation_id'),
                   model_uri=AK_SCHEMA.SequenceDelineationV_sequence_delineation_id, domain=SequenceDelineationV, range=Union[str, SequenceDelineationVSequenceDelineationId])

slots.AlleleDescription_allele_description_id = Slot(uri=AK_SCHEMA.allele_description_id, name="AlleleDescription_allele_description_id", curie=AK_SCHEMA.curie('allele_description_id'),
                   model_uri=AK_SCHEMA.AlleleDescription_allele_description_id, domain=AlleleDescription, range=Union[str, AlleleDescriptionAlleleDescriptionId])

slots.GermlineSet_germline_set_id = Slot(uri=AK_SCHEMA.germline_set_id, name="GermlineSet_germline_set_id", curie=AK_SCHEMA.curie('germline_set_id'),
                   model_uri=AK_SCHEMA.GermlineSet_germline_set_id, domain=GermlineSet, range=Union[str, GermlineSetGermlineSetId])

slots.GenotypeSet_receptor_genotype_set_id = Slot(uri=AK_SCHEMA.receptor_genotype_set_id, name="GenotypeSet_receptor_genotype_set_id", curie=AK_SCHEMA.curie('receptor_genotype_set_id'),
                   model_uri=AK_SCHEMA.GenotypeSet_receptor_genotype_set_id, domain=GenotypeSet, range=Union[str, GenotypeSetReceptorGenotypeSetId])

slots.Genotype_receptor_genotype_id = Slot(uri=AK_SCHEMA.receptor_genotype_id, name="Genotype_receptor_genotype_id", curie=AK_SCHEMA.curie('receptor_genotype_id'),
                   model_uri=AK_SCHEMA.Genotype_receptor_genotype_id, domain=Genotype, range=Union[str, GenotypeReceptorGenotypeId])

slots.MHCGenotypeSet_mhc_genotype_set_id = Slot(uri=AK_SCHEMA.mhc_genotype_set_id, name="MHCGenotypeSet_mhc_genotype_set_id", curie=AK_SCHEMA.curie('mhc_genotype_set_id'),
                   model_uri=AK_SCHEMA.MHCGenotypeSet_mhc_genotype_set_id, domain=MHCGenotypeSet, range=Union[str, MHCGenotypeSetMhcGenotypeSetId])

slots.MHCGenotype_mhc_genotype_id = Slot(uri=AK_SCHEMA.mhc_genotype_id, name="MHCGenotype_mhc_genotype_id", curie=AK_SCHEMA.curie('mhc_genotype_id'),
                   model_uri=AK_SCHEMA.MHCGenotype_mhc_genotype_id, domain=MHCGenotype, range=Union[str, MHCGenotypeMhcGenotypeId])

slots.MHCAllele_allele_designation = Slot(uri=AK_SCHEMA.allele_designation, name="MHCAllele_allele_designation", curie=AK_SCHEMA.curie('allele_designation'),
                   model_uri=AK_SCHEMA.MHCAllele_allele_designation, domain=MHCAllele, range=Union[str, MHCAlleleAlleleDesignation])

slots.Study_study_id = Slot(uri=AK_SCHEMA.study_id, name="Study_study_id", curie=AK_SCHEMA.curie('study_id'),
                   model_uri=AK_SCHEMA.Study_study_id, domain=Study, range=Union[str, StudyStudyId])

slots.SequencingData_sequencing_data_id = Slot(uri=AK_SCHEMA.sequencing_data_id, name="SequencingData_sequencing_data_id", curie=AK_SCHEMA.curie('sequencing_data_id'),
                   model_uri=AK_SCHEMA.SequencingData_sequencing_data_id, domain=SequencingData, range=Union[str, SequencingDataSequencingDataId])

slots.DataProcessing_data_processing_id = Slot(uri=AK_SCHEMA.data_processing_id, name="DataProcessing_data_processing_id", curie=AK_SCHEMA.curie('data_processing_id'),
                   model_uri=AK_SCHEMA.DataProcessing_data_processing_id, domain=DataProcessing, range=Union[str, DataProcessingDataProcessingId])

slots.Repertoire_repertoire_id = Slot(uri=AK_SCHEMA.repertoire_id, name="Repertoire_repertoire_id", curie=AK_SCHEMA.curie('repertoire_id'),
                   model_uri=AK_SCHEMA.Repertoire_repertoire_id, domain=Repertoire, range=Union[str, RepertoireRepertoireId])

slots.RepertoireGroup_repertoire_group_id = Slot(uri=AK_SCHEMA.repertoire_group_id, name="RepertoireGroup_repertoire_group_id", curie=AK_SCHEMA.curie('repertoire_group_id'),
                   model_uri=AK_SCHEMA.RepertoireGroup_repertoire_group_id, domain=RepertoireGroup, range=Union[str, RepertoireGroupRepertoireGroupId])

slots.Alignment_sequence_id = Slot(uri=AK_SCHEMA.sequence_id, name="Alignment_sequence_id", curie=AK_SCHEMA.curie('sequence_id'),
                   model_uri=AK_SCHEMA.Alignment_sequence_id, domain=Alignment, range=Union[str, AlignmentSequenceId])

slots.Rearrangement_sequence_id = Slot(uri=AK_SCHEMA.sequence_id, name="Rearrangement_sequence_id", curie=AK_SCHEMA.curie('sequence_id'),
                   model_uri=AK_SCHEMA.Rearrangement_sequence_id, domain=Rearrangement, range=Union[str, RearrangementSequenceId])

slots.Clone_clone_id = Slot(uri=AK_SCHEMA.clone_id, name="Clone_clone_id", curie=AK_SCHEMA.curie('clone_id'),
                   model_uri=AK_SCHEMA.Clone_clone_id, domain=Clone, range=Union[str, CloneCloneId])

slots.Tree_tree_id = Slot(uri=AK_SCHEMA.tree_id, name="Tree_tree_id", curie=AK_SCHEMA.curie('tree_id'),
                   model_uri=AK_SCHEMA.Tree_tree_id, domain=Tree, range=Union[str, TreeTreeId])

slots.Cell_cell_id = Slot(uri=AK_SCHEMA.cell_id, name="Cell_cell_id", curie=AK_SCHEMA.curie('cell_id'),
                   model_uri=AK_SCHEMA.Cell_cell_id, domain=Cell, range=Union[str, CellCellId])

slots.CellExpression_expression_id = Slot(uri=AK_SCHEMA.expression_id, name="CellExpression_expression_id", curie=AK_SCHEMA.curie('expression_id'),
                   model_uri=AK_SCHEMA.CellExpression_expression_id, domain=CellExpression, range=Union[str, CellExpressionExpressionId])

slots.Receptor_receptor_id = Slot(uri=AK_SCHEMA.receptor_id, name="Receptor_receptor_id", curie=AK_SCHEMA.curie('receptor_id'),
                   model_uri=AK_SCHEMA.Receptor_receptor_id, domain=Receptor, range=Union[str, ReceptorReceptorId])

slots.SampleProcessing_sample_processing_id = Slot(uri=AK_SCHEMA.sample_processing_id, name="SampleProcessing_sample_processing_id", curie=AK_SCHEMA.curie('sample_processing_id'),
                   model_uri=AK_SCHEMA.SampleProcessing_sample_processing_id, domain=SampleProcessing, range=Union[str, SampleProcessingSampleProcessingId])
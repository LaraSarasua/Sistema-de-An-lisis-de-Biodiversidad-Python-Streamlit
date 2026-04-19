# Atributos || Dataset IADIZA

### gbifID
* Identificador numérico y estable asignado por GBIF a un registro de ocurrencia.
* Ejemplo: 1660908055
### license
* Un documento legal que otorga permiso oficial para hacer algo con el recurso.
* Ejemplo: CC_BY_NC_4_0
### modified
* Fecha en la que se modificó el recurso.
* Ejemplo:2015-05-19T00:00:00Z
### institutionCode	
* Un identificador de la institución que tiene la custodia del(los) objeto(s) o información mencionada en el registro.
* Ejemplo: IADIZA
### collectionCode
* Un identificador de la colección o conjunto de datos del que se derivó el registro.
* Ejemplo: COI
### basisOfRecord
* La naturaleza específica del registro de datos.
* Ejemplo: PRESERVED_SPECIMEN
### occurrenceID	
* Un identificador para dwc:Occurrence (en contraposición a un registro digital particular de dwc:Occurrence). En ausencia de un identificador global único persistente, construye uno a partir de una combinación de identificadores en el registro que hará que el dwc:occurrenceID sea globalmente único.
* Ejemplo: IADIZA:COI:006861
### catalogNumber
* Un identificador (preferiblemente único) para el registro dentro del conjunto de datos o la colección.
* Ejemplo: 6861
### recordedBy
* Una lista (concatenada y separada) de nombres de personas, grupos u organizaciones responsables de registrar el dwc:Occurrence original. El recolector u observador principal, especialmente aquel que aplica un identificador personal (dwc:recordNumber), debe ser listado primero
* Ejemplo: R.G. Spurr
### occurrenceStatus
* Una afirmación sobre la presencia o ausencia de un dwc:Taxon en un dcterms:Location.
* Ejemplo: PRESENT

### continent
* El nombre del continente en el que aparece el dcterms:Location.
* Ejemplo: SOUTH_AMERICA
### country
* El nombre completo y sin abreviatura de la siguiente región administrativa más pequeña que stateProvince (condado, shire, departamento, etc.) en la que se encuentran los dcterms:Location
* Ejemplo:Pilcaniyeu
### countryCode
* El código estándar para el país en el que ocurre el dcterms:Location.
* Ejemplo: AR
### stateProvince
* El nombre de la siguiente región administrativa más pequeña que el país (estado, provincia, cantón, departamento, región, etc.) en la que aparecen los términos dc:Ubicación.
* Ejemplo: Río Negro
### locality
* La descripción específica del lugar.
* Ejemplo: Lago Los Juncos, Est. Perito Moreno 900m
### scientificName
* El nombre científico completo, con la autoría y la fecha si se conoce. Al formar parte de un dwc:Identification, este debe ser el nombre en el rango taxonómico de nivel más bajo que se pueda determinar. Este término no debe contener cualificaciones de identificación, que en su lugar deben proporcionarse en el término dwc:identificationQualifier.
* Ejemplo: Chloephaga picta (J.F.Gmelin, 1789)
### kingdom
* El nombre científico completo del reino en el que se clasifica el dwc:Taxon.
* Ejemplo: Animalia
### phylum
* El nombre científico completo del filo o división en el que se clasifica el dwc:Taxon.
* Ejemplo: Chordata
### class
* El nombre científico completo de la clase en la que se clasifica el dwc:Taxon.
* Ejemplo: Aves
### order
* El nombre científico completo del orden en que se clasifica el dwc:Taxon.
* Ejemplo: Anseriformes
### family
* El nombre científico completo de la familia en la que se clasifica el dwc:Taxon.
* Ejemplo: Anatidae
### genus	
* El nombre científico completo del género en el que se clasifica el dwc:Taxon.
* Ejemplo: Chloephaga
### genericName	
* La parte de género del dwc:scientificName sin autoría.
* Ejemplo: Chloephaga

### specificEpithet
* El nombre del primer o epíteto de especie del dwc: NombreCientífico.
* Ejemplo: picta

### taxonRank	
* El rango taxonómico del nombre más específico en el dwc:scientificName.
* Ejemplo: SPECIES
### taxonomicStatus
* El estado del uso del dwc:scientificName como etiqueta para un taxón. Requiere opinión taxonómica para definir el alcance de un dwc:Taxon. Las reglas de prioridad se utilizan entonces para definir el estatus taxonómico de la nomenclatura contenida en ese ámbito, combinada con la opinión de los expertos. Debe estar vinculado a una referencia taxonómica específica que defina el concepto.
* Ejemplo: ACCEPTED
### datasetKey
* La clave UUID para el conjunto de datos registrada en GBIF.
* Ejemplo: a0d072fc-e6be-45d7-9fa8-afa4b38b788a
### lastInterpreted
* Marca temporal de la última vez que el registro fue (re)interpretado por GBIF.
* Ejemplo: 2025-11-25T07:12:45.267Z
### issue
* Cualquier problema detectado durante el procesamiento e interpretación del registro. Consulta enumeración OccurrenceIssue para posibles valores.
* Ejemplo: CONTINENT_DERIVED_FROM_COUNTRY;IDENTIFIED_DATE_INVALID;INSTITUTION_MATCH_NONE
### hascordinate
* Booleano indica que existe una latitud y longitud válidas. Aunque exista, podría seguir teniendo problemas, consulta hasGeospatialIssues y issue.
* Ejemplo: FALSE
### hasgeospatiallssues
* Booleano que indica que alguna regla de validación espacial no ha pasado. Se utiliza principalmente para indicar que el registro no debe mostrarse en un mapa
* Ejemplo: FALSE
### taxonkey
* La tecla de la columna vertebral GBIF.
El uso de nombre de columna vertebral GBIF que mejor coincide y acepta que representa esta ocurrencia. En caso de que el nombre científico literal y su clasificación solo puedan ser asignados a un rango superior, esto se hará representan el rango más bajo que coincide. En el peor de los casos, esto podría ser simplemente, por ejemplo, Animalia.
En cambio, dwc:taxonID solo se usa para los IDs de origen, similar a occurrenceID
* Ejemplo: 5232428
### acceptedTaxonKey
* La clave de columna vertebral GBIF de la clave taxonal aceptada.
* Ejemplo: 5232428
### kingdomKey
* La clave del reino aceptado en la taxonomía.
* Ejemplo: 1
### phylumKey
* La clave del filo aceptado en la taxonomía.
* Ejemplo: 44
### classKey
* La clave para la clase aceptada en la taxonomía.
* Ejemplo: 212
### orderKey
* La clave para el orden aceptado en la taxonomía.
* Ejemplo: 1108
### familyKey
* La clave para la superfamilia aceptada en la taxonomía.
* Ejemplo: 2986
### genusKey
* La clave del género aceptado en la taxonomía.
* Ejemplo: 2497988
### speciesKey
* La clave principal de la especie aceptada. En caso de que el taxonKey sea de rango superior al de especie (por ejemplo, especie) Key es nulo. En caso de taxonKey representa un taxón infraespecífico, la especie Key apunta a la especie la infraespecie se clasifica como. En caso de que el taxón sea una especie, la especie Key es la misma.
* Ejemplo: 5232428
### species
* El nombre canónico sin autoría de la especie aceptada.
* Ejemplo: Chloephaga picta.
### acceptedScientificName
* El nombre científico del tipo asociado aceptóNubKey.
* Ejemplo: Chloephaga picta (J.F.Gmelin, 1789).
### verbatimScientificName
* Nombre científico tal como lo proporciona la fuente.
* Ejemplo: Chloephaga picta.
### protocol
* El tipo de protocolo que se usaba cuando GBIF rastreó por última vez el registro. Consulta enumeración por EndpointType para posibles valores.
* Ejemplo: EML
### lastParsed
* La fecha en que este disco fue analizado por última vez de xml/json en bruto a un registro GBIF literalmente.
* Ejemplo: 2025-11-25T07:12:45.267Z.
### lastCrawled
* La fecha en que este registro fue rastreado/cosechado por última vez por GBIF desde el endpoint.
* Ejemplo: 2025-11-24T06:34:24.956Z.
### repatriated
* Booleano indica si el país de publicación es diferente al país de ubicación.
* Ejemplo: FALSE.
### isSequenced
* Ocurrencia de banderas cuando existen secuencias/extensión asociadas
* Ejemplo: FALSE
### gbifRegion
* Región GBIF según el código de país
* Ejemplo: LATIN_AMERICA.
### publishedByGbifRegion
* Región GBIF basada en el código de país de publicación.
* Ejemplo: LATIN_AMERICA.
### iucnRedListCategory
* Indica el estado de conservacion de una especie.
* Ejemplo: LC


# Atributos sin valores en el dataset

##accessRights	
##bibliographicCitation	
##language
##publisher	
##references	
##rightsHolder	
##type	
##institutionID	
##collectionID	
##datasetID
##datasetName
##ownerInstitutionCode	
##informationWithheld	
##dataGeneralizations	
##dynamicProperties
##recordNumber
##recordedByID	
##individualCount	
##organismQuantity	
##organismQuantity
##Type
##sex	
##lifeStage	
##reproductiveCondition	
##caste	
##behavior	
##vitality	
##establishmentMeans	
##degreeOfEstablishment	
##pathway
##georeferenceVerificationStatus
##preparations	
##disposition	
##associatedOccurrences	
##associatedReferences
##associatedSequences	
##associatedTaxa	
##otherCatalogNumbers	
##occurrenceRemarks	
##organismID	
##organismName	
##organismScope
##associatedOrganisms	
##previousIdentifications	
##organismRemarks	
##materialEntityID	
##materialEntityRemarks	
##verbatimLabel	
##materialSampleID	
##eventID	
##parentEventID	
##eventType	
##fieldNumber	
##eventDate	
##eventTime
##startDayOfYear	
##endDayOfYear	
##year	
##month	
##day	
##verbatimEventDate	
##habitat	
##samplingProtocol	
##sampleSizeValue	
##sampleSizeUnit	
##samplingEffort	
##fieldNotes	
##eventRemarks
##locationID	
##higherGeographyID	
##higherGeography	
##waterBody	
##islandGroup	
##island	
##municipality
##verbatimLocality
##verbatimElevation	
##verticalDatum	
##verbatimDepth	
##minimumDistanceAboveSurfaceInMeters	
##maximumDistanceAboveSurfaceInMeters	
##locationAccordingTo	
##locationRemarks	
##decimalLatitude	
##decimalLongitude	
##coordinateUncertaintyInMeters	
##coordinatePrecision	
##pointRadiusSpatialFit	
##verbatimCoordinateSystem
##verbatimSRS	
##footprintWKT	
##footprintSRS	
##footprintSpatialFit	
##georeferencedBy	
##georeferencedDate	
##georeferenceProtocol	
##georeferenceSources	
##georeferenceRemarks	
##geologicalContextID	
##earliestEonOrLowestEonothem	
##latestEonOrHighestEonothem	
##earliestEraOrLowestErathem
##latestEraOrHighestErathem
##earliestPeriodOrLowestSystem	
##latestPeriodOrHighestSystem	
##earliestEpochOrLowestSeries	
##latestEpochOrHighestSeries	
##earliestAgeOrLowestStage	
##latestAgeOrHighestStage	
##lowestBiostratigraphicZone	
##highestBiostratigraphicZone	
##lithostratigraphicTerms	
##group	
##formation	
##member
##bed	
##identificationID	
##verbatimIdentification	
##identificationQualifier	
##typeStatus	
##identifiedBy	
##identifiedByID	
##dateIdentified	
##identificationReferences	
##identificationVerificationStatus	
##identificationRemarks	
##taxonID
##scientificNameID	
##acceptedNameUsageID	
##parentNameUsageID	
##originalNameUsageID	
##nameAccordingToID	
##namePublishedInID	
##taxonConceptID	
##acceptedNameUsage	
##parentNameUsage	
##originalNameUsage	
##nameAccordingTo	
##namePublishedIn
##higherClassification	
##superfamily	
##subfamily	
##tribe	
##subtribe	
##subgenus
##infragenericEpithet	
##infraspecificEpithet	
##cultivarEpithet	
##verbatimTaxonRank	
##vernacularName	
##nomenclaturalCode	
##nomenclaturalStatus	
##taxonRemarks
##publishingCountry	
##elevationAccuracy	
##depth	
##depthAccuracy	
##distanceFromCentroidInMeters
##taxonomicIssue	
##nonTaxonomicIssue	
##mediaType
##superfamilyKey	
##subfamilyKey	
##tribeKey	
##subtribeKey
##subgenusKey	
##relativeOrganismQuantity	
##projectId	
##level0Name	
##level1Gid	
##level1Name	
##level2Gid	
##level2Name	
##level3Gid	
##level3Name
##isInvasive
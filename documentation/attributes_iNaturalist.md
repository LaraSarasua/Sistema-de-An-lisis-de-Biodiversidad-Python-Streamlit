# Atributos || Dataset iNaturalist

### id
* Identificador numérico.
* Ejemplo: 254213783

### ocurrenceID
* Un identificador para el elemento dwc:Occurrence
* Ejemplo: https://www.inaturalist.org/observations/42369866

### basisOfRecord
* La naturaleza del registro.
* Ejemplo: HumanObservation

### modified
* Fecha en la que se modificó el recurso.
* Ejemplo: 2020-10-27T19:46:33Z

### institutionCode
* El nombre que utiliza la institución que tiene en su poder el objeto.
* Ejemplo: iNaturalist

### collectionCode
* El nombre que identifica la colección del que se ha extraído el registro.
* Ejemplo: Observations

### datasetName
* El nombre que identifica el conjunto de datos del que se ha extraído el registro.
* Ejemplo: iNaturalist research-grade observations

### informationWithheld
* Información adicional que no se ha incluido en el registro.
* Ejemplo: Coordinate uncertainty increased to 29304m at the request of the observer

### catalogNumber
* Un identificador (preferiblemente único) para el registro dentro del conjunto de datos o la colección.
* Ejemplo: 42369866

### references 
* Un recurso relacionado al que el recurso descrito hace referencia, cita o menciona de alguna otra forma.
* Ejemplo: https://www.inaturalist.org/observations/42369866

### recordedBy
* Una lista (concatenada y separada) de nombres de personas, grupos u organizaciones responsables de registrar el dwc:Occurrence original. El recolector u observador principal, especialmente aquel que aplica un identificador personal (dwc:recordNumber), debe ser listado primero.
* Ejemplo: Pablo H Capovilla

### identifiedBy
* Una lista (concatenada y separada) de nombres de personas, grupos u organizaciones que asignaron el dwc:Taxon al sujeto.
* Ejemplo: Pablo H Capovilla

### captive
* La observación es de un organismo que existe en el tiempo y lugar en el que lo encuentra se observó porque los humanos lo quisieron en ese momento. 
* Ejemplo: wild

### eventDate
* La fecha-hora o intervalo durante el cual ocurrió un evento dwc:Evento. Para ocurrencias, esta es la fecha y hora en la que se registró el evento dwc:Evento. No es adecuado para un tiempo en un contexto geológico.
* Ejemplo: 2018-03-31T08:09:00-03:00

### eventTime
* El tiempo o intervalo durante el cual ocurrió un evento dwc:Evento.
* Ejemplo: 08:09:00-03:00

### verbatimEventDate
* La representación original literal de la información de fecha y hora para un dwc:Event.
* Ejemplo: 2018/03/31 8:09 AM -0300

### verbatimLocality
* La descripción textual original del lugar.
* Ejemplo: Gral Obligado, Santa Fe, Argentina

### decimalLatitude
* La latitud geográfica (en grados decimales, usando el sistema de referencia espacial dado en dwc:geodeticDatum) del centro geográfico de un dcterms:Location. Los valores positivos están al norte del ecuador, los negativos al sur de él. Los valores legales se sitúan entre -90 y 90, inclusive.
* Ejemplo: -28.5015951692

### decimalLongitude
* La longitud geográfica (en grados decimales, usando el sistema de referencia espacial dado en dwc:geodeticDatum) del centro geográfico de un dcterms:Location. Los valores positivos están al este del Meridiano de Greenwich, los valores negativos al oeste de este. Los valores legales se sitúan entre -180 y 180, inclusive.
* Ejemplo: -59.2650295264

### coordinateUncertaintyInMeters
* La distancia horizontal (en metros) desde el dwc:Latitud decimal dado y dwc:LongitudeDecimal que describen el círculo más pequeño que contiene la totalidad de los términos dc:Ubicación. Deja el valor vacío si la incertidumbre es desconocida, no puede estimarse o no es aplicable (porque no hay coordenadas). El cero no es un valor válido para este término.
* Ejemplo: 28

### geodeticDatum
* El elipsoide, el dato geodésico o sistema de referencia espacial (SRS) sobre el cual se basan las coordenadas geográficas dadas en dwc:decimalLatitude y dwc:decimalLongitude.
* Ejemplo: EPSG:4326

### countryCode
* El código estándar para el país en el que ocurre el dcterms:Location.
* Ejemplo: AR

### stateProvince
* El nombre de la siguiente región administrativa más pequeña que el país (estado, provincia, cantón, departamento, región, etc.) en la que aparecen los términos dc:Ubicación.
* Ejemplo: Santa Fe

### identificationID
* Un identificador para el dwc:Identification (el conjunto de información asociado a la asignación de un nombre científico). Puede ser un identificador global único o un identificador específico del conjunto de datos.
* Ejemplo: 95899387

### dateIdentified
* La fecha en la que se determinó que el sujeto representaba al dwc:Taxon.
* Ejemplo: 2020-04-17T04:09:14Z

### taxonID
* Un identificador para el conjunto de información dwc:Taxon. Puede ser un identificador global único o un identificador específico del conjunto de datos.
* Ejemplo: 15764

### scientificName
* El nombre científico completo, con la autoría y la fecha si se conoce. Al formar parte de un dwc:Identification, este debe ser el nombre en el rango taxonómico de nivel más bajo que se pueda determinar. Este término no debe contener cualificaciones de identificación, que en su lugar deben proporcionarse en el término dwc:identificationQualifier.
* Ejemplo: Thamnophilus doliatus

### taxonRank
* El rango taxonómico del nombre más específico en el dwc:scientificName.
* Ejemplo: species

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
* Ejemplo: Passeriformes

### family
* El nombre científico completo de la familia en la que se clasifica el dwc:Taxon.
* Ejemplo: Thamnophilidae

### genus
* El nombre científico completo del género en el que se clasifica el dwc:Taxon.
* Ejemplo: Thamnophilus

### license
* Un documento legal que da permiso oficial para hacer algo con el recurso.
* Ejemplo: https://creativecommons.org/licenses/by/4.0/

### rightsHolder
* Una persona u organización que posee o gestiona derechos sobre el recurso.
* Ejemplo: Andrea Talone Rìo

### publishingCountry
* El código ISO 3166 de 2 letras del país de la organización que publica el conjunto de datos al que pertenece la ocurrencia.
* Ejemplo: AR

### sex
* El sexo del(los) individuo(s) biológico representado(s) en el dwc:Ocurrencia.
* Ejemplo: male

### lifeStage
* La clase de edad o etapa vital del dwc:Organismo(s) en el momento en que se registró la dwc:Occurrence.
* Ejemplo: adult

### reproductiveCondition
* La condición reproductiva del individuo o individuos biológicos representados en la dwc:Occurrence.
* Ejemplo: flowers

### vitality
* Una indicación de si un dwc:Organismo estaba vivo o muerto en el momento de la recogida o observación.
* Ejemplo: alive

### dynamicProperties
* Una lista de medidas adicionales, hechos, características o afirmaciones sobre el registro. Pensado para proporcionar un mecanismo para contenido estructurado.
* Ejemplo: {""evidenceOfPresence"":""organism""}

# Atributos sin valores en el dataset

##occurrenceRemarks
##recordedByID
##identifiedByID
##identificationRemarks
##projectID
##reproductiveCondition
##inaturalistLogin
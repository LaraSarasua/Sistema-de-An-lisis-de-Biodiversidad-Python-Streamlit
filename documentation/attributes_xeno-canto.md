# Atributos || Dataset Xeno-Canto

### ocurrenceID

* Un identificador para la dwc:Occurrence (en contraposición a un registro digital particular de la misma). Ante la ausencia de un identificador global único persistente, se debe construir uno a partir de una combinación de identificadores en el registro que permita, en la medida de lo posible, que el dwc:occurrenceID sea globalmente único
* Ejemplo: https://data.biodiversitydata.nl/xeno-canto/observation/XC999540

### catalogNumber

* Un identificador (preferiblemente único) para el registro dentro del conjunto de datos o la colección
* Ejemplo: XC999540

### basisOfRecord

* La naturaleza específica del registro de datos.
* Ejemplo: HumanObservation

### collectionCode

* El nombre, acrónimo, código o sigla que identifica la colección o el conjunto de datos del cual se derivó el registro.
* Ejemplo: Wildlife sounds - Birds

### dynamicProperties

* Una lista de mediciones adicionales, hechos, características o afirmaciones sobre el registro. Está destinado a proporcionar un mecanismo para contenido estructurado.
* Ejemplo: {""recordingDevice"":""Audiornis 014 & Zoom 4Hn"",""microphone"":""Zoom 4Hn""}

### genus

* El nombre científico completo del género en el que se clasifica el dwc:Taxon.
* Ejemplo: Oreopholus

### specificEpithet

* El nombre del primer epíteto o epíteto específico del dwc:scientificName.
* Ejemplo: ruficollis

### scientificName

* El nombre científico completo, con información de autoría y fecha si se conocen. Cuando forma parte de una dwc:Identification, este debe ser el nombre del rango taxonómico más bajo que se pueda determinar. Este término no debe contener calificadores de identificación, los cuales deben proporcionarse en el término dwc:identificationQualifier.
* Ejemplo: Oreopholus ruficollis

### taxonRank

* El rango taxonómico del nombre más específico en el dwc:scientificName.
* Ejemplo: species

### kingdom

* El nombre científico completo del reino en el que se clasifica el dwc:Taxon.
* Ejemplo: Animalia

### family

* El nombre científico completo de la familia en la que se clasifica el dwc:Taxon.
* Ejemplo: Tyrannidae

### higherClassification

* Una lista (concatenada y separada) de nombres de taxones que terminan en el rango inmediatamente superior al referenciado dwc:Taxon.
* Ejemplo: Animalia|PASSERIFORMES|Tyrannidae

### nomenclaturalCode

* El código nomenclatural (o códigos en el caso de un nombre ambiregnal) bajo el cual se construye el dwc:scientificName.
* Ejemplo: ICZN

### vernacularName

* Un nombre común o vernáculo.
* Ejemplo: Chilean Elaenia

### longitudeDecimal

* La longitud geográfica (en grados decimales, usando el sistema de referencia espacial dado en dwc:geodeticDatum) del centro geográfico de un dcterms:Location. Los valores positivos están al este del Meridiano de Greenwich, los valores negativos al oeste de este. Los valores legales se sitúan entre -180 y 180, inclusive.
* Ejemplo: -60.6486

### latitudeDecimal

* La latitud geográfica (en grados decimales, usando el sistema de referencia espacial dado en dwc:geodeticDatum) del centro geográfico de un dcterms:Location. Los valores positivos están al norte del ecuador, los negativos al sur de él. Los valores legales se sitúan entre -90 y 90, inclusive.
* Ejemplo: -32.8606

### geodeticDatum

* La mejor práctica recomendada es usar el código EPSG del SRS, si se conoce. De lo contrario, utiliza un vocabulario controlado para el nombre o código del dato geodésico, si se conoce. De lo contrario, utiliza un vocabulario controlado para el nombre o código del elipsoide, si se conoce. Si ninguno de estos se conoce, se utiliza el valor . Este término tiene un equivalente en dwciri: un espacio de nombres que solo permite un IRI como valor, mientras que este término permite un valor literal de cadena.not recorded
* Ejemplo: WGS84

### country

* El nombre del país o unidad administrativa principal en la que aparecen los términos dc:Ubicación.
* Ejemplo: Argentina

### locality

* La descripción específica del lugar.
* Ejemplo: Victoria, Entre Ríos

### verbatimElevation

* La descripción original de la elevación (altitud, normalmente sobre el nivel del mar) de la ubicación.
* Ejemplo: 10 m

### recordedBy

* Una lista (concatenada y separada) de nombres de personas, grupos u organizaciones responsables de registrar el dwc:Occurrence original. El recolector u observador principal, especialmente aquel que aplica un identificador personal (dwc:recordNumber), debe ser listado primero.
* Ejemplo: Franco Vushurovich

### eventDate

* La fecha-hora o intervalo durante el cual ocurrió un evento dwc:Evento. Para ocurrencias, esta es la fecha y hora en la que se registró el evento dwc:Evento. No es adecuado para un tiempo en un contexto geológico.
* Ejemplo: 2025-05-03

### eventTime

* El tiempo o intervalo durante el cual ocurrió un evento dwc:Evento.
* Ejemplo: 11:22

### verbatimEventDate

* La representación original literal de la información de fecha y hora para un dwc:Event.
* Ejemplo: 2025-05-03

### fieldNotes

* Uno de a) un indicador de la existencia de, b) una referencia a (publicación, URI), o c) el texto de notas tomadas en el campo sobre el dwc:Evento.
* Ejemplo: Vocalizando a baja altura en el denso albardón de Salix humbltiana y Tessaria integrifolia (Bosque de galería a 100mt del Río Paraná)..  .  Migratory bird calling in the gallery forest nearby Parana river..  .  *Elaenia albiceps chilensis.  .; animal seen:no; playback used:no

### behavior

* El comportamiento mostrado por el sujeto en el momento en que se registró la ocurrencia dwc:Occurrence.
* Ejemplo: flight call

### sex

* El sexo del(los) individuo(s) biológico representado(s) en el dwc:Ocurrencia.
* Ejemplo: female

### lifestage

* La clase de edad o etapa vital del dwc:Organismo(s) en el momento en que se registró la dwc:Ocurrencia.
* Ejemplo: adult

### preparations

* Una lista (concatenada y separada) de preparaciones y métodos de preservación para un dwc:MaterialEntity.
* Ejemplo: In the hand


### references

* Un recurso relacionado que es referenciado, citado o señalado de otro modo por el recurso descrito.
* Ejemplo: https://data.biodiversitydata.nl/xeno-canto/observation/XC999248

### Associated Taxa

* Una lista (concatenada y separada) de identificadores o nombres de registros dwc:Taxon y las asociaciones de este dwc:Occurrence a cada uno de ellos.
* Ejemplo: has background sounds: Furnarius rufus

### rightsHolder

* Una persona u organización que posee o gestiona derechos sobre el recurso.
* Ejemplo: Franco Vushurovich

### license

* Un documento legal que da permiso oficial para hacer algo con el recurso.
* Ejemplo: CC BY-NC


## Atributos sin valores (dataset/darwincore)

##ID

##otherCatalogNumbers

##infraspecificEpithet

##identificationRemarks


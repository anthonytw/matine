"""Spanish (es-ES) metadata for the demo library, keyed by catalog slug. Our own words, nothing copied from
Wikipedia/TMDB/IMDb. A title is translated only where an established Spanish title exists, otherwise the original stays.
Jellyfin keeps ONE metadata language per library, so build-media.py writes both sets and provision.py --language
switches the server between them (README.md, "Language")."""

LIBRARIES = {"en": ("Movies", "Shows"), "es": ("Películas", "Series")}
SEASON = {"en": "Season 1", "es": "Temporada 1"}

GENRES = {
    "Animation": "Animación", "Comedy": "Comedia", "Family": "Familiar", "Science Fiction": "Ciencia ficción",
    "Fantasy": "Fantasía", "Adventure": "Aventura", "Action": "Acción", "Horror": "Terror", "Western": "Western",
    "Crime": "Crimen", "Documentary": "Documental", "Drama": "Drama", "Mystery": "Misterio", "History": "Historia",
}

ES = {
    "bbb": dict(tagline="No molestes al conejo.",
        plot="Un conejo enorme y bonachón se despierta en una mañana de primavera perfecta, hasta que tres roedores "
             "matones deciden estropeársela. Espera su momento y responde con una cadena de trampas muy elaboradas."),
    "ed": dict(
        plot="Dos viajeros recorren una inmensa máquina zumbante de cables y salas extrañas. Uno quiere entenderla, "
             "el otro está seguro de que ya la entiende, y su amistad se resiente al descubrir sus reglas."),
    "sintel": dict(tagline="Algunas amistades merecen todo el camino.",
        plot="Una joven solitaria se hace amiga de un dragón herido y lo pierde. Su búsqueda la lleva por nieves, "
             "ciudades y desiertos hasta un reencuentro que no esperaba."),
    "tos": dict(
        plot="En un Ámsterdam del futuro, un grupo de científicos y soldados intenta un último experimento para "
             "reparar un viejo error, mientras una amenaza robótica los rodea."),
    "spring": dict(tagline="Cada estación tiene su guardián.",
        plot="Una joven pastora y su perro suben a un prado de alta montaña, donde deberán enfrentarse a los viejos "
             "espíritus de las estaciones para que la primavera pueda volver."),
    "cosmos": dict(
        plot="Una oveja cansada llamada Franck conoce a un alegre desconocido que le ofrece empezar de nuevo, con la "
             "forma que quiera. Cuidado con lo que deseas."),
    "sprite": dict(
        plot="Un grupo de adolescentes ruidosos acampa en un bosque inglés de los años ochenta y molesta a los "
             "tranquilos hongos que viven allí. Despiertos, resultan ser mucho menos tranquilos."),
    "notld": dict(title="La noche de los muertos vivientes",
        plot="Unos desconocidos se refugian una noche en una granja aislada mientras los muertos caminan fuera. "
             "El miedo y las discusiones de dentro resultan tan peligrosos como las criaturas de la puerta."),
    "general": dict(title="El maquinista de la General",
        plot="Un maquinista persigue a los ladrones que le robaron su querida locomotora y, sin querer, también a su "
             "novia. Acrobacias y golpes cómicos recorren toda la vía."),
    "sherlock": dict(title="El moderno Sherlock Holmes",
        plot="Un proyeccionista que sueña con ser gran detective es acusado de un robo. Se queda dormido y entra en "
             "la película de la pantalla, donde por fin lo es."),
    "gtr": dict(title="Asalto y robo de un tren",
        plot="Unos bandidos toman una oficina de telégrafos, asaltan un tren y huyen al bosque con el botín, con una "
             "partida pisándoles los talones, en una de las primeras películas que cuentan una historia."),
    "nosferatu": dict(
        plot="Un joven agente inmobiliario viaja a un castillo remoto para cerrar un trato y, sin saberlo, lleva a "
             "su antiguo y sombrío dueño hasta su tranquila ciudad portuaria."),
    "wingit": dict(
        plot="Un perro con traje de astronauta y un gato con gafas de aviador construyen una máquina con piezas "
             "sueltas y la sacan a dar un primer vuelo muy ambicioso."),
    "coffee": dict(
        plot="Una mujer, una ciudad y una taza de café muy urgente: una carrera elegante por tejados y tirolinas con "
             "una misión cargada de cafeína."),
    "trip": dict(title="Viaje a la Luna", tagline="La ópera espacial original.",
        plot="Unos astrónomos discutidores disparan una cápsula desde un cañón gigante al ojo de la Luna y hallan un "
             "mundo de cavernas con hongos y habitantes extraños. El regreso es todavía menos digno."),
    "caligari": dict(title="El gabinete del doctor Caligari",
        plot="Un feriante y su atracción sonámbula llegan a una feria justo cuando empieza una serie de asesinatos. "
             "La búsqueda del culpable lleva a un joven a algo más extraño que los crímenes."),
    "nanook": dict(title="Nanuk el esquimal",
        plot="Un retrato mudo de un cazador inuit y su familia durante un duro año ártico: la caza, los viajes por "
             "el hielo y un refugio hecho de nieve."),
    "metropolis": dict(title="Metrópolis",
        plot="En una reluciente ciudad del futuro, el hijo de su amo se enamora de una mujer que predica paciencia a "
             "los obreros del subsuelo. La distancia entre las torres y las máquinas está a punto de romperse."),
    "steamboat": dict(title="El héroe del río",
        plot="Un universitario llega para conocer a su padre, capitán de un vapor, que se horroriza al ver que es un "
             "señorito. Un barco rival, una fuga de la cárcel y una tormenta enorme los ponen a prueba."),
    "caminandes": dict(
        plot="Koro es una llama joven de la Patagonia que solo quiere una cosa: algo rico que comer. Cada corto le "
             "pone un nuevo obstáculo: una carretera, una valla, un pingüino."),
    "cam1": dict(plot="Koro la llama y una estrecha carretera de montaña, con un coche que no piensa frenar."),
    "cam2": dict(plot="Koro ve unas bayas al otro lado de una valla eléctrica, y un armadillo cercano le da una idea."),
    "cam3": dict(plot="Ha llegado el invierno y la comida escasea. Koro y un pingüino pesado, Oti, quieren la última baya."),
    "apollo": dict(
        plot="Cuatro películas que hizo la NASA sobre sus misiones Apolo, desde el primer viaje alrededor de la Luna "
             "hasta las colinas de Hadley."),
    "nasa8": dict(plot="El primer viaje alrededor de la Luna, en la Navidad de 1968, contado con conversaciones "
                       "entre la nave y tierra, el control de la misión y fotografías tomadas desde la órbita lunar."),
    "nasa11": dict(plot="El primer alunizaje, en julio de 1969, desde el lanzamiento hasta el amerizaje pasando por "
                        "el paseo lunar, visto a través de televisión, película y fotografías."),
    "nasa12": dict(plot="El segundo alunizaje: un aterrizaje de precisión junto a una vieja sonda, una estación de "
                        "instrumentos científicos y un largo paseo geológico."),
    "nasa15": dict(plot="Tres días entre las montañas y cañones de la región de Hadley: el primer vehículo lunar, un "
                        "martillo y una pluma soltados a la vez y un pequeño satélite lanzado de camino a casa."),
}


def localize(item: dict, lang: str) -> dict:
    """A copy of a catalog movie, show or episode with its title, plot, tagline and genres in `lang` (en|es)."""
    out = dict(item)
    if lang == "es":
        es = ES[item["slug"]]
        out["title"] = es.get("title", item["title"])
        out["plot"] = es["plot"]
        out["tagline"] = es.get("tagline", "")
        if "genres" in item:
            out["genres"] = [GENRES[g] for g in item["genres"]]
    return out

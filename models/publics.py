from sqlmodel import Field
from models.pokemons import pokemon_base
from models.clase import clase_base, RelacionTipoBase
from models.egg_group import egg_base
from models.movimientos import movimiento_base
from models.equipo import equipo_base
from models.habilidades import habilidad_base
from models.naturalezas import naturaleza_base
from models.estadisticas import estadistica_base
from models.ev import ev_base
from models.pokemon_equipo import pokemon_equipo_base

class relacion_tipo_public(RelacionTipoBase):
    id_relacion: int

class habilidades_public(habilidad_base):
    pass

class ev_public(ev_base):
    pass

class clase_public(clase_base):
    pass    

class clase_public_relations(clase_public):
    relaciones: list[relacion_tipo_public] = []

class egg_group_public(egg_base):
    pass

class estadistica_public(estadistica_base):
    pass

class movimiento_public(movimiento_base):
    pass

class naturalezas_public(naturaleza_base):
    id_naturalezas: int

class pokemon_equipo_public(pokemon_equipo_base):
    id_pokemon_equipo: int
    pokemon_base: pokemon_base

class pokemon_equipo_public_relations(pokemon_equipo_public):
    movimiento_1: movimiento_public
    movimiento_2: movimiento_public | None
    movimiento_3: movimiento_public | None
    movimiento_4: movimiento_public | None
    evs: ev_public
    naturaleza: naturalezas_public

class pokemon_public_simple(pokemon_base):
    id_pokemon: int = Field(primary_key=True)

class pokemon_public(pokemon_base):
    id_pokemon: int = Field(primary_key=True)
    clase_1: clase_public
    clase_2: clase_public | None
    egg_group_1: egg_group_public | None
    egg_group_2: egg_group_public | None
    stats: estadistica_public | None
    habilidad_1: habilidades_public | None
    habilidad_2: habilidades_public | None

class pokemon_public_relations(pokemon_public):
    mov_tipo_huevo : list[movimiento_public] = []
    mov_tipo_lvlup : list[movimiento_public] = []
    mov_tipo_maquina : list[movimiento_public] = []

class equipo_public(equipo_base):
    id_equipo: int
    pokemons_equipo: list[pokemon_equipo_public] = []

class equipo_public_relations(equipo_base):
    pokemons_equipo: list[pokemon_equipo_public_relations] = []

class movimiento_public_relations(movimiento_base):
    pokemones_por_egg: list[pokemon_public_simple] | None = []
    pokemones_por_lvlup: list[pokemon_public_simple] | None = []
    pokemones_por_maquina: list[pokemon_public_simple] | None = []
# LosCuatroPanzasticos.

- Nuestro nombre de equipo es "LosCuatroPanzasticos". 
Somos un grupo de estudiantes para Ingenieria en Informatica en la UBA.

- Conformación de equipo:

    1_ Federico Puchetta.
    2_ Valentino García Vázquez.
    3_ Juan Rodriguez.
    4_ Franco Martín Alonso.

- Nuestro proyecto se enfoca en la creacion de una pagina WEB que se utilizará para la obtencion de toda la informacion de pokemones (como: habilidades, estadisticas, id, clases, tipos, etc...).
- uso general:
	- para clonar el repositorio: git@github.com:Los-cuatro-panzasticos/LosCuatroPanzasticos.git
	- Se deberá cambiar la RUTA "/home/[usuario]/tp2/tp2_parte1/archivos_csv/" por la ruta que usted utilice, reemplazando "archivo" por el archivo deseado.
 	- deberan cambiar la ruta generica sys path -> ""/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos" reemplanzando por la ruta que usted use.
    
PARTE_1:
	- información importante:
 
	1. los archivos que necesitara son:
		- pokemon.csv, pokemons_moves.csv, pokemon_stats.csv, pokemon_evolutions.csv,pokemon_types.csv
		- pokemon_abilites.csv, stats.csv, moves.csv, move_effect.csv, move_damage_ class.csv, egg_group.csv.
		- types_efficacy.csv, type_name.csv, abilities_names.csv.
		esos archivos estan en este link, debera descomprimir el ZIP.
		-> https://intro-tb022.github.io/intro/tps/2024_c2/tp2/archivos.zip
	2. debera instalar fastapi, python3, coverage, pytest.
		- utilizando:
	
					sudo apt update
					sudo apt install nombre_del_paquete
    
	3. para correr la app se deberá usar "fastapi run main.py"
	4. para correr los test en la carpeta "tests" se debera usar "coverage run -m pytest tests/ -vv"
	
	- Cualidades a tener en cuenta:
	
	1. En la parte_1 aparecen sub_ramas de cada endpoint hecho por los integrantes.
	2. No se realizo la parte optativa (creacion de pokemones).
	3. La organizacion fue llevada a cabo mediante el "TRELLO" -> "https://trello.com/invite/b/66fddbc5229958cd35fecd21/ATTI3cf2f2c83d5285af09ef9d0c9a8fc4b3543B29B6/tp-2-intro" en el           que se explica detalladamente cual parte del BackEnd hizo cada compañero.

PARTE_2:

	- informacion importante:
 	1. Para poder utilizar/probar nuestra base debera tener instalado: Pytests, SQLlite, SQlMODEL, fastapi, alembic.
			- utilizando:
	
					sudo apt update
					sudo apt install nombre_del_paquete

  
  	2. En esta parte encontrara el mismo backend de la parte_1 pero refactorizado para usar datos persistidos de la base de datos.
   
   	3. Se realizo:
		    Creacion de la base de datos necesaria en SQLite
		    Creacion de las migraciones pertinentes y las tablas necesarias para estructurar nuestros datos.
		    Ingestar los datos de los CSVs en la base de datos mediante un “seed”.
		    Adaptar a los endpoints para que realicen consultas a la base de datos
		    Adaptar tests.
      
      	4. Se reorganizo las carpetas del trabajo para tener un mejor orden.
      
      - Cualidades a tener en cuenta:
	
	1. En la parte_2 aparecen sub_ramas de cada endpoint hecho por los integrantes.
	2. La organizacion fue llevada a cabo mediante el "TRELLO" -> "https://trello.com/invite/b/66fddbc5229958cd35fecd21/ATTI3cf2f2c83d5285af09ef9d0c9a8fc4b3543B29B6/tp-2-intro" en el           que se 		explica detalladamente cual parte de la base de datos hizo cada compañero.
 	3. para correr los tests debera utilizar "coverage run -m pytest tests_db/ -vv"
  	4. para las migraciones deberan tener instalado alembic y usar "alembic upgrade head"
   	5. para correr la app se deberá usar "fastapi run main.py""/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos"
    
  	

# README_PATCH.md – Cómo integrar el ZIP en el proyecto Udacity

1. Copia `config.py` y `models.py` a la raíz del proyecto (junto a `app.py`).
2. En `app.py`:
   - Importa `get_config` desde `config.py` y los modelos desde `models.py`.
   - Inicializa `db` y `Migrate` como en el bloque mostrado.
   - Pega el contenido de `controllers_snippets.py` en las rutas correspondientes o sustitúyelas.
3. Crea la base de datos y ejecuta migraciones.
4. (Opcional) Ejecuta `python seed.py` para generar datos de prueba.
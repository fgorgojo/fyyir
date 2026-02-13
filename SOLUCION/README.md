# Fyyur – Paquete de solución (DB + Modelos + Controladores)

Este ZIP contiene archivos listos para integrar en el repositorio de Udacity **cd0046-SQL-and-Data-Modeling-for-the-Web**.

## Archivos
- `config.py` → conexión a PostgreSQL mediante `FYYUR_DATABASE_URL`.
- `models.py` → modelos `Venue`, `Artist`, `Show` con relaciones y tipos adecuados (ARRAY para `genres`).
- `controllers_snippets.py` → endpoints listos para pegar en `app.py`.
- `README_PATCH.md` → guía de integración en el proyecto.
- `seed.py` (opcional) → datos de ejemplo.

## Pasos rápidos
```bash
pip install -r requirements.txt
export FYYUR_DATABASE_URL="postgresql://postgres:postgres@localhost:5432/fyyur"
export FLASK_APP=app.py
flask db init || true
flask db migrate -m "Initial schema"
flask db upgrade
python app.py
```

## Rearranque cada vez que se refresca el workspace
```bash
pip install -r requirements.txt
createdb -U 'postgres' fyyur
flask db upgrade
psql -U postgres -d fyyur -f fyyur_inserts.sql
python app.py
```

- Comprobaciones en postgres
psql -U postgres -d fyyur
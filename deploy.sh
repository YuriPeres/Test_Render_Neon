#!/bin/bash
# Instala dependências
pip install -r requirements.txt

# Roda migrações automaticamente
alembic upgrade head
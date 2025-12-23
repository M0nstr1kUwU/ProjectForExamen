# PRINT API

### Setup

pip install poetry
poetry install

alembic revision --autogenerate -m "Create tables"
alembic upgrade head

mkdir certs  
cd certs                                                                                                                                                                     
openssl genrsa -out private.pem 2048   
openssl rsa -in private.pem -outform PEM -pubout -out public.pem    
cd ..


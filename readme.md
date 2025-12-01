1) crear proyecto
    python -m django startproject   Universidad

2) crear app 
    cd Aplicaciones
    python -m django startapp Academico

3) migrar db
    python manage.py  migrate

4) crear tablas
    python manage.py makemigrations

5) crear super usuario
    python manage.py create superuser
(
    user: admin
    pass: 123456789
)

6) migrar nuevamente para que tome los modelos nuevos
    python manage.py  migrate

7) ejecutar aplicacion 
    python manage.py runserver

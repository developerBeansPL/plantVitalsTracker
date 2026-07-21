# To jest plik, który faktycznie uruchamiasz, żeby wystartować serwer, np.:
#   flask --app wsgi run --debug
# lub, dla produkcyjnego serwera WSGI (gunicorn itd.):
#   gunicorn wsgi:app
#
# Po prostu wywołuje app factory z app/__init__.py, żeby zbudować aplikację Flask.

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

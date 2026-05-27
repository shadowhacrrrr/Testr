from app import app

# WSGI handler for Vercel
class handler:
    def __init__(self):
        self.app = app

    def __call__(self, environ, start_response):
        return self.app(environ, start_response)

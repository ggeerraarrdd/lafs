"""Gunicorn settings for running the site in production

Gunicorn reads this file by itself when started with `gunicorn app.app:app`.
Local development still uses `flask run`.
"""





# Python Standard Library
import socket
from threading import Timer

# Third-Party Libraries
from dotenv import load_dotenv










load_dotenv(".env")  # `flask run` does this by itself, gunicorn doesn't

bind = "0.0.0.0:5000"
workers = 2
threads = 100
keepalive = 75  # seconds; many load balancers close idle connections at 60
accesslog = "-"  # log every request, like `flask run` does
control_socket_disable = True  # not used here


def pre_request(worker, req):
    """Stop waiting for form data after 30 seconds."""
    if req.method == "POST":
        try:
            # Relies on gunicorn's internals, which an upgrade could change
            sock = req.unreader.sock
            req.form_timer = Timer(30, sock.shutdown, [socket.SHUT_RD])
            req.form_timer.start()
        except AttributeError:
            worker.log.warning("The form time limit doesn't work with this gunicorn")


def post_request(worker, req, environ, resp):
    """Cancel the time limit once the request is finished."""
    timer = getattr(req, "form_timer", None)
    if timer:
        timer.cancel()

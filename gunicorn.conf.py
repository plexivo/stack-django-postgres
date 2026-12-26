import logging
import os
import threading
import time

bind = f"0.0.0.0:{os.environ.get('PORT', '8080')}"
workers = 1
threads = 4
accesslog = "-"
timeout = 60


def post_worker_init(_worker):
    """Makes the tables as soon as the database answers; the app serves meanwhile."""

    def migrate():
        from django.core.management import call_command
        from django.db import DatabaseError, close_old_connections

        while True:
            try:
                call_command("migrate", interactive=False, verbosity=0)
                return
            except DatabaseError as error:
                logging.getLogger("migrate").warning("database not ready: %s", error)
            finally:
                close_old_connections()
            time.sleep(5)

    threading.Thread(target=migrate, daemon=True).start()

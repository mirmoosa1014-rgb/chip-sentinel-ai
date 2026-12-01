"""A client that stops sending must not hold a worker indefinitely."""
import http.client
import socket
import threading
import unittest
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from chipsentinel.server import Handler


class RequestTimeout(unittest.TestCase):
    def test_stalled_body_returns_408_without_diagnosis(self):
        with patch.object(Handler, 'timeout', .1, create=True):
            server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with patch('chipsentinel.server.diagnose') as diagnose:
                    with socket.create_connection(server.server_address, timeout=2) as connection:
                        connection.sendall(b'POST /api/diagnose HTTP/1.0\r\nContent-Length: 10\r\n\r\n{')
                        response = http.client.HTTPResponse(connection)
                        response.begin()
                        self.assertEqual(response.status, 408)
                        response.read()
                    diagnose.assert_not_called()
            finally:
                server.shutdown()
                server.server_close()
                thread.join()

    def test_production_timeout_is_bounded(self):
        self.assertIsNotNone(Handler.timeout)
        self.assertGreater(Handler.timeout, 0)
        self.assertLessEqual(Handler.timeout, 5)

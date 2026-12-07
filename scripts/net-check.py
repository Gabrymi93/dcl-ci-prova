"""Dentro il namespace la rete non c'è: una connessione verso GitHub fallisce."""
import socket
import sys

try:
    socket.create_connection(("140.82.112.3", 443), timeout=3)
    print("RETE PRESENTE")
    sys.exit(1)
except OSError as exc:
    print("rete assente:", exc)

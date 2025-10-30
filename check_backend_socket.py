
import socket

HOST = "127.0.0.1"
PORT = 8088
TIMEOUT = 5


request = (
    "GET /api/health HTTP/1.1\r\n"
    "Host: encuestas.innovatech.local\r\n"
    "User-Agent: PythonSocketClient/1.0\r\n"
    "Accept: */*\r\n"
    "Connection: close\r\n"
    "\r\n"
)

try:
    with socket.create_connection((HOST, PORT), timeout=TIMEOUT) as s:
        s.sendall(request.encode())
        response = b""
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            response += chunk
        text = response.decode(errors="replace")

        if "200 OK" in text or '"status"' in text:
            print("Servicio Backend: ONLINE ")
            print("Respuesta completa:\n", text)
        else:
            print("Servicio Backend: ONLINE  pero respuesta no esperada")
            print("Respuesta:\n", text[:400])
except Exception as e:
    print("Servicio Backend: OFFLINE ")
    print("Detalle:", e)

import socket
import utils


class PTZHandler:
    def __init__(self):
        self.cams = ['192.168.1.28', '192.168.1.29']
        self.ports = [5678, 5678]
        self.timeout = 10.0

    def setPreset(self, cam, preset):
        camAddress = self.cams[cam - 1]
        port = self.ports[cam - 1]

        print(f"Setting camera {camAddress} to preset {preset}")
        command = utils.recall_command(preset)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(self.timeout)
            sock.connect((camAddress, port))
            sock.sendall(command)

            buffer = b""
            while True:
                data = sock.recv(1024)
                if not data:
                    raise ConnectionError("camera closed the connection")

                buffer += data
                if utils.check_reply(buffer):
                    return

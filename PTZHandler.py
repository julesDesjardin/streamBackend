

class PTZHandler:
    def __init__(self):
        self.cams = ['1', '2']

    def setPreset(self, cam, preset):
        camAddress = self.cams[cam - 1]
        # TODO actual preset
        print(f"Setting camera {camAddress} to preset {preset}")

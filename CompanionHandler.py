import requests
from enum import IntEnum


class CompanionHandler:
    class Page(IntEnum):
        CROP_PTZ = 1
        CROP_PTZ_CHOOSE_STATION = 2
        OTHER = 3
        COMPETITOR_RECAP = 4
        FINALS = 5
        SETUP = 6
        CHOOSE_COMPETITOR = 7
        CHOOSE_STATION_FINAL = 8
        CHOOSE_STATION = 9
        MAIN = 10

    def __init__(self, ip, port):

        self.COMPANION = f"http://{ip}:{port}"

    def setButton(self, page, buttonRow, buttonCol, text=None, color=None):
        payload = dict()
        if text is not None:
            payload["text"] = text
        if color is not None:
            payload["bgcolor"] = color
        print(f'{self.COMPANION}/api/location/{page}/{buttonRow}/{buttonCol}/style')
        print(payload)
        requests.post(f'{self.COMPANION}/api/location/{page}/{buttonRow}/{buttonCol}/style',
                      json=payload)

    def setValue(self, variable, value):
        print(f'{self.COMPANION}/api/custom-variable/{variable}/value')
        requests.post(f'{self.COMPANION}/api/custom-variable/{variable}/value', json=value)

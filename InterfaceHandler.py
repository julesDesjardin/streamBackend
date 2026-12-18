import requests
from enum import IntEnum


class InterfaceHandler:

    def __init__(self, ip, port, venue, rooms):

        self.INTERFACE = f"http://{ip}:{port}"
        self.VENUE = venue
        self.ROOMS = rooms

    def getCompetitors(self, event, round, group):

        urlOptions = []
        for i in self.ROOMS:
            urlOptions.append(f'venue={self.VENUE}&room={i}&event={event}&round={round}&group={group}')
        url = f'{self.INTERFACE}/competitors?{"&".join(urlOptions)}'
        response = requests.get(url)
        print(response.json().get("result"))
        return response.json().get("result")

    def reloadWCIF(self):
        requests.post(f"{self.INTERFACE}/reload")
        return None

    def pressButton(self, cam, button):
        payload = {"camera": cam - 1, "buttonId": button}
        requests.post(f'{self.INTERFACE}/button', json=payload)
        return None

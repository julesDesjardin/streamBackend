import socket
from unittest import case
import urllib.request
import json


def reloadWcif(compId):
    jsonFile = urllib.request.urlopen(f'https://worldcubeassociation.org/api/v0/competitions/{compId}/wcif/public')
    wcif = json.loads(jsonFile.read())
    groupsMain = []
    groupsSide = []

    for activity in wcif['schedule']['venues'][0]['rooms'][0]['activities']:
        toEnter = []
        if len(activity['childActivities']) == 0:
            toEnter.append(activity)
        else:
            for child in activity['childActivities']:
                toEnter.append(child)
        for child in toEnter:
            groupsMain.append((child['activityCode'], child['startTime']))
    groupsMain.sort(key=lambda x: x[1])

    for activity in wcif['schedule']['venues'][0]['rooms'][0]['activities']:
        toEnter = []
        if len(activity['childActivities']) == 0:
            toEnter.append(activity)
        else:
            for child in activity['childActivities']:
                toEnter.append(child)
        for child in toEnter:
            groupsSide.append((child['activityCode'], child['startTime']))

    groupsSide.sort(key=lambda x: x[1])

    return (groupsMain, groupsSide, wcif)


events = {
    '333': '3x3',
    '222': '2x2',
    '444': '4x4',
    '555': '5x5',
    '666': '6x6',
    '777': '7x7',
    '333bf': '3BLD',
    '333fm': 'FMC',
    '333oh': 'OH',
    'clock': 'Clock',
    'minx': 'Megaminx',
    'pyram': 'Pyraminx',
    'skewb': 'Skewb',
    'sq1': 'Square-1',
    '444bf': '4BLD',
    '555bf': '5BLD',
    '333mbf': 'Multi'
}


def getTexts(activity):
    eventId = activity.split("-")[0]
    if eventId in events:
        return (events[eventId], f'Round {activity.split("-")[1][1:]}', f'Group {activity.split("-")[2][1:]}')

    match activity.split("-")[1]:
        case 'checkin':
            return ('Check-in', '', '')
        case 'lunch':
            return ('Lunch', '', '')
        case 'misc':
            return ('Coupe de France', '', '')
        case 'multi':
            return ('Dropoff multi', '', '')
        case _:
            return ('', '', '')


def recall_command(preset: int) -> bytes:
    """VISCA Memory Recall: 81 01 04 3F 02 pp FF"""
    if not 0 <= preset <= 127:
        raise ValueError("preset must be between 0 and 127")
    return bytes([0x81, 0x01, 0x04, 0x3F, 0x02, preset, 0xFF])


def check_reply(reply: bytes) -> bool:
    """Return True on completion, False on ACK or unrelated data."""
    # A TCP read may contain several messages, each ending with FF
    for msg in reply.split(b"\xff"):
        if len(msg) < 2 or msg[0] & 0xF0 != 0x90:
            continue
        kind = msg[1] & 0xF0
        if kind == 0x60:
            raise RuntimeError(f"camera returned VISCA error: {msg.hex(' ')} ff")
        if kind == 0x50:
            return True
    return False

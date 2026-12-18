import utils

from FlaskServer import post_payload, with_dependency


def setupPageRoutes(app, obs, companion, interface):
    """Register setupPage routes on the Flask app."""

    scheduleIndices = {
        "main": 0,
        "side": 0
    }

    COMP_ID = "PalaisOpen2026"

    LOCAL_REGION = ['FR']

    groupsMain, groupsSide, wcif = utils.reloadWcif(COMP_ID)

    groups = {
        "main": groupsMain,
        "side": groupsSide
    }
    row = {
        "main": 2,
        "side": 3
    }

    seedings = [
        [7, 5, 3, 1, 2, 4, 6, 8],
        [15, 13, 11, 9, 10, 12, 14, 16]
    ]

    @app.route("/updateSchedule", methods=["POST"])
    @post_payload
    @with_dependency(obs=obs, companion=companion)
    def updateSchedule(payload, obs, companion):
        print("Received updateSchedule")
        room = payload.get("room")
        increment = payload.get("increment")
        if room is None:
            return {"error": "Missing 'room' parameter"}
        if room not in ["main", "side"]:
            return {"error": "Invalid 'room' parameter. Must be 'main' or 'side'"}
        if increment is None:
            return {"error": "Missing 'increment' parameter"}
        if increment not in ["-1", "+1"]:
            return {"error": "Invalid 'increment' parameter. Must be '-1' or '+1'"}

        print(f"Updating schedule for room {room} with increment {increment}")

        if not (scheduleIndices[room] == 0 and increment == "-1") and not (scheduleIndices[room] == len(groups[room]) - 1 and increment == "+1"):
            scheduleIndices[room] += int(increment)

        event, round, group = utils.getTexts(groups[room][scheduleIndices[room]][0])

        companion.setButton(companion.Page.SETUP, row[room], 0, event)
        companion.setButton(companion.Page.SETUP, row[room], 1, round)
        companion.setButton(companion.Page.SETUP, row[room], 2, group)

        if scheduleIndices[room] + 1 >= len(groups[room]):
            nextEvent, nextRound, nextGroup = "End", "", ""
        else:
            nextEvent, nextRound, nextGroup = utils.getTexts(groups[room][scheduleIndices[room] + 1][0])

        companion.setButton(companion.Page.SETUP, row[room], 3, nextEvent)
        companion.setButton(companion.Page.SETUP, row[room], 4, nextRound)
        companion.setButton(companion.Page.SETUP, row[room], 5, nextGroup)

        return {"room": room, "increment": increment}

    @app.route("/fetch", methods=["POST"])
    @post_payload
    @with_dependency(companion=companion, interface=interface)
    def fetchCompetitors(payload, companion, interface):
        print("Received fetch")

        companion.setButton(companion.Page.SETUP, 0, 4, color="#FF9100")
        activity = groupsMain[scheduleIndices["main"]][0]
        event = activity.split("-")[0]
        round = activity.split("-")[1][1:]
        group = activity.split("-")[2][1:]

        competitors = interface.getCompetitors(event, round, group)
        print(competitors)
        print(len(competitors))

        localCompetitors = sorted(competitors, key=lambda x: (x[3] not in LOCAL_REGION, x[2]))
        print(localCompetitors)

        buttons = []
        for row in range(2):
            for col in range(8):
                i = 8 * row + col

                # Choose competitor
                if i < len(competitors):
                    competitor = competitors[i]
                    companion.setButton(companion.Page.COMPETITOR_RECAP, row, col, competitor[0], competitor[1])
                    companion.setButton(companion.Page.CHOOSE_COMPETITOR, row, col, competitor[0], competitor[1])
                else:
                    companion.setButton(companion.Page.COMPETITOR_RECAP, row, col, "", "#000000")
                    companion.setButton(companion.Page.CHOOSE_COMPETITOR, row, col, "", "#000000")

                # Choose competitor final
                seeding = seedings[row][col] - 1
                if seeding < len(localCompetitors):
                    competitor = localCompetitors[seeding]
                    companion.setButton(companion.Page.CHOOSE_STATION_FINAL, row, col, f'{1 + 4 * row + (col % 4)}\n{competitor[0]}', competitor[1])
                    buttons.append(competitors.index(competitor))
                else:
                    companion.setButton(companion.Page.CHOOSE_STATION_FINAL, row, col, "", "#000000")
                    buttons.append(100)  # 100 is the "no competitor" button

        companion.setButton(companion.Page.SETUP, 0, 4, color="#000000")
        print(buttons)
        companion.setValue("buttons", buttons)

    @app.route("/reload", methods=["POST"])
    @post_payload
    @with_dependency(companion=companion, interface=interface)
    def reloadWCIF(payload, companion, interface):
        print("Received reload")

        companion.setButton(companion.Page.SETUP, 1, 4, color="#FF9100")
        interface.reloadWCIF()
        companion.setButton(companion.Page.SETUP, 1, 4, color="#000000")

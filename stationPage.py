from FlaskServer import post_payload, with_dependency


def stationPageRoutes(app, obs, interface, ptz):
    """Register stationPage routes on the Flask app."""

    overheadIds = [
        [None, None, "A", "B", None, None, None, None],
        ["C", "D", None, None, None, None, None, None]
    ]

    @app.route("/chooseStation", methods=["POST"])
    @post_payload
    @with_dependency(obs=obs, interface=interface, ptz=ptz)
    def chooseStation(payload, obs, interface, ptz):
        print("Received chooseStation")
        cam = payload.get("cam")
        stage = payload.get("stage")
        station = payload.get("station")
        button = payload.get("button")
        if cam is None:
            return {"error": "Missing 'cam' parameter"}
        if cam not in [1, 2]:
            return {"error": "Invalid 'cam' parameter. Must be 1 or 2"}
        if stage is None:
            return {"error": "Missing 'stage' parameter"}
        if stage not in [1, 2]:
            return {"error": "Invalid 'stage' parameter. Must be 1 or 2"}
        if station is None:
            return {"error": "Missing 'station' parameter"}
        if station not in range(1, 9):
            return {"error": "Invalid 'station' parameter. Must be between 1 and 8"}

        print(f"Setting camera {cam} to stage {stage} and station {station}")

        preset = (stage - 1) * 8 + station  # No -1 in station because preset 0 is reset
        ptz.setPreset(cam, preset)
        overheadId = overheadIds[stage - 1][station - 1]

        obs.setSourceVisibility(f"Source_Overhead{cam}", "Empty_Source", overheadId is None)
        obs.setSourceVisibility(f"Source_Overhead{cam}", f"Source_Display{cam}", overheadId is not None)
        for overhead in ["A", "B", "C", "D"]:
            obs.setSourceVisibility(f"Source_Overhead{cam}", f"Source_Overhead{overhead}", overhead == overheadId)
            obs.setSourceVisibility(f"Source_Display{cam}", f"Source_Display{cam}{overhead}", overhead == overheadId)

        if button is None:
            print(f"Not a final, not setting competitor")
            return {"cam": cam, "stage": stage, "station": station}

        interface.pressButton(cam, button)

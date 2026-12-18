from FlaskServer import post_payload, with_dependency


def competitorPageRoutes(app, interface):
    """Register competitorPage routes on the Flask app."""

    @app.route("/chooseCompetitor", methods=["POST"])
    @post_payload
    @with_dependency(interface=interface)
    def chooseCompetitor(payload, interface):
        print("Received chooseCompetitor")
        cam = payload.get("cam")
        button = payload.get("button")
        if button == 100:
            button = -1  # Special case for no competitor
        if cam is None:
            return {"error": "Missing 'cam' parameter"}
        if cam not in [1, 2]:
            return {"error": "Invalid 'cam' parameter. Must be 1 or 2"}
        if button is None:
            return {"error": "Missing 'button' parameter"}
        if button not in range(-1, 32):
            return {"error": "Invalid 'button' parameter. Must be between -1 and 31 (-1 for no competitor)"}

        print(f"Setting camera {cam} to competitor {button}")

        interface.pressButton(cam, button)

        return {"cam": cam, "button": button}

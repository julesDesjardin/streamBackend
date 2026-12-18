from CompanionHandler import CompanionHandler
from FlaskServer import FlaskServer
from OBSHandler import OBSHandler
from InterfaceHandler import InterfaceHandler
from PTZHandler import PTZHandler
from mainPage import mainPageRoutes
from setupPage import setupPageRoutes
from stationPage import stationPageRoutes
from competitorPage import competitorPageRoutes

OVERHEADS_IP = "192.168.1.31"


def main():
    flaskServerInst = FlaskServer()
    obsLocal = OBSHandler("localhost")
    obsOverheads = OBSHandler(OVERHEADS_IP)
    companion = CompanionHandler("127.0.0.1", 8000)
    interface = InterfaceHandler("127.0.0.1", 5001, 1, [1, 2])
    ptz = PTZHandler()

    # Register feature routes
    mainPageRoutes(flaskServerInst.app, obsLocal, obsOverheads, ptz)
    setupPageRoutes(flaskServerInst.app, obsLocal, companion, interface)
    stationPageRoutes(flaskServerInst.app, obsLocal, interface, ptz)
    competitorPageRoutes(flaskServerInst.app, interface)

    flaskServerInst.run()


if __name__ == "__main__":
    main()

from CompanionHandler import CompanionHandler
from FlaskServer import FlaskServer
from OBSHandler import OBSHandler
from InterfaceHandler import InterfaceHandler
from mainPage import mainPageRoutes
from setupPage import setupPageRoutes


def main():
    flaskServerInst = FlaskServer()
    obs = OBSHandler()
    companion = CompanionHandler("127.0.0.1", 8000)
    interface = InterfaceHandler("127.0.0.1", 5001, 1, [1, 4])

    # Register feature routes
    mainPageRoutes(flaskServerInst.app, obs)
    setupPageRoutes(flaskServerInst.app, obs, companion, interface)

    flaskServerInst.run()


if __name__ == "__main__":
    main()

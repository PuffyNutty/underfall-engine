# LoadingZone.py

from Underfall import tiles


characterKeysCorrespondingToTiles = {
    "0": tiles.tileNothing,
    "1": tiles.tileGrass,
    "2": tiles.tileBrick,
    "3": tiles.tileStoneBrick,
    "4": tiles.tileTopLog,
    "5": tiles.tileLog,
    "6": tiles.tileWindow,
    "7": tiles.tileRoof
}


class LoadingZone:
    def __init__(self, world):
        self.tileMap: list = []
        self.entityList: list = []
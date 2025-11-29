import warnings
import json

class Map:
    SUPPORTED_ORIGIN_TYPES = ["JSON"]

    def __init__(self, originType ,path = "src/resources/maps", name = "defaultMap.json"):
        if originType not in Map.SUPPORTED_ORIGIN_TYPES:
            warnings.warn(
                f"originType '{originType}' not supported. "
                f"Supported types: {Map.SUPPORTED_ORIGIN_TYPES}",
                UserWarning
            )
        else:
            self.originType = originType
        self.path = path
        self.name = name
        
    def load(self):
        match self.originType:
            case "JSON":
                self.metadata, self.mapGrid = loadLabyrinthJSON(f"{self.path}/{self.name}")
            case _:
                warnings.warn("That map origin type is not supported yet.", UserWarning)
                
        print(f"Loading map from {self.path}/{self.name} ")

    

def loadLabyrinthJSON(path):
    with open(path, "r") as f:
        data = json.load(f)

    metadata = data.get("metadata", {})
    mapGrid = data.get("map", [])

    return metadata, mapGrid
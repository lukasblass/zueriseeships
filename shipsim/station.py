from shipsim.LatLon import LatLon

class Station:
  coords = None
  idx = 1
  name = ""

  def __init__(self, idx: int, name: str, coords: LatLon):
    self.idx = idx
    self.name = name
    self.coords = coords


def Stations() -> dict[str, Station]:
  return     {"Bürkliplatz"     : Station(0, "Bürkliplatz", LatLon(47.366011, 8.541672)),
              "Wollishofen"     : Station(1, "Wollishofen", LatLon(47.345510, 8.536825)),
              "Kilchberg"       : Station(2, "Kilchberg", LatLon(47.322612, 8.551967)),
              "Rüschlikon"      : Station(3, "Rüschlikon", LatLon(47.309937, 8.558368)),
              "Thalwil"         : Station(4, "Thalwil", LatLon(47.296745, 8.567986)),
              "Oberrieden"      : Station(5, "Oberrieden", LatLon(47.278500, 8.582014)),
              "Horgen"          : Station(6, "Horgen", LatLon(47.262338, 8.597616)),
              "Halbinsel Au"    : Station(7, "Halbinsel Au", LatLon(47.250578, 8.648803)),
              "Wädenswil"       : Station(8, "Wädenswil", LatLon(47.230244, 8.675517)),
              "Richterswil"     : Station(9, "Richterswil", LatLon(47.209037, 8.707273)),
              "Pfäffikon"       : Station(10, "Pfäffikon", LatLon(47.207825, 8.775079)),
              "Rapperswil"      : Station(11, "Rapperswil", LatLon(47.225724, 8.813183)),
              "Uerikon"         : Station(12, "Uerikon", LatLon(47.233554, 8.758176)),
              "Stäfa"           : Station(13, "Stäfa", LatLon(47.238540, 8.718417)),
              "Männedorf"       : Station(14, "Männedorf", LatLon(47.252725, 8.688965)),
              "Meilen"          : Station(15, "Meilen", LatLon(47.267473, 8.640123)),
              "Herrliberg"      : Station(16, "Herrliberg", LatLon(47.283423, 8.609593)),
              "Erlenbach"       : Station(17, "Erlenbach", LatLon(47.302991, 8.589531)),
              "Heslibach"       : Station(18, "Heslibach", LatLon(47.308349, 8.584194)),
              "Küsnacht"        : Station(19, "Küsnacht", LatLon(47.319077, 8.578058)),
              "Zollikon"        : Station(20, "Zollikon", LatLon(47.339069, 8.567285)),
              "Tiefenbrunnen"   : Station(21, "Tiefenbrunnen", LatLon(47.349858, 8.560509)),
              "Zürichhorn"      : Station(22, "Zürichhorn", LatLon(47.352150, 8.553169)),
              "Insel Ufenau"    : Station(23, "Insel Ufenau", LatLon(47.2180174,8.7756505))}
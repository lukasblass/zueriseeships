from shipsim.station import Stations, Station
from shipsim.segments import TimedSegment
import pendulum as pn

class Route:
  def __init__(self, name: str, stops: list[str], durations: list[pn.Duration]):
    self.name = name
    self.timed_segments : list[TimedSegment] = None
  
    self.timed_segments : list[TimedSegment] = []
    for i in range(len(stops) - 1):
      self.timed_segments.append(TimedSegment(stops[i], stops[i+1], durations[i]))


class KleineRundfahrt(Route):
  def __init__(self, name):
    stops = ["Bürkliplatz", "Zürichhorn", "Küsnacht", "Heslibach", "Erlenbach", "Thalwil", "Rüschlikon", "Kilchberg", "Bürkliplatz"]
    durations = [pn.duration(minutes=13), pn.duration(minutes=15), pn.duration(minutes=7),
                 pn.duration(minutes=4), pn.duration(minutes=8), pn.duration(minutes=7),
                 pn.duration(minutes=8), pn.duration(minutes=23)]
    super().__init__(name, stops, durations)
    
class KleineRundfahrtCCW(Route):
  def __init__(self, name):
    stops = ["Bürkliplatz", "Wollishofen", "Kilchberg", "Rüschlikon", "Thalwil", "Erlenbach", "Küsnacht", "Bürkliplatz"]
    durations = [pn.duration(minutes=16), pn.duration(minutes=11), pn.duration(minutes=7),
                 pn.duration(minutes=9), pn.duration(minutes=9), pn.duration(minutes=10),
                 pn.duration(minutes=23)]
    super().__init__(name, stops, durations)

class MiniRundfahrt(Route):
  def __init__(self, name):
    stops = ["Bürkliplatz", "Zürichhorn", "Tiefenbrunnen", "Zollikon", "Wollishofen", "Bürkliplatz"]
    durations = [pn.duration(minutes=16), pn.duration(minutes=5), pn.duration(minutes=6),
                 pn.duration(minutes=13), pn.duration(minutes=15)]
    super().__init__(name, stops, durations)

class MiniRundfahrtCCW(Route):
  def __init__(self, name):
    stops = ["Bürkliplatz", "Wollishofen", "Zollikon", "Tiefenbrunnen", "Zürichhorn", "Bürkliplatz"]
    durations = [pn.duration(minutes=16), pn.duration(minutes=12), pn.duration(minutes=7),
                 pn.duration(minutes=5), pn.duration(minutes=15)]
    super().__init__(name, stops, durations)
  
class GrosseRundfahrt(Route):
  def __init__(self, name):
    self.stops = ["Bürkliplatz", "Küsnacht", "Erlenbach", "Herrliberg",
            "Meilen", "Halbinsel Au", "Wädenswil", "Richterswil",
            "Insel Ufenau", "Rapperswil"]
    durations = [pn.duration(minutes=27), pn.duration(minutes=11), pn.duration(minutes=11), pn.duration(minutes=13),
                 pn.duration(minutes=10), pn.duration(minutes=13), pn.duration(minutes=14), pn.duration(minutes=20),
                 pn.duration(minutes=11)]
    assert(sum(durations, pn.duration()).total_minutes() == 130)
    super().__init__(name, self.stops, durations)
    
class GrosseRundfahrtRetour(Route):
  def __init__(self, name):
    temp = GrosseRundfahrt("")
    temp.stops.reverse()
    durations = [pn.duration(minutes=13), pn.duration(minutes=19), pn.duration(minutes=15), pn.duration(minutes=12),
                 pn.duration(minutes=10), pn.duration(minutes=13), pn.duration(minutes=11), pn.duration(minutes=11),
                 pn.duration(minutes=26)]
    assert(sum(durations, pn.duration()).total_minutes() == 130)
    super().__init__(name, temp.stops, durations)
  
class GrosseRundfahrtCCW(Route):
  def __init__(self, name):
    self.stops = ["Bürkliplatz", "Thalwil", "Oberrieden", "Horgen",
                  "Halbinsel Au", "Wädenswil", "Männedorf", "Stäfa",
                  "Insel Ufenau", "Rapperswil"]

    durations = [pn.duration(minutes=35), pn.duration(minutes=11), pn.duration(minutes=10), pn.duration(minutes=16),
                 pn.duration(minutes=13), pn.duration(minutes=11), pn.duration(minutes=11), pn.duration(minutes=19),
                 pn.duration(minutes=11)]
    assert(sum(durations, pn.duration()).total_minutes() == 137)
    super().__init__(name, self.stops, durations)

  
class GrosseRundfahrtCCWRetour(Route):
  def __init__(self, name):
    temp = GrosseRundfahrtCCW("")
    temp.stops.reverse()
    durations = [pn.duration(minutes=13), pn.duration(minutes=18), pn.duration(minutes=11), pn.duration(minutes=12),
                 pn.duration(minutes=12), pn.duration(minutes=17), pn.duration(minutes=11), pn.duration(minutes=12),
                 pn.duration(minutes=34)]
    mins = sum(durations, pn.duration()).total_minutes()
    print(mins)
    assert(mins == 140)
    super().__init__(name, temp.stops, durations)
  

class PersonenFähre(Route):
  def __init__(self, name):
    stops = ["Thalwil", "Küsnacht", "Erlenbach", "Thalwil"]
    durations = [pn.duration(minutes=10), pn.duration(minutes=8), pn.duration(minutes=8)]
    super().__init__(name, stops, durations)

class PersonenFähreCCW(Route):
  def __init__(self, name):
    stops = ["Thalwil", "Erlenbach", "Küsnacht", "Thalwil"]
    durations = [pn.duration(minutes=8), pn.duration(minutes=8), pn.duration(minutes=10)]
    super().__init__(name, stops, durations)


class RouteFactory:
  routes = {
    "KleineRundfahrt" : KleineRundfahrt("KleineRundfahrt"),
    "KleineRundfahrtCCW" : KleineRundfahrtCCW("KleineRundfahrtCCW"),
    "MiniRundfahrt" : MiniRundfahrt("MiniRundfahrt"),
    "MiniRundfahrtCCW" : MiniRundfahrtCCW("MiniRundfahrt"),
    "GrosseRundfahrt" : GrosseRundfahrt("GrosseRundfahrt"),
    "GrosseRundfahrtRetour" : GrosseRundfahrtRetour("GrosseRundfahrt"),
    "GrosseRundfahrtCCW" : GrosseRundfahrtCCW("GrosseRundfahrtCCW"),
    "GrosseRundfahrtCCWRetour" : GrosseRundfahrtCCWRetour("GrosseRundfahrtCCW"),
    "PersonenFähre" : PersonenFähre("PersonenFähre"),
    "PersonenFähreCCW" : PersonenFähreCCW("PersonenFähre"),
  }

  @classmethod
  def getRoute(cls, route_name: str):
    return cls.routes[route_name]
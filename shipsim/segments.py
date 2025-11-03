
from shipsim.station import Stations
from shipsim.LatLon import LatLon
import pendulum as pn

class Segments:
  def __init__(self):
    self.segments = {
      ("Bürkliplatz", "Wollishofen") : LatLon(47.3556076,8.5387701),
      ("Bürkliplatz", "Kilchberg") : LatLon(47.3437856,8.5456621),
      ("Bürkliplatz", "Thalwil") : LatLon(47.3282896,8.5585011),
      ("Wollishofen", "Kilchberg") : LatLon(47.3316048,8.5565694),
      ("Wollishofen", "Zollikon") : LatLon(47.3422556,8.5499721),
      ("Kilchberg", "Rüschlikon") : LatLon(47.3196676,8.5612691),
      ("Rüschlikon", "Thalwil") : LatLon(47.3052546,8.5711941),
      ("Thalwil", "Oberrieden") : LatLon(47.2892386,8.5799811),
      ("Thalwil", "Erlenbach") : LatLon(47.2982196,8.5780881),
      ("Thalwil", "Küsnacht") : LatLon(47.3171956,8.5602621),
      ("Erlenbach", "Heslibach") : LatLon(47.3047056,8.5818591),
      ("Erlenbach", "Küsnacht") : LatLon(47.3021226,8.5723381),
      ("Heslibach", "Küsnacht") : LatLon(47.3126346,8.5720571),
      ("Küsnacht", "Zürichhorn") : LatLon(47.3376766,8.5554791),
      ("Küsnacht", "Bürkliplatz") : LatLon(47.3489806,8.5434741),
      ("Zürichhorn", "Bürkliplatz") : LatLon(47.3584066,8.5410171),
      ("Zürichhorn", "Tiefenbrunnen") : LatLon(47.3493906,8.5529911),
      ("Tiefenbrunnen", "Zollikon") : LatLon(47.3422146,8.5524551),
      ("Oberrieden", "Horgen") : LatLon(47.2738056,8.5969061),
      ("Horgen", "Halbinsel Au") : LatLon(47.2640426,8.6257871),
      ("Halbinsel Au", "Wädenswil") : LatLon(47.2448986,8.6760031),
      ("Wädenswil", "Männedorf") : LatLon(47.2418636,8.6780701),
      ("Männedorf", "Stäfa") : LatLon(47.2389246,8.7017891),
      ("Stäfa", "Insel Ufenau") : LatLon(47.2162726,8.7312041),
      ("Insel Ufenau", "Rapperswil") : LatLon(47.2302876,8.7660591),
      ("Richterswil", "Insel Ufenau") : LatLon(47.2207456,8.7363421),
      ("Wädenswil", "Richterswil") : LatLon(47.2312836,8.7045361),
      ("Meilen", "Halbinsel Au") : LatLon(47.2588626,8.6433581),
      ("Herrliberg", "Meilen") : LatLon(47.2654566,8.6082431),
      ("Erlenbach", "Herrliberg") : LatLon(47.2855556,8.5833521)}
    
    inverted = {}
    for (s1, s2), coord in self.segments.items():
      inverted[(s2, s1)] = coord
    self.segments.update(inverted)

  def __getitem__(self, index):
    return self.segments[index]


class TimedSegment:
  def __init__(self, origin: str, destination: str, duration: pn.Duration):
    self.origin : str = origin
    self.destination : str = destination
    self.duration : pn.Duration = duration
    
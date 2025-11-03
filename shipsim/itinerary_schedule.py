from shipsim.itinerary import Itinerary
from shipsim.routes import RouteFactory
import pendulum as pn

class ItinerarySchedule:
  def __init__(self):
    self.itinerary_schedule : list[Itinerary] = []


class SpringSchedule(ItinerarySchedule):
  def __init__(self):
    super().__init__()
    time: pn.Time = None
    ############# Kleine Rundfahrten ###############
    time = pn.Time(10, 0)
    while time < pn.Time(20,0):
      self.itinerary_schedule.append(Itinerary("KleineRundfahrt", time))
      half = time.add(minutes=30)
      self.itinerary_schedule.append(Itinerary("KleineRundfahrtCCW", half))
      time = time.add(hours=1)
    
    ############# Mini Rundfahrten ###############
    time = pn.Time(9, 45)
    while time < pn.Time(18,0):
      if time.hour % 2 == 0:
        self.itinerary_schedule.append(Itinerary("MiniRundfahrt", time))
      else:
        self.itinerary_schedule.append(Itinerary("MiniRundfahrtCCW", time))
    
      time = time.add(hours=1)
    
    ############# Gross Zürich -> Rappi ###############
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCW", pn.Time(11, 20)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrt", pn.Time(13, 20)))

    ############# Gross Rappi -> Zürich ###############
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtRetour", pn.Time(13, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(15, 40)))
    

    ############# Personenfähre ###############
    # thalwil - küsnacht - erlenbach - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(6, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(7, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(16, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(17, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(18, 47)))

    # thalwil - erlenbach - küsnacht - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(7, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(8, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(17, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(18, 17)))



class WinterSchedule(ItinerarySchedule):
  def __init__(self):
    super().__init__()
    time: pn.Time = None
    ############# Kleine Rundfahrten ###############
    time = pn.Time(10, 0)
    while time < pn.Time(20,0):
      self.itinerary_schedule.append(Itinerary("KleineRundfahrt", time))
      half = time.add(minutes=30)
      self.itinerary_schedule.append(Itinerary("KleineRundfahrtCCW", half))
      time = time.add(hours=1)
    '''sat + sun:
    self.itinerary_schedule.append(Itinerary("KleineRundfahrtCCW", pn.Time(11, 30)))
    self.itinerary_schedule.append(Itinerary("KleineRundfahrtCCW", pn.Time(13, 30)))
    self.itinerary_schedule.append(Itinerary("KleineRundfahrt", pn.Time(15, 0)))
    self.itinerary_schedule.append(Itinerary("KleineRundfahrt", pn.Time(16, 0)))
    '''
  
    ############# Gross Zürich -> Rappi ###############
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCW", pn.Time(11, 20)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrt", pn.Time(13, 20)))

    ############# Gross Rappi -> Zürich ###############
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtRetour", pn.Time(13, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(15, 40)))
    

    ############# Personenfähre ###############
    # thalwil - küsnacht - erlenbach - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(6, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(7, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(16, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(17, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(18, 47)))

    # thalwil - erlenbach - küsnacht - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(7, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(8, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(17, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(18, 17)))


class SummerSchedule(ItinerarySchedule):
  def __init__(self):
    super().__init__()
    time: pn.Time = None
    ############# Kleine Rundfahrten ###############
    time = pn.Time(10, 0)
    while time < pn.Time(20,0):
      self.itinerary_schedule.append(Itinerary("KleineRundfahrt", time))
      half = time.add(minutes=30)
      self.itinerary_schedule.append(Itinerary("KleineRundfahrtCCW", half))
      time = time.add(hours=1)

    ############# Mini Rundfahrten ###############
    time = pn.Time(9, 45)
    while time < pn.Time(18,0):
      if time.hour % 2 == 0:
        self.itinerary_schedule.append(Itinerary("MiniRundfahrt", time))
      else:
        self.itinerary_schedule.append(Itinerary("MiniRundfahrtCCW", time))
      time = time.add(hours=1)

    ############# Gross Zürich -> Rappi ###############
    time = pn.Time(9, 20)
    while time < pn.Time(16,0):
      if time.hour % 2 == 1:
        self.itinerary_schedule.append(Itinerary("GrosseRundfahrt", time))
      else:
        self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCW", time))
      time = time.add(hours=1)
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCW", pn.Time(17, 20)))
    
    ############# Gross Rappi -> Zürich ###############
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtRetour",  pn.Time(11, 40)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(12, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(13, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtRetour",  pn.Time(14, 40)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtRetour",  pn.Time(15, 40)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(16, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(17, 45)))
    self.itinerary_schedule.append(Itinerary("GrosseRundfahrtCCWRetour", pn.Time(19, 50)))
          

    ############# Personenfähre ###############
    # thalwil - küsnacht - erlenbach - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(6, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(7, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(16, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(17, 47)))
    self.itinerary_schedule.append(Itinerary("PersonenFähre", pn.Time(18, 47)))

    # thalwil - erlenbach - küsnacht - thalwil
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(7, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(8, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(17, 17)))
    self.itinerary_schedule.append(Itinerary("PersonenFähreCCW", pn.Time(18, 17)))



class ScheduleFactory:
  schedules = {
    "Winter" : WinterSchedule(),
    "Spring" : SpringSchedule(),
    "Fall" : SpringSchedule(),
    "Summer" : SummerSchedule()
  }

  @classmethod
  def getSchedule(cls, time_of_year: str):
    return cls.schedules[time_of_year]
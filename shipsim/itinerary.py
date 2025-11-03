from shipsim.routes import *
from shipsim.segments import TimedSegment
import pendulum as pn



class Itinerary:
  def __init__(self, route_name: str, t_start : pn.Time):
    self.route : Route = RouteFactory.getRoute(route_name)
    self.start_time = t_start
    self.active = False
    self.completed = False

  
  def get_segment_at_time(self, curr_time: pn.Time):
    if curr_time < self.start_time: # itinerary hasn't started yet
      return (None, None)
    
    time_added_up: pn.Time = self.start_time
    segment_idx : int = -1
    segment_progress_ratio: float = 0.
    for i, segment in enumerate(self.route.timed_segments):
      time_added_up = time_added_up.add(minutes=segment.duration.minutes)
      if time_added_up > curr_time:
        segment_idx = i
        segment_progress_ratio = curr_time.diff(time_added_up.subtract(minutes=segment.duration.minutes)).total_seconds() / segment.duration.total_seconds()
        break
    else: # executed if the trip is already over
      return (None, None)
    return (self.route.timed_segments[segment_idx], segment_progress_ratio)



    

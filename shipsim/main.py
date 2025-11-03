from shipsim.itinerary_schedule import ItinerarySchedule, ScheduleFactory
from shipsim.visualization import ShipVisualization
import time

import pendulum as pn
import cv2 as cv

import threading
import queue
import tkinter as tk

class ShipSimulation:
  def __init__(self, time_of_year="Winter"):
    self.curr_time = pn.Time(6, 30)
    self.active_itineraries = []
    self.schedule : ItinerarySchedule = ScheduleFactory().getSchedule(time_of_year)
    self.vis = ShipVisualization()

  def drawStateAtTime(self, curr_time: pn.Time):  
    segment_points_to_draw : list[(str, str, float, str)]= []
    for itinerary in self.schedule.itinerary_schedule: # self.itineraries:
      if itinerary.completed or curr_time < itinerary.start_time:
        continue    
      (timed_segment, segment_progress) = itinerary.get_segment_at_time(curr_time)
      if timed_segment == None:
        # itinerary.completed = True
        pass
      else:
        segment_points_to_draw.append((timed_segment.origin, timed_segment.destination, segment_progress, itinerary.route.name))
    self.vis.drawActiveState(segment_points_to_draw, curr_time)
    
  def tick(self, seconds):
    self.curr_time = self.curr_time.add(seconds=seconds)
    self.drawStateAtTime(self.curr_time)
    
# Create a queue for communication between threads
slider_queue = queue.Queue()

def run_gui():
    def slider_changed(value):
        """Puts slider value into the queue for the main thread."""
        current_time = pn.Time(6, 0).add(minutes=int(value))
        time_label.config(text=current_time.format("HH:mm"))
        slider_queue.put(int(value))
    
    # Create main window
    gui = tk.Tk()
    gui.title("Time Slider")

    # Create a label to display time
    time_label = tk.Label(gui, text="06:00", font=("Arial", 16))
    time_label.pack(pady=10)
    # Create a slider
    slider = tk.Scale(gui, from_=0, to=960, orient="horizontal", length=500, command=slider_changed)
    slider.pack(pady=20)

    slider.focus_set()

    gui.mainloop() # Run the Tkinter main loop
    

if __name__ == '__main__':
  play = False
  shipsim = ShipSimulation("Summer")

  if play:
    fps = 60
    period = 1 / fps

    speedup = 2000
    dt_sim = period * speedup
    while shipsim.curr_time < pn.Time(21,0):
      t_s = time.time()
      shipsim.tick(dt_sim)
      sleep_for = period - (time.time() - t_s)
      if (sleep_for > 0):
        time.sleep(sleep_for)
      else:
        print("Sim cannot catch up to framerate!")
      cv.waitKey(1)

  else:
    threading.Thread(target=run_gui, daemon=True).start()
    while True:
      try:
        # Get slider value if available
        slider_value = slider_queue.get_nowait()
        current_time : pn.Time = pn.Time(6, 0).add(minutes=int(slider_value)) # Convert slider value to time
        shipsim.drawStateAtTime(current_time)
        cv.waitKey(1)
      except queue.Empty:
        pass  # No new slider value, just continue
    
from shipsim.LatLon import LatLon
from shipsim.station import Station, Stations
from shipsim.routes import *
from shipsim.segments import Segments
import numpy as np
import cv2 as cv
import math

route_colormap = {
  "KleineRundfahrt" : (255, 0, 0),
  "KleineRundfahrtCCW" : (235, 171, 52),
  "MiniRundfahrt" : (255, 0, 255), 
  "GrosseRundfahrt" : (70, 234, 240), 
  "GrosseRundfahrtCCW" : (17, 151, 240), 
  "PersonenFähre" : (0, 100, 255)
}

R = 6371 # km

# x-direction is long
# y-direction is lat
latlong_tl: LatLon = LatLon(47.370933, 8.531378)
latlong_br: LatLon = LatLon(47.194912, 8.826371) # rappi
# latlong_br: LatLon = LatLon(47.2487926,8.6431351) # meilen


class ShipVisualization:

  segments = Segments()
  stations = Stations()

  def __init__(self):
    self.d_lat = -(latlong_br.Latitude - latlong_tl.Latitude)
    self.d_lon = latlong_br.Longitude - latlong_tl.Longitude

    ratio = self.getRatio()
    self.H = 900
    self.W = int(self.H / ratio)

    window_h = self.H
    window_w = int(window_h * self.W / self.H)
    cv.namedWindow("Shipsim", cv.WINDOW_NORMAL)
    cv.resizeWindow("Shipsim", window_h, window_w)

    self.base_image = self.createImage()

  def getImage(self):
    return self.base_image.copy()
  
  def haversine(self, latlon1 : LatLon, latlon2 : LatLon):
    def deg2rad(deg: float):
      return deg * math.pi / 180
    
    lat1_rad = deg2rad(latlon1.Latitude)
    lon1_rad = deg2rad(latlon1.Longitude)
    lat2_rad = deg2rad(latlon2.Latitude)
    lon2_rad = deg2rad(latlon2.Longitude)

    d_lat = lat1_rad - lat2_rad
    d_lon = lon1_rad - lon2_rad

    temp = math.sin(d_lat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(d_lon/2)**2
    return 2 * R * math.asin(math.sqrt(temp))

  def getRatio(self):
    tr = LatLon(latlong_tl.Latitude, latlong_br.Longitude)
    bl = LatLon(latlong_br.Latitude, latlong_tl.Longitude)
    dx = self.haversine(latlong_tl, tr)
    dy = self.haversine(latlong_tl, bl)
    return dx / dy

  def latlon2xy(self, ll: LatLon):
    lat = -(ll.Latitude - latlong_tl.Latitude)
    lon = ll.Longitude - latlong_tl.Longitude

    y = int(lat * self.W / self.d_lat)
    x = int(lon * self.H / self.d_lon)
    return np.array([x,y])
  
  def getXYOnSpline(self, p1: np.ndarray, p2: np.ndarray, peak: np.ndarray, t: float):
    x = (1-t)**2 * p1[0]  + 2 * (1-t) * t * peak[0] + t**2 * p2[0]
    y = (1-t)**2 * p1[1]  + 2 * (1-t) * t * peak[1] + t**2 * p2[1]
    return np.array([x, y])

  def drawSpline(self, image, start: str, goal: str, color=(255,255,255)):
    peak = self.latlon2xy(ShipVisualization.segments[(start, goal)])
    p1 = self.latlon2xy(ShipVisualization.stations[start].coords)
    p2 = self.latlon2xy(ShipVisualization.stations[goal].coords)

    dist = np.linalg.norm(p1 - p2)
    inc = 1 / (2*dist)
    for t in np.arange(0, 1.01, inc):
      [x, y] = self.getXYOnSpline(p1, p2, peak, t)
      cv.circle(image, (int(x), int(y)), 1, color, -1)

  def drawPointOnSegment(self, image, start: str, goal: str, progress: float, color: tuple[int, int, int]):
    peak = self.latlon2xy(ShipVisualization.segments[(start, goal)])
    coords_start = self.latlon2xy(ShipVisualization.stations[start].coords)
    coords_goal = self.latlon2xy(ShipVisualization.stations[goal].coords)

    [x, y] = self.getXYOnSpline(coords_start, coords_goal, peak, progress)
    cv.circle(image, (int(x), int(y)), 7, (0,0,0), -1)
    cv.circle(image, (int(x), int(y)), 5, color, -1)
    
  def drawRoute(self, image, route: Route, color=(255,255,255)):
    for segment in route.timed_segments:
      self.drawSpline(image, segment.origin, segment.destination, color)

  def createImage(self):
    # Create a blank white image
    image = np.ones((self.W, self.H , 3), dtype=np.uint8) * 128
    stations_coords = []
    # Draw the circles on the image
    for name, station in ShipVisualization.stations.items():
        xycoords = self.latlon2xy(station.coords)
        stations_coords.append([int(xycoords[0]), int(xycoords[1])])
        cv.circle(image, xycoords, 10, (128, 50, 0), -1)

    stations_coords = np.array(stations_coords[:-1])  # don't use insel ufenau
    stations_coords = stations_coords.reshape((-1, 1, 2))
    cv.fillPoly(image, [stations_coords], (245, 190, 90))

    draw_routes = [ KleineRundfahrt("KleineRundfahrt"),
                    KleineRundfahrtCCW("KleineRundfahrtCCW"),
                    MiniRundfahrt("MiniRundfahrt"),
                    GrosseRundfahrt("GrosseRundfahrt"),
                    GrosseRundfahrtCCW("GrosseRundfahrtCCW"),
                    PersonenFähre("PersonenFähre")]    
    for route in draw_routes:
      self.drawRoute(image, route, route_colormap[route.name])

    return image
  
  def drawActiveState(self, segment_points_to_draw : list[(str, str, float, str)], curr_time: pn.Time):
    image = self.getImage()
    for (origin, destination, segment_progress, route_name) in segment_points_to_draw:
      color = route_colormap[route_name] if route_colormap[route_name] != None else (255, 255, 255)
      self.drawPointOnSegment(image, origin, destination, segment_progress, color)

    cv.putText(image, curr_time.format("HH:mm"), (self.W - 75, 50), cv.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv.LINE_AA)
    cv.imshow("Shipsim", image)
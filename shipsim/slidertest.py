import tkinter as tk
import pendulum
import threading
import queue
import time

# Create a queue for communication between threads
slider_queue = queue.Queue()

def run_gui():
    def slider_changed(value):
        """Puts slider value into the queue for the main thread."""
        current_time = pendulum.Time(6, 0).add(minutes=int(value))
        time_label.config(text=current_time.format("HH:mm"))
        # slider_queue.put(int(value))
    
    # Create main window
    gui = tk.Tk()
    gui.title("Time Slider")

    # Create a label to display time
    time_label = tk.Label(gui, text="06:00", font=("Arial", 16))
    time_label.pack(pady=10)
    # Create a slider
    slider = tk.Scale(gui, from_=0, to=960, orient="horizontal", length=500, command=slider_changed)
    slider.pack(pady=20)

    # Run the Tkinter main loop
    gui.mainloop()


if __name__ == '__main__':
  # Start the GUI thread
  threading.Thread(target=run_gui, daemon=True).start()

  # Main application logic
  print("Main application running...")

  while True:
      try:
          # Get slider value if available
          slider_value = slider_queue.get_nowait()
          
          # Convert slider value to time
          current_time = pendulum.Time(6, 0).add(minutes=slider_value)
          
          # Print time (replace this with actual app logic)
          print(f"Slider Time: {current_time.format('HH:mm')}")
          
      except queue.Empty:
          pass  # No new slider value, just continue

      # time.sleep(0.1)  # Adjust for performance
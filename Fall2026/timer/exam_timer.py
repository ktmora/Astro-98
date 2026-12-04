# File: exam_timer
import time

def timer(total_time, sleep_interval=1):
	"""
	Takes in some integer in minutes, and prints the time elapsed and remaining time ever 5 minutes.
	"""
	interval = sleep_interval * 60 # converts to seconds
	# start_time = time.perf_counter()
	while total_time > 0:
		start_time = time.perf_counter()
		m_time = start_time / 60 # convert seconds to minutes
		print(f"Time Elapsed:{m_time}")
		time_left = total_time - m_time
		print(f"Remaining Time:{time_left}")
		time.sleep(interval) # pauses code for this amount of time
		total_time -= sleep_interval
	return print("Time's up! Congrats on finishing the exam. :)")


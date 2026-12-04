# File: exam2_questions.py

# Problem 1: How close is Mars?
def closest_approach():
	# Calculates the minimum distance that could occur between Earth and Mars.
	earth_dist = 1.5 * (10 ** 8) # km
	mars_dist = 2.3 * (10 ** 8) # km
	min_dist = mars_dist - earth_dist
	return min_dist

print(f'The closest approach will be: {closest_approach()} km.')

# Problem 2: Potential Launch Dates


def opposition_dates():
	# Calculates potential launch dates between 2034 and 2042.

	# Initialize launch date list
	launch_dates = []
	# Let February 2027 be month 0
	# We don't want to count the first 7 years until then.
	# Convert the range of years we want to months.
	beginning = 12 * 7
	end = (7 + 8) * 12
	month_range = end - beginning
	year = 2034
	# If the month is divisible by 26, then it is a possible launch month.
	current_month = 1 # python is 0 indexed, February is 1!

	start = dateimte.date(2027, 2, 20)
	end = datetime.date(2042, 12, 31)
	for year in range(2027, 2042, 2):
		for month in range(0, 12):
			month += 2
			if month % 26 == 0:
				months.append(month)
			else:
				None
		months_list = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
		months_list[months // 12]
		launch_dates.append(f'')
		.

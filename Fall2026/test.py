# File: test.py

d_max = 345 * (10**7)
d_min = 15 * (10 ** 7)
def transit_times(d_min, d_max, v):
	t_max = d_max / v
	t_min = d_min / v
	interval = t_max - t_min
	times = []
	for i in range(0,5):
		times += [t_min + (interval * (i/4))]
	return times
v = 3
# print(transit_times(d_max, d_min, v))


mylist = []
mylist[0] = 5
print(mylist)

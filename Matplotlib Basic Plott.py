import matplotlib.pyplot as plt
year = [1950, 1970, 1990, 2010]
pop = [2.519, 3.692, 5.263, 6.972]
#.plot plots the graph together, the marker "o" ill see little circles each year 
plt.plot(year,pop, marker="o", color="red", linestyle="--") # Dashed red line with circles
plt.xlabel("Year") # adds label and so on 
plt.ylabel("Population (billions)") # adds label
plt.grid(True) # Makes it easier to trace values across
plt.title("World Population Over Time")
plt.show() #.show shows the graph 
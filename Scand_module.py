#!/python/bin

import matplotlib.animation as animation
import matplotlib.pyplot as plt
from datetime import date
import numpy as np
import xarray as xr

def Temp_over_time_gif(dx,dy,d1,d2,title):
    """
    This function creates a gif of map of temperatures from dataset d1 and d2 titled "title". Also displays the time = 0 plot.

    Args:
    dx: longitude
    dy: latitude
    d1: First temperature dataset in Celsius, typically high
    d2: Second temperature dataset in Celsius, typically low
    title: title of the gif

    Return:
    gif titled "title" of mapped temperature over dataset time frame, stationary plot of the map at time=0
    """
    vmax = float(d1.max())
    vmin = float(d2.min())

    fig, axes = plt.subplots(1, 2, figsize = (11,4))
    im1 = axes[0].pcolormesh(dx, dy, d1.isel(time=0), shading = "auto", cmap = "bwr", vmax = vmax, vmin = vmin)
    fig.colorbar(im1, ax=axes[0], label = "Temperature (°C)")
    axes[0].set(xlabel="Longitude (°E)",ylabel="Latitude (°N)")
    im2 = axes[1].pcolormesh(dx, dy, d2.isel(time=0), shading = "auto", cmap = "bwr", vmax = vmax, vmin = vmin)
    fig.colorbar(im1, ax=axes[1], label = "Temperature (°C)")
    axes[1].set(xlabel="Longitude (°E)",ylabel="Latitude (°N)")
    axes[0].set_title(f"High Temperature in the Nordics, Time:{str(np.datetime64(d1.time[0].values, 'D'))}")
    axes[1].set_title(f"Low Temperature in the Nordics, Time:{str(np.datetime64(d2.time[0].values, 'D'))}")


    def update(frame):
        t1 = d1.isel(time=frame)
        t2 = d2.isel(time=frame)
        im2.set_array(t2)
        im1.set_array(t1)
        axes[0].set_title(f"High Temperature in the Nordics, Time:{str(np.datetime64(d1.time[frame].values, 'D'))}")
        axes[1].set_title(f"Low Temperature in the Nordics, Time:{str(np.datetime64(d2.time[frame].values, 'D'))}")
        return (im1, im2)

    ani = animation.FuncAnimation(fig=fig, func=update, frames=65, interval=400)
    return (ani.save(f"{title}.gif", writer="pillow"))

def Avg_temp_v_time(d, temp, month):
    """
    This function plots the chosen temperature averaged over all of scandinavia with line of best fit, 
    and plots it over time. Converts YYYY-MM-DD into YYYY for easier plotting

    Args:
    d: Temperature dataset, in Celsius
    temp: High, Low, Average, etc.
    month: Chosen month of dataset

    Return:
    Plot of average temperature over time from 1961-2026
    """
    fig, ax = plt.subplots()
    scand_mean = d.mean(dim=["Y","X"])
    scand_mean["time"] = scand_mean["time"].dt.year
    t = d.time.dt.year.values
    a, b = np.polyfit(t, scand_mean, 1)
    scand_mean.plot(label = "Average Temperature")
    plt.plot(t, a*t+b, label = f"Line of Best Fit {a:.3g}t - {-b:.3g}")
    ax.set(xlabel="Time (year)", ylabel=f"Daily {temp} Temperature (C)", title = f"Average {temp} Temperature of Scandinavia over Time in {month}")
    ax.legend(loc="lower left",fontsize=8)
    plt.savefig(f"Average {temp} in {month}")

def Avg_temp_map(d, temp, month):
    """
    This function maps out the average temperature of each coordinate averaged over time.

    Args:
    d: Temperature dataset, in Celsius
    temp: High, Low, Average, etc.
    month: Chosen month of dataset

    Return:
    Map of average temperature over time range of dataset
    """
    fig, ax = plt.subplots()
    scand_mean_time = d.mean(dim=["time"])
    scand_mean_time.plot(x="lon", y="lat", cmap = "bwr")
    ax.set(xlabel="Longitude (°E)",ylabel="Latitude (°N)", title=f"Average {temp} over time in {month}. Scandinavia, 1961-2026")
    plt.savefig(f"Average {temp} over time in {month}")
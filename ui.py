#streamlit run "c:\Users\ethan\OneDrive\Desktop\Python Project One\Vertical_projectile\ui.py"
import streamlit as st
import io
from math import cos, pi, sin, radians
import matplotlib.pyplot as plt
import csv

st.title("2D-Projectile Motion Simulator")

g = -9.81 #Use Upper Case for constants
fig, ax = plt.subplots()

def plot_traj(v, ang, h):


    angle_rad = radians(ang) #(angle_deg/360) *2*pi 
    hor_velocity = v * cos(angle_rad) #trigonometric function work in radians
    vert_velocity = v * sin(angle_rad)


    height_above_launch = (0-vert_velocity**2)/(2*g)
    time_to_peak = (2*height_above_launch)/(0+vert_velocity)
    flight_time = (-vert_velocity-(vert_velocity**2-4*(g/2)*(h))**0.5)/g


    dispx = [0]
    dispy = [h]


    y= h
    dt = 0
    while y >=0:
        dt += 0.01
        x_cord = hor_velocity * dt
        dispx.append(x_cord)


        y_cord = (vert_velocity*dt + 0.5*g*dt**2) + h
        dispy.append(y_cord)
        y = y_cord


    dispx[-1] = hor_velocity * flight_time
    dispy[-1] = (vert_velocity*flight_time + 0.5*g*flight_time**2) + h

    return dispx, dispy, hor_velocity*time_to_peak, height_above_launch+h, hor_velocity*flight_time


if "saved_runs" not in st.session_state:
    st.session_state.saved_runs = []

velocity = st.slider("Initial Velocity (m/s)", min_value = 1.0, max_value = 500.0, value = 23.0)
launch_angle = st.slider("Launch Angle (°)", min_value = 1, max_value = 90, value = 45)
launch_height = st.slider("Launch height (m)", min_value = 0.0, max_value = 100.0, value = 10.0)

col1, col2 = st.columns(2)

if col1.button("Save"):
    st.session_state.saved_runs.append(plot_traj(velocity, launch_angle, launch_height))

if col2.button("Clear"):
    st.session_state.saved_runs = [] 

for run in st.session_state.saved_runs:
    plotx, ploty, peak_x, peak_y, max_x = run
    ax.plot(plotx, ploty)
    ax.plot(peak_x, peak_y, "ro", label="_nolegend_")
    ax.plot(max_x, 0, "go", label="_nolegend_")

   

prev_x, prev_y,_,_,_ = plot_traj(velocity,launch_angle,launch_height)
ax.plot(prev_x, prev_y, linestyle="--", color = "grey", alpha = 0.5, label="Current Preview" )

ax.plot([], [], "ro", label = "Peak Height")
ax.plot([], [], "go", label = "Impact Point")

ax.legend()
ax.set_xlabel("Distance(m)")
ax.set_ylabel("Height(m)")
ax.grid(True, linestyle = "--", alpha = 0.6)
st.pyplot(fig)
plt.close(fig)

if st.session_state.saved_runs:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["Launch ID", "X_Coord", "Y_Coord"])

    for n, run in enumerate(st.session_state.saved_runs, start =1):
        x_list, y_list,_,_,_ = run

        for i in range(0,len(x_list)):
            writer.writerow([n, x_list[i], y_list[i]])

    st.download_button(
        label = "Download Data",
        data = buffer.getvalue(),
        file_name = "projectile_motion_data.csv",
        mime ="text/csv"
    )





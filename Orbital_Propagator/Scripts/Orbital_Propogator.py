import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Initial Conditions
mu = 398600
R_e = 6371
r = np.array([7000, 0, 0])
v = np.array([0, 8, 0])
y0 = np.concatenate((r,v))
t = 12000 #sec
t_eval = np.linspace(0, t, 1000)
print(y0)

# Equations of Motion
def orbital_dynamics(t,y):
    r = y[:3]
    v = y[3:]
    r_mag = np.linalg.norm(r)
    a = (-mu/r_mag**3)*r
    y_dot = np.concatenate((v,a))
    return y_dot
result = orbital_dynamics(0,y0)
print(result)

# Numerical Intergration
solution = solve_ivp(orbital_dynamics, (0,t), y0, method='RK45', t_eval=t_eval, rtol= 1e-9, atol= 1e-9)
print(solution.success)

# Extract States
x = solution.y[0]
y = solution.y[1]
z = solution.y[2]
vx = solution.y[3]
vy = solution.y[4]
vz = solution.y[5]
r_history = np.array([x, y, z])
r_mag = np.linalg.norm(r_history, axis=0)
v_history = np.array ([vx, vy,vz])
v_mag = np.linalg.norm(v_history, axis=0)
h = r_mag - R_e

# Plotting the Orbit
plt.figure()
plt.plot(x,y)
plt.xlabel('X-Axis Distance (km)')
plt.ylabel('Y-Axis Distance (km)')
plt.title('2D Orbital Position')
plt.axis('equal')
plt.grid(True)
earth = plt.Circle((0,0), R_e, color='blue', alpha=0.4)
plt.gca().add_patch(earth)
plt.show()

# Altitude Graph
plt.figure()
plt.plot(solution.t/60, h)
plt.xlabel('Time from Initial Conditions (min)')
plt.ylabel('Height of Orbit Above Earth (km)')
plt.title('Height vs. Time')
plt.grid(True)
apogee = np.argmax(h)
perigee = np.argmin(h)
plt.scatter(solution.t[apogee]/60, h[apogee], color='red', label='apogee')
plt.scatter(solution.t[perigee]/60, h[perigee], color='green', label='perigee')
plt.legend()
plt.show()

# Speed Graph
plt.figure()
plt.plot(solution.t/60, v_mag)
plt.xlabel('Time from Initial Conditions (min)')
plt.ylabel('Speed (km/s)')
plt.title('Speed vs. Time')
plt.grid(True)
plt.scatter(solution.t[apogee]/60, v_mag[apogee], color='red', label='apogee')
plt.scatter(solution.t[perigee]/60, v_mag[perigee], color='green', label='perigee')
plt.legend()
plt.show()

# Orbital Elements
epsilon = ((np.linalg.norm(v)**2)/2)-(mu/np.linalg.norm(r)) # Specific Orbital Energy
a = -mu/(2*epsilon) # semimajor axis
H = np.cross(r,v) # Angular Momentum
H_mag = np.linalg.norm(H)
e = np.sqrt(1+((2*epsilon)*(H_mag**2)/(mu**2))) # eccentricity
T = (2*np.pi)*(np.sqrt((a**3)/mu)) # Orbital Period

# Validation
epsilon_history = (v_mag**2)/2 - mu/r_mag
H_history = np.cross(r_history, v_history, axis=0)
H_mag_history = np.linalg.norm(H_history, axis=0)
energy_error = np.abs(epsilon_history-epsilon)
H_error = np.abs(H_mag_history-H_mag)
max_energy_error = np.max(energy_error)
max_H_error = np.max (H_error)
percent_error_energy = (max_energy_error/np.abs(epsilon))*100
percent_error_H = (max_H_error/H_mag)*100
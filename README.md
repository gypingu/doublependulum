# doublependulum
used python to create a double pendulum simulation : which is 2 pendulums connected together (prior reading about chaos theory) <br>
simulation uses motion equations and RK 4th order method (Range Kutta), an integration method, for pendulum movement + matplotlib animation
<br> physics behind a double pendulum: A first rod is attached to a fixed pivot.Then the second rod is attached to the first mass.So, both masses are free to swing and rotate (g=9.81m/s^2) 
<br><br> <b> Parameters </b> --> <br>
m1 (mass of 1st pendulum) = 1 kg <br>
m2 (mass of 2nd pendulum) = 1 kg <br>
L1	(length of the first rod) = 1 m <br>
L2	(length of the second rod) =	1 m <br>
g	(gravitational acceleration) =	9.81 m/s^2 <br>
<br><br>
Runge-Kutta 4th Order Method is a way to solve differential equations. Because the double pendulum system keeps changing the angular positions and angular velocities must be calculated over small time intervals. For eg. Euler's method uses only the current rate of change to estimate the next state but RK4 uses four intermediate estimates (k1, k2, k3 and k4).

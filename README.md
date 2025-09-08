# Van der Pol Oscillator Phase Portrait (RK4)

This project visualizes the phase portrait of the **Van der Pol oscillator** using the **Runge-Kutta 4th order (RK4)** integration method. It plots trajectories for various initial conditions along with arrows showing the direction of motion for different values of the nonlinearity parameter $\mu$.

![Generated Image](VDP_RK4.png)

# Inspiration

A wonderful explanation of phase plane analysis: [Fabrizio Musacchio Blog](https://www.fabriziomusacchio.com/blog/2024-03-24-van_der_pol_oscillator/)

## Features

* RK4 integration for the nonlinear Van der Pol oscillator equation
* Overlay of multiple trajectories with direction arrows
* Visualization for multiple values of the nonlinearity parameter $\mu$
* Grid and vector normalization for clear trajectory depiction

## Requirements

* Python 3.x
* NumPy
* Matplotlib

Install dependencies with:

```sh
pip install numpy matplotlib
```

## Usage

Run the script to display the phase portraits:

```sh
python vanderpol_phase.py
```

## File Structure

* `vanderpol_phase.py`: Main script for simulation and visualization of Van der Pol oscillator phase portraits

## Output

The script generates a set of subplots showing:

* Trajectories in phase space for several initial conditions
* Arrows along trajectories indicating direction of motion
* Phase portraits for different $\mu$ values

## Customization

You can modify:

* Initial conditions (`initial_conditions`)
* Values of the nonlinearity parameter (`mu_values`)
* Number of arrows along trajectories (`n_arrows`)
* Time step (`h`) and total simulation time (`t_max`)
* Plot limits and styling directly in [`vanderpol_phase.py`](vanderpol_phase.py)

## License

MIT

---

If you want, I can also **add a small example image in the README** using `plt.savefig("VanDerPolPhase.png")` in your script so the README has a preview like your pendulum one.

Do you want me to do that?

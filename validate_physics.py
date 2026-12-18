
from physics import HorizontalMotion


def run_validation(dt, duration=10):
    simulation = HorizontalMotion(
        mass=60.0,
        force=500.0,
        cr=0.04,
        rho=1.225,
        cd=0.8,
        area=0.7
    )

    steps = round(duration / dt)

    # Perhitungan numerik
    for _ in range(steps):
        simulation.update(dt)

    numerical = (
        simulation.position,
        simulation.velocity,
        simulation.acceleration
    )

    # Perhitungan analitik
    analytical = simulation.analytic_state(simulation.time)

    print(f"\n===== DT = {dt:.6f} s =====")
    print(f"Waktu simulasi: {simulation.time:.4f} s")

    labels = ["Posisi (m)", "Kecepatan (m/s)", "Percepatan (m/s²)"]

    for label, num, ana in zip(labels, numerical, analytical):
        error = abs(ana - num)

        relative_error = (
            error / abs(ana) * 100
            if abs(ana) > 1e-12 else 0.0
        )

        print(f"\n{label}")
        print(f"Numerik   : {num:.8f}")
        print(f"Analitik  : {ana:.8f}")
        print(f"Error     : {error:.8f}")
        print(f"Error (%) : {relative_error:.6f}%")


if __name__ == "__main__":
    run_validation(1/60)
    run_validation(1/120)
    run_validation(1/240)

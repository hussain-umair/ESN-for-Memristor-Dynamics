import matplotlib.pyplot as plt

def plot(df):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    axes[0].plot(df['t'], df['V'], color='blue')
    axes[0].set_title("Voltage Waveform V(t)")
    axes[0].set_xlabel("Time [s]")
    axes[0].set_ylabel("Voltage [V]")
    axes[0].grid(True)

    axes[1].plot(df['t'], df['I'], color='red')
    axes[1].set_title("Current Response I(t)")
    axes[1].set_xlabel("Time [s]")
    axes[1].set_ylabel("Current [A]")
    axes[1].grid(True)

    axes[2].plot(df['V'], df['I'], color='purple')
    axes[2].set_title("I-V Hysteresis Loop")
    axes[2].set_xlabel("Voltage [V]")
    axes[2].set_ylabel("Current [A]")
    axes[2].grid(True)

    plt.tight_layout()
    plt.show()
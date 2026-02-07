import matplotlib.pyplot as plt
import numpy as np


def plot_skill_radar(skill_series):
    labels = skill_series.index.tolist()
    values = skill_series.values.tolist()

    # Radar needs circular closure
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False)
    values += values[:1]
    angles = np.append(angles, angles[0])

    fig, ax = plt.subplots(
        figsize=(6, 6),
        subplot_kw=dict(polar=True)
    )

    ax.plot(angles, values, linewidth=2)
    ax.fill(angles, values, alpha=0.25)

    ax.set_thetagrids(
        angles[:-1] * 180 / np.pi,
        labels
    )

    ax.set_title("Skill Profile Radar", pad=20)

    return fig

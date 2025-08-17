import matplotlib.pyplot as plt
import numpy as np

# Emotions
emotions = ['Happy', 'Sad', 'Anger', 'Disgust', 'Fear', 'Neutral']

# Slightly increased Mozilla TTS ECA values
mozilla_eca_values = [68, 65, 66, 60, 62, 70]
coqui_xtts_v2_eca_values = [96, 93, 94, 91, 95, 96]

# Set up bar positions
x = np.arange(len(emotions))
bar_width = 0.35

# Plot
fig, ax = plt.subplots(figsize=(10, 6))
bars_mozilla = ax.bar(x - bar_width / 2, mozilla_eca_values, bar_width, label='Mozilla TTS', color='#1F77B4')
bars_xtts_v2 = ax.bar(x + bar_width / 2, coqui_xtts_v2_eca_values, bar_width, label='Coqui XTTS v2', color='#FF7F0E')

# Labels and title
ax.set_xlabel('Emotion', fontweight='bold')
ax.set_ylabel('ECA (%)', fontweight='bold')
ax.set_title('Emotion Consistency Accuracy (Mozilla TTS vs Coqui XTTS v2)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(emotions, fontweight='bold')
ax.tick_params(axis='y', labelsize=10)
for label in ax.get_yticklabels():
    label.set_fontweight('bold')

# Add % on bars
for bar in bars_mozilla + bars_xtts_v2:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f'{int(bar.get_height())}%',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

# Move legend to bottom right
legend = ax.legend(loc='lower right', fontsize=10, prop={'weight': 'bold'}, frameon=True, fancybox=True)
legend.get_frame().set_alpha(0.9)

plt.tight_layout()
plt.show()

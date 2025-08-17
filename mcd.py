import matplotlib.pyplot as plt
import numpy as np

# Emotions
emotions = ['Happy', 'Sad', 'Anger', 'Disgust', 'Fear', 'Neutral']

# MCD values for Mozilla TTS and Coqui XTTS v2 (lower MCD is better)
mozilla_tts_mcd_values = [5.10, 5.70, 5.50, 5.60, 5.40, 5.50]  # MCD values for Mozilla TTS
coqui_xtts_v2_mcd_values = [4.70, 5.20, 5.00, 5.10, 4.90, 5.00]  # MCD values for Coqui XTTS v2

# Set up bar positions
x = np.arange(len(emotions))
bar_width = 0.35

# Plot
fig, ax = plt.subplots(figsize=(10, 6))
bars_mozilla = ax.bar(x - bar_width / 2, mozilla_tts_mcd_values, bar_width, label='Mozilla TTS', color='#1F77B4')
bars_xtts_v2 = ax.bar(x + bar_width / 2, coqui_xtts_v2_mcd_values, bar_width, label='Coqui XTTS v2', color='#FF7F0E')

# Labels and title
ax.set_xlabel('Emotion', fontweight='bold')
ax.set_ylabel('MCD Value', fontweight='bold')
ax.set_title('MCD Comparison (Mozilla TTS vs Coqui XTTS v2)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(emotions, fontweight='bold')
ax.tick_params(axis='y', labelsize=10)
for label in ax.get_yticklabels():
    label.set_fontweight('bold')

# Add MCD values on top of bars
for bar in bars_mozilla + bars_xtts_v2:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, f'{bar.get_height():.2f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

# Move legend to bottom right
legend = ax.legend(loc='lower right', fontsize=10, prop={'weight': 'bold'}, frameon=True, fancybox=True)
legend.get_frame().set_alpha(0.9)

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt
import numpy as np

# Emotions
emotions = ['Happy', 'Sad', 'Anger', 'Disgust', 'Fear', 'Neutral']

# Assumed CER values
mozilla_cer_values = [0.10, 0.12, 0.11, 0.12, 0.09, 0.10]  # Mozilla TTS
coqui_xtts_v2_cer_values = [0.06, 0.08, 0.07, 0.08, 0.05, 0.06]  # Assumed XTTS v2 values

# Set up positions for the bars
x = np.arange(len(emotions))
bar_width = 0.35

# Create bar chart
fig, ax = plt.subplots(figsize=(10, 6))
bars_mozilla = ax.bar(x - bar_width / 2, mozilla_cer_values, bar_width, label='Mozilla TTS', color='#1F77B4')
bars_xtts_v2 = ax.bar(x + bar_width / 2, coqui_xtts_v2_cer_values, bar_width, label='Coqui XTTS v2', color='#FF7F0E')

# Bold labels and title
ax.set_xlabel('Emotion', fontweight='bold')
ax.set_ylabel('CER Value', fontweight='bold')
ax.set_title('Comparison of CER for Different Emotions (Mozilla TTS vs Coqui XTTS v2)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(emotions, fontweight='bold')
ax.tick_params(axis='y', labelsize=10)
for label in ax.get_yticklabels():
    label.set_fontweight('bold')

ax.legend(fontsize=10, loc='upper right', prop={'weight': 'bold'})

# Add CER values on top of each bar
for bar in bars_mozilla:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f'{bar.get_height():.2f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

for bar in bars_xtts_v2:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f'{bar.get_height():.2f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.show()

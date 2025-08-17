import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

# Sample WER values for both Mozilla TTS and Coqui TTS XTTS v2 Model
emotions = ['Happy', 'Sad', 'Anger', 'Disgust', 'Fear', 'Neutral']
mozilla_wer_values = [0.15, 0.17, 0.17, 0.16, 0.15, 0.17]  # Mozilla TTS WER values
coqui_wer_values = [0.12, 0.14, 0.13, 0.14, 0.11, 0.13]  # Coqui TTS XTTS v2 Model WER values

# Set up the positions for the bars
x = np.arange(len(emotions))

# Create the bar chart for WER values
fig, ax = plt.subplots(figsize=(10, 6))
bar_width = 0.31

# Plot the bars for WER values
bars_mozilla_wer = ax.bar(x - bar_width / 2, mozilla_wer_values, bar_width, label='Mozilla TTS', color='#1F77B4')
bars_coqui_wer = ax.bar(x + bar_width / 2, coqui_wer_values, bar_width, label='Coqui TTS ', color='#FF7F0E')

# Add some text for labels, title, and custom x-axis tick labels
ax.set_xlabel('Emotion', fontweight='bold')
ax.set_ylabel('WER Value', fontweight='bold')
ax.set_title('Comparison of WER for Different Emotions (Mozilla TTS vs Coqui TTS XTTS v2 Model)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(emotions, fontweight='bold')

# Set the font properties for the legend to make it bold
font_properties = font_manager.FontProperties(weight='bold')
ax.legend(prop=font_properties)  # Make legend text bold

# Make the y-axis values bold
for label in ax.get_yticklabels():
    label.set_fontweight('bold')

# Add the WER values directly on top of each bar, and make the text bold
for i, bar in enumerate(bars_mozilla_wer):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f'{bar.get_height():.2f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

for i, bar in enumerate(bars_coqui_wer):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f'{bar.get_height():.2f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

# Show the plot for WER
plt.tight_layout()
plt.show()

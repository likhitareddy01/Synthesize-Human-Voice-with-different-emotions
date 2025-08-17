import matplotlib.pyplot as plt
import numpy as np

# Sample ratings for each emotion for both Mozilla TTS and Coqui XTTS v2
emotions = ['Happy', 'Sad', 'Anger', 'Disgust', 'Fear', 'Neutral']
mozilla_tts_mos = [4.20, 3.40, 3.42, 3.51, 4.40, 4.20]  # Mozilla TTS ratings
coqui_tts_mos    = [4.50, 3.65, 3.98, 3.81, 4.71, 4.51]  # Coqui XTTS v2 ratings

x = np.arange(len(emotions))
bar_width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

bars_m = ax.bar(x - bar_width/2, mozilla_tts_mos, bar_width, label='Mozilla TTS', color='#1F77B4')
bars_c = ax.bar(x + bar_width/2, coqui_tts_mos, bar_width, label='Coqui XTTS v2', color='#FF7F0E')

# Bold labels & title
ax.set_xlabel('Emotion',   fontweight='bold', fontsize=12)
ax.set_ylabel('MOS Score', fontweight='bold', fontsize=12)
ax.set_title('Comparison of MOS Scores per Emotion', fontweight='bold', fontsize=14)

# Bold tick labels
ax.set_xticks(x)
ax.set_xticklabels(emotions, fontweight='bold', fontsize=10)
ax.tick_params(axis='y', labelsize=10)
for lbl in ax.get_yticklabels():
    lbl.set_fontweight('bold')

# Annotate bar values
for bar in bars_m + bars_c:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width()/2, h + 0.05,
        f'{h:.2f}',
        ha='center', va='bottom',
        fontsize=10, fontweight='bold'
    )

# Move legend to bottom right
ax.legend(
    loc='lower right',
    fontsize=10,
    prop={'weight':'bold'},
    frameon=True,
    fancybox=True
)

plt.grid(axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

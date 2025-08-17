import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from math import pi

# Load CSV
df = pd.read_csv('estimated_mos_scores.csv')

# Print and rename columns
print("Column names:", list(df.columns))
df = df[['Emotion', 'Estimated Naturalness', 'Estimated Emotion Expressiveness']]
df.columns = ['Emotion', 'Naturalness', 'Expressiveness']

# 1. Table
print(df)

# 2. Bar Graph
plt.figure(figsize=(10, 6))
df.set_index('Emotion')[['Naturalness', 'Expressiveness']].plot(kind='bar', colormap='Set2')
plt.title('MOS Scores by Emotion')
plt.ylabel('MOS Score')
plt.ylim(0, 5)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(title='Evaluation Metric')
plt.tight_layout()
plt.savefig('mos_bar_graph.png')

# 3. Heatmap
plt.figure(figsize=(8, 4))
heatmap_data = df.set_index('Emotion').T
sns.heatmap(heatmap_data, annot=True, cmap='YlGnBu', cbar_kws={'label': 'MOS Score'}, vmin=0, vmax=5)
plt.title('MOS Heatmap: Naturalness vs Expressiveness')
plt.xlabel('Emotion')
plt.ylabel('Evaluation Metric')
plt.tight_layout()
plt.savefig('mos_heatmap.png')

# 4. Line Plot
plt.figure(figsize=(10, 6))
plt.plot(df['Emotion'], df['Naturalness'], marker='o', label='Naturalness')
plt.plot(df['Emotion'], df['Expressiveness'], marker='o', label='Expressiveness')
plt.title('MOS Line Plot')
plt.ylabel('MOS Score')
plt.ylim(0, 5)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig('mos_line_plot.png')

# 5. Radar Chart
labels = df['Emotion']
num_vars = len(labels)
angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
angles += angles[:1]

natural = df['Naturalness'] / 5
express = df['Expressiveness'] / 5
natural = natural.tolist() + [natural.tolist()[0]]
express = express.tolist() + [express.tolist()[0]]

fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
ax.plot(angles, natural, label='Naturalness', color='blue')
ax.fill(angles, natural, alpha=0.1)
ax.plot(angles, express, label='Expressiveness', color='red')
ax.fill(angles, express, alpha=0.1)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels)
ax.set_yticklabels([])
ax.set_title('MOS Radar Chart')
ax.legend()
plt.tight_layout()
plt.savefig('mos_radar_chart.png')

# 6. Box Plot (simulated)
df_sim = df.copy()
for _ in range(3):
    temp = df.copy()
    temp['Naturalness'] += np.random.normal(0, 0.1, len(temp))
    temp['Expressiveness'] += np.random.normal(0, 0.1, len(temp))
    df_sim = pd.concat([df_sim, temp])

plt.figure(figsize=(10, 6))
sns.boxplot(x='Emotion', y='Naturalness', data=df_sim)
plt.title('Box Plot - Naturalness')
plt.tight_layout()
plt.savefig('boxplot_naturalness.png')

# 7. Violin Plot
plt.figure(figsize=(10, 6))
sns.violinplot(x='Emotion', y='Expressiveness', data=df_sim, inner='quartile')
plt.title('Violin Plot - Expressiveness')
plt.tight_layout()
plt.savefig('violinplot_expressiveness.png')

# 8. Dot Plot
plt.figure(figsize=(10, 6))
for i, row in df.iterrows():
    plt.plot(['Naturalness', 'Expressiveness'], [row['Naturalness'], row['Expressiveness']],
             marker='o', label=row['Emotion'])

plt.title('Grouped Dot Plot by Emotion')
plt.ylabel('MOS Score')
plt.ylim(0, 5)
plt.legend(title='Emotion', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('dot_plot.png')

# 9. Stacked Bar Graph
plt.figure(figsize=(10, 6))
plt.bar(df['Emotion'], df['Naturalness'], label='Naturalness')
plt.bar(df['Emotion'], df['Expressiveness'], bottom=df['Naturalness'], label='Expressiveness')
plt.ylabel('Combined MOS')
plt.title('Stacked Bar Graph - MOS')
plt.legend()
plt.tight_layout()
plt.savefig('stacked_bar_graph.png')

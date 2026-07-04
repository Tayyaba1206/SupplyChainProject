import sys
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

# Load dataset
df = pd.read_csv("../Data/raw_supply_chain.csv")

# Create application
app = QApplication(sys.argv)

# Create main window
window = QWidget()
window.setWindowTitle("Supply Chain Dashboard")
window.resize(600, 500)

# Create layout
layout = QVBoxLayout()

# Title
title = QLabel("Supply Chain Analysis Dashboard")
layout.addWidget(title)

# Dataset summary
summary = QTextEdit()
summary.setReadOnly(True)

text = f"""
Total Records: {len(df)}

Columns:
{list(df.columns)}

Total Quantity: {df['Quantity'].sum()}

Total Cost: {df['Cost'].sum()}

Average Quantity: {df['Quantity'].mean():.2f}

Average Cost: {df['Cost'].mean():.2f}
"""

summary.setText(text)

layout.addWidget(summary)

# Apply layout
window.setLayout(layout)

# Show window
window.show()

# Run application
sys.exit(app.exec())
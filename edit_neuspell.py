import os
import torch

file_path = r"C:\\Users\\Venka\AppData\\Local\\Programs\\Python\\Python310\\lib\site-packages\\neuspell\seq_modeling\subwordbert.py"

with open(file_path, 'r') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    # Remove weights_only=False from os.path.join if present
    if 'os.path.join(' in line and 'weights_only=False' in line:
        line = line.replace(', weights_only=False', '')
        lines[i] = line
    # Fix torch.load line to ensure weights_only=False is only in torch.load
    if 'torch.load(os.path.join(' in line:
        # Remove any trailing commas and whitespace
        line = line.rstrip()
        # Remove any existing weights_only argument in torch.load
        if 'weights_only=False' in line:
            # Remove all instances except the last closing parenthesis
            parts = line.split('weights_only=False')
            # Keep only the part before the first occurrence
            line = parts[0]
            # Add the correct ending
            if not line.endswith(')'):
                line += ')'
        # Add weights_only=False to torch.load if not present
        if 'weights_only=False' not in line:
            if line.endswith(')'):
                line = line[:-1] + ', weights_only=False)\n'
        lines[i] = line

# Incorporating the suggested code change
for i, line in enumerate(lines):
    if 'checkpoint_data = torch.load(os.path.join(' in line:
        lines[i] = 'checkpoint_data = torch.load(os.path.join(checkpoint_path, "model.pth.tar"), map_location=map_location, weights_only=False)\n'

with open(file_path, 'w') as f:
    f.writelines(lines)

print("Fixed neuspell torch.load to add weights_only=False correctly")

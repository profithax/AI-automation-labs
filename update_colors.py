import os
import re

files_to_update = [
    '/home/ng/Our_website (Copy)/index.html',
    '/home/ng/Our_website (Copy)/policy.html'
]

replacements = [
    (r'--primary: #4F46E5', '--primary: #1e293b'),
    (r'--primary-dark: #4338CA', '--primary-dark: #0f172a'),
    (r'--gradient-from: #6366F1', '--gradient-from: #334155'),
    (r'--gradient-to: #8B5CF6', '--gradient-to: #0f172a'),
    (r'#667eea', '#334155'),
    (r'#764ba2', '#0f172a'),
    (r'purple-600', 'slate-800'),
    (r'indigo-600', 'blue-600'),
    (r'purple-500', 'slate-700'),
    (r'indigo-500', 'blue-500'),
    (r'purple-100', 'slate-100'),
    (r'indigo-100', 'blue-100'),
    (r'purple-50', 'slate-50'),
    (r'indigo-50', 'blue-50'),
    (r'rgba\(106, 27, 154', 'rgba(30, 41, 59'),
    (r'rgba\(255, 64, 129', 'rgba(15, 23, 42')
]

for filepath in files_to_update:
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for old, new in replacements:
            content = re.sub(old, new, content)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
    else:
        print(f"File not found: {filepath}")

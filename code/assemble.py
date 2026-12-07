"""Assemble paper/draft.md from the section files.  Run: python -I -X utf8 code/assemble.py"""
import os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'paper')
parts = ['draft_abstract.md', 'draft_background.md', 'draft_methods.md', 'draft_results.md', 'draft_discussion.md',
         'draft_refs.md', 'appendix_a_sources.md', 'appendix_b_rules.md']
txt = '\n\n'.join(open(os.path.join(P, f), encoding='utf8').read().strip() for f in parts) + '\n'
left = re.findall(r'\{\{\w+\}\}', txt)
open(os.path.join(P, 'draft.md'), 'w', encoding='utf8').write(txt)
print('draft.md written,', len(txt.split()), 'words; unfilled placeholders:', left)


with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix 1: Move head/js from gr.Blocks() to demo.launch()
content = content.replace(
    'with gr.Blocks(title="Startup Validator Agent",\n               head=f"<style>{CSS}</style>",\n               js=THEME_JS) as demo:',
    'with gr.Blocks(title="Startup Validator Agent") as demo:'
)

# Fix 2: Move to launch() - update the launch call
content = content.replace(
    'demo.launch(share=True)',
    'demo.launch(share=True, head=f"<style>{CSS}</style>", js=THEME_JS)'
)

# Fix 3: Make header use transparent bg so it inherits properly
old_header_bg = '    background: var(--bg);\n    border-bottom: 1px solid var(--border);\n    margin-bottom: 40px;\n    transition: background 0.35s ease, border-color 0.35s ease;'
new_header_bg = '    background: transparent;\n    border-bottom: 1px solid var(--border);\n    margin-bottom: 40px;\n    transition: background 0.35s ease, border-color 0.35s ease;'
content = content.replace(old_header_bg, new_header_bg)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
import ast
try:
    ast.parse(content)
    print("Syntax OK!")
except SyntaxError as e:
    print(f"Syntax error: {e}")

import re

file_path = r'c:\Users\anush\ismart\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    # SERVICE 4: Automation Equipment (Industrial machinery/gears)
    (r'(<img src=")[^"]+(" alt="Automation Equipment" loading="lazy">)', r'\g<1>https://images.unsplash.com/photo-1580983533418-5a21006e8da4?auto=format&fit=crop&w=800&q=80\g<2>'), 
    
    # PRODUCT 3: Automatic Folding Gate (Heavy iron gate)
    (r'(<img src=")[^"]+(" alt="Automatic Folding Gate" loading="lazy">)', r'\g<1>https://images.unsplash.com/photo-1495904786722-d2b5a19a8535?auto=format&fit=crop&w=800&q=80\g<2>'),

    # PRODUCT 5: Video Door Phone (Smart intercom/panel device)
    (r'(<img src=")[^"]+(" alt="Video Door Phone" loading="lazy">)', r'\g<1>https://images.unsplash.com/photo-1558383409-98dd3c004be9?auto=format&fit=crop&w=800&q=80\g<2>'), 
    
    # PRODUCT 7: Swing Gate Opener (Metal hinge / mechanism)
    (r'(<img src=")[^"]+(" alt="Swing Gate Opener" loading="lazy">)', r'\g<1>https://images.unsplash.com/photo-1564759077036-3def242e69c5?auto=format&fit=crop&w=800&q=80\g<2>'), 

    # PRODUCT 10: Digital Door Lock (Digital keypad lock on a door)
    (r'(<img src=")[^"]+(" alt="Digital Door Lock" loading="lazy">)', r'\g<1>https://images.unsplash.com/photo-1563013544-824ae1b704d3?auto=format&fit=crop&w=800&q=80\g<2>'), 
]

for pattern, repl in replacements:
    html, count = re.subn(pattern, repl, html)
    if count == 0:
        print(f"Warning: No match found for pattern {pattern}")
    else:
        print(f"Replaced {count} occurrences for pattern {pattern}")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(html)
print("Finished setting correct specific images.")

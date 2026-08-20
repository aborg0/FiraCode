import re
import string

def update_glyphs_file(filepath):
    print(f"Processing {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Read ss11.fea
    with open('features/ss11.fea', 'r', encoding='utf-8') as f:
        fea_content = f.read()

    # Extract title and code
    m = re.match(r'###\s*([^\n]+)\n(.*)', fea_content, re.DOTALL)
    if m:
        title = m.group(1).strip()
        code = m.group(2).strip()
    else:
        title = 'Render camelCase as spaced lowercase'
        code = fea_content.strip()

    # Format feature entry for glyphs file
    escaped_code = code.replace('\\', '\\\\').replace('"', '\\"')
    feature_entry = f'''{{
code = "{escaped_code}";
labels = (
{{
language = dflt;
value = "{title}";
}}
);
tag = ss11;
}},
'''

    # If ss11 is already in content, replace it
    if 'tag = ss11;' in content:
        # Pattern matching the ss11 block
        pattern = r'\{\s*code\s*=\s*"[^"]*";\s*labels\s*=\s*\([^)]*\);\s*tag\s*=\s*ss11;\s*\},?\n?'
        content = re.sub(pattern, feature_entry, content)
        print(f"Updated ss11 feature in {filepath}")
    else:
        # Insert ss11 right after ss10
        ss10_marker = 'tag = ss10;\n},\n'
        if ss10_marker in content:
            content = content.replace(ss10_marker, ss10_marker + feature_entry)
            print(f"Added ss11 feature to {filepath}")
        else:
            print(f"Warning: ss10 marker not found in {filepath}")

    # Define glyphs to add
    bases_lower = list(string.ascii_lowercase)
    variants_lower = [
        'a.cv01', 'g.cv02', 'i.cv03', 'i.cv04', 'i.cv05', 'i.cv06',
        'l.cv07', 'l.cv08', 'l.cv09', 'l.cv10', 'r.ss01',
        'i.salt_low', 'j.salt_low', 'l.salt_low'
    ]
    all_left = [(b, f'{b}.camel_left', -250) for b in (bases_lower + variants_lower)]
    all_right = [(b, f'{b}.camel_right', 250) for b in bases_lower]

    glyphs_to_add = all_left + all_right

    glyph_entries = []
    for base_glyph, new_name, shift_x in glyphs_to_add:
        if f'glyphname = {new_name};' in content:
            continue
        entry = f'''{{
glyphname = {new_name};
layers = (
{{
layerId = "4B7A3BAF-EAD8-4024-9BEA-BB1DE86CFCFA";
shapes = (
{{
pos = ({shift_x},0);
ref = {base_glyph};
}}
);
width = 1200;
}},
{{
layerId = "B67F0F2D-EC95-4CB8-966E-23AE86958A69";
shapes = (
{{
pos = ({shift_x},0);
ref = {base_glyph};
}}
);
width = 1200;
}}
);
tags = (
lower
);
}}'''
        glyph_entries.append(entry)

    if glyph_entries:
        marker = '\n);\ninstances = ('
        idx = content.find(marker)
        if idx != -1:
            before = content[:idx]
            after = content[idx:]
            if before.endswith('\n}'):
                before = before + ','
            new_glyphs_block = '\n' + ',\n'.join(glyph_entries)
            content = before + new_glyphs_block + after
            print(f"Added {len(glyph_entries)} new glyphs to {filepath}")
        else:
            print(f"Error: marker '{marker}' not found in {filepath}")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Saved {filepath}")

if __name__ == '__main__':
    update_glyphs_file('FiraCode.glyphs')

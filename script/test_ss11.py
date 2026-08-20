import uharfbuzz as hb

def test_string(font_path, text, features):
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, features)
    
    print(f'Text: "{text}", Features: {features}')
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = font.glyph_to_string(info.codepoint)
        print(f'  {gname:20s} (cluster {info.cluster}) adv={pos.x_advance} offset={pos.x_offset}')
    print()

if __name__ == '__main__':
    font_path = 'distr/ttf/Fira Code/FiraCode-Regular.ttf'
    print("=== BASELINE (ss11 off) ===")
    test_string(font_path, 'camelCase', {'ss11': False})
    
    print("=== SS11 ENABLED ===")
    test_string(font_path, 'camelCase', {'ss11': True})
    test_string(font_path, 'getUserName', {'ss11': True})
    test_string(font_path, 'fooBarBaz', {'ss11': True})
    test_string(font_path, 'isXMLParser', {'ss11': True})
    test_string(font_path, 'snake_case', {'ss11': True})
    test_string(font_path, 'UPPERCASE', {'ss11': True})
    test_string(font_path, 'lowercase', {'ss11': True})

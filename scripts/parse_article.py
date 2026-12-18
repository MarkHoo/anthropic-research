import re, json

def flight_text(html):
    parts = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html, re.S)
    return ''.join(json.loads(p) for p in parts)

def find_json_obj(text, start_key):
    """Find `start_key` occurrence and return the JSON object starting at the first '{' at/after it."""
    i = text.find(start_key)
    if i < 0:
        return None, -1
    j = text.find('{', i)
    if j < 0:
        return None, -1
    depth = 0; in_str = False; esc = False
    k = j
    while k < len(text):
        c = text[k]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': in_str = False
        else:
            if c == '"': in_str = True
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    frag = text[j:k+1]
                    try:
                        return json.loads(frag), k
                    except Exception as e:
                        return None, k
        k += 1
    return None, -1

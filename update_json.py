import csv
import json

with open('data/predictions.json', 'r') as f:
    data = json.load(f)

candidates = {}
with open('data/constituency_candidates_with_image_paths.csv', 'r') as f:
    lines = (line for line in f if line.strip())
    reader = csv.DictReader(lines)
    for row in reader:
        candidates[row['constituency']] = {
            'LDF': {
                'name': row['ldf_candidate'],
                'image': row['image_url_LDF'].replace('src/images/', 'data/') if row.get('image_url_LDF') else ''
            },
            'UDF': {
                'name': row['udf_candidate'],
                'image': row['image_url_UDF'].replace('src/images/', 'data/') if row.get('image_url_UDF') else ''
            },
            'NDA': {
                'name': row['nda_candidate'],
                'image': row['image_url_NDA'].replace('src/images/', 'data/') if row.get('image_url_NDA') else ''
            }
        }

for p in data['predictions']:
    c = p['constituency']
    if c in candidates:
        p['candidates'] = candidates[c]

with open('data/predictions.json', 'w') as f:
    json.dump(data, f, indent=2)

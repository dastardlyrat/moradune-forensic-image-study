import base64, hashlib, json, sys, zlib
from pathlib import Path
doc = json.loads(Path(sys.argv[1]).read_text())
mode, output = sys.argv[2:]
payload = doc[{'jpeg':'original_jpeg', 'rgb':'raster'}[mode]]
data = base64.b64decode(payload['data'], validate=True)
if payload['encoding'] == 'zlib+base64':
    data = zlib.decompress(data)
if len(data) != payload['size_bytes'] or hashlib.sha256(data).hexdigest() != payload['sha256']:
    raise ValueError('Payload integrity check failed')
Path(output).write_bytes(data)

#!/usr/bin/env python3
import base64
import zlib
import json
import sys


def decode_share_code(code: str) -> dict:
    decoded = base64.b64decode(code)
    decompressed = zlib.decompress(decoded, -zlib.MAX_WBITS)
    return json.loads(decompressed)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        code = sys.argv[1]
    else:
        code = input("Enter share code: ").strip()

    data = decode_share_code(code)
    print(json.dumps(data, indent=2))

    # Save to file
    with open("decoded_share_code.json", "w") as f:
        json.dump(data, f, indent=2)
    print("Decoded data saved to decoded_share_code.json")

def encode(text: str) -> str:
    result = ""
    for char in text:
        binary = format(ord(char), '08b')
        result += binary.replace('0', 'N').replace('1', 'Y')
    return result


def decode(yabc: str) -> str:
    if len(yabc) % 8 != 0:
        raise ValueError("Invalid YABC string: length must be a multiple of 8")

    result = ""
    for i in range(0, len(yabc), 8):
        chunk = yabc[i:i+8]
        binary = chunk.replace('N', '0').replace('Y', '1')
        result += chr(int(binary, 2))
    return result


def main():
    import argparse

    parser = argparse.ArgumentParser(
        prog="yabc",
        description="Yet Another Binary Code — because binary was apparently too easy."
    )
    subparsers = parser.add_subparsers(dest="command")

    encode_parser = subparsers.add_parser("encode", help="Encode text to YABC")
    encode_parser.add_argument("text", help="Text to encode")

    decode_parser = subparsers.add_parser("decode", help="Decode YABC back to text")
    decode_parser.add_argument("yabc", help="YABC string to decode")

    args = parser.parse_args()

    if args.command == "encode":
        print(encode(args.text))
    elif args.command == "decode":
        try:
            print(decode(args.yabc))
        except ValueError as e:
            print(f"Error: {e}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

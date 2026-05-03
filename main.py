from re import escape, sub, compile
from phonemizer import phonemize
from string import punctuation
from argparse import ArgumentParser

table = {
    "oʊ": "OW ",
    "iː": "IY ",
    "tʃ": "T CH ",
    "ɑː": "AO ",
    "uː": "UW ",
    "ɔː": "AH ",
    "ɜː": "ER ",
    "oː": "OW ",
    "aɪ": "AY ",
    "n̩": "N ",
    "ɔɪ": "OY ",
    "ɔ": "AO ",
    "ʊ": "UW ",
    "ɫ": "EH L ",
    "ɪ": "IY ",
    "ɛ": "EH ",
    "ə": "EH ",
    "e": "EH ",
    "ᵻ": "EH ",
    "a": "AE ",
    "æ": "AE ",
    "ɐ": "AH ",
    "ʌ": "AH ",
    "u": "UW ",
    "w": "W ",
    "ʍ": "WH ",
    "i": "IY ",
    "ɚ": "ER ",
    "ɹ": "R ",
    "l": "L ",
    "m": "M ",
    "n": "N ",
    "ŋ": "NG ",
    "f": "F ",
    "θ": "TH ",
    "s": "S ",
    "ʃ": "SH ",
    "v": "V ",
    "ð": "DH ",
    "z": "Z ",
    "h": "HH ",
    "p": "P ",
    "b": "B ",
    "t": "T ",
    "ʔ": "T EH ",
    "ɾ": "D ",
    "j": "Y ",
    "d": "D ",
    "k": "K ",
    "ɡ": "G ",
    "ʒ": "JH ",
}


def handle(text, debug=False):
    phenomes = str(phonemize(text))
    punct = compile("[" + escape(punctuation) + "]")
    phenomes = punct.sub(" ", phenomes)
    print(phenomes)
    pattern = compile("|".join(escape(key) for key in table.keys()))
    translated = pattern.sub(lambda m: table[m.group(0)], phenomes)
    print(translated)
    if debug:
        print()
        missed = sub(r"[A-Z\s]", "", translated)
        print(f"[DEBUG] missed characters: {missed}")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("input", nargs="?")
    args = parser.parse_args()
    while not args.input:
        try:
            handle(input("> "), debug=args.verbose)
        except KeyboardInterrupt:
            exit(0)
    else:
        handle(args.input, debug=args.verbose)

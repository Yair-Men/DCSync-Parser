#!/usr/bin/env python

import argparse
from argparse import RawTextHelpFormatter
import pathlib

from Parsers import DSInternals

def main():
    
    description = """
    Parsing DCSync from various tools to a HASHCAT format
    Output to a directory containing: NTLM, LM
    """

    parser = argparse.ArgumentParser(
        formatter_class = RawTextHelpFormatter, 
        description = description
    )

    parser.add_argument("-if", "--input-file", type=argparse.FileType(mode="r", encoding="utf-16-le"), required=True, help="Input file to parse")
    parser.add_argument("-of", "--output-file", type=str, required=True, help="Output file")
    parser.add_argument("-ih", "--include-history", action="store_true", default=True, help="Include history of LM and NTLM (Default: True)")

    # Choose one from list of options
    parser.add_argument("-p", "--parser", type=str, choices=["DSinternals", "MIMIKATZ", "impacket"], required=True, help="The original DCSync format")
    
    
    #TODO: Add support for removing objects where the NTLM and LM hashes are blank (Also in history)
    # parser.add_argument("-rb", "--remove-blanks", type=str, required=True, help="Do not add objects where the NTLM and LM hashes are blank (Also in history)")

    #TODO: Add support for removing machine accounts (Maybe test for Pre-2k and add only those)
    # parser.add_argument("-rm", "--remove-machine", type=str, required=True, help="Do not add machine accounts (Don't waste your time)")


    args = parser.parse_args()

    raw_string_data = args.input_file.read()
    args.input_file.close()

    results = DSInternals.Parse(input_file_raw_string=raw_string_data, include_history=args.include_history)

    if(pathlib.Path(args.output_file).is_file()):
        while True:
            answer = input("[!] File already exists. overwrite? [Y/N]").upper()
            if answer == "Y":
                break
            elif answer == "N":
                exit()


    with open(args.output_file, "w") as output_file:
        output_file.write(results)

if __name__ == '__main__':
    main()
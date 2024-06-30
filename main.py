#!/usr/bin/env python

import argparse
from argparse import RawTextHelpFormatter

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
    parser.add_argument("-od", "--output-directory", type=str, required=True, help="Output directory for parsed files (Will create if not exists)")

    # Choose one from list of options
    parser.add_argument("-p", "--parser", type=str, choices=["DSinternals", "MIMIKATZ", "impacket"], required=True, help="The original DCSync format")
    
    
    #TODO: Add support for removing objects where the NTLM and LM hashes are blank (Also in history)
    # parser.add_argument("-rb", "--remove-blanks", type=str, choices=["DSinternals", "MIMIKATZ", "impacket"], required=True, help="Do not add objects where the NTLM and LM hashes are blank (Also in history)")

    #TODO: Add support for removing machine accounts (Maybe test for Pre-2k and add only those)
    # parser.add_argument("-rm", "--remove-machine", type=str, choices=["DSinternals", "MIMIKATZ", "impacket"], required=True, help="Do not add machine accounts (Don't waste your time)")



    # args holds a dict of all arguments given
    args = parser.parse_args()

    # If you wish to print the args
    # print(vars(args))

    print(f"Chosen parser: {args.parser}")

    DSInternals.Parse(input_file=args.input_file, output_dir=args.output_directory)

if __name__ == '__main__':
    main()
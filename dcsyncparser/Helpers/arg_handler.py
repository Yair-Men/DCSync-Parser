#!/usr/bin/env python

import argparse
from argparse import RawTextHelpFormatter
import pathlib


print("Running arg_handler.py")


def __create_args()->argparse.ArgumentParser:
    """
    Create the arg parser and return an ArgumentParser instance to be parsed.
    """
    
    description = """
    Parsing DCSync from various tools to a HASHCAT format
    Output to file in pwdump format (DOMAIN/USER:RID:LM:NTLM)
    """

    parser = argparse.ArgumentParser(
        formatter_class = RawTextHelpFormatter, 
        description = description
    )

    parser.add_argument("-if", "--input_file", type=str, required=True, help="Input file to parse")
    parser.add_argument("-of", "--output_file", type=str, required=True, help="Output file")
    parser.add_argument("-nh", "--no_history", type=bool, nargs='?', const=True, default=False, help="Don't include NT/LM history (Default: False)")

    # Choose one from list of options
    parser.add_argument("-p", "--parser", type=str, choices=["d", "m", "mc", "i"], required=True, help="Input file format (d - DSInternals, m - mimikatz, mc - mimikatz CSV, i - impacket)")

    
    #TODO: Add support for removing objects where the NTLM and LM hashes are blank (Also in history)
    #parser.add_argument("-rb", "--remove-blanks", type=bool, nargs='?', const=True, default=False, help="Don't include objects where both  NTLM and LM hashes are blank (Default: False)")

    return parser

# args = None so we can pass arg object from __init__.py when consumed as package in a different script 
def main(is_cli:bool = False, args:argparse.Namespace = None):

    
    args = __create_args().parse_args() if args is None else args

    # Just a workaround so we can consume this as a moudle, a cli script and import in a another script
    if is_cli:
        from Parsers import DSInternals, mimikatz, mimikatz_csv
    else:
        from dcsyncparser.Parsers import DSInternals, mimikatz, mimikatz_csv

    
    # Negate the condition so it will be easier to work with
    include_history = not args.no_history

    raw_string_data = None

    # Try few encodings for the input file, if all failed return with the error as string
    for encoding in ["utf-8", "utf-16-le", "ansi", "latin-1"]:
        try:
            raw_string_data = open(args.input_file, "r", encoding=encoding).read()
            break
        except UnicodeDecodeError:
            pass
    
    if raw_string_data is None:
        return "Failed to find correct encode for file"

    if args.parser == "d":
        results = DSInternals.Parse(input_file_raw_string=raw_string_data, include_history=include_history)
    elif args.parser == "m":
        results = mimikatz.Parse(input_file_raw_string=raw_string_data, include_history=include_history)
    elif args.parser == "mc":
        results = mimikatz_csv.Parse(input_file_raw_string=raw_string_data, include_history=include_history)
    elif args.parser == "i":
        exit("Not implemented yet")


    #TODO: Maybe change this to a random file so Maor can consume this non-interactive
    # Finally, write the results to a file.
    # Check if the file exists, if it does - ask the user if he wants to overwrite its content.
    if(pathlib.Path(args.output_file).is_file()):
        while True:
            answer = input("[!] File already exists. overwrite? [Y/N]").upper()
            if answer == "Y":
                break
            elif answer == "N":
                exit()


    with open(args.output_file, "w") as output_file:
        output_file.write(results)
    
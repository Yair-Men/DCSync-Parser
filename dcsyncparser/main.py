#!/usr/bin/env python

import argparse
from argparse import RawTextHelpFormatter
from pathlib import Path
import re


from parser.parser import Parser, ParserFactory
from Helpers.ntds_utils import get_boot_key


def validate_args() -> argparse.Namespace:
  description = """
  Parsing DCSync from various tools to a HASHCAT format
  Output to file in pwdump format (DOMAIN/USER:RID:LM:NTLM)
  """

  parser = argparse.ArgumentParser(
      formatter_class=RawTextHelpFormatter,
      description=description
  )

  parser.add_argument("-if", "--input_file", type=str,
                      required=True, help="Input file to parse")
  parser.add_argument("-of", "--output_file", type=str,
                      required=True, help="Output file")
  parser.add_argument("-wh", "--with_history", action="store_true",
                      help="Include NT/LM history")
  parser.add_argument("-p", "--parser", type=str, choices=["d", "m", "mc", "i", "nx", "ntds"], required=True,
                      help="Input file format (d - DSInternals, m - mimikatz, mc - mimikatz CSV, i - impacket, nx - NetExec, ntds - raw NTDS.dit)")
  parser.add_argument("-k", "--key", type=str,
                      help="Either path to SYSTEM hive file or the bootkey (i.e. 0xefce5b0a6d1bf93e7c80292e7b959e60)")

  args = parser.parse_args()

  # If NTDS, we need either the booykey or the path to the SYSTEM hive file to extract the bootkey from
  if args.parser.lower() == "ntds":
    if args.key is None:
      raise Exception(
          "ntds options must have either bootkey or path to SYSTEM hive file")

    # if the args.k is path to SYSTEM hive, check if file exists and extract bootkey
    # else check that the supplied bootkey matches the regex
    if (dec_key := Path(args.key).is_file()):
      dec_key = get_boot_key(dec_key)
    else:
      dec_key = re.match(r"(0x)[a-f0-9]{32}", args.key, re.IGNORECASE)
      dec_key = dec_key.group(0) if dec_key else None

    if dec_key is None:
      raise Exception("Failed to retrieve bootkey")

    args.key = dec_key

  return args


def main():

  args: argparse.Namespace = validate_args()

  raw_string_data = None

  # TODO: If NTDS, we shoud open(NTDS, "rb") ?!
  # Try few encodings for the input file, if all failed return with the error as string
  for encoding in ["utf-8", "ansi", "latin-1", "utf-16-le"]:
    try:
      raw_string_data = open(args.input_file, "r", encoding=encoding).read()
      break
    except UnicodeDecodeError:
      pass

  if raw_string_data is None:
    raise Exception("Failed to find correct encode for file")

  parser: Parser = ParserFactory.get_parser(args.parser)

  if parser is None:
    raise Exception("Parser type not supported")

  results = parser.parse(
      input_file_raw_string=raw_string_data, include_history=args.with_history)

  # TODO: Create an abstract class for all parsers to implement, and convert to Factory pattern
  # if args.parser == "d":
  #   results = DSInternals.Parse(
  #       input_file_raw_string=raw_string_data, include_history=args.with_history)
  # elif args.parser == "m":
  #   results = mimikatz.Parse(
  #       input_file_raw_string=raw_string_data, include_history=args.with_history)
  # elif args.parser == "mc":
  #   results = mimikatz_csv.Parse(
  #       input_file_raw_string=raw_string_data, include_history=args.with_history)
  # elif args.parser == "i":
  #   # results = impacket.Parse(
  #   #     input_file_raw_string=raw_string_data, include_history=args.with_history)
  #   from parsers.impacket import Impacket
  #   results = Impacket().parse(
  #       input_file_raw_string=raw_string_data, include_history=args.with_history)
  # elif args.parser == "nx":
  #   results = netexec.Parse(
  #       input_file_raw_string=raw_string_data, include_history=args.with_history)
  # TODO: Add NTDS raw parser

  if results is None:
    raise Exception("No regex matches found")

  # TODO: move this check to the start of the function
  # Check if the file exists, if it does - ask the user if he wants to overwrite its content (Only when running from CLI).
  if (Path(args.output_file).is_file()):
    while True:
      answer = input("[!] File already exists. overwrite? [Y/N]").upper()
      if answer == "Y":
        break
      elif answer == "N":
        exit()

  with open(args.output_file, "w") as output_file:
    output_file.write(results)

  return {"error": False, "message": None}


if __name__ == '__main__':
  res = main()
  print(res)

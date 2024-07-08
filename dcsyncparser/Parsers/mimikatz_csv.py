#!/usr/bin/env python

import re

BLANK_LM = "aad3b435b51404eeaad3b435b51404ee"
BLANK_NTLM = "31d6cfe0d16ae931b73c59d7e0c089c0"


def Parse(input_file_raw_string:str, include_history:bool, output_model:str = "hashcat") -> str:
    """
    :param input_file_raw_string: the input file to parse as a raw string
    :param include_history: if True, include the NT and LM history
    :param output_model: either hashcat or John (Not supported yet)
    :return: string ready to be written to file in hashcat format
    """

    output_file = ""

    # Try to get the domain name from the first lines of the file, if error use a PLACEHOLDER
    domain_name_groups = re.search(r"\[DC\] Exporting domain\s*\'(?P<domain>.*?)\'\n", input_file_raw_string)

    # Exception if regex is None (AttributeError), or if regex found but the 'domain' group is not (IndexError)
    try:
        domain_name = domain_name_groups.group("domain")
    except (AttributeError, IndexError):
        domain_name = "DOMAIN_NAME_PLACEHOLDER"

    # Example output with /csv:
    # '96880	CSCMVWIN7A$	453558fa0c5c901c4794147b25d250b3	4098'
    #  RID, Object Name, NTHASH, Primary Group
    all_objects:list[str] = re.findall(r"(^[0-9]+)\s+(.*?)\s([0-9a-fA-F]{32})\s*([\d]{2,})\n", input_file_raw_string, re.MULTILINE)

    for obj in all_objects:
        (rid, san, nt, *rest) = obj
        output_format = f"{domain_name}/{san}:{rid}:{BLANK_LM}:{nt}:::"

        output_file += f"{output_format}\n"

    return output_file


if __name__ == '__main__':
    exit("Do not be smartass, use main.py")
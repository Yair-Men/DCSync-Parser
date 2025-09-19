import re

from parser.parser import Parser

BLANK_LM = "aad3b435b51404eeaad3b435b51404ee"
BLANK_NTLM = "31d6cfe0d16ae931b73c59d7e0c089c0"


class Mimikatz(Parser):

  def parse(self, input_file_raw_string, include_history=True) -> str:

    output_file = ""

    # Try to get the domain name from the first lines of the file, if error use a PLACEHOLDER
    domain_name_groups = re.search(
        r"\[DC\] Exporting domain\s*\'(?P<domain>.*?)\'\n", input_file_raw_string)

    # Exception if regex is None (AttributeError), or if regex found but the 'domain' group is not (IndexError)
    try:
      domain_name = domain_name_groups.group("domain")
    except (AttributeError, IndexError):
      domain_name = "DOMAIN_NAME_PLACEHOLDER"

    all_objects: list[str] = re.findall(
        r"\*\*\sSAM\sACCOUNT\s\*\*(.*?)\n{2,}Object RDN+?", input_file_raw_string, re.DOTALL)

    for obj in all_objects:

      if (ntlm := get_ntlm(obj)) is None:
        continue

      if rid := get_rid(obj) is None:
        rid = "XXXX"

      if (username := get_subject_alternative_name(obj)) is None:
        continue

      output_file += f"{domain_name}/{username}:{rid}:{BLANK_LM}:{ntlm}:::\n"

    return output_file

  def get_rid(obj) -> str | None:
    """
    In mimikatz full output, there are also groups.
    Identify groups by the relatively short SID (Groups have only 3 '-' after the first 'S').

    :return: The RID of the object or None if the object is a group (And not user/computer)
    """

    rid_match = re.search(
        r"Object Relative ID\s+:\s*(?P<RID>[\d]{1,}?)\n", obj)

    try:
      rid = rid_match.group("RID")
    except (AttributeError, IndexError):
      rid = None

    return rid

  def get_subject_alternative_name(obj) -> str | None:

    user_match = re.search(r"SAM Username\s+:\s*(?P<USERNAME>.*?)\n", obj)

    try:
      username = user_match.group("USERNAME")
    except (AttributeError, IndexError):
      username = None

    return username


def get_ntlm(obj) -> str | None:
  """
  In mimikatz full output, there are also groups.
  If there are no credentials we ignore (May be a group or disabled user or...)

  :return: The NTHASH of a user or None if no HASH (hence this is not a user/computer)
  """
  ntlm_match = re.search(
      r"Credentials:\n\s+Hash NTLM:\s+(?P<NTLM>[0-9A-Fa-f]{32}?)", obj)

  try:
    ntlm = ntlm_match.group("NTLM")
  except (AttributeError, IndexError):
    ntlm = None

  return ntlm


if __name__ == '__main__':
  exit("Do not be smartass, use main.py")

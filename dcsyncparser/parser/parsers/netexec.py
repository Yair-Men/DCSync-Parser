import re

from parser.parser import Parser


class Netexec(Parser):

  def parse(self, input_file_raw_string, include_history=True) -> str:

    output_file = ""

    # First capture group is non-capture group that catches all the garbage before the data we want
    #  Example row: 2024-07-03 07:48:00,903 - INFO - SMB         10.0.0.100      445    DC01             krbtgt:502:aad3b435b51404eeaad3b435b51404ee:54d448f7f155dcbb075212654c46ba82:::

    # TODO: This works just fine but what if the user contains spanish letters. We need .* for user name (As in the commented line below)
    all_objects: list[str] = re.findall(
        r"(?:^.*\s+445\s+.*?)\s+([\w\'\-\$\\\.\s]*):(\d*):([\da-f]{32}):([\da-f]{32}):::[\n]?", input_file_raw_string, re.MULTILINE | re.IGNORECASE)
    # all_objects:list[str] = re.findall(r"(?:^.*\s+445\s+.*?)\s+(.*):(\d*):([\da-f]{32}):([\da-f]{32}):::[\n]?", input_file_raw_string, re.MULTILINE|re.IGNORECASE)

    for obj in all_objects:
      (name, rid, lm, nt, *rest) = obj
      output_format = f"{name}:{rid}:{lm}:{nt}:::"

      output_file += f"{output_format}\n"

    return output_file

import re

from ..parser import Parser


class Impacket(Parser):

  def parse(self, input_file_raw_string, include_history=True) -> str:
    """
    :param input_file_raw_string: the input file to parse as a raw string
    :param include_history: if True, include the NT and LM history
    :return: string ready to be written to file in hashcat format
    """

    parsed_data = ""

    all_objects: list[str] = re.findall(
        r"(^.*?):(\d*):([\da-f]{32}):([\da-f]{32}):::[\n]?",
        input_file_raw_string, re.MULTILINE | re.IGNORECASE)

    for obj in all_objects:
      line = self.__format_line(obj)
      parsed_data += line

    return parsed_data

  def __format_line(self, obj) -> str:
    (name, rid, lm, nt, *rest) = obj
    return f"{name}:{rid}:{lm}:{nt}:::\n"

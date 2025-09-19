from abc import ABC, abstractmethod
from enum import Enum


class Parser(ABC):
  """An Interface for all parsers to implement"""

  def __init__(self):
    pass

  @abstractmethod
  def parse(self, input_file_raw_string: str, include_history: bool = True) -> str:
    pass


class ParserFactory:
  """
  Factory class to get the correct parser based on the input type
  """

  @staticmethod
  def get_parser(parser_type: str) -> Parser | None:
    """
    :Args:
      parser_type (str): The type of parser to use (Available types are listed in ParserType enum)
    :Returns:
      Parser: The parser or None if the parser type is not supported
    """
    from .parsers import DSInternals, mimikatz, mimikatz_csv, netexec, impacket

    class ParserType(Enum):
      D = DSInternals.DSInternals
      M = mimikatz.Mimikatz
      MC = mimikatz_csv.Mimikatz_CSV
      I = impacket.Impacket
      NX = netexec.Netexec

    parser = None

    try:
      parser = ParserType[parser_type.upper()].value
      parser = parser()
    except KeyError:
      pass

    return parser

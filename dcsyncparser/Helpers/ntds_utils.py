from binascii import unhexlify
from regipy.registry import RegistryHive
from regipy.hive_types import SYSTEM_HIVE_TYPE
from six import b


# TODO: This function never called nor return something
def get_boot_key(system_hive_path) -> str | None:

  results: bytes = b""

  reg: RegistryHive = RegistryHive(system_hive_path, SYSTEM_HIVE_TYPE)

  key = reg.get_key("\\Select")
  control_set = key.get_value("Current")

  control_set = "ControlSet%03d" % control_set
  for key in ['JD', 'Skew1', 'GBG', 'Data']:

    # ans = reg.getClass('\\%s\\Control\\Lsa\\%s' % (control_set, key))
    sub_key = reg.get_key(f"\\{control_set}\\Control\\Lsa\\{key}")
    ans = sub_key.get_values()[0].value

    digit = ans[:16].decode('utf-16le')
    resuls += b(digit)

  # TODO: is transforms needed?
  transforms = [8, 5, 4, 2, 11, 9, 13, 3, 0, 6, 1, 12, 14, 10, 15, 7]

  tmpKey = unhexlify(resuls)

#!/usr/bin/env python

import re


class DomainObject():
    LM:str
    NTLM:str
    LM_history:list[str]
    NTLM_history:list[str]

    def __init__(self, domain, sam_account_name):
        self.domain = domain
        self.sam_account_name = sam_account_name
    
    def __str__(self) -> str:
        crack_string:str = ""

        if self.LM.strip() != "":
            crack_string += f"{self.domain}\\{self.sam_account_name}:{self.LM}"
        
        if self.NTLM.strip() != "":
            crack_string += f"{self.domain}\\{self.sam_account_name}:{self.NTLM}"

        for idx, val in enumerate(self.LM_history):
            crack_string += f"{self.domain}\\{self.sam_account_name}_LMHistory{idx}:{val}"
            
        for idx, val in enumerate(self.NTLM_history):
            crack_string += f"{self.domain}\\{self.sam_account_name}_NTLMHistory{idx}:{val}"


def Parse(input_file:str, output_dir:str) -> bool:
    
    raw_string_data = input_file.read()
    input_file.close()

    # Each user starts with 'DistinguishedName' and (at least)2 newlines delimtes between each user  
    all_users:list[str] = re.findall(r"(DistinguishedName:.*?)\n{2,}", raw_string_data, re.DOTALL)

    san = _Get_sAMAccountName_and_Domain(all_users[0])
    san = _Get_sAMAccountName_and_Domain(all_users[1])

    lm, nt = _Get_NT_and_LM(all_users[1])
    whatami = _Get_NT_and_LM(all_users[1])
    
    return True

# Get the SamAccountName and the domain FQDN
def _Get_sAMAccountName_and_Domain(user_string:str) -> str|None:
    
    dn = re.search(r"DistinguishedName:.*\n", user_string)
    if dn is None:
        return None
    
    domain = re.findall(r"DC=.*", dn[0])
    if domain is None:
        return None
    
    domain = domain[0].replace("DC=", "").replace(",", ".")
    
    san = re.search(r"SamAccountName:\s*(.*?)\n", user_string)
    # Last index is only the name (our capture group), if nothing captured we are None
    san = san[san.lastindex] if san else None

# Get the NTLM and LM hash, or die trying (Nahh just fill with Null)
def _Get_NT_and_LM(user_string) -> list[str|None, str|None]:
    lm = re.search(r"LMHash:\s*([0-9a-f]{32})\n", user_string)
    nt = re.search(r"NTHash:\s*([0-9a-f]{32})\n", user_string)

    # Last index is only the hash itself (our capture group), if nothing captured we are None
    lm = lm[lm.lastindex] if lm else None
    nt = nt[nt.lastindex] if nt else None

    return lm, nt

if __name__ == '__main__':
    exit("Do not be smartass, use main.py")
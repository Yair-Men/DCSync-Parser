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

    # Each user starts with 'DistinguishedName' and (at least) 2 LF delimtes between each user  
    all_objects:list[str] = re.findall(r"(DistinguishedName:.*?)\n{2,}", input_file_raw_string, re.DOTALL)

    for obj in all_objects:
        rid = __Get_user_rid(obj)
        san, domain = __Get_sAMAccountName_and_Domain(obj)
        lm, nt = __Get_NT_and_LM(obj)
        
        output_format = f"{domain}/{san}:{rid}:{lm}:{nt}:::"
        output_file += f"{output_format}\n"
        
        if include_history:
            lm_history_lst, nt_history_lst = _Get_LM_and_NT_History(obj)
            
            # Running on range of either LM or NTLM becuase the history of both should be the same
            max_hashes_len = len(lm_history_lst) if (len(lm_history_lst) > len(nt_history_lst)) else len(nt_history_lst)

            for i in range(max_hashes_len):
                try:
                    nt = nt_history_lst[i] if nt_history_lst[i] else BLANK_NTLM
                except IndexError:
                    nt = BLANK_NTLM
                
                try:
                    lm = lm_history_lst[i] if lm_history_lst[i] else BLANK_LM
                except IndexError:
                    lm = BLANK_LM

                output_format = f"{domain}/{san}_history{i}:{rid}:{lm}:{nt}:::"
                output_file += f"{output_format}\n"

    return output_file

# Get the SamAccountName and the domain FQDN
#TODO: Getting the domain from the DN is not accurate (The DN could be this domain but the user can be from a different domain)
def __Get_sAMAccountName_and_Domain(user_string:str) -> list[str|None, str|None]:
    
    dn = re.search(r"DistinguishedName:.*\n", user_string)
    if dn is None:
        return None
    
    domain = re.findall(r"DC=.*", dn[0])
    if domain is not None:
        domain = domain[0].replace("DC=", "").replace(",", ".")
    else:
        domain = "UNKNOWN"
    
    
    san = re.search(r"SamAccountName:\s*(.*?)\n", user_string)
    # Last index is only the name (our capture group), if nothing captured we are None
    san = san[san.lastindex] if san else None
    
    return san, domain

def __Get_user_rid(user_string:str) -> str:
    sid = re.search(r"Sid:\s*S([0-9\-]*)\n", user_string)
    
    sid = sid[sid.lastindex].split("-")[-1] if sid else None
    rid = sid if sid else "UNKNOWN"

    return rid


# Get the NTLM and LM hash, or die trying (Nahh just fill with Null)
def __Get_NT_and_LM(user_string) -> list[str|None, str|None]:
    """
    Extract the NT and LM hash of an object (user/computer)
    replace with blank NT/LM if the object has no hash
    """

    lm = re.search(r"LMHash:\s*([0-9a-f]{32})\n", user_string)
    nt = re.search(r"NTHash:\s*([0-9a-f]{32})\n", user_string)

    # Last index is only the hash itself (our capture group), if nothing captured we are None
    lm = lm[lm.lastindex] if lm else BLANK_LM
    nt = nt[nt.lastindex] if nt else BLANK_NTLM

    return lm, nt


def _Get_LM_and_NT_History(user_string)->list[ list[str]|None, list[str]|None ]:
    """
    Extract NT/LM history of an object(user/computer).
    
    :return: A list of lists (First list is LM, second list is NT)
    """
    
    nt_history = re.findall(r"(NTHashHistory:.*)(LMHashHistory:?)", user_string, re.DOTALL)
    lm_history = re.findall(r"(LMHashHistory:.*)(SupplementalCredentials:?)", user_string, re.DOTALL)
    
    if nt_history:
        nt_history_lst = re.findall(r"[0-9a-f]{32}", nt_history[0][0])
    
    if lm_history:
        lm_history_lst = re.findall(r"[0-9a-f]{32}", lm_history[0][0])

    return lm_history_lst, nt_history_lst 

if __name__ == '__main__':
    exit("Do not be smartass, use main.py")
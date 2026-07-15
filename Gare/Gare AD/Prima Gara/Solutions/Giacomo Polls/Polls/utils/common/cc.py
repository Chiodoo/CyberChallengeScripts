def decode_flag(flag: str) -> tuple[str,int,int,int]:
    """
        returns the tuple (flag: str, round_number: int, team_number: int, service_number: int)
    """
    round_number = int(flag[0:2], 36)
    team_number = int(flag[2:4], 36)
    service_number = int(flag[4:6], 36)
    return flag, round_number, team_number, service_number

def extract_flags(text: str, pattern = r"[A-Z0-9]{31}=") -> list[str]:
    # pattern = r"^[A-Z0-9]{31}=$"
    flags = re.findall(pattern, text)
    return list(set(flags)) # removes duplicates
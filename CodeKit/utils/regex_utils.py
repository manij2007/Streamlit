import re

def test_regex(
    pattern : str ,
    text : str ,
    ignore_case : bool = False
) -> list[dict]:
    if not isinstance(pattern , str):
        raise ValueError("Regex pattern must be a string.")
    if not isinstance(text , str):
        raise ValueError("Input text must be a string.")
    if not isinstance(ignore_case , bool):
        raise ValueError("ignore_case must be a boolean.")
    flags = re.IGNORECASE if ignore_case else 0
    matches = re.finditer(pattern , text , flags)
    results = []
    for match in matches:
        results.append({
            "match" : match.group() ,
            "start" : match.start() ,
            "end" : match.end() ,
            "groups" : match.groups()})
    return results
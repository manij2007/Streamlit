import re

def analyze_text(text : str) -> dict:
    if not isinstance(text , str):
        raise ValueError("Input must be a string.")
    words = text.split()
    characters = len(text)
    characters_without_spaces = len("".join(text.split()))
    lines = len(text.splitlines())
    sentences = len(re.findall(r'[.!?]+(?=\s|$)', text))
    average_word_length = (
        sum(len(word) for word in words) / len(words)
        if words else 0)
    longest_word = max(words , key = len) if words else ""
    shortest_word = min(words , key = len) if words else ""
    return {
        "words" : len(words) ,
        "characters" : characters ,
        "characters_without_spaces" : characters_without_spaces ,
        "lines" : lines ,
        "sentences" : sentences ,
        "average_word_length" : round(average_word_length, 2) ,
        "longest_word" : longest_word ,
        "shortest_word" : shortest_word}
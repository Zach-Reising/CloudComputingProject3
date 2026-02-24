from collections import Counter
import re
import socket
import os

def expand_contractions(text: str) -> str:
    c_map = {"don't": "do not", "can't": "cannot", "i'll": "i will", "it's": "it is", "wouldn't": "would not", "that's": "that is", "you'll": "you will", "you've": "you have", "couldn't": "could not", "i'm": "i am", "won't": "will not", "you're": "you are"}
    for contraction, expansion in c_map.items():
        text = text.replace(contraction, expansion)
    return text

def counter(path: str, handle_contractions: bool = False) -> tuple[int, int, list]:
    word_counts = Counter()
    total_words = 0
    total_contract_words = 0
    with open(path, 'r') as file:
        content = file.read().lower()
        total_words += len(content.split())

        content = content.replace('—', ' ').replace('-', ' ')

        expanded_content = expand_contractions(content)

        clean_content = re.sub(r'[^\w\s]', '', content)
        clean_expanded_content = re.sub(r'[^\w\s]', '', expanded_content)
        
        words = clean_content.split()
        words_expanded = clean_expanded_content.split()

        total_contract_words += len(words_expanded)

        if handle_contractions:
            word_counts.update(words_expanded)
        else:
            word_counts.update(words)

        file.close()


    return total_words, total_contract_words, word_counts.most_common(3)

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        ip = s.getsockname()[0]
    finally:
        s.close()

    return ip

def main():
    if_words, if_contract_words, if_common = counter("/home/data/IF.txt")
    always_words, always_contract_words, always_common = counter("/home/data/AlwaysRememberUsThisWay.txt", True)
    ip = get_ip()
    grand_total = if_words + always_words

    output_path = "/home/data/output/result.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(f"Total Words in IF.txt: {if_words}\n")
        f.write(f"Total Words in IF.txt with contraction splits {if_contract_words}\n")
        f.write(f"Total Words in AlwaysRememberUsThisWay.txt: {always_words}\n")
        f.write(f"Total Words in AlwaysRememberUsThisWay.txt with contraction splits {always_contract_words}\n")
        f.write(f"Grand Total of Words: {grand_total}\n")
        f.write(f"Grand Total of Words with contract split {if_contract_words + always_contract_words}\n")
        f.write(f"Top 3 words in IF.txt (No Contraction Split): {if_common}\n")
        f.write(f"Top 3 words in AlwaysRememberUsThisWay.txt (Contraction Split): {always_common}\n")
        f.write(f"Machine IP Address: {ip}")
        f.close()

    with open(output_path, 'r') as f:
        print(f.read())

if __name__ == "__main__":
    main()
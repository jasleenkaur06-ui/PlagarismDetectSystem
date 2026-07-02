from utils import calculate_similarity

with open("sample_files/Assignment01.txt", "r", encoding="utf-8") as f:
    text1 = f.read()

with open("sample_files/Assignment02.txt", "r", encoding="utf-8") as f:
    text2 = f.read()

score = calculate_similarity(text1, text2)

print("Similarity Score:", score, "%")
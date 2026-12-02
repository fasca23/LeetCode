class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        vowels = set("aeiouAEIOU")
        words = sentence.split()
        result = []
        
        for i, word in enumerate(words, 1):
            if word[0] in vowels:
                # Гласная — просто + "ma"
                new_word = word + "ma"
            else:
                # Согласная — первая буква в конец
                new_word = word[1:] + word[0] + "ma"
            
            # Добавляем "a" × номер слова
            new_word += "a" * i
            result.append(new_word)
        
        return " ".join(result)

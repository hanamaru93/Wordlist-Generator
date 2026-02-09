import sys

class TextLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_text(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            file = f.read()

            return file

class WordlistGenerator:
    def __init__(self, textloaded, save_path):
        self.textloaded = textloaded
        self.save_path = save_path
        self.simple_chars = [".", ",", ";", "!", "?"]
        self.final_wordlist = []
    
    def generate(self):
        treat_text = self.textloaded.lower()
        treat_text = list(treat_text)
        new_text = ""

        counter = 0
        
        for schar in self.simple_chars:
            while counter < len(treat_text):
                treat_text[counter] = treat_text[counter].replace(schar, "")
                counter += 1
            counter = 0

        for ch in treat_text:
            new_text += ch
        generated_list = new_text.split()
        treated_list = []
        
        for i in generated_list:
            if i not in treated_list:
                treated_list.append(i)

        while counter < len(treated_list):
            if len(treated_list[counter]) <= 3:
                treated_list.pop(counter)
                counter -= 1
            counter += 1

        self.final_wordlist = treated_list

    
    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            for w in self.final_wordlist:
                f.write(f"{w}\n")



def main():
    if len(sys.argv[1]) > 1 and len(sys.argv[2]) > 1:
        text_path = sys.argv[1]
        filename_to_save = sys.argv[2]
        tload = TextLoader(text_path)
        received_file = tload.load_text()
        wordgen = WordlistGenerator(received_file, filename_to_save)
        wordgen.generate()
        wordgen.save(wordgen.save_path)
        

    else:
        print("File not found!")

    

if __name__ == "__main__":
    main()

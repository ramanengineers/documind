import re
from collections import Counter


IGNORED_WORDS = {
    "the", "is", "and", "a", "an", "in",
    "to", "of", "it", "from", "we", "us",
    "for", "with", "are", "this", "that"
}

def get_file_path():
    while True:
        file_path = input("Write file path here: or x to exit: ").strip()
        if not file_path:
            print("file path can't be empty")
            continue
        elif file_path.lower() == "x":
            return None
        return file_path


def load_file(file_path):
    try:
        with open(file_path, "r", encoding="UTF-8") as file:
            return file.read()
    
    except FileNotFoundError: 
        print("file not found") 
    
    except PermissionError:
        print("Error: Permission denied.")
        
    except IsADirectoryError:
        print("Error: Enter file path inside the directory")
    

    return None

def count_words(file_content):
    return len(file_content.split())

def count_sentences(file_content):
    if not file_content.split():
        return 0
    return len(get_sentences(file_content))


def count_paragraphs(file_content):
    if not file_content.split():
        return 0

    paragraphs = re.split(r'\n\s*\n', file_content.strip())
    return len(paragraphs)


def  user_search(file_content):
    search_query = input("Input what you wanna search \"word or phrase\" : ")
    search_results = search_file(file_content, search_query)
    print("**** Search Results: **** ")
    if search_results:
        for result in search_results:
            print("- ",result)
    else:
        print("No matches found.")


def search_file(file_content, query):
    if not query.strip():
        return []
    search_results = []
    pattern = rf'(?<!\w){re.escape(query.strip())}(?!\w)'

    for sentence in get_sentences(file_content):
        if re.search(pattern= pattern, string= sentence, flags=re.IGNORECASE):
            search_results.append(sentence.strip())
    
    return search_results



def get_sentences(content):
    return re.split(r'(?<=[.!?])\s+', content.strip())


def get_words(content):
    return re.findall(r"\b[a-zA-Z]+\b", content.lower())

def get_imp_words_list(content):
    return [
        word for word in get_words(content)
        if word not in IGNORED_WORDS
    ]

def word_frequency_count(content):
    return Counter(get_imp_words_list(content))


def top_keywords(content):
    return word_frequency_count(content).most_common(5)    

def display(content):
    print("Here's our analysis")
    print("Total words: ",count_words(content))
    print("Total Sentences: ",count_sentences(content))
    print("Total Paragraphs: ",count_paragraphs(content))
    print("Top 5 keywords ", word_frequency_count(content) )
    for word, frequency in top_keywords(content):
        print(f"{word} : {frequency}")
        

            
def sentence_score(content):
    sentences = get_sentences(content)
    word_frequencies =  word_frequency_count(content)
    sentence_list = []
    seen_sentence = set()

    for index, sentence in enumerate(sentences):
        if sentence in seen_sentence:
            continue
        seen_sentence.add(sentence)
        words = get_imp_words_list(sentence.strip().lower())
        if len(words) == 0:
            continue
        wordSum = 0         
        for word in words:
            wordSum += word_frequencies[word.strip().lower()]
        sentence_score = wordSum/len(words)
        sentence_list.append((index, sentence, sentence_score))
    return sentence_list

def file_summary(content, sentence_count = 2):
    sorted_sentences = sorted(sentence_score(content), key = lambda item: item[2], reverse=True)
    top_sentences = sorted_sentences[:sentence_count]

    return [sentence for index, sentence, score in sorted(top_sentences, key= lambda item: item[0])]

def display_summary(content):
    summary =  file_summary(content)
    if summary:
        print(summary)
    else:
        print("No summary available")


def choose_an_option():
    print("Here's available functions:")
    print("1 -> Display Analysis")
    print("2 -> Search File")
    print("3 -> Get Summary")
    print("4 -> Select another document")
    print("5 -> Exit")
    
def main():
    file_path = None
    content = None
    while True:
        if content is None: 
            file_path = get_file_path() 
            if file_path is None:
                print("We have nothing. Exiting now.")
                return
            content = load_file(file_path)
            if content is None:
                continue
        
        
        choose_an_option()
        option = input("\nSelect an option: ").strip()
        
        if option == "1":
            display(content)
            
        elif option == "2":
            user_search(content)
        
        elif option == "3":
            display_summary(content)
        
        elif option == "4":
            file_path = None
            content = None
            continue
        
        elif option == "5":
            print("\nThank you for using DocuMind. Goodbye!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")



if __name__ == "__main__":
    main()



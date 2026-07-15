from operator import truediv

file_path= "data/input.txt"
kw_file_path = "data/keywords.txt"
#read file
def read_file(file_path):
    print("Reading file...")
    try:
        with open(file_path, "r", encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print("File not found")
        return None

    except:
        print("Invalid! Try again.")
        return None

#write file
def write_file(file_path, content):
    print("Writing file...")
    try:
        with open(file_path, "w",encoding='utf-8') as file:
            file.write(content)
        return True
    except FileNotFoundError:
        print("File not found")
        return False
    except:
        print("Invalid! Try again.")
        return False

#load_keywords
def load_keywords():
    print("Loading keywords...")
    list_keywords = []
    content= read_file(kw_file_path)
    if content:
        lines=content.strip().split("\n")
        for kw in lines:
            if kw:
                list_keywords.append(kw)
    print("Success!\n")
    return list_keywords


#save_keywords
def save_keywords(file_path, keywords):
    print("Saving keywords...")
    content = "\n".join(keywords)
    print("Success!\n")
    return write_file(file_path, content)

#add_keywords:
def add_keywords(file_path, keywords,new_keyword):
    if new_keyword not in keywords:
        keywords.append(new_keyword)
        print("Success!\n")
        return save_keywords(file_path, keywords)
    print("Faild")
    return False
#remove_keyword:
def remove_keywords(file_path, keywords, old_keyword):
    if old_keyword in keywords:
        keywords.remove(old_keyword)
        print("Success!\n")
        return save_keywords(file_path, keywords)
    print("Faild")
    return False

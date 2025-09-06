import bz2
from tqdm import tqdm
from typing import cast

def parse_wikipedia_dump(file_path):
    with bz2.open(file_path, "rt", encoding="utf-8") as f:
        text = []
        in_page = False
        for line in f:
            line = cast(str, line)
            if "<page>" in line:
                in_page = True
                text = []
            if in_page:
                text.append(line)
            if "</page>" in line:
                in_page = False
                page_xml = "".join(text)
                yield page_xml

if __name__ == "__main__":
    dump_file = "data/jawiki-20250901-pages-articles.xml.bz2"

    total_pages = 0
    for page in tqdm(parse_wikipedia_dump(dump_file)):
        total_pages += 1
    
    print(f"Total pages: {total_pages}")
    print(f"final page xml: {page}")
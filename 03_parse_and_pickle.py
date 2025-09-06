import bz2
from tqdm import tqdm
from typing import cast
import re
import sys
import pickle

def parse_wikipedia_dump(file_path:str, max_pages:int|None=None):
    with bz2.open(file_path, "rt", encoding="utf-8") as f, open("03_empty_pages.out", "w") as empty_f:
        text = []
        in_page = False
        page_count = 0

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
                try:
                    title, links = parse_each_wikipedia_page(page_xml)
                except ValueError:
                    print("Failed to parse page", page_xml, file=sys.stderr)
                    continue
                if links is None:
                    print(f"Text not found in page title: {title}", file=empty_f)
                    print(page_xml, file=empty_f)
                    continue
                yield title, links, page_xml
                page_count += 1
                if max_pages is not None and page_count >= max_pages:
                    break


pattern_title = re.compile(r"<title>(.*?)</title>")
pattern_text = re.compile(r"<text[^>]*>(.*?)</text>", re.DOTALL)
pattern_link = re.compile(r"\[\[([^|\]]+)(?:\|[^\]]*)?\]\]")
def parse_each_wikipedia_page(page_xml:str):
    title_match = pattern_title.search(page_xml)
    if title_match:
        title = title_match.group(1)
    else:
        raise ValueError("Title not found")
    
    text_match = pattern_text.search(page_xml)
    if text_match:
        text = text_match.group(1)
    else:
        return title, None
    
    matches = pattern_link.findall(text)
    links = [match.strip() for match in matches]
    return title, links


if __name__ == "__main__":
    dump_file = "data/jawiki-20250901-pages-articles.xml.bz2"

    all_links = {}
    for title, links, page_xml in tqdm(parse_wikipedia_dump(dump_file, max_pages=None), total=3016140):
        all_links[title] = links

    new_all_links = {}
    for title, links in tqdm(all_links.items()):
        new_all_links[title] = []

        for link in links:
            if link in all_links:
                new_all_links[title].append(link)
    
    with open("data/tmp_parsed.pkl", "wb") as f:
        pickle.dump(new_all_links, f)

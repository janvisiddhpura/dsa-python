# Linear search algorithm
def find_paper(papers, name):
    for paper in papers:
        if paper == name:
            return True
    return False

papers = ["AI", "MAD", "BEE", "CCT", "TOC", "Enterprenurship", "CG", "CN", "DBMS", "ESL", "IoT", "OS",]

search_name = "TOC"

result = find_paper(papers, search_name)

if result:
    print("Paper found!")

else:
    print("Not found!")
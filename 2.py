
def parse_item(ln):
    p1,s1,rest = ln.partition('|')
    if not s1:
        return None
    p2,s2,p3 = rest.partition('|')
    if not s2:
        return None
    code=p1.strip()
    name=p2.strip()
    qty_s=p3.strip()
    if not code or not name or not qty_s:
        return None
    if not qty_s.isdigit():
        return None
    qty=int(qty_s)
    if qty<=0:
        return None
    return (code.upper(),name,qty)
def main():
    tests=["  bk-12 | Тетрадь | 4 ","  pen-1|Ручка|0","a-3|Ластик|два","x-2|Папка"]
    for ln in tests:
        print(f"{repr(ln)} -> {parse_item(ln)}")
if __name__=="__main__":
    main()
def clean_names(tx):
    tx=tx.strip()
    if not tx:
        return ""
    ws=tx.split()
    ws=[w.title() for w in ws]
    return ", ".join(ws)
def main():
    tests=["   аННА   иВАН    МАРИЯ  ","  пЕТР  ","     "]
    for tx in tests:
        print(f"{repr(tx)} -> {repr(clean_names(tx))}")
if __name__=="__main__":
    main()
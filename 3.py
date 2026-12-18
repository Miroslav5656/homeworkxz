def select_orders(cd):
    return list(filter(lambda x: x.startswith('ORD-') and x[4:].isdigit() and len(x)==8,map(lambda x: x.strip().upper(),cd)))
def main():
    tests = [[" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"],[]]
    for cd in tests:
        print(f"{cd}->{select_orders(cd)}")
if __name__=="__main__":
    main()
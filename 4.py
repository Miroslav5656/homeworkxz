def make_rating(st):
    return sorted(st,key=lambda x: (-x[1],x[0].lower()))
def main():
    tests=[[("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)],[]]
    for st in tests:
        print(f"Исходный: {st}")
        res = make_rating(st)
        print(f"Рейтинг:  {res}")
        print(f"Исходный после: {st}")
        print()
if __name__=="__main__":
    main()
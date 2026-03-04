def main():
    name = input("Enter your name: ")
    print(hello(name))

def hello(x = "World"):
    return(f"Hello, {x}!")


if __name__ == "__main__":
    main()
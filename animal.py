import sys

def default():
    print('Hello')

def cat():
    print('Meow!')

def dog():
    print('Woof!')

def main():
    if len(sys.argv)>1 and sys.argv[1] == 'cat':
        cat()
    elif len(sys.argv)>1 and sys.argv[1]=='dog':
        dog()
    else:
        default()

if __name__ == '__main__':
    main()
    

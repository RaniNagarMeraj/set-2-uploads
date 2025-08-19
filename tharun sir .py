n=input()


if (int(n)%9==0 or int(n[0])==9 or int(n[1])==9):
    print("lucky")
else:
    print("unlucky")

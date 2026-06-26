from core.boot import boot
from core.menu import menu

boot()

while True:

    pilih = menu()

    if pilih == "1":
        print("\n📈 Trading Module")
        input()

    elif pilih == "2":
        print("\n🪙 Crypto Module")
        input()

    elif pilih == "3":
        print("\n🇯🇵 Japanese Module")
        input()

    elif pilih == "4":
        print("\n📝 Notes Module")
        input()

    elif pilih == "5":
        print("\n🧮 Calculator Module")
        input()

    elif pilih == "0":
        print("\nGood Bye Aal 😎")
        break

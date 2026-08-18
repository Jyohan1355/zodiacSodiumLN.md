birth_year = int(input("Enter your birth year: "))

if birth_year < 1900:
    print("\nInvalid Year, it should not be earlier than 1900")
else:
    zodiac = (birth_year - 1900) % 12

    if zodiac == 0:
        print("\nYour Chinese Zodiac Sign is : Rat (鼠 / Shǔ)")
    elif zodiac == 1:
        print("\nYour Chinese Zodiac Sign is : Ox (牛 / Niú)")
    elif zodiac == 2:
        print("\nYour Chinese Zodiac Sign is : Tiger (虎 / Hǔ)")
    elif zodiac == 3:
        print("\nYour Chinese Zodiac Sign is : Rabbit (兔 / Tù)")
    elif zodiac == 4:
        print("\nYour Chinese Zodiac Sign is : Dragon (龙 / Lóng)")
    elif zodiac == 5:
        print("\nYour Chinese Zodiac Sign is : Snake (蛇 / Shé)")
    elif zodiac == 6:
        print("\nYour Chinese Zodiac Sign is : Horse (马 / Mǎ)")
    elif zodiac == 7:
        print("\nYour Chinese Zodiac Sign is : Goat (羊 / Yáng)")
    elif zodiac == 8:
        print("\nYour Chinese Zodiac Sign is : Monkey (猴 / Hóu)")
    elif zodiac == 9:
        print("\nYour Chinese Zodiac Sign is : Rooster (鸡 / Jī)")
    elif zodiac == 10:
        print("\nYour Chinese Zodiac Sign is : Dog (狗 / Gǒu)")
    elif zodiac == 11:
        print("\nYour Chinese Zodiac Sign is : Pig (猪 / Zhū)")
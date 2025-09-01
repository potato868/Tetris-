import random

print("1から9の数字を当ててください。")

corret_number = random.choice(["1", "2", "3", "4", "5", "6", "7", "8", "9"])
guess = input("予想した数字を入力してください(1から9)")
if guess == corret_number:
    print("正解です！おめでとうございます！")
else:
    print("残念でした！正解は " + corret_number + " でした。")
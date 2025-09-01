weather = input("今日の天気は何ですか？ ")

if weather == "晴れ":
    print("熱中症対策をしましょう")
elif weather == "曇り":
    print("念のため折り畳み傘を持っていきましょう")
elif weather == "雨":
    print("傘を持っていきましょう")
elif weather == "雪":
    print("外出はなるべく避けましょう")
else:
    print("天気情報が不明です")
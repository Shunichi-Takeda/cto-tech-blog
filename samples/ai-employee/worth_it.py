"""AI 社員に任せる差し引き（1か月分）。数字は自分のものに書き換える"""
JOBS = [  # 仕事, 月の件数, 人がやる分, 頼む分, 確かめて直す分
    ("会議メモの清書", 40, 25, 3, 8),
]
CARE_MIN = 60 * 4     # 質問に答える・決まりを直す（週60分×4）
HOURLY = 2500         # 1時間の値段（円）
COST = 5000           # 道具とアカウントの費用（円）
BUILD_HOURS = 20      # 作る手間（時間）

total = -CARE_MIN
for name, n, human, ask, check in JOBS:
    saved = n * (human - ask - check)
    total += saved
    print(f"{name}: {saved / 60:+.1f}時間")
net = total / 60 * HOURLY - COST
print(f"面倒を見る時間: {-CARE_MIN / 60:+.1f}時間")
print(f"差し引き: {total / 60:+.1f}時間 / {net:+,.0f}円")
print(f"元が取れるまで: {BUILD_HOURS * HOURLY / net:.1f}か月" if net > 0 else "元は取れません")

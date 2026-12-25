# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
with open("AGY2_FundAdvisory/strategy_bridge.py", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if 'tier == "C3"' in line or "tier == 'C3'" in line:
            print(f"{i}: {line.strip()}")

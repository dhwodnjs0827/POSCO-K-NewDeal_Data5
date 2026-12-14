# 10_mct_tools.csv 파일을 읽어서 _peek 파일에 저장하도록
import os
import numpy as np

def dp(name):
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (os.path.join('data', name),
                  os.path.join(here, "data", name),
                  os.path.join(here, "..", "data", name)):
        if os.path.exists(c):
            return c
    return os.path.join("data", name)

F = dp("10_mct_tool.csv")

def col():
    return np.genfromtxt(F, delimiter=',', encoding="utf-8", skip_header=1)

a = col()

print(a, a.dtype, a.shape)

print("=========")

x = np.array([2.0, np.nan, 4.0, np.nan])

# nan 몇 개인지
# nan이 있을 때도 평균율 계산
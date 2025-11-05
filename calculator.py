# 결과값 보관용
result = 0

def add(num):
    global result
    # 전역 변수 호출용
    result += num
    # 결과값의 입력값을 더함
    return result

print(add(3))
# add함수에 3을 입력하고 결과를 출력
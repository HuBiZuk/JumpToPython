class FourCal:
    # 생성자 추가하기
    def __init__(self, first, second):
        self.first = first
        self.second = second
    # 기능 구현
    def setdata(self, first, second):
        # 메서드의 첫번째 매개변수 self를 명시적으로 구현. 파이썬에서 특징
        self.first = first
        self.second = second
    def add(self):
        result = self.first + self.second
        return result
    def mul(self):
        result = self. first * self.second
        return result
    def sub(self):
        result = self.first - self.second
        return result
    def div(self):
        result = self.first / self.second
        return result
# 상속 - FourCal의 모든기능 사용 가능
class MoreFourCal(FourCal):
    def pow(self):
        result = self.first ** self.second  # 제곱
        return result
# 메서드 오버라이딩 : 0으로 나눌때 오류 제거
class SafeFourCal(FourCal):
    def div(self):
        if self.second == 0:
            return 0
        else:
            return self, self.first / self.second


a = MoreFourCal(4,2)
print(a.add())
print(a.mul())
print(a.sub())
print(a.div())

a = MoreFourCal(4,2)
print(a.pow())
print(a.add())

a = FourCal(4,1)
print(a.div())

a = SafeFourCal(4,0)
print(a.div())

"""
# b = FourCal()
# a.setdata(4,2)
# b.setdata(3, 8)
a = FourCal(4,2)

print(a.first)
print(a.second)
print(a.add())
print(a.mul())
print(a.div())
print(a.sub())
print(b.add())
print(b.mul())
print(b.div())
print(b.sub())
"""
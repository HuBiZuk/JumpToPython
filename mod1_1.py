# 모듈
import mod1
print(mod1.add(3,4))
print(mod1.sub(4,2))

# 모듈이름 없이 함수이름만 쓰고싶을때 1
from mod1 import add
add(3,4)
print(add(3,4))

from mod1 import add, sub
add(3,4)
sub(3,4)

# 모듈이름 없이 함수이름만 쓰고싶을때 2
from mod1 import *
print(add(3,4))




# arifmetika 10
# x=int(input())
# hisoblash=x*365*24*60*60//1000
# print(hisoblash)


# Summa 11
# n=int(input())
# natija =n*(n+1)//2
# print(natija)


# og'irlik 12
# m=int(input())
# g=9.8
# hisoblash=m*g
# print(f"{hisoblash:.2f}")


# kuch 13
# m, a=map(int,input().split())
# natija=m*a
# print(natija)


#  Tok kuchi
# U, R=map(int,input().split())
# natija=U/R
# print(f"{natija:.3f}")


# Zanjirlar 15
# r1, r2, r3=map(int,input().split())
# r_umumiy=1/r1+1/r2+1/r3
# print(f"{r_umumiy:.2f}")


# chiziqli1 16
# import math
# x,y=map(float,input().split())
# c1=(x+y)/(y*y+(y*y+2)/(x+x*x*x))+math.exp(y+2)

# print(f"{c1:.2f}")


# chiziqli2 17
# import math
# x,y=map(float,input().split())
# f1=(2*math.tan(x+math.pi/6))/(1/3+math.cos(y+x*x)**2)+math.log2(x*x+2)
# print(f"{f1:.2f}")


# chiziqli_3 18
# import math
# x, y = map(float, input().split())

# f = ((1 / (x + 2 / x**2 + 3 / x**3) + math.exp(x**2 + 3*x))/ (math.atan(x + y) + abs(5 + x)**2)- math.cos(y**2 + x**2 / 2)**2)

# print(f"{f:.2f}")


# chiziqli4_19
# import math


# x, y = map(int, input().split())


# z = (math.log(abs((x + y)**2+ math.sqrt(abs(y) + 2)- (x - (x * y) / (x**2 / 2 - 5))))+ (math.cos(x + y)**2) / ((x + y)**(1/5)))


# print(f"{z:.2f}")

# chiziqli5_20
# import math

# x, y = map(float, input().split())

# f1 = y**2 + (y + x*y) / (abs(x*y) + 5)
# f2 = (x**2 + 1) / (x**2 + (x*y + y**2) / f1)
# f3 = 1 / (1 + math.cos(x) + 1 / math.sin(abs(x)))

# T11 = f2 + f3

# print(f"{T11:.2f}")


# chiziqli6_21
# import math

# a, b = map(float, input().split())

# T = a**(1/5) + (b * (a + b) / (2*b + a*b))**(1/4) * (a*a + b*b + 2)

# print(f"{T:.2f}")


# chiziqli7_22
# import math

# x1, x2, c, d = map(float, input().split())

# surat = math.sin(abs(c*x2**3 + d*x1**3 - c*d))**2

# maxraj = math.sqrt(c*x1**2 + d*x2**2 + 5 + 2)

# umumiy_qoshiluvchi = math.tan(x1 * x2**2 + d**3)

# F = surat / maxraj + umumiy_qoshiluvchi

# print(f"{F:.2f}")

# chiziqli8_23

import math

a, b, c, d, x = map(float, input().split())

birinchi_qism = (a*x**2 + b*x + c) / (x*a**3 + a**2 + a**(b - c))

ikkinchi_qism = math.cos(abs((a*x + b) / (c*x + d + 2**c)))

y2 = birinchi_qism + ikkinchi_qism

print(f"{y2:.2f}")


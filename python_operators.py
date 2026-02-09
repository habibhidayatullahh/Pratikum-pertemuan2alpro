print(10 + 5)#operator digunakan untuk melakukan operasi,misalnya operasi aritmatika

sum1 = 100 + 50     # 150 (100 + 50)
sum2 = sum1 + 250    # 400 (150 + 250)
sum3 = sum2 + sum2   # 800 (400 + 400)

print(sum1)
print(sum2)
print(sum3)

x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)#modulus digunakan untuk menghasilkan sisa hasil bagi dari bilangan yg dibagi
print(x ** y)#eksponensial atau pangkat 2
print(x // y)#floor division digunakan untuk menghasilkan s=hasil bilangan bulat


x = 12
y = 5

print(x / y) #division yaitu pembagian yang menghasilkan bilangan float

x = 12
y = 5

print(x // y) 

#Assignment Operators
numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")

#example
"""
=	x = 5	x = 5	
+=	x += 3	x = x + 3	
-=	x -= 3	x = x - 3	
*=	x *= 3	x = x * 3	
/=	x /= 3	x = x / 3	
%=	x %= 3	x = x % 3	
//=	x //= 3	x = x // 3	
**=	x **= 3	x = x ** 3	
&=	x &= 3	x = x & 3	
|=	x |= 3	x = x | 3	
^=	x ^= 3	x = x ^ 3	
>>=	x >>= 3	x = x >> 3	
<<=	x <<= 3	x = x << 3	
:=	print(x := 3)	x = 3
print(x)
"""

#Comparison Operators
x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


x = 5

print(1 < x < 10)

print(1 < x and x < 10)


#Logical Operators
x = 5

print(x > 0 and x < 10)


x = 5

print(x < 5 or x > 10)


x = 5

print(not(x > 3 and x < 10))


#Identity Operators
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)


x = ["apple", "banana"]
y = ["apple", "banana"]

print(x is not y)

#Difference Between is and ==
#is - Memeriksa apakah kedua variabel menunjuk ke objek yang sama di memori.
#== - Memeriksa apakah nilai kedua variabel sama.

x = [1, 2, 3]
y = [1, 2, 3]

print(x == y)
print(x is y)

#Membership Operators
fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)


fruits = ["apple", "banana", "cherry"]

print("pineapple" not in fruits)

#Membership in Strings=Operator keanggotaan juga bekerja dengan string.
text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)

# Bitwise Operators
#Operator & membandingkan setiap bit dan menetapkannya menjadi 1 jika keduanya bernilai 1, jika tidak, nilainya ditetapkan menjadi 0.
# 6 = 0110
# 3 = 0011
# --------
# 2 = 0010

print(6 & 3)

#Operator membandingkan setiap bit dan menetapkannya menjadi 1 jika salah satu atau kedua bit bernilai 1, jika tidak, nilainya ditetapkan menjadi 0.
# 6 = 0110
# 3 = 0011
# --------
# 7 = 0111

print(6 | 3)

#Operator ^ membandingkan setiap bit dan menetapkannya menjadi 1 jika hanya satu bit yang bernilai 1, jika tidak, nilainya ditetapkan menjadi 0
# 6 = 0110
# 3 = 0011
# --------
# 5 = 0101

print(6 ^ 3)

#Operator Precedence
#Prioritas operator menjelaskan urutan pelaksanaan operasi.

print((6 + 3) - (6 + 3))

print(100 + 5 * 3)


print(5 + 4 - 7 + 3)





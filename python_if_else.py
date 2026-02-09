#if statement

"""
a == b #membandingkan apakah a sama dengan b
a != b #tidak sama
a < b #kurang dari
a <= b #kurang dari sama dengan
a > b # lebih dari
a >= b #lebih dari sama dengan
"""
a = 33
b = 200

if b > a: #apakah b lebih dari a jika true maka aksi akan dijalankan
  print("tercetak bang")

#multiple statement
age = 20
if age >= 18:
  print("You are an adult")
  print("You can vote")
  print("You have full legal rights")

#menggunakan boolean variabel sebagai kondisi if
habib = True #variable yang memiliki nilai true
if habib: # intinya jika kondisi dari if true maka blok kode didalam nya akan dijalankan
  print("haloooo")

#Elif
#jika kondisi if sebelumnya tidak benar maka jalankan kondisi ini
a = 33
b = 33
if b > a:
  print("b lebih besar a")
elif a == b:
  print("a dan b sama")

#contoh multiple elif
score = 75

if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")

#python akan mengecek kondisi dari atas sampai bawah, 
#begitu menemukan suatu kondisi bernilai true blok kode setelahnya akan dilewatkan

# Elif
# jika kondisi dari if dan elif tidak benar maka pernyataan else akan dijalankan
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")

#Jika Anda hanya memiliki satu pernyataan untuk dieksekusi, Anda dapat meletakkannya pada baris yang sama dengan pernyataan if.
a = 5
b = 2
if a > b: print("a is greater than b") 

a = 2
b = 330
print("A") if a > b else print("B") #cetak A jika a > b jika tidak maka cetak B

#menetapkan nilai dari variabel dengan if...else
a = 10
b = 20
bigger = a if a > b else b #jika a  > b maka b artinya variabel biggers menyimpan nilai b yaitu 20
print("Bigger is", bigger)

a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")

a = 200
b = 33
c = 500
if a > b and c > a:
  print("Both conditions are True")

#Operator Logika
#AND
a = 200
b = 33
c = 500
if a > b and c > a:
  print("Both conditions are True")

#OR
a = 200
b = 33
c = 500
if a > b or a > c:
  print("At least one of the conditions is True")

# a tidak lebih dari b
a = 33
b = 200
if not a > b:
  print("a is NOT greater than b")

#kombinasi and, or, not
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
  print("Discount applies!")


#kondisi kompleks
temperature = 25
is_raining = False
is_weekend = True

if (temperature > 20 and not is_raining) or is_weekend:
  print("Great day for outdoor activities!")

  #if bersarang
  #dapat memiliki pernyataan if di dalam pernyataan if lainnya.


x = 41
if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")


score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")

#if bersarang bisa disederhanakan dengan logika operator
temperature = 25
is_sunny = True

if temperature > 20:
  if is_sunny:
    print("Perfect beach weather!")

temperature = 25
is_sunny = True

if temperature > 20 and is_sunny: #logika operator and
  print("Perfect beach weather!")

#contoh login validasi
username = "Emil"
password = "python123"
is_active = True

if username:
  if password:
    if is_active:
      print("Login successful")
    else:
      print("Account is not active")
  else:
    print("Password required")
else:
  print("Username required")

#Pass Statement
"""
Pernyataan if tidak boleh kosong, 
tetapi jika karena suatu alasan Anda memiliki pernyataan if tanpa isi, 
masukkan pernyataan pass untuk menghindari kesalahan.
"""
#jika pernyataan if kosong seperti ini, 
#akan muncul kesalahan tanpa pernyataan pass.

a = 33
b = 200

if b > a:
  pass


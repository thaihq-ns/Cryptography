def euclid(m, n):
     
    if n == 0:
        return m
    else:
        r = m % n
        return euclid(n, r)
     
     
# Program to find
# Multiplicative inverse
def exteuclid(a, b):
     
    r1 = a
    r2 = b
    s1 = int(1)
    s2 = int(0)
    t1 = int(0)
    t2 = int(1)
     
    while r2 > 0:
         
        q = r1//r2
        r = r1-q * r2
        r1 = r2
        r2 = r
        s = s1-q * s2
        s1 = s2
        s2 = s
        t = t1-q * t2
        t1 = t2
        t2 = t
         
    if t1 < 0:
        t1 = t1 % a
         
    return (r1, t1)
def coprimes(a):
  key = []
  for i in range(2, phi):
    gcd = euclid(phi, i)
    if gcd == 1:
      key.append(i)
  return key
p=int(17)
q=int(11)
print("Choosen primes:\np=" + str(p) + ", q=" + str(q) + "\n")
n=p*q
print("n = p * q = " + str(n) + "\n")
phi=(p-1)*(q-1)
print("Euler's function (totient) [phi(n)]: " + str(phi) + "\n")
print("array: ")
cp = coprimes(phi)
print(str(cp) + "\n")
e = int(7)
r, d = exteuclid(phi, e)
if r == 1:
  d = int(d)
  print("decryption key is: ", d)
  print("encryption key is: ", e)


# M = 19070
M = "ILOVEVKU"
# Signature is created by Alice
CT = []
for c in M:
  Mt = ord(c)
  S = (Mt**e) % n
  CT.append(S)
print(CT)
# Alice sends M and S both to Bob
# Bob generates message M1 using the
# signature S, Alice's public key e
# and product n.
PT = []
for c in CT:
  M1 = (c**d) % n
  PT.append(chr(M1))
# M1 = (S**e) % n
print(''.join(PT))

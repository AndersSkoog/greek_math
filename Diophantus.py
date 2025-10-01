import math

def divide_with_difference(whole, difference):
  """
  To divide a proposed number into two numbers having a given difference.
  Now, let the given number be 100, and the difference be 40 units.
  To find the numbers.
  Let the smaller be assigned to be 1 Number. Therefore, the greater will be 1
  Number, 40 units. The two together, therefore, become 2 Numbers, 40 units. But
  they were given to be 100 units. Thus, 100 units are equal to 2 Numbers, 40 units.
  And likes from likes From the 100 (units) I subtract 40 units, and from the
  2 Numbers and the 40 units, similarly, 40 units.  The remaining 2 Numbers are
  equal to 60 units; therefore, each one becomes 30 units.
  To the hypostases: the smaller will be 30 units, the greater 70 units, and the
  proof is obvious.
  """
  sml = (whole - difference) / 2
  grt = whole - sml
  return [grt, sml]

def divide_with_ratio(whole, ratio):
  """
  It is required to divide a proposed number into two numbers having a given ratio.
  Now, let it be proposed to divide 60 into two numbers having a triple ratio.
  Let the smaller be assigned to be 1 Number. Therefore, the greater will be 3 Numbers,
  so the greater is the triple of the smaller. Then the two must be equal to 60
  units. But the two, when added together, are 4 Numbers. Thus, 4 Numbers are equal to 60 units;
  therefore, the Number is 15 units. Thus, the smaller will be 15 units, and the greater 45 units.
  """
  sml = whole / (ratio + 1)
  grt = whole - sml
  return [grt, sml]

def divide_with_diff_and_ratio(whole, diff, ratio):
  """
  To divide a proposed number into two numbers having a given ratio and difference
  Now, let it be proposed to divide 80 into two numbers so that the greater is the
  triple of the smaller and, moreover, exceeds (it) by (an additional) 4 units.
  Let the smaller be assigned to be 1 Number. Therefore, the greater will be 3
  Numbers and 4 units; so the greater, being the triple of the smaller, exceeds more-
  over by (an additional) four units. Then, I want the two to be equal to 80 units. But
  the two, when added together, are 4 Numbers and 4 units. Thus, 4 Numbers and 4
  units are equal to 80 units.
  And I subtract likes from likes. Then, there remain 76 units equal to 4 Numbers,
  and the Number becomes 19 units
  """
  wsub = whole - diff
  sml = wsub / (ratio + 1)
  grt = (sml * ratio) + diff
  return [grt, sml]

def find_dividends(diff, ratio):
  """
  Now, let it be proposed that the greater is the quintuple of the smaller,
  and their difference makes 20 units.
  Let the smaller be assigned to be 1 Number. Therefore, the greater will be 5
  Numbers. Then, I want 5 Numbers to exceed 1 Number by 20 units. But their dif-
  ference is 4 Numbers. These are equal to 20 units.
  The smaller number will be 5 units, and the greater 25 units. And it is fulfilled,
  since the greater is the quintuple of the smaller, and the difference is 20 units.
  """
  part = diff / (ratio - 1)
  sml = part
  grt = part * ratio
  return [grt, sml]

def divide_by_ratios(whole, ratio1, ratio2):
  """
  Now, let it be proposed to divide 100 into two numbers such that the third of the
  first and the fifth of the second, if added together, make 30 units.
  I assign the fifth of the second to be 1 Number; (the second) itself, therefore,
  will be 5 Numbers. Then, the third of the first will be 30 units lacking 1 Number;
  (the first) itself, therefore, will be 90 units lacking 3 Numbers. Then, I want the
  two, if added together to make 100 units. But the two, when added together, make
  2 Numbers and 90 units. These are equal to 100 units.
  And likes from likes. Then, there remain 10 units equal to 2 Numbers;
  therefore, the Number will be 5 units.
  To the hypostases: I assigned the fifth of the second to be 1 Number;
  it will be 5 units; (the second) itself, therefore, will be 25 units.
  And (I assigned) the third of the first, to be 30 units lacking 1 Number; it will be | 25 units;
  (the first) itself, therefore, will be 75 units. And it is fulfilled,
  since the third of the first and the fifth of the second is 30 units,
  and these, when added together, make the proposed number
  """
  r1 = max(ratio1, ratio2)
  r2 = min(ratio1, ratio2)
  part1 = whole / (r1 + 1)
  part2 = part1 / r2
  grt = part1 * r1
  sml = part2 * r2
  return [grt, sml, grt + sml]

def divide_with_by_ratios_and_exant(whole, ratio1, ratio2, extant):
  """
  To divide a proposed number into two numbers such that a given part of the
  first exceeds a given part of the second by a given number.
  It is certainly necessary for the given number to be smaller than the number produced when, from the
  (number) proposed in the beginning, that given part is taken which exceeds (the other part).
  Now, let it be proposed to divide 100 into two numbers such that the fourth of the
  first exceeds the sixth of the second by 20 units.
  I assign  the sixth of the second to be 1 Number; (the second) itself, therefore,
  will be 6 Numbers. Then, the fourth of the first will be 1 Number and 20 units;
  (the first) itself, therefore, will be 4 Numbers and 80 units. Then, I want the two,
  if added together, to make 100 units. But the two, when added together, make 10
  Numbers and 80 units. These are equal to 100 units.
  Likes from likes. Then, 10 Numbers are equal to 20 units, and the number becomes 2 units.
  To the hypostases: I assigned the sixth of the second to be 1 Number; it will
  be 2 units; (the second) itself, therefore, will be 12 units. And (I assigned) the
  fourth of the first, to be 1 Number and 20 units; it will be 22 units; (the first) itself,
  therefore, will be 88 units. And it is fulfilled, since the fourth of the first exceeds
  the sixth of the second by 20 units, (and) these, when added together, make the proposed number.
  """
  sec_part = 1
  second = sec_part * ratio2

  first_part = [1, extant]
  second = sec_part[1] * ratio2
  first = (second * ratio2) + extant
  print(sec_part, first_part, second, first)

#print(divide_with_difference(100, 40))
#print(divide_with_ratio(75, 9))
#print(divide_with_diff_and_ratio(120, 4, 3))
#print(find_dividends(20, 5))
#print(find_dividends(27, 3))
#print(divide_by_two_ratios(135, 2, 5))
#divide_with_by_ratios_and_exant(100,4,6, 20)

#print(divide_with_ratio(7 - 3,2))

#print(math.log(7 / 3, 60))




class Diophantus_number:

  def __init__(self, int_val):
    if(int_val < 2):
      raise ArithmeticError("constructor argument must be an integer >= 2")
    self.num = int_val
    self.pow = self.num * self.num
    self.cube = self.pow * self.num
    self.powpow = self.cube * self.num
    self.powcube = self.powpow * self.num
    self.cubecube = self.powcube * self.num
    self.inv_num = 1 / self.num
    self.inv_pow = 1 / self.pow
    self.inv_cube = 1 / self.cube
    self.inv_powpow = 1 / self.powpow
    self.inv_powcube = 1 / self.powcube
    self.inv_cubecube = 1 / self.cubecube

  def test(self):
    pa = (self.inv_num * self.inv_num) - self.inv_pow
    pb = (self.inv_num * self.inv_pow) - self.inv_cube
    pc = (self.inv_num * self.inv_cube) - self.inv_powpow
    pd = (self.inv_num * self.inv_powpow) - self.inv_powcube
    pe = (self.inv_num * self.inv_powcube) - self.inv_cubecube

    a = (self.inv_num * self.pow) - self.num
    b = (self.inv_num * self.cube) - self.pow
    c = (self.inv_num * self.powpow) - self.cube
    d = (self.inv_num * self.powcube) - self.powpow
    e = (self.inv_num * self.cubecube) - self.powcube

    f = (self.inv_pow * self.num) - self.inv_num
    g = (self.inv_pow * self.cube) - self.num
    h = (self.inv_pow * self.powpow) - self.pow
    i = (self.inv_pow * self.powcube) - self.cube
    j = (self.inv_pow * self.cubecube) - self.powpow

    k = (self.inv_cube * self.num) - self.inv_pow
    l = (self.inv_cube * self.pow) - self.inv_num
    m = (self.inv_cube * self.powpow) - self.num
    n = (self.inv_cube * self.powcube) - self.pow
    o = (self.inv_cube * self.cubecube) - self.cube

    p = (self.inv_powpow * self.num) - self.inv_cube
    q = (self.inv_powpow * self.pow) - self.inv_pow
    r = (self.inv_powpow * self.cube) - self.inv_num
    s = (self.inv_powpow * self.powcube) - self.num
    t = (self.inv_powpow * self.cubecube) - self.pow

    u = (self.inv_powcube * self.num) - self.inv_powpow
    v = (self.inv_powcube * self.pow) - self.inv_cube
    x = (self.inv_powcube * self.cube) - self.inv_pow
    y = (self.inv_powcube * self.powpow) - self.inv_num
    z = (self.inv_powcube * self.cubecube) - self.num

    aa = (self.inv_cubecube * self.num) - self.inv_powcube
    ab = (self.inv_cubecube * self.pow) - self.inv_powpow
    ac = (self.inv_cubecube * self.cube) - self.inv_cube
    ad = (self.inv_cubecube * self.powpow) - self.inv_pow
    ae = (self.inv_cubecube * self.powcube) - self.inv_num
    #res = all(map(lambda x: x < 0.00000000000001,[pa,pb,pc,pd,pe,a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,x,y,aa,ab,ac,ad,ae]))
    #print(res)
    return list(map(lambda val: abs(round(val, 6)), [pa, pb, pc, pd, pe, a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, t, u, v, x, y, z, aa, ab, ac, ad, ae]))

import math_utils
import math
from Diophantus import divide_with_ratio

"""
Plato builds up the number of the Macrocosm from the number
which expresses the gestation of the Microcosm, Man.
Taking the sum of the 3 numbers, 3, 4, 5,
the sides of the Pythagorean triangle, he multiplies them by
the hypotenuse 5, and raises the product to the power denoted
by 4, which is the number of the remaining side of the triangle.
The sepiodos of the Oetov yevvnréy is therefore produced by


Thus among the Indians 
360 years was ‘a year of the gods,’ 
3600 a ‘cycle of Brihaspati,’ 
216000 a ‘cycle of Prajapati, 
4,320,000 an ‘age of the gods,’ 
and the ‘kalpa’ 1000 ‘ages of the gods’ or one ‘day of Brahma, 
while twice this number, or 8,640,000,000 years was ‘a day and a night of Brahma’

2700 : 3600 :: 3600 ; 4800 ie. 9: 12::12:16.
But we have not yet sounded the full depth of meaning in the word yewpetpixos. 
It is the climax of the whole—a climax not unworthy of the Muses.
The whole number, 25,920,000 days or 72000 years, is the measure of the Earth—from the day of her
begetting till the day she issued from the womb, and from the
hour of her birth till her soul returns to God who gave it.
For 36000 years she waxes: through 36000 years she wanes’.


(1) w^3 + x^3 + y^3 = z = 216,
where w = 3, x = 4, y = 5.
i,e the pythagorean triangle.
(2) [(w+a+y) x 5]^4 = 3600^2 = 4800 * 2700.

At the time of conception
the sun must be in some one sign, and in some part of it: the
name of this part is the locus conceptioms: they are in all 360,
30 in each sign: and they are called by the Greeks poipaz, eo
videlicet quod deas fatales nuncupant Moeras et eae particulae
nobis velut. fata sunt’.
"""
#signs = ["A","B","C","D","E","F","G","B","H","K","L","M","N"]
#year = [30 * i for i in range(0,12)]
#year_signs = [[signs[i],60 * i] for i in range(0,12)]
#great_year = 360 * 36000
#full_great_year = 360 * 72000

"""
begining of new golden age, 
marks the end of an iron age
marks the start of a new bronze age towards an iron age
marks the start of retrogression of previous golden and silver ages.

Example framework for eternal return
imagine a hexagon, and 12 instances of self grouped in pairs, 
where each pair is assoicated with a start vertex
"""



def findIrrationals(n):
  res = []
  for i in range(1,n):
      for j in range(1,n):
          v = ((i / j) ** 2) != 2
          res.append(f"{i}/{j}")
  return res


def perfects(limit):
  ret = []
  for i in range(2,limit):
    v = math.sqrt(i)
    iv = int(v)
    rv = v - iv
    if(rv == 0):
      ret.append({"power":i,"root":iv,"cubling":iv*pow(iv,2)})
  return ret

cubling         = lambda v: v * pow(v,2)
pyth_area_tri   = lambda n: int(((3*n) * (4*n)) / 2)
pyth_area_rect  = lambda n: (3*n) * (4*n)
pyth_hypot      = lambda n: int(math.hypot(3*n,4*n))
pyth_prod       = lambda n: math.prod([3*n,4*n,pyth_hypot(n)])
pyth_tripple    = lambda n: [3*n,4*n,int(math.hypot(3*n,4*n))]
pyth_trip_pow   = lambda n: [pow(v,2) for v in pyth_tripple(1)]
pyth_side_a     = lambda n: 3*n
pyth_side_b     = lambda n: 4*n
prop            = lambda w,a,b: w / (a/b)
frac_series     = lambda w,q,n: [int(w * (1/q)) * i for i in range(1,n+1)]
pyth_tri = [3,4,5]
cyc_unit = 360
philo_years = 100
unit_area = pyth_area_tri(1) # 6
nup_a = pyth_side_a(unit_area) # 3*6=18
nup_b = pyth_side_b(unit_area) # 4*6=24
nup_num = pyth_area_tri(unit_area) #(18*24) / 2 = 216
nup_hyp = pyth_hypot(unit_area) # math.hypot(18,24) = 30
nup_ratio_a = nup_a / nup_b # 3/4
nup_ratio_b = nup_b / nup_a # 4/3
cyc_ratio_a = int(cyc_unit * nup_ratio_a) # 270
cyc_ratio_b = int(cyc_unit * nup_ratio_b) # 480
greatyear_days = (cyc_ratio_a * cyc_ratio_b) * philo_years # (270*480)*100 = 12960000
greatyear_years = greatyear_days // 360 # 36000
cosmicyear_days = greatyear_days * 2
cosmicyear_years = greatyear_years * 2
cosmic_harm = cosmicyear_years / nup_num # 333.333333333
ages_of_man = 4
age_days = greatyear_days / ages_of_man
birth_months = [4+3,4+4,4+5] # [7,8,9]
gestation_periods = [30 * m for m in birth_months] # [210,240,270]
gestation_periods_plato = [v+6 for v in gestation_periods]
harms = {"forth":(4/3),"fifth":(3/2),"octave":(12/6)}

def cosmic_date(n):
 years = n // 360
 day_in_year = n % (360 * years)
 month_in_year = day_in_year // 12
 day_in_month = day_in_year % 30
 ret = {
   "years":years,
    "month_in_year":month_in_year,
    "day_in_year":day_in_year,
    "day_in_month":day_in_month
 }
 return ret

cons_vals = [
  divide_with_ratio(100*360,1),
  divide_with_ratio(100*360,2),
  divide_with_ratio(100*360,3),
  divide_with_ratio(100*360,4)
]

possible_births =


def philo(b):
  births = [30*7,30*8,30*9]
  death =

  life_span = (100 * 360)
  cons = (life_span * (1/3))

  child_birth = cons + (30 * 9)
  child_cons = child_birth + ((36 * 360) + (30 * 3))
  new_birth = child_cons + (30 * 9)
  return [life_span,cons,child_birth,child_cons,new_birth]


  #child_birth = cons + 270
  #child_cons  = child_birth + cons
  #death = child_cons + 270
  #new_birth = b + death
  #return {new_birth:"new_birth","cons":cons_1,"child_birth":child_birth,"child_cons":child_cons,"death":death}

print(philo(0))
#cons_day = [90 + (life_span * n) for n in range(0,101)]
#birth_day = [v + 270 for v in cons_day]
#death_day = [v + life_span for v in birth_day]
#print("consdays:",cons_day)
#print("birthdays:",birth_day)
#print("deathdays:",death_day)
#cons_day = 0
#birth_day = gestation # 360
#death_day = birth_day + (100 * 360)
#philo_life = [cons_day,gestation,birth_day,death_day]
#print(philo_life)

obj = dict(
  unit_cycle=360,
  years_of_philosopher=100,
  ages_of_man=4,
  pyth_tripple=[3,4,5],
  days_greatyear=(3*4*5) ** 4,
  nuptial_tripple=[18,24,30],
  nuptial_number=pyth_area_tri(6),
  nuptial_hypot=pyth_hypot(6),
  nuptial_ratio=pyth_area_tri(6) * pyth_hypot(6),
  cosmic_a=((pyth_area_tri(6) * pyth_hypot(6)) * 100) / 18,
  cosmic_b=((pyth_area_tri(6) * pyth_hypot(6)) * 100) / 24
)

"""
Not only to plants within the
ground, but also among animals upon the ground, cometh
fertility and infertility of soul and bodies, as often as their
revolutions make the circumferences of the respective circles
complete their course’, faring a short way in those whose life
is short, and the reverse in the reverse. Now as touching your
kind‘, clever though the leaders of the city be whom you saw
educated, none the more will they by calculation together with
perception attain to due fecundity and barrenness, but it will
escape them, and they will one day beget children when they
ought not. Now for a divine creature there is a period which
is comprehended by a number that is final, and for a human the
number is the first in which multiplications of root by square,
having laid hold on three distances, with four limits, of that
which maketh like and unlike and waxeth and waneth, have
rendered all things conversable and rational with one another:
whereof the base, containing the ratio of four to three, yoked
with five, furnishes two harmonies when thrice increased : the
one equal an equal number of times, so many times a hundred,
the other of equal lengths one way, the other way unequal ;—
on the one side, of one hundred squares rising from rational
diameters of five diminished by one each, or if from irrational
diameters by two; on the other, of one hundred cubes of three.
The sum of these, a number measuring the earth, is lord of
better and worse births, which not knowing, when your guar-
dians marry brides to bridegrooms out of season, children of
ill nature and ill fortune will be born: whereof the best their
predecessors will indeed make rulers; nevertheless, being un-
worthy, when they have succeeded to their fathers’ offices of
power, us’ they will first begin to heed not though they are
our guardians, having set too little store by music first and
second by gymnastic*, and so our® children will grow up with-
out us. And the rulers who succeed them will have little of
the guardian in them to prove Hesiod’s races and your own,—
races of gold and silver and copper and iron. And, iron mixed
with silver, and copper with gold, unlikeness will arise within,
and inequality wherein there is no harmony, which evermore
breed war and enmity, whereinsoever they arise. This surely
is the pedigree of Sedition, wherever she arises, evermore.

To Plants and animals comes production or non-production of soul and bodies,
whenever revolutions join for each the circumfereces of their circles,
Plants and animals have fixed periods of gestation which may be represented by circles whose circumferences revolve.
Every time that the fixed point A is reached, there is: adpyovia

The period of gestation for a human creature is measured by the first number which contains w x w’, # x 2”, and yxy";
w, x, and y denoting three distances in months from the time of a child’s conception,
and these multiplications rendering all things conversable and rational towards one another.
Now we have seen that 216 is the whole number of B; and wxw’, axa, yxy’, are contained in 216,
if we put w=3, c=4, y=5, since 216 = (3 x 3") + (4x 4°) + (5 x 5°).

(1) w^3 + x^3 + y^3 = z = 216,
where w = 3, x = 4, y = 5.
i,e the pythagorean triangle.
(2) [(w+a+y) x 5]^4 = 3600^2 = 4800 * 2700.

It will be observed that in the left-hand member of both
equations no number occurs which is not the number of a side
in the Pythagorean triangle, and further, that in the second
equation the numbers of the sides of this triangle virtually
occur twice over,viz. first in w+x+y, ie. 3+4+5, and second,
when we multiply the sum of these terms, which are 3 in
number, by 5, and raise the product to the power denoted by 4.
Thus are the symbols on the Sibyl’s leaves deciphered in sibyls leaves.

The first number, 216, he obtains, with
Dupuis, not from the Pythagorean triangle, but from 2^3 x 3^3, the
smallest number in which each member of the two scales
1, 2, 4, 8 and 1, 3, 9, 27, is contained as a factor.

The method is Aoytopds
per aicOnoews, and in the end it fails, from no fault of our
rulers, but, as we shall see, dud ro pn pévery pndév ard’
dwavra év tit twepiodw peraBaraAeu, because “the great world
spins for ever down the ringing grooves of change.”
"""

import math
from num_utils import factors

# éxarov &é uBwv tpiddos.
one_hundred_cubes_of_3 = 100 * (3 ** 3) # 2700
# éxardv pév dpiOuov aro Stapérpov pnTov teumacos, Seopévwn évos Exaotwv, appntarv dé Svoiv.
hundred_squares_of_seven_wanting_1 = (100 * (7 ** 2)) - 100
# Now the nearest rational number to sqrt(50) is 7 = sqrt(49)
area_of_squares = 7

cube_of_six = 216

sixty_cubes = 60 ** 4
"""
the process which calls a
thing into being out of nothing isdaA7n yéveats, not avénacs : in
. ab&nous the original size is not lost, but increased.
this to the number 60.
Now apply Increased once, what does it become ?
Certainly not 60, which it already is: else what of the words
Tov évuTdpxovtTos émidoou, and viropéves TO avTO TO av-
Eavopevov,...év0a 8 To wéyeOos TO avTo ov péver? Does
the process of av&nous, when applied to a number, scare it away
first, and afterwards tempt it back agam? Credat Judaeus
_Apella. 60 once “increased” (i.e. according to the Greek idiom’,
multiplied by itself), 1s 60’; twice “increased” it is 60°; thrice
‘“‘increased ’” it 1s 60°. Apply the reverse process to 60°, and
the absurdity of the usual interpretation will at once appear.
If 60° is 60 three times “increased,” then 60* is 60 twice ‘“‘in-
creased,” 60 is 60 once increased, and nothing—or rather, unity,
which is the point’—is 60. Shylock will “make money for
others and not for himself” if he even takes
“doit of usance” by this scale: ‘‘Give me my principal and let me go;
I pray you give me leave to go from hence; I am not well.”

the keystone of the whole fabric of the Nuptial Number I
make no apology for presenting the drift of my argument in a
tabulated form:
1    = unity
60   = unity once multiplied by 60
60^2 = 2 *

multiplications of roots by
squares,—in other words, cubings. Take for example w x w*
axa, yxy". Each of these, taken by itself, is an avEnous
Suvapévyn te xal Svvactevopéevn: collectively, they are avEnoecs
Suvapevai Te Kat Svvacrevoyevat. The awkwardness of the
_English expression “ root-and-square multiplications” is escaped

Three, four, and five are the only three numbers the sum of
whose cubes will produce the number 216, which we have seen
to be the whole number of B.
There remain the words dpotovvtwy te Kal avopsorovyreyr
kal av&ovrav xal d@ivovtwv. These words are not here used
with any geometrical or arithmetical meaning, and it will be
shewn in Part 2 that they denote months and nothing more.

They tell us in what the dwoordoets consist: it is “distances
of months,” “ distances in months” with which we have to deal,
_ for the three azroaraceis, as we shall see, are the third, fourth,
and fifth months after a child has been conceived.
"""
# adpyovia
#4800 : 2700 = 48 : 27
#other words, by multiplying both terms of the ratio 48 : 27 by 100.
rect_a = 4800
rect_b = 2700
rect_area = rect_a * rect_b # = 1296000
factors_360 = factors(360)
factors_360.append(360)
square_360 = 360 ** 2
#print(factors_360)
factors_of_factors = [factors(v) for v in factors_360]
#print(factors_of_factors)
"""
let A, B, C be points of a right triangle
let the side AB = 3, and AC = 4, join BC and your diagram is complete.
Then BC^2 = 3^2 + 4^2 = 9 + 16 = 25; «. BC=5.


"""
def ratio_series(n):
  ret = [[3,4]]
  for i in range(0,n):
    prev_a = ret[i][0]
    prev_b = ret[i][1]
    prev_d = prev_b - prev_a
    prev_s = prev_a + prev_b
    cur_a = prev_s - prev_d
    cur_b = prev_s + prev_d
    ret.append([cur_a,cur_b])
  return ret

print(ratio_series(10))

#print(pythtriExp(3))


def pyth_triangle(n):
  if isinstance(n,int):
    a = n
    b = n + 1
    c = int(math.hypot(a,b))
    area = int((a * b) / 2)
    return dict(A=a, B=b, Hyp=c, Area=area)

#pythtriangle(3)
hour       = (60 * 60) #in seconds
dayPeriod  = hour * 24 #in seconds
yearPeriod = 36

def allDistinct(_list):
    return len(_list) == len(set(_list))


def sinesOfPeriod(whole,start,end):
    if isinstance(start, int) and isinstance(end, int) and whole > end > start >= 0:
      arclen = (2 * math.pi) / whole
      return [math.sin(arclen * rational_index) for rational_index in range(start,end)]
    else:
        raise ArithmeticError("cannot compute,start and end must be of of type int start not < end or end < whole")


def sinesOfDayHour(n):
    start = hour * (n % 23)
    end = start + hour
    return sinesOfPeriod(dayPeriod,start,end)

def factors_pattern():
  ret = []
  for i in range(1,len(factors_360)):
    index = i
    val = factors_360[i]
    _factors = factors_of_factors[i]
    facsum = sum(factors_of_factors[i])
    tri = pyth_triangle(val)
    print(dict(index=index, val=val, facsum=facsum, tri=tri))
    ret.append(dict(index=index,facts=_factors,val=val,facsum=facsum,tri=tri))
  return ret

factors_pattern()
#print(factors_pattern())




#Here we prove by induction, that we can associate a unique sine value to every second of a 24h period
#for i in range(0,23):
#    arr = sinesOfDayHour(i)
#    print(allDistinct(arr))

#print(factors(360))







































#print(c_tri)
#print(120-90,150-120)
#print((pyth_area_tri(30) / 2) * 2)
#print(((216 * 30) * 100) / 18)
#print(((216 * 30) * 100) / 24)
#print(pyth_side_a(30))
#print(pyth_side_b(30))
#print(pyth_hypot(30))
#print(pyth_hypot(pyth_area(2)))



#print(nuptial_hypot)
#print(nuptial_area * nuptial_hypot)
#print(cosmic_ratio)

#fac_60      = utils.factors(60)
#first_sqr   = first_area ** 2 # 6^2 = 36
#first_cube  = first_area ** 3 # 6^3 = 216 is the first cube of the first area
#days_great_year  = (3*4*5) ** ages_of_man #prod of pythagorean tripple is 60^4=12960000
#days_cosmic_year = days_great_year * 2
#years_great_year = days_great_year // unit_cycle
#years_cosmic_year = years_great_year * 2
#cosmic_ratio = days_cosmic_year / first_cube

#print(pyth_area(60))

#powers_of_3 = [3*n for i in range(1,12)][-1]
#powers_of_4 = [pow(3,i) for i in range(1,12)][-1]
#print(pyth_areas)
#print(powers_of_3)

#great_area = 2700 * 4800
#great_hyp = math.hypot(2700,4800)



#ages_of_man = 4
#days_greatyear  = first_prod**ages_of_man // unit_cycle # 36000
#years_greatyear = days_greatyear // 360
#days_universe   = days_greatyear * 2
#years_universe  = years_greatyear * 2
#print(days_universe / 216)
#print(root_by_sqr)
#print(pyth_hypots)
#print(pyth_areas)













"""
great_area = 2700 * 4800
great_hyp = math.hypot(2700,4800)
root_and_sqr = [v*v**2 for v in pyth_tri]
print(root_and_sqr)

#(math.hypot(2700,4800))
great_year = great_area / unit_cycle # = 36000
areas = [12 * (n ** 2) for n in range(1, 901)][-1]
print(areas)
print(great_hyp / 360)
print(6*36)



def pyth_tri_area_pow(n):
  a = 3**n
  b = 4**n
  c = int(math.hypot(a,b))
  return int((a*b)/2)

def pyth_tri_area(n):
  a = 3*n
  b = 4*n
  c = int(math.hypot(a, b))
  area = int((a * b) / 2)
  return area

def point_on_circle(y,r):
    return math.sqrt(r - pow(y, 2))

def pyth_rect(n):
  if isinstance(n,int):
    a = 3*n
    b = 4*n
    c = int(math.hypot(a,b))
    area = int(a * b)
    return dict(A=a, B=b, Hyp=c, Area=area)

pyth_area_pow_series = [pyth_tri_area_pow(i) for i in range(1,12)]
pyth_area_series = [pyth_tri_area(i) for i in range(1,12)]
pyth_area_prod_series = [p[0] * p[1] for p in utils.adj(pyth_area_series)]
pyth_area_prod_pow_series = [p[0] * p[1] for p in utils.adj(pyth_area_pow_series)]
#print(utils.adj(pyth_area_series))
print(pyth_area_series)
print(pyth_area_pow_series)
print(pyth_area_prod_series)
print(pyth_area_prod_pow_series)
print([36000 / pyth_area_prod_series[i] for i in range(0,len(pyth_area_prod_series))])
pyth_tri_areas = [6, 24, 54, 96, 150, 216, 294, 384, 486, 600, 726]
pyth_tri_pow_areas = [6, 72, 864, 10368, 124416, 1492992, 17915904, 214990848, 2579890176, 30958682112, 371504185344]
pyth_tri_areas_adj_prod = [144, 1296, 5184, 14400, 32400, 63504, 112896, 186624, 291600, 435600]
factors_of_360 = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120, 180]
#print(utils.factors(360))
#pyth_triangles = [pyth_triangle(i) for i in range(1,36)]
#print([t.get("A") * t.get("B") * t.get("Hyp") for t in pyth_triangles])
#print([t.get("A") * t.get("B") for t in pyth_triangles])
#print([pyth_triangle(i) for i in range(1,12)])
"""



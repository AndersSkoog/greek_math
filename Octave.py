import math_utils
import Diophantus
from Diophantus import divide_with_ratio

"""
Early sketch for thinkng about how to generate a musical octave of harmonic ratios using a root note (a chosen lowest frequency or longest length of a pythagorean string) and a note count (number of intervals in the octave).
Why should we confine ourselves to the western system of equal intervals between notes?
Its so boring, goal here is to explore some general mathematical rules for generating new and unheard scales from imaginary civilizations.

"""

def generateOctave(temrament,notecnt,interval):
  temrament_factors = utils.factors(temrament)

def prop(l,h):
 return h - (l + 1)

def harm_mean(A, B):
  nom = 2 * (A*B)
  dnom = A + B
  return nom / dnom

def arithmetic_mean(A, B):
  return (A + B) / 2

def serial(start,l,fn):
  ret = [start]
  for i in range(1,len(l)):
    ret.append(fn(ret[i-1],l[i]))
  return ret

def propvalue(base,l,h):
  factors = utils.factors(base)
  low = base * l
  high = base * h
  h_factors = utils.factors(high)
  ret = high / h_factors[h+1]
  return ret

def generateOctave(root_note,note_count):
  fc = utils.factors(temp)
  root = int(temp / fc[notecnt])
  root_fc = utils.factors(root)
  ratios = [divide_with_ratio(root,r) for r in root_fc]
  test = serial(root,root_fc,lambda prev,li: prev + divide_with_ratio(36,li)[1])
  print(test)
  print(root_fc)
  print(ratios)

  #print(prop_vals)
  #3:2 36 + (36 / 3)


generateOctave(36,8)





"""
notecnt = 8
factors_of_360 = utils.factors(360)
root_note = int(360 / factors_of_360[notecnt])
root_note_factors = utils.factors(root_note)
smallest_interval = int(root_note / root_note_factors[-1])
lowest_octave = [root_note * root_note_factors[i] for i in range(notecnt)]
#intervals = [f *  for f in root_note_factors]
#print(36 + 18)
#print(root_note_factors)
#print(lowest_octave)
#print(72 / utils.factors(36*2)[3])
#print(36+(18*2))
#print(utils.factors(72))
#print(propvalue(36,1,2))
generateOctave(360,8)
"""

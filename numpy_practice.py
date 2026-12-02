import numpy as np
print(np.__version__)
'''array = np.array([1,2,3,4,5])
array =  3 * array

print(array)'''
array = np.array([[['a','b','c'],
                  ['d','e','f'],
                  ['g','h','i']],

                 [['j','k','l'],
                  ['m','n','o'],
                  ['p','q','r']],

                 [['s','t','u'],
                  ['v','w','x'],
                  ['y','z'," "]]])
word =array[0,0,0]+array[1,1,1]+array[2,0,2]
print(word)

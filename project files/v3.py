import numpy as np
input = int(input("enter any 4 digit no. : "))
if len(str(input)) <= 4:
    number = input
else:
    print('max is 4 characters')
in_1 = len(str(number))
in_2 = set(str(number))
a0_0 = in_1/10
if '4' in in_2:
    a0_1 =0.1
else:
    a0_1=0
oactiv = np.array([a0_0,a0_1])
hwet = np.array([
     [0,3],
     [4,0]
])    
hbias = np.array([-0.9,-0.7])
def sigmoid(x):
    return 1/(1+ np.exp(-x))
hact = np.dot(hwet,oactiv) + hbias
hact = sigmoid(hact)
owet = np.array([
    [1,1],
    [-1,-1],
    [-1,1],
    [2,-1],
]
)
obias = np.array([-0.46,1.5,0.17,0.52])
oact = np.dot(owet,hact) + obias
oact = sigmoid(oact)
print(oact)
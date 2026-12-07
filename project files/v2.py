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

hw0_0 = 0
hw0_1 = 3
hb0 = -0.9
a1_0 = hw0_0*a0_0 + hw0_1*a0_1 + hb0
a1_0 = 1/(1 + (2.7182818**(-a1_0)))
hw1_0 = 4
hw1_1 = 0
hb1 = -0.7
a1_1 = hw1_0*a0_0 + hw1_1*a0_1 + hb1
a1_1 = 1/(1 + (2.7182818**(-a1_1)))
ow0_0 = 1
ow0_1 = 1
ob0 = -0.46
a2_0 = ow0_0*a1_0 + ow0_1*a1_1 + ob0
a2_0 = 1/(1 + (2.7182818**(-a2_0)))
ow1_0 = -1
ow1_1 = -1
ob1 = 1.5
a2_1 = ow1_0*a1_0 + ow1_1*a1_1 + ob1
a2_1 = 1/(1 + (2.7182818**(-a2_1)))
ow2_0 = 1
ow2_1 = -1
ob2 = 0.17
a2_2 = ow2_0*a1_1 + ow2_1*a1_0 + ob2
a2_2 = 1/(1 + (2.7182818**(-a2_2)))
ow3_0 = -1
ow3_1 = 2
ob3 = 0.52
a2_3 = ow3_0*a1_1 + ow3_1*a1_0 + ob3
a2_3 = 1/(1 + (2.7182818**(-a2_3)))
print( a2_0, a2_1, a2_2, a2_3)

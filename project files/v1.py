```neuron_1 = int(input('enter any no.'))
neuron_1 = neuron_1/10
bias = -1
h_neuron_1 = 0.6
h_neuron_1 = h_neuron_1*neuron_1 + bias
h_neuron_1 = 1/(1+(2.7182818**(-h_neuron_1)))
neuron_2 = 0
neuron_3 = 0.3
neuron_4 = 0.6
neuron_5 = 1
if neuron_2 < h_neuron_1 <= neuron_3:
 print(1)
elif neuron_3 < h_neuron_1 <= neuron_4:
 print(2)
elif neuron_4 < h_neuron_1 <= neuron_5:
 print(3)
else:
 print(0)
```

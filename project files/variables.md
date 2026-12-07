imp. variables i used:

v1:

1. neuron 1 : for input neuron

2. h_neuron_1 : for the neuron of the hidden layer

3. neuron 2-5 : just for the hard coded boundaries of the output

v2:

1. a0_0-a2_3 : the activation values of all the neurons, where the first numeric digit signifies the layer the neuron is present in, 0 for input, 1 for hidden, 2 for output
   and the second numeric digit signifies the no./ position of the neuron in the given layer.

2. ow0_0-ow3_1 and hw0_0-hw0_1 : the weights of the output layer neurons (o) hidden layer neurons (h) respectively, where the first digit is for the position of the neuron in
   the given layer and the second is for the the position of the neuron in the previous layer which it is connected to.

3. ob0-ob3 and hb0-hb1 : biases of the output layer neurons (o) and the hidden layer neurons (h) respectively, where the digit signifies the position of the neuron in the given layer.

v3:

1. in_1 & in_2 : input neurons 1 and 2.

2. a0_0 & a0_1 : same as previous.

3. iactiv, oct, hact : activation arrays of the input, output and the hidden layer neurons respectively.

4. owet & hwet : weight matrix of the output and hidden layer neurons respectively.

5. obias & hbias : biases of output and hidden layer neurons respectively.

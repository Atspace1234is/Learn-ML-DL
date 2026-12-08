# Learn-ML-DL
just my projects as I learn ML and DL

## version history:

### v1:
Its a single neuron mlp with 1 input neuron and 1 hidden layer neuron , while the code says neurons for output neurons, they are just hardcoded boundaries to see where the activation of the hidden layer neuron falls in.

### v2:
Its a big jump up from the previous version, its a 2 X 2 X 3 architecture with 2 neurons in the input layer, 2 in the hidden layer and 4 in the output layer.

The goal of the network is simple. when given any 4 digit or lower no., it has to predict one the following four things:
1. the the input is a 4 digit no. only.
2. the input is has the number 4 in it
3. the input is 4 digits and has number 4 in it simultaneously
4. the input is neither 4 digits, nor does it has the number 4 in it

For this, i first used len to count the no. of digits in the input, and stored the value after dividing by 10 as the activation value of the first neuron of the input layer.

Then is used set to find what digits does the input have then used a conditional if block to store 0.1 as the activation value of the neuron 2 of the input layer if the input has 4 in it else, it stores 0

Next i decided to chose -1 to 1 as the range where i want all the values inside the sigmoid to fall into, to this extent i carefully handpicked the weights for both the connections of each neuron of the hidden layer and a bias for each of them too

Then i stored their activations into a variable by manually first calculating the values inside the sigmoid function through the general (weight1*activation1 + weight2*activation2 + bias) formula which i then inputted into a hand written sigmoid function.

### Note : i gave each neuron of the hidden layer a job , neuron 1 decides how big the input is and the neuron 2 decides whether 4 is present in the input, and i set the weight of the connection to input neuron 2 and 1 to 0 for the neuron 1 and 2 of the hidden layer respectively

### Note : i pruned the original 6 neuron concept to leave just 2 since the other 4 were mostly redundant.

Then i calculated the all the weights and biases of the output layer neurons painstakingly by hands for over a few hours, yes all 12 of them all with just a notebook and my brain, then i used those weights and biases to calculate the activations of the output layer, then printed out these values

I also ran a sweep script of all 9999 possible no. combinations and the result was 100% accuracy with 0 mismatches,
margin=+0.011988 | num=1000 | exp=a2_2 pred=a2_2 | outs=[0.6318, 0.6225, 0.6438, 0.5956]
this was the closest the outputs of these neurons got, see sweep_report.txt or sweep_results.csv from for anything else, see ya at v3

### v3:
Simple optimizations, optimized with numpy, reduced code length to 33 lines from 44, a sharp 11 lines cut or 25% smaller code with about the same output, same sweep cause the output and the values of the weights and biases are the same.

### Note (optimizations) : used arrays and dot product.

See ya at v4!

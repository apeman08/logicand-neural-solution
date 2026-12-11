from lib import Data, Neuron

if __name__ == "__main__":
    data = Data(7)
    neuron = Neuron()
    print(f"Initial Weights: {neuron.weights}, Initial Bias: {neuron.bias}")
    # Epochen
    for i in range(10):
        dataset = data.generate_data()
        for index, item in enumerate(dataset):
            #print(item.get("expected"))
            #print(item.get("input"))
            neuron.and_logic(item.get("input")[0], item.get("input")[1], item.get("expected"))
        percentage = neuron.get_percentage()
        print(f"Epoche {i} percentage: {percentage}%")
    print(f"Weights: {neuron.weights}, Bias: {neuron.bias}")
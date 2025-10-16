class InsertionSort:
    def __init__(self, array):
        self.array = array

    def sort(self):
        for i in range(1, len(self.array)):
            key = self.array[i]
            j = i - 1
            while j >= 0 and key < self.array[j]:
                self.array[j + 1] = self.array[j]
                j -= 1
            self.array[j + 1] = key

    def display(self):
        print("Gesorteerde Array:")
        for element in self.array:
            print(element, " ")
        print()


if __name__ == "__main__":
    input_array = [12, 11, 13, 5, 6]
    sorter = InsertionSort(input_array)
    print("Originele Array:")
    for element in input_array:
        print(element," ")
    print("\n")
    sorter.sort()
    sorter.display()

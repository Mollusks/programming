# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Test score averager

def test_average():
    test = 0
    for i in range(3):
        score = int(input("Test score: "))
        test = score + test
    test_score = test/3
    print(f"Average: {test_score:.1f}")
test_average()
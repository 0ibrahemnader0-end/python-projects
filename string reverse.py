sentence = input("Enter a sentence : ").split()
index = -(len(sentence) + 1)
after_reverse = sentence[-1:index:-1]
print(" ".join(after_reverse))


sentence = input("Enter a sentence : ").split()
after_reverse = sentence[::-1]
print (" ".join(after_reverse))


sentence = input("Enter a sentence : ").split()
sentence.reverse()                            #!  in place
@ نفس فانكشن ال random.shuffle بردو مينفعش استخدم ال المتغير
print(" ".join(sentence))


sentence = input("Enter a sentence : ").split()
after_reverse = list(reversed(sentence))            #! iterator
print(" ".join(after_reverse))

#! how are you, broooo

target ?= main.cpp


res:
	g++ -std=c++23 $(target) -o res -lstdc++exp

run: clean res
	res.exe

clean:
	del res*


.PHONY: clean run

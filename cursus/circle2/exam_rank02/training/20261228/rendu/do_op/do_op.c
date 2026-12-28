#include<stdio.h>
#include<unistd.h>
#include<stdlib.h>

int main(int ac, char **av) {
	int a = 0;
	int b = 0;
	char c;
	if (ac == 4) {
		a = atoi(av[1]);
		b = atoi(av[3]);
		c = av[2][0];
		if (c == '+') {
			printf("%d", a + b);
		}
		if (c == '-') {
			printf("%d", a - b);
		}
		if (c == '*') {
			printf("%d", a * b);
		}
		if (c == '/') {
			printf("%d", a / b);
		}
		if (c == '%') {
			printf("%d", a % b);
		}
	}
	printf("\n");
	return 0;
}

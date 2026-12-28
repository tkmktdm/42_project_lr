#include<stdio.h>
#include <stdlib.h>

int main(int ac, char **av) {
	if (ac == 2) {
		int n = atoi(av[1]);
		int p = 2;
		if (n == 1) {
			printf("1");
		}
		while (n > 1) {
			if (n % p == 0) {
				printf("%d", p);
				n = n /p;
				if (n > 1) {
					printf("*");
				}
			} else {
				p++;
			}
		}
	}
	printf("\n");
	return 0;
}

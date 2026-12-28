#include<unistd.h>
// #include<stdio.h>

int main(int ac, char **av) {
	int i = 0;
	char c;
	if (ac == 2) {
		while(av[1][i]) {
			c = av[1][i];
			// printf("%d", av[1][i] - 13);
			if (c >= 'a' && c <= 'z') {
				if (c > 'm') {
					c = c-13;
					write(1, &c, 1);
				} else {
					c = c+13;
					write(1, &c, 1);
				}
			} else if (c >= 'A' && c <= 'Z') {
				if (c > 'M') {
					c = c-13;
					write(1, &c, 1);
				} else {
					c = c+13;
					write(1, &c, 1);
				}
			} else {
				write(1, &c, 1);
			}
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}

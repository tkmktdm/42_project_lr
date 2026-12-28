#include<unistd.h>
int main (int ac, char **av) {
	int i = 0;
	if (ac == 2) {
		char *c = av[1];
		while (c[i]) {
			if (c[i] >= 'a' && c[i] <= 'z') {
				c[i] -= 32;
			} else if (c[i] >= 'A' && c[i] <= 'Z') {
				c[i] += 32;
			}
			write(1,&c[i],1);
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
